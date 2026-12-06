"""Unapplied shortest same-via connector escape screen; no source copper mutation."""
from pathlib import Path
import hashlib,json,math
from shapely.geometry import LineString,Point,Polygon
from shapely.ops import unary_union
from local_routing_context import Context
from local_copper_router import solve
R=Path(__file__).resolve().parents[1];D=R/'dist/module-usb-fields-initial';raw=(D/'circuit.json').read_bytes();sha=hashlib.sha256(raw).hexdigest();assert sha=='6393981b03abde5536a3b7930b9b6f2b6a56fa5326d5603700104783acc31eaa';c=Context(D/'circuit.json',sha);t=next(t for t in c.j if t['type']=='pcb_trace'and t['pcb_trace_id']=='module_usb_pair_USB_HOST_N_0');r=t['route'];k=max(i for i,v in enumerate(r)if v['route_type']=='via');old=r[k+1:];via=r[k];port=c.ports[('J2',3)]
obs=[dict(o)for o in c.objects if o['net']!='GND_REFERENCE_RESERVATION'and not o['id'].startswith(t['pcb_trace_id']+':')]
# Existing .121 router via gap is slightly below the separate .125 outer
# drill screen. Inflate all foreign via annuli by .005 for this search.
for o in obs:
 if o['kind']=='via':o['g']=o['g'].buffer(.005)
route=solve(obs,'USB_HOST_N',port,(via['x'],via['y'],'top'),['top'],0,width=.1,bounds=(-26,6,-22.5,8.95),step=.025)
length=lambda rr:sum(math.dist((a['x'],a['y']),(b['x'],b['y']))for a,b in zip(rr,rr[1:])if a['route_type']==b['route_type']=='wire'and a['layer']==b['layer'])
gr=json.loads((D/'ground-islands.json').read_text());main=set(gr['groups'][0]['pour_ids']);gs=[]
for p in c.j:
 if p['type']=='pcb_copper_pour'and p['layer']=='inner1'and p['pcb_copper_pour_id']in main:
  b=p['brep_shape'];gs.append(Polygon([(v['x'],v['y'])for v in b['outer_ring']['vertices']], [[(v['x'],v['y'])for v in h['vertices']]for h in b.get('inner_rings',[])]))
g=unary_union(gs);own=Point(via['x'],via['y']).buffer(.6);missing=sum(LineString([(a['x'],a['y']),(b['x'],b['y'])]).buffer(.2).difference(g).difference(own).area for a,b in zip(route,route[1:]))
o={'status':'UNAPPLIED_ESCAPE_PROBE_REQUIRES_NATIVE_BUILD_AND_ALL_CHECKS','baseline_sha256':sha,'route_from_J2_3_to_existing_via':route,'old_escape_length_mm':length(old),'proposed_escape_length_mm':length(route),'reduction_mm':length(old)-length(route),'proposed_missing_lateral_reference_mm2_outside_own_0p6mm_zone':missing,'only_one_escape_probed':True,'carrier_source_changed':False,'accepted':False}
(R/'evidence/controller/usb-channel-review/shorter-escape-probe.json').write_text(json.dumps(o,indent=2)+'\n');print(json.dumps({k:v for k,v in o.items()if k!='route_from_J2_3_to_existing_via'},indent=2))
