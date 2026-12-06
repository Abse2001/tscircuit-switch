"""Bounded return repair; lateral signal-antipad gaps and SI stay explicitly open."""
from pathlib import Path
from collections import Counter
import json,hashlib,math
from shapely.geometry import Point,LineString,Polygon,box
from shapely.ops import unary_union
R=Path(__file__).resolve().parents[1];B=R/'dist/module-usb-pair-initial';D=R/'dist/module-usb-return-initial';E=R/'evidence/controller/module-usb-return';load=lambda p:json.loads(p.read_text());old=load(B/'circuit.json');raw=(D/'circuit.json').read_bytes();new=json.loads(raw);sha=hashlib.sha256(raw).hexdigest();p=load(E/'control-plan.json');g=load(E/'ground-plan.json');assert hashlib.sha256((B/'circuit.json').read_bytes()).hexdigest()==p['baseline_sha256']==g['baseline_sha256'];paths={t['replaces_track']:t for t in p['paths']};assert len(paths)==3 and not p['failures']and len(g['ground_vias'])==4
clean=lambda r:[{k:v for k,v in q.items()if k not in ['start_pcb_port_id','end_pcb_port_id','copper_pour_id','is_inside_copper_pour']}for q in r]
for typ in ['source_component','source_port','source_net','source_trace','pcb_component','pcb_port','pcb_smtpad','pcb_plated_hole','cad_component','pcb_board']:
 key=typ+'_id';a={q[key]:q for q in old if q['type']==typ};b={q[key]:q for q in new if q['type']==typ};assert a.keys()<=b.keys(),typ
 extra=16 if typ in ['source_port','pcb_port']else 4 if typ=='pcb_component'else 0;assert len(b)-len(a)==extra,typ
 for k,q in a.items():assert b[k]==q,(typ,k)
a={q['pcb_trace_id']:q for q in old if q['type']=='pcb_trace'};b={q['pcb_trace_id']:q for q in new if q['type']=='pcb_trace'};assert a.keys()==b.keys()and len(b)==551
for tid,t in a.items():
 assert t.get('source_trace_id')==b[tid].get('source_trace_id')and t.get('connectsTo')==b[tid].get('connectsTo'),tid
 assert clean(b[tid]['route'])==clean(paths[tid]['route']if tid in paths else t['route']),tid
 if tid in paths:
  q=paths[tid];r=clean(t['route']);assert q['prefix'][:-1]==r[:q['lo']+1]and q['suffix'][1:]==r[q['hi']+1:]
  for index,xy in [(q['lo'],q['entry']),(q['hi'],q['exit'])]:assert LineString([(r[index]['x'],r[index]['y']),(r[index+1]['x'],r[index+1]['y'])]).distance(Point(xy['x'],xy['y']))<1e-8
  region=box(*q['bounds']).buffer(1e-7);assert all(region.covers(Point(v['x'],v['y']))for v in q['replacement_patch'])
oldv=[q for q in old if q['type']=='pcb_via'];newv=[q for q in new if q['type']=='pcb_via'];vk=lambda v:json.dumps({k:x for k,x in v.items()if k!='pcb_via_id'},sort_keys=True);assert not(Counter(vk(v)for v in oldv)-Counter(vk(v)for v in newv));assert len(oldv)==596 and len(newv)==604
assert all(v['hole_diameter']==.3 and v['outer_diameter']==.45 and set(v['layers'])=={'top','inner1','inner2','bottom'}for v in newv)
for name in ['native-build','independent-checks','ground-islands','ctrl-3v3-islands','module-usb-reference-audit','reference-audit','clock-reference-audit','hub-upstream-reference-audit','controller-clock-reference-audit','cad-verification','outer-via-drill-clearance','inner-via-clearance','power-plane-drill-clearance']:
 assert load(D/(name+'.json'))['input_sha256']==sha,name
native=load(D/'native-build.json');assert not native['hard_errors']and native['tracks']==551 and native['vias']==604 and native['port_findings']==264 and native['replacement_routes_applied']==3
checks=load(D/'independent-checks.json');assert not[q for q in checks['routing']+checks['placement']if q['type'].endswith('_error')and q['type']!='pcb_port_not_connected_error'];acc=load(D/'acceptance.json');assert acc['phase_candidate_passes']and acc['selected_nets']==192 and acc['selected_pcb_ports']==992
assert load(D/'ground-islands.json')['main_component_ports']==346 and load(D/'ctrl-3v3-islands.json')['main_component_ports']==72
partition=lambda q:sorted(sorted(v['label']for v in r['ports'])for r in q['groups']if r['ports'])
for n in ['SYS_5V','AON_3V3','HUB_3V3','MODULE_3V3','USB_MUX_OE_N','USB_MUX_SELECT_RECOVERY','PD_RESET','PD_SCL','HDMI_DDC_SCL']:
 q=load(D/(n+'-islands.json'));assert q['input_sha256']==sha;baseline=E/('baseline-'+n+'-islands.json')if n in ['PD_RESET','PD_SCL','HDMI_DDC_SCL']else B/(n+'-islands.json');assert partition(q)==partition(load(baseline)),n
