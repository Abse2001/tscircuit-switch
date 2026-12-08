"""Independent Shapely rail-connectivity diagnostic; does not alter copper."""
from pathlib import Path
import json,collections,math,sys,hashlib
from shapely.geometry import Polygon,Point,LineString,box
from shapely.affinity import rotate,translate
from shapely.strtree import STRtree
r=Path(__file__).resolve().parents[1];directory=r/(sys.argv[1] if len(sys.argv)>1 else 'dist/haptic-supply');j=json.loads((directory/'circuit.json').read_text());rail=sys.argv[2] if len(sys.argv)>2 else 'HAPTIC_3V3';outname=sys.argv[3] if len(sys.argv)>3 else 'haptic-supply-islands.json'
# Optional 4th argument: comma-separated other names of the same connected net (nets joined by an added source trace).
names={rail}|set(filter(None,(sys.argv[4] if len(sys.argv)>4 else '').split(',')))
sc={x['source_component_id']:x['name'] for x in j if x['type']=='source_component'};sp={x['source_port_id']:x for x in j if x['type']=='source_port'};pp={x['pcb_port_id']:x for x in j if x['type']=='pcb_port'};ns={x['source_net_id']:x['name'] for x in j if x['type']=='source_net'};pn=collections.defaultdict(set)
for t in j:
 if t['type']=='source_trace':
  for p in t.get('connected_source_port_ids',[]):pn[p].update(ns[n] for n in t.get('connected_source_net_ids',[]))
def pill(w,h):
 if w>h:return LineString([(-(w-h)/2,0),((w-h)/2,0)]).buffer(h/2,quad_segs=128)
 if h>w:return LineString([(0,-(h-w)/2),(0,(h-w)/2)]).buffer(w/2,quad_segs=128)
 return Point(0,0).buffer(w/2,quad_segs=128)
def pad_shape(p):
 typ=p['shape'];rot=p.get('ccw_rotation',0)
 if typ=='polygon':return Polygon([(v['x'],v['y']) for v in p['points']])
 if typ in ['rect','pill_hole_with_rect_pad']:
  w=p.get('width',p.get('rect_pad_width'));h=p.get('height',p.get('rect_pad_height'));g=box(-w/2,-h/2,w/2,h/2)
 elif typ=='circle':g=Point(0,0).buffer(p.get('outer_diameter',2*p.get('radius',0))/2,quad_segs=128)
 elif typ in('pill','rotated_pill'):g=pill(p.get('width',p.get('outer_width')),p.get('height',p.get('outer_height')))
 else:raise ValueError(typ)
 if p['type']=='pcb_plated_hole':
  if 'hole_diameter' in p:g=g.difference(Point(0,0).buffer(p['hole_diameter']/2,quad_segs=128))
  elif 'hole_width' in p:g=g.difference(pill(p['hole_width'],p['hole_height']))
 return translate(rotate(g,rot,origin=(0,0)),p['x'],p['y'])
traceids={x['source_trace_id'] for x in j if x['type']=='source_trace' and any(ns[n]in names for n in x.get('connected_source_net_ids',[]))}
rail_pcb_trace_ids={x['pcb_trace_id'] for x in j if x['type']=='pcb_trace' and (x.get('source_trace_id') in traceids or ns.get(x.get('source_trace_id'))in names)}
conductors=[]
for x in j:
 if x['type']=='pcb_copper_pour' and ns.get(x.get('source_net_id'))in names:
  b=x['brep_shape'];g=Polygon([(v['x'],v['y']) for v in b['outer_ring']['vertices']], [[(v['x'],v['y']) for v in h['vertices']] for h in b.get('inner_rings',[])])
  conductors.append({'id':x['pcb_copper_pour_id'],'kind':'pour','layers':[x['layer']],'g':g})
 elif x['type'] in ['pcb_smtpad','pcb_plated_hole'] and 'pcb_port_id' in x:
  p=pp[x['pcb_port_id']];s=sp[p['source_port_id']]
  if not names&pn[s['source_port_id']]:continue
  conductors.append({'id':x['pcb_port_id'],'kind':'port','label':f'{sc[s["source_component_id"]]}.pin{s["pin_number"]}','layers':x.get('layers',[x.get('layer')]),'g':pad_shape(x),'x':p['x'],'y':p['y']})
 elif x['type']=='pcb_via' and (ns.get(x.get('source_net_id'))in names or x.get('pcb_trace_id') in rail_pcb_trace_ids):
  g=Point(x['x'],x['y']).buffer(x['outer_diameter']/2,quad_segs=128).difference(Point(x['x'],x['y']).buffer(x['hole_diameter']/2,quad_segs=128))
  conductors.append({'id':x['pcb_via_id'],'kind':'via','layers':x['layers'],'g':g})
