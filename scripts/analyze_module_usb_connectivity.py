"""Conservative minimum-width connectivity; clearance is checked with maximum width."""
from pathlib import Path
import json,hashlib,sys
from shapely.geometry import Point,LineString
from shapely.ops import unary_union
from shapely.strtree import STRtree
from local_routing_context import Context
R=Path(__file__).resolve().parents[1];D=R/(sys.argv[1]if len(sys.argv)>1 else'dist/module-usb-pair-initial');raw=(D/'circuit.json').read_bytes();sha=hashlib.sha256(raw).hexdigest();c=Context(D/'circuit.json',sha)
for net,src,dst in [('USB_HOST_N',('J2',3),('U50',7)),('USB_HOST_P',('J2',5),('U50',8))]:
 t=next(t for t in c.j if t['type']=='pcb_trace'and c.trace_nets[t['pcb_trace_id']]==net);r=t['route'];vias=[v for v in r if v['route_type']=='via'];assert len(vias)==2;holes=unary_union([Point(v['x'],v['y']).buffer(.15,quad_segs=128)for v in vias]);objects=[];changes=[]
 for key in [src,dst]:
  xyz=c.ports[key];pad=next(o for o in c.objects if o['kind']=='pad'and o['net']==net and o['g'].covers(Point(xyz[:2])));objects.append({'id':str(key),'kind':'port','label':key[0]+'.pin'+str(key[1]),'g':pad['g'],'layers':pad['layers']})
 for i,(a,b)in enumerate(zip(r,r[1:])):
  if a['route_type']!=b['route_type']or a['route_type']!='wire'or a['layer']!=b['layer']or(a['x'],a['y'])==(b['x'],b['y']):continue
  width=min(a['width'],b['width']);assert width>=.1
  if a['width']!=b['width']:changes.append({'segment':i,'start_width_mm':a['width'],'end_width_mm':b['width'],'connectivity_lower_bound_width_mm':width})
  shape=LineString([(a['x'],a['y']),(b['x'],b['y'])]).buffer(width/2,quad_segs=128).difference(holes)
  objects.append({'id':'segment'+str(i),'kind':'trace','g':shape,'layers':{a['layer']}})
 for i,v in enumerate(vias):objects.append({'id':'via'+str(i),'kind':'via','layers':{'top','inner1','inner2','bottom'},'g':Point(v['x'],v['y']).buffer(.225,quad_segs=128).difference(Point(v['x'],v['y']).buffer(.15,quad_segs=128))})
 parent=list(range(len(objects)))
 def find(k):
  while parent[k]!=k:parent[k]=parent[parent[k]];k=parent[k]
  return k
 tree=STRtree([o['g']for o in objects])
 for i,a in enumerate(objects):
  for z in tree.query(a['g'].buffer(1e-8)):
   k=int(z);b=objects[k]
   if i<k and a['layers']&b['layers']and a['g'].distance(b['g'])<1e-8:parent[find(i)]=find(k)
 groups={}
 for i,o in enumerate(objects):groups.setdefault(find(i),[]).append(o)
 portgroups=[{'ports':[{'label':q['label']}for q in group if q['kind']=='port'],'pour_ids':[]}for group in groups.values()if any(q['kind']=='port'for q in group)];assert len(portgroups)==1 and len(portgroups[0]['ports'])==2,net
 out={'input_sha256':sha,'scope':'Lower-bound connectivity using min endpoint width per finite span, with drilled holes removed. Maximum-width clearance is separately audited. No taper/export/SI assumption accepted.','main_component_ports':2,'rail_port_components':1,'rail_ports':2,'groups':portgroups,'signal_vias':2,'finite_variable_width_segments':changes,'native_connected_path':True,'USB_SI_or_hardware_accepted':False};(D/(net+'-islands.json')).write_text(json.dumps(out,indent=2)+'\n');print(net,'PASS_MINIMUM_WIDTH_CONTINUITY',len(changes),'finite width changes')
