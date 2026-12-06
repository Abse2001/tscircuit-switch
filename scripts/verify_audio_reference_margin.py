"""Strict six-barrel scope and existing connectivity/reference regression guard."""
from pathlib import Path
from collections import Counter
import json, hashlib
from shapely.geometry import Point, LineString, Polygon
from shapely.ops import unary_union

R = Path(__file__).resolve().parents[1]
B = R / 'dist/audio-ground-corridors-six-repaired'
D = R / 'dist/audio-reference-margin'
load = lambda p: json.loads(p.read_text())
raw = (D / 'circuit.json').read_bytes(); sha = hashlib.sha256(raw).hexdigest()
old, new = load(B / 'circuit.json'), json.loads(raw)
p = load(R / 'evidence/controller/audio-reference-margin/barrel-relocation-plan.json')
assert hashlib.sha256((B / 'circuit.json').read_bytes()).hexdigest() == p['baseline_sha256']
clean = lambda route: [{k: v for k, v in x.items() if k not in ['copper_pour_id', 'is_inside_copper_pour']} for x in route]
a = {t['pcb_trace_id']: t for t in old if t['type'] == 'pcb_trace'}
b = {t['pcb_trace_id']: t for t in new if t['type'] == 'pcb_trace'}
assert set(a) == set(b) and len(b) == 547
changes = {x['replaces_track']: x for x in p['paths']}
for key in a:
    assert {k: v for k, v in a[key].items() if k != 'route'} == {k: v for k, v in b[key].items() if k != 'route'}, key
    route = clean(b[key]['route'])
    if key not in changes:
        assert route == clean(a[key]['route']), key
    else:
        x = changes[key]
        expected = clean(x['route'])
        # Native restores pin IDs at the same original endpoints.
        for q in expected:
            q.pop('start_pcb_port_id', None); q.pop('end_pcb_port_id', None)
        observed = [{k: v for k, v in q.items() if k not in ['start_pcb_port_id', 'end_pcb_port_id']} for q in route]
        assert observed == expected, key
        for i, (u, v) in enumerate(zip(clean(a[key]['route']), route)):
            if i not in x['moved_original_nodes']: assert u == v, (key, i)
            else: assert {k: z for k, z in u.items() if k not in ['x', 'y']} == {k: z for k, z in v.items() if k not in ['x', 'y']}, (key, i)
for typ in ['source_component','source_port','source_net','source_trace','pcb_component','pcb_port','pcb_smtpad','pcb_plated_hole','cad_component','pcb_board']:
    assert sorted([x for x in old if x['type'] == typ], key=lambda x: json.dumps(x, sort_keys=True)) == sorted([x for x in new if x['type'] == typ], key=lambda x: json.dumps(x, sort_keys=True)), typ
key = lambda v: (v.get('pcb_trace_id'), round(v['x'], 7), round(v['y'], 7), v['hole_diameter'], v['outer_diameter'], tuple(v['layers']))
va = Counter(key(v) for v in old if v['type'] == 'pcb_via'); vb = Counter(key(v) for v in new if v['type'] == 'pcb_via')
assert sum(va.values()) == sum(vb.values()) == 570 and sum((va - vb).values()) == sum((vb - va).values()) == 6
for name in ['native-build','independent-checks','ground-islands','ctrl-3v3-islands','inner-via-clearance','power-plane-drill-clearance','reference-audit','clock-reference-audit','ground-reference-measurement']:
    assert load(D / (name + '.json'))['input_sha256'] == sha, name
native = load(D / 'native-build.json'); assert not native['hard_errors'] and native['port_findings'] == 280
acc = load(D / 'acceptance.json'); assert acc['phase_candidate_passes'] and acc['selected_nets'] == 188 and acc['selected_pcb_ports'] == 984
for name, count in [('ground-islands',346),('ctrl-3v3-islands',72)]: assert load(D / (name + '.json'))['main_component_ports'] == count
partition = lambda g: sorted(sorted(q['label'] for q in x['ports']) for x in g['groups'] if x['ports'])
for net in ['SYS_5V','AON_3V3','HUB_3V3','USB_PORT4_OVERCURRENT_N','USB_PORT4_POWER_EN','HUB_STRAP_40','HUB_STRAP_17','HUB_STRAP_31']:
    x = load(D / (net + '-islands.json')); assert x['input_sha256'] == sha
    if (B / (net + '-islands.json')).exists(): assert partition(x) == partition(load(B / (net + '-islands.json'))), net
    else: assert x['main_component_ports'] == x['rail_ports'], net