# Explicit manual rail traces are swept at their recorded copper width.
for x in j:
 if x['type']!='pcb_trace' or x['pcb_trace_id'] not in rail_pcb_trace_ids:continue
 for segment,(u,v) in enumerate(zip(x['route'],x['route'][1:])):
  if u['route_type']=='wire' and v['route_type']=='wire':
   assert u['layer']==v['layer'],'Layer transition without an explicit via'
   # A via adapter may insert different-width markers at the identical point.
   # There is no finite segment to sweep there; retain the real adjoining spans.
   if (u['x'],u['y'])==(v['x'],v['y']) and abs(u['width']-v['width'])>=1e-9:continue
   assert abs(u['width']-v['width'])<1e-9,'Variable-width rail segment needs a tapered polygon'
   g=LineString([(u['x'],u['y']),(v['x'],v['y'])]).buffer(u['width']/2,quad_segs=128)
   conductors.append({'id':x['pcb_trace_id']+':'+str(segment),'kind':'trace','layers':[u['layer']],'g':g})
invalid=[x['id'] for x in conductors if not x['g'].is_valid];assert not invalid,invalid[:10]
parent=list(range(len(conductors)))
def find(i):
 while parent[i]!=i:parent[i]=parent[parent[i]];i=parent[i]
 return i
tree=STRtree([x['g'] for x in conductors]);contacts=0
for i,a in enumerate(conductors):
 for k in tree.query(a['g'].buffer(1e-7)):
  k=int(k)
  if k<=i:continue
  b=conductors[k]
  if set(a['layers']).intersection(b['layers']) and a['g'].distance(b['g'])<=1e-7:
   parent[find(k)]=find(i);contacts+=1
components=collections.defaultdict(list)
for i,x in enumerate(conductors):components[find(i)].append(x)
groups=[]
for members in components.values():
 ports=[{k:v for k,v in x.items() if k!='g'} for x in members if x['kind']=='port'];pours=[x for x in members if x['kind']=='pour']
 groups.append({'ports':ports,'port_count':len(ports),'pour_ids':[x['id'] for x in pours],'pour_count':len(pours),'total_pour_area_mm2':sum(x['g'].area for x in pours)})
groups.sort(key=lambda x:(x['port_count'],x['total_pour_area_mm2']),reverse=True)
out={'input_sha256':hashlib.sha256((directory/'circuit.json').read_bytes()).hexdigest(),'scope':f'Independent diagnostic of {rail} pads, plated barrels, stitching vias, swept traces and pours; no geometry changes','rail_traces':len(rail_pcb_trace_ids),'rail_vias':sum(x['kind']=='via' for x in conductors),'contacts':contacts,'rail_ports':sum(g['port_count'] for g in groups),'rail_port_components':sum(g['port_count']>0 for g in groups),'main_component_ports':groups[0]['port_count'],'disconnected_rail_ports':sum(g['port_count'] for g in groups[1:]),'groups':groups,'hardware_accepted':False,'limitations':['Arc outlines sampled with 128 segments per quadrant','No SI, antenna keepout or thermal qualification','Floating copper retained and reported; not accepted manufacturing output']}
(directory/outname).write_text(json.dumps(out,indent=2)+'\n');print(json.dumps({k:v for k,v in out.items() if k!='groups'},indent=2));print('OUTSIDE MAIN:',[(g['port_count'],[p['label'] for p in g['ports']]) for g in groups[1:] if g['port_count']])
