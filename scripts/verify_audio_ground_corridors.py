"""Verify bounded physical changes; deliberately does not qualify USB or the board."""
from pathlib import Path
from collections import Counter
import hashlib, json
from shapely.geometry import Polygon, LineString, Point, box
from shapely.ops import unary_union

R = Path(__file__).resolve().parents[1]
D = R / 'dist/audio-ground-corridors-six-repaired'
B = R / 'dist/audio-upstream-pullup'
load = lambda p: json.loads(p.read_text())
sha = hashlib.sha256((D / 'circuit.json').read_bytes()).hexdigest()
old, new = load(B / 'circuit.json'), load(D / 'circuit.json')
cfg = load(R / 'evidence/controller/audio-reference-crossings/paths.json')
plan = load(R / 'evidence/controller/audio-ground-corridors/repaired-plan.json')
assert hashlib.sha256((B / 'circuit.json').read_bytes()).hexdigest() == cfg['baseline_sha256']
a = {t['pcb_trace_id']: t for t in old if t['type'] == 'pcb_trace'}
b = {t['pcb_trace_id']: t for t in new if t['type'] == 'pcb_trace'}
changed = set(cfg['removed_tracks'])
clean = lambda t: [{k: v for k, v in q.items() if k not in ['is_inside_copper_pour', 'copper_pour_id']} for q in t['route']]
assert len(b) == 547 and set(b) - set(a) == {'upstream_ref_CTRL_feed_' + str(i) for i in range(3)}
for k in a:
    if k not in changed:
        assert clean(a[k]) == clean(b[k]), k
    assert {f: v for f, v in a[k].items() if f != 'route'} == {f: v for f, v in b[k].items() if f != 'route'}, k
for typ in ['source_component', 'source_port', 'source_net', 'source_trace', 'pcb_component', 'pcb_port', 'pcb_smtpad', 'pcb_plated_hole', 'cad_component', 'pcb_board']:
    x = {v[typ + '_id']: v for v in old if v['type'] == typ}
    y = {v[typ + '_id']: v for v in new if v['type'] == typ}
    assert all(y[k] == v for k, v in x.items()), typ
    assert len(y) - len(x) == {'source_port': 20, 'pcb_port': 20, 'pcb_component': 5}.get(typ, 0), typ
vkey = lambda v: (v.get('pcb_trace_id'), round(v['x'], 8), round(v['y'], 8), v['outer_diameter'], v['hole_diameter'], tuple(v['layers']))
va = Counter(vkey(v) for v in old if v['type'] == 'pcb_via')
vb = Counter(vkey(v) for v in new if v['type'] == 'pcb_via')
assert not (va - vb) and sum(vb.values()) == 570
assert all(abs(v['hole_diameter'] - .3) < 1e-9 and abs(v['outer_diameter'] - .45) < 1e-9 and set(v['layers']) == {'top', 'inner1', 'inner2', 'bottom'} for v in new if v['type'] == 'pcb_via')
for name in ['native-build', 'independent-checks', 'ground-islands', 'ctrl-3v3-islands', 'cad-verification', 'dual-module-controls', 'display-connector-verification', 'inner-via-clearance', 'power-plane-drill-clearance', 'reference-audit', 'clock-reference-audit', 'ground-reference-measurement']:
    assert load(D / (name + '.json'))['input_sha256'] == sha, name
native = load(D / 'native-build.json')
assert not native['hard_errors'] and native['port_findings'] == 280
acc = load(D / 'acceptance.json')
assert acc['phase_candidate_passes'] and acc['selected_nets'] == 188 and acc['selected_pcb_ports'] == 984
for name, count in [('ground-islands', 346), ('ctrl-3v3-islands', 72)]:
    g = load(D / (name + '.json'))
    assert g['main_component_ports'] == count and g['disconnected_' + ('ground' if count == 346 else 'rail') + '_ports'] == 0
partition = lambda g: sorted(sorted(p['label'] for p in c['ports']) for c in g['groups'] if c['ports'])
for net in ['HUB_3V3', 'USB_PORT4_OVERCURRENT_N', 'HUB_STRAP_48', 'USB_PORT3_N', 'USB_PORT3_P', 'SYS_5V', 'AON_3V3']:
    g = load(D / (net + '-islands.json'))
    assert g['input_sha256'] == sha and partition(g) == partition(load(B / (net + '-islands.json'))), net
for net in cfg['removed_tracks'].values():
    g = load(D / (net + '-islands.json'))
    assert g['input_sha256'] == sha and g['main_component_ports'] == g['rail_ports'], net