for name in ['reference-audit','clock-reference-audit']:
    x,y=load(B/(name+'.json')),load(D/(name+'.json'))
    assert len(x['paths']) == len(y['paths'])
    for u,v in zip(x['paths'],y['paths']):
        assert u['net'] == v['net'] and len(u['segments']) == len(v['segments'])
        for s,t in zip(u['segments'],v['segments']):
            for metric in ['centerline_without_connected_adjacent_GND_mm','without_adjacent_GND_outside_own_transition_disks_mm','copper_sweep_outside_adjacent_GND_mm2']:
                assert t[metric] <= s[metric]+1e-7,(name,u['net'],metric)
drill,pour=load(D/'inner-via-clearance.json'),load(D/'power-plane-drill-clearance.json')
assert not drill['below_requirement_pairs'] and not pour['below_requirement']
ref=load(D/'ground-reference-measurement.json')
assert all(x[layer]['outside_all_signal_via_zones_without_GND_mm']<1e-7 and x[layer]['wire_plus_0p15mm_lateral_margin_missing_GND_mm2']<1e-7 for x in ref['legs'] for layer in ['top','bottom'])
assert all(all(v>.088 for v in x['annulus_main_GND_contact_mm2'].values()) for x in ref['ground_returns'])
# Check regenerated pour unions beyond the metal intentionally relocated.
scope=[]
for key,x in changes.items():
    scope.extend(Point(*xy).buffer(.5) for xy in [x['old_via_xy_mm'],x['new_via_xy_mm']])
    for route in [a[key]['route'],b[key]['route']]:
        for i,(u,v) in enumerate(zip(route,route[1:])):
            if i not in x['moved_original_nodes'] and i+1 not in x['moved_original_nodes']:continue
            if u['route_type']==v['route_type']=='wire' and u['layer']==v['layer'] and (u['x'],u['y'])!=(v['x'],v['y']):
                scope.append(LineString([(u['x'],u['y']),(v['x'],v['y'])]).buffer(max(u['width'],v['width'])/2+.21))
scope=unary_union(scope)
def plane(rows,layer,net):
    ids={x['source_net_id'] for x in rows if x['type']=='source_net' and x.get('name')==net};ps=[]
    for q in rows:
        if q['type']!='pcb_copper_pour' or q['layer']!=layer or q.get('source_net_id')not in ids:continue
        s=q['brep_shape'];ps.append(Polygon([(v['x'],v['y'])for v in s['outer_ring']['vertices']], [[(v['x'],v['y'])for v in h['vertices']]for h in s.get('inner_rings',[])]))
    return unary_union(ps)
delta={}
for layer in ['top','inner1','inner2','bottom']:
    for net in ['GND','CTRL_3V3']:
        u,v=plane(old,layer,net),plane(new,layer,net);outside=u.symmetric_difference(v).difference(scope).area
        assert outside<1e-6,(layer,net,outside)
        delta[layer+'/'+net]={'added_mm2':v.difference(u).area,'removed_mm2':u.difference(v).area,'outside_changed_metal_scope_mm2':outside}
out={'status':'PASS_BOUNDED_REFERENCE_MARGIN_GEOMETRY_ONLY','input_sha256':sha,'tracks':547,'vias':570,'remaining_findings':280,'unchanged_tracks':541,'explicitly_relocated_old_barrels':6,'other_564_barrels_retained':True,'all_USB_pair_pullup_geometry_and_all_parts_pads_logical_CAD_exact':True,'selected_nets':188,'selected_pads':984,'GND_pads':346,'CTRL_supply_pads':72,'old_reference_metrics_not_worse':True,'extra_0p15mm_lateral_margin_missing_GND_mm2':0,'diagnostic_via_zone_radius_mm':.6,'diagnostic_margin_and_radius_are_not_USB_requirements':True,'impedance_eye_return_inductance_enumeration_hardware_accepted':False,'order_ready':False,'goal_status':'ACTIVE'}
out['bounded_pour_union_deltas']=delta
(D/'milestone-verification.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
