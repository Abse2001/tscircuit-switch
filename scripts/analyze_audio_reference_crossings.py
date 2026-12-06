"""Check three inner-section splices and unchanged USB geometry/reference."""
from pathlib import Path
import json,hashlib,collections,sys
from shapely.geometry import Polygon,LineString,Point
from shapely.ops import unary_union
R=Path(__file__).resolve().parents[1];D=R/(sys.argv[1]if len(sys.argv)>1 else'dist/audio-reference-crossings-four');B=R/'dist/audio-upstream-pullup';raw=(D/'circuit.json').read_bytes();sha=hashlib.sha256(raw).hexdigest();j=json.loads(raw);old=json.loads((B/'circuit.json').read_text());cfg=json.loads((R/'evidence/controller/audio-reference-crossings'/('four-crossing-paths.json'if D.name.endswith('-four')else'paths.json'if D.name.endswith('-six')else'three-crossing-paths.json')).read_text());assert hashlib.sha256((B/'circuit.json').read_bytes()).hexdigest()==cfg['baseline_sha256']
a={t['pcb_trace_id']:t for t in old if t['type']=='pcb_trace'};b={t['pcb_trace_id']:t for t in j if t['type']=='pcb_trace'};assert set(a)==set(b)and len(b)==544;changed=set(cfg['removed_tracks'])
def clean(t):return[{k:v for k,v in q.items()if k not in ['is_inside_copper_pour','copper_pour_id']}for q in t['route']]
for k in a:
 if k not in changed:assert clean(a[k])==clean(b[k]),k
 assert{k:v for k,v in a[k].items()if k!='route'}=={k:v for k,v in b[k].items()if k!='route'},k
for typ in ['source_component','source_port','source_net','source_trace','pcb_component','pcb_port','pcb_smtpad','pcb_plated_hole','cad_component','pcb_board']:
 assert sorted([x for x in old if x['type']==typ],key=lambda x:json.dumps(x,sort_keys=True))==sorted([x for x in j if x['type']==typ],key=lambda x:json.dumps(x,sort_keys=True)),typ
vkey=lambda v:(v.get('pcb_trace_id'),round(v['x'],8),round(v['y'],8),v['outer_diameter'],v['hole_diameter'],tuple(v['layers']))
va=collections.Counter(vkey(v)for v in old if v['type']=='pcb_via');vb=collections.Counter(vkey(v)for v in j if v['type']=='pcb_via');assert not(va-vb)and sum(vb.values())==555+sum(p['after_vias']-p['before_vias']for p in cfg['paths'])
G=json.loads((D/'ground-islands.json').read_text());P=json.loads((D/'ctrl-3v3-islands.json').read_text());assert G['input_sha256']==P['input_sha256']==sha and G['main_component_ports']==G['ground_ports']==346 and P['main_component_ports']==P['rail_ports']==72
ids=set(G['groups'][0]['pour_ids']);planes={}
for l in ['inner1','inner2']:
 ps=[]
 for x in j:
  if x['type']=='pcb_copper_pour'and x['layer']==l and x['pcb_copper_pour_id']in ids:
   q=x['brep_shape'];ps.append(Polygon([(p['x'],p['y'])for p in q['outer_ring']['vertices']], [[(p['x'],p['y'])for p in h['vertices']]for h in q.get('inner_rings',[])]))
 planes[l]=unary_union(ps)
refs=[]
for key in ['upstream_pair_USB_PORT3_N_0','upstream_pair_USB_PORT3_P_0']:
 t=b[key];zones=unary_union([Point(p['x'],p['y']).buffer(.6)for p in t['route']if p['route_type']=='via']);row={'track':key}
 for l,adj in [('top','inner1'),('bottom','inner2')]:
  g=unary_union([LineString([(p['x'],p['y']),(q['x'],q['y'])])for p,q in zip(t['route'],t['route'][1:])if p['route_type']==q['route_type']=='wire'and p['layer']==q['layer']==l and(p['x'],p['y'])!=(q['x'],q['y'])]);row[l]={'wire_mm':g.length,'without_main_GND_mm':g.difference(planes[adj]).length,'outside_0p6mm_diagnostic_via_zones_without_main_GND_mm':g.difference(zones).difference(planes[adj]).length}
 refs.append(row)
acc=json.loads((D/'acceptance.json').read_text());assert acc['phase_candidate_passes']and acc['selected_nets']==188 and acc['selected_pcb_ports']==984
out={'status':'PASS_INNER_SECTION_REWORKS_ONLY_BOTTOM_REFERENCE_STILL_UNFINISHED','input_sha256':sha,'baseline_sha256':cfg['baseline_sha256'],'tracks':544,'vias':sum(vb.values()),'findings':280,'reworked_tracks':sorted(changed),'unchanged_old_tracks_geometry_and_binding':len(a)-len(changed),'all_original_parts_pads_poses_logical_records_CAD_board_exact':True,'all_555_old_drilled_barrels_retained':True,'new_drilled_barrels':sum((vb-va).values()),'USB_pair_and_pullup_geometry_exact':True,'GND_ports_connected':346,'CTRL3V3_ports_connected':72,'selected_nets':188,'selected_ports':984,'actual_pair_reference':refs,'diagnostic_radius_is_USB_limit':False,'reference_impedance_or_hardware_accepted':False,'order_ready':False,'goal_status':'ACTIVE'}
(D/'bounded-verification.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