for n in ['USB_HOST_N','USB_HOST_P']:
 q=load(D/(n+'-islands.json'));assert q['input_sha256']==sha and q['main_component_ports']==2 and q['rail_port_components']==1
assert not load(D/'outer-via-drill-clearance.json')['findings']and not load(D/'inner-via-clearance.json')['below_requirement_pairs']and not load(D/'power-plane-drill-clearance.json')['below_requirement']
for name in ['reference-audit','clock-reference-audit','hub-upstream-reference-audit','controller-clock-reference-audit']:
 x,y=load(B/(name+'.json')),load(D/(name+'.json'));assert len(x['paths'])==len(y['paths'])
 for u,v in zip(x['paths'],y['paths']):
  assert u['net']==v['net']and len(u['segments'])==len(v['segments'])
  for s,t in zip(u['segments'],v['segments']):
   for metric in ['centerline_without_connected_adjacent_GND_mm','copper_sweep_outside_adjacent_GND_mm2','without_adjacent_GND_outside_own_transition_disks_mm']:assert t[metric]<=s[metric]+1e-7,(name,u['net'],metric)
ns={q['source_net_id']:q['name']for q in new if q['type']=='source_net'};main=set(load(D/'ground-islands.json')['groups'][0]['pour_ids']);planes={}
for layer in ['inner1','inner2']:
 pp=[]
 for q in new:
  if q['type']=='pcb_copper_pour'and q['layer']==layer and q['pcb_copper_pour_id']in main:
   s=q['brep_shape'];pp.append(Polygon([(v['x'],v['y'])for v in s['outer_ring']['vertices']], [[(v['x'],v['y'])for v in h['vertices']]for h in s.get('inner_rings',[])]))
 planes[layer]=unary_union(pp)
annuli=[]
for q in g['ground_vias']:
 xy=(q['x'],q['y']);v=next(v for v in newv if math.dist((v['x'],v['y']),xy)<1e-8);assert ns.get(v.get('source_net_id'))=='GND';ring=Point(xy).buffer(.225).difference(Point(xy).buffer(.15));missing={l:ring.difference(pg).area for l,pg in planes.items()};assert all(z<1e-8 for z in missing.values()),(xy,missing);annuli.append({'label':q['label'],'xy_mm':xy,'annulus_outside_main_GND_mm2':missing})
ref=load(D/'module-usb-reference-audit.json');assert all(q['without_adjacent_main_GND_outside_own_transition_disks_mm']<1e-7 for q in ref['by_layer'].values())
cad=load(D/'cad-verification.json');assert cad['actual_placed_meshes_loaded']==295 and cad['failed_mesh_loads']==0 and set(cad['missing_exact_models'])=={'J30','U62'}
assessment=load(E/'native-assessment.json');assert assessment['baseline_sha256']==sha;before=load(E/'assessment.json');area=lambda q:{p['net']:sum(s['missing_lateral_strip_mm2_outside_own_0p6mm_zones']for s in p['segments'])for p in q['paths']};before_area=area(before);after_area=area(assessment);assert all(after_area[n]<=before_area[n]+1e-7 for n in after_area)
out={'status':'PASS_BOUNDED_RETURN_REPAIR_LATERAL_SIGNAL_ANTIPAD_GAPS_REMAIN','input_sha256':sha,'tracks':551,'vias':604,'remaining_findings':264,'selected_nets':192,'selected_ports':992,'GND_connected_pads':346,'CTRL_supply_connected_pads':72,'preserved_tracks':548,'bounded_control_tracks_replaced':sorted(paths),'original_596_via_geometries_preserved':True,'new_control_vias':4,'new_GND_return_vias':4,'all_original_parts_pads_poses_CAD_and_logic_exact':True,'old_supply_control_partitions_preserved':True,'old_USB_audio_and_clock_reference_geometry_not_worse':True,'outer_inner_plane_drill_findings':0,'new_return_annuli':annuli,'module_USB_centerline_gap_outside_own_0p45mm_zones_mm':{l:q['without_adjacent_main_GND_outside_own_transition_disks_mm']for l,q in ref['by_layer'].items()},'lateral_gap_area_outside_own_0p6mm_zones_before_mm2':before_area,'lateral_gap_area_outside_own_0p6mm_zones_after_mm2':after_area,'actual_meshes_loaded':295,'warnings':checks['counts'],'full_lateral_reference_SI_stackup_and_hardware_accepted':False,'order_ready':False,'goal_status':'ACTIVE'};(D/'return-verification.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
