"""Audit actual adjacent-layer copper beneath oscillator. Projection is not field/SI acceptance."""
from pathlib import Path
import json,hashlib,math,sys
from shapely.geometry import Polygon,LineString,Point
from shapely.ops import unary_union
R=Path(__file__).resolve().parents[1];d=R/(sys.argv[1]if len(sys.argv)>1 else'dist/usb-audio-supply-clock');raw=(d/'circuit.json').read_bytes();sha=hashlib.sha256(raw).hexdigest();j=json.loads(raw)
if d.name=='controller-usb-joint':assert sha=='720d513fff82973ac2642fb017d951e0e445da754b4f558d1b0a04f51b6d0740'
ns={x['source_net_id']:x['name']for x in j if x['type']=='source_net'};st={x['source_trace_id']:x for x in j if x['type']=='source_trace'}
def net(t):
 s=t.get('source_trace_id');return ns.get(s)or next(iter(ns[n]for n in st.get(s,{}).get('connected_source_net_ids',[])),None)
tn={x['pcb_trace_id']:net(x)for x in j if x['type']=='pcb_trace'};ground=json.load(open(d/'ground-islands.json'));assert ground['input_sha256']==sha;main=set(ground['groups'][0]['pour_ids']);planes={};pours=[]
for p in j:
 if p['type']!='pcb_copper_pour':continue
 b=p['brep_shape'];g=Polygon([(v['x'],v['y'])for v in b['outer_ring']['vertices']], [[(v['x'],v['y'])for v in h['vertices']]for h in b.get('inner_rings',[])]);assert g.is_valid
 n=ns.get(p.get('source_net_id'));pours.append((p,g,n));planes.setdefault((p['layer'],n),[]).append(g)
for k,v in planes.items():planes[k]=unary_union(v)
main_ground={l:unary_union([g for p,g,n in pours if p['layer']==l and p['pcb_copper_pour_id']in main])for l in ['top','inner1','inner2','bottom']}
barrels=[]
for v in j:
 if v['type']=='pcb_via'and tn.get(v.get('pcb_trace_id'),ns.get(v.get('source_net_id')))=='GND':
  q=Point(v['x'],v['y']).buffer(v['outer_diameter']/2);attached=any(q.intersection(main_ground[l]).area>1e-10 for l in v['layers'])
  if attached:barrels.append(v)
usb={'CTRL_XIN','CTRL_XOUT','CTRL_XTAL_OUT'};paths=[];transitions=[]
for t in j:
 if t['type']!='pcb_trace'or tn[t['pcb_trace_id']]not in usb:continue
 segments=[];local_antipads=unary_union([Point(v['x'],v['y']).buffer(.45)for v in t['route']if v['route_type']=='via'])
 for i,(a,b)in enumerate(zip(t['route'],t['route'][1:])):
  if a['route_type']==b['route_type']=='wire'and a['layer']==b['layer']and(a['x'],a['y'])!=(b['x'],b['y']):
   ref={'top':'inner1','bottom':'inner2'}[a['layer']];line=LineString([(a['x'],a['y']),(b['x'],b['y'])]);swept=line.buffer(max(a['width'],b['width'])/2);g=main_ground[ref]
   segments.append({'index':i,'layer':a['layer'],'adjacent_layer':ref,'length_mm':line.length,'centerline_over_connected_adjacent_GND_mm':line.intersection(g).length,'centerline_without_connected_adjacent_GND_mm':line.difference(g).length,'without_adjacent_GND_outside_own_transition_disks_mm':line.difference(g).difference(local_antipads).length,'copper_sweep_outside_adjacent_GND_mm2':swept.difference(g).area,'other_net_adjacent_projection_mm':{n:line.intersection(p).length for(l,n),p in planes.items()if l==ref and n!='GND'and line.intersection(p).length>1e-8}})
 for v in t['route']:
  if v['route_type']=='via':
   nearest=min(barrels,key=lambda q:math.dist((v['x'],v['y']),(q['x'],q['y'])));transitions.append({'net':tn[t['pcb_trace_id']],'signal_via_xy':[v['x'],v['y']],'from':v['from_layer'],'to':v['to_layer'],'nearest_main_pour_attached_GND_via':nearest['pcb_via_id'],'ground_via_xy':[nearest['x'],nearest['y']],'center_distance_mm':math.dist((v['x'],v['y']),(nearest['x'],nearest['y'])),'return_inductance_or_transition_accepted':False})
 paths.append({'net':tn[t['pcb_trace_id']],'segments':segments})
by_layer={l:{'wire_mm':sum(s['length_mm']for p in paths for s in p['segments']if s['layer']==l),'without_adjacent_main_GND_mm':sum(s['centerline_without_connected_adjacent_GND_mm']for p in paths for s in p['segments']if s['layer']==l),'without_adjacent_main_GND_outside_own_transition_disks_mm':sum(s['without_adjacent_GND_outside_own_transition_disks_mm']for p in paths for s in p['segments']if s['layer']==l)}for l in ['top','bottom']}
out={'status':'GEOMETRIC_REFERENCE_DEFICIENCIES_IDENTIFIED','input_sha256':sha,'adjacency_assumption':'top->inner1,bottom->inner2 in the actual four-layer board','main_ground_ports':346,'eligible_ground_vias_attached_to_main_pours':len(barrels),'by_layer':by_layer,'paths':paths,'transitions':transitions,'field_extraction':False,'oscillator_startup_load_frequency_or_hardware_accepted':False,'limits':['Exact native pour polygons including holes are used; island pours excluded from GND reference','Centerline and copper-sweep projection do not prove RF return current, impedance or useful plane width','Own transition disks of radius.45mm are reported separately to distinguish intentional signal-via antipads; this is an engineering diagnostic exclusion, not a qualified permitted return interruption','Nearby net-tagged ground via is included only if its annulus touches a main GND pour; distance is not a pass/fail return-inductance criterion','Adjacent connected ground projection is only a geometric diagnostic; resonator startup, drive and frequency require independent qualification','Projection does not establish crystal load capacitance, ESR, drive, startup or clock accuracy'],'next':'Qualify crystal loop/ground return, actual load capacitance, ESR, drive, startup margin and frequency before treating this routing as an accepted oscillator.'};(d/'controller-clock-reference-audit.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps({'input_sha256':sha,'by_layer':by_layer,'nearest_return_via_distance_range_mm':([min(v['center_distance_mm']for v in transitions),max(v['center_distance_mm']for v in transitions)]if transitions else []),'accepted':False},indent=2))