for name in ['reference-audit', 'clock-reference-audit']:
    x, y = load(B / (name + '.json')), load(D / (name + '.json'))
    assert len(x['paths']) == len(y['paths'])
    for u, v in zip(x['paths'], y['paths']):
        assert u['net'] == v['net'] and len(u['segments']) == len(v['segments'])
        for s, t in zip(u['segments'], v['segments']):
            for metric in ['centerline_without_connected_adjacent_GND_mm', 'without_adjacent_GND_outside_own_transition_disks_mm', 'copper_sweep_outside_adjacent_GND_mm2']:
                assert t[metric] <= s[metric] + 1e-7, (name, u['net'], metric)
cad = load(D / 'cad-verification.json')
assert cad['actual_placed_meshes_loaded'] == 295 and cad['failed_mesh_loads'] == 0 and cad['missing_exact_models'] == ['J30', 'U62']
drill, pour = load(D / 'inner-via-clearance.json'), load(D / 'power-plane-drill-clearance.json')
assert not drill['below_requirement_pairs'] and not pour['below_requirement']

# Compare native union, so splitting overlapping rectangular source pours cannot
# conceal a distant plane change behind apparently local source edits.
parent = load(R / plan['baseline_native_directory'] / 'circuit.json')
allowed = [box(v[0]-.51, v[1]-.51, v[2]+.51, v[3]+.51) for v in plan['patch_bounds_mm']]
for p in plan['power_paths']:
    allowed.extend(Point(v['x'], v['y']).buffer(.6) for v in p['route'] if v['route_type'] == 'via')
    for u, v in zip(p['route'], p['route'][1:]):
        if (u['x'], u['y']) != (v['x'], v['y']):
            allowed.append(LineString([(u['x'], u['y']), (v['x'], v['y'])]).buffer(.4))
scope = unary_union(allowed)
def plane(rows, layer, net):
    ps = []
    # Source net association is carried by each native pour's source_net_id.
    ids = {x['source_net_id'] for x in rows if x['type'] == 'source_net' and x.get('name') == net}
    for p in rows:
        if p['type'] != 'pcb_copper_pour' or p['layer'] != layer or p.get('source_net_id') not in ids:
            continue
        s = p['brep_shape']
        ps.append(Polygon([(v['x'], v['y']) for v in s['outer_ring']['vertices']], [[(v['x'], v['y']) for v in h['vertices']] for h in s.get('inner_rings', [])]))
    return unary_union(ps)
delta = {}
for layer in ['inner1', 'inner2']:
    for net in ['GND', 'CTRL_3V3']:
        x, y = plane(parent, layer, net), plane(new, layer, net)
        outside = x.symmetric_difference(y).difference(scope).area
        assert outside < 1e-6, (layer, net, outside)
        delta[layer + '/' + net] = {'added_mm2': y.difference(x).area, 'removed_mm2': x.difference(y).area, 'outside_scope_delta_mm2': outside}
ref = load(D / 'ground-reference-measurement.json')
assert all(leg[layer]['outside_all_signal_via_zones_without_GND_mm'] < 1e-7 for leg in ref['legs'] for layer in ['top', 'bottom'])
assert all(all(v > .088 for v in q['annulus_main_GND_contact_mm2'].values()) for q in ref['ground_returns'])
out = {'status': 'PASS_BOUNDED_ROUTING_REFERENCE_DIAGNOSTIC_ONLY', 'input_sha256': sha, 'tracks': 547, 'vias': 570, 'remaining_findings': 280, 'unchanged_old_tracks': 538, 'reworked_old_tracks': sorted(changed), 'original_drilled_barrels_retained': 555, 'GND_pads_connected': 346, 'CTRL_3V3_pads_connected': 72, 'selected_nets': 188, 'selected_pads': 984, 'old_USB_and_audio_clock_reference_metrics_not_worse': True, 'plane_delta_from_six_crossing_stage': delta, 'actual_loaded_meshes': 295, 'missing_exact_models': ['J30', 'U62'], 'warnings': load(D / 'independent-checks.json')['counts'], 'USB_impedance_return_inductance_eye_and_hardware_accepted': False, 'extra_lateral_reference_margin_still_incomplete': True, 'order_ready': False, 'goal_status': 'ACTIVE'}
(D / 'milestone-verification.json').write_text(json.dumps(out, indent=2) + '\n')
print(json.dumps(out, indent=2))
