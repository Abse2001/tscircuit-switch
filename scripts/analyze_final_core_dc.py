"""Routing-only DC screen, with explicit copper/temperature assumptions."""
import json,hashlib,math,heapq,sys,collections
from pathlib import Path
from shapely.geometry import LineString,Point,MultiPoint
from shapely.ops import unary_union,split
R=Path(__file__).resolve().parents[1];d=R/(sys.argv[1] if len(sys.argv)>1 else 'dist/ctrl-3v3-final-escape');raw=(d/'circuit.json').read_bytes();j=json.loads(raw);ns={x['source_net_id']:x['name'] for x in j if x['type']=='source_net'};st={x['source_trace_id']:x for x in j if x['type']=='source_trace'};cs={x['source_component_id']:x['name'] for x in j if x['type']=='source_component'};sp={x['source_port_id']:(cs.get(x['source_component_id']),x.get('pin_number')) for x in j if x['type']=='source_port'}
def n(t):
 s=t.get('source_trace_id');return ns.get(s) or next(iter([ns[q] for q in st.get(s,{}).get('connected_source_net_ids',[])]),None)
def key(x,y,l):return (round(x,8),round(y,8),l)
traces=[x for x in j if x['type']=='pcb_trace' and n(x)=='CTRL_CORE_1V1'];assert len(traces)==5;ids={t['pcb_trace_id'] for t in traces};vias=[v for v in j if v['type']=='pcb_via' and v.get('pcb_trace_id') in ids];assert len(vias)==3
ports={sp[p['source_port_id']]:key(p['x'],p['y'],p['layers'][0]) for p in j if p['type']=='pcb_port'};segments=collections.defaultdict(list);width_segments=collections.defaultdict(list);nodes=collections.defaultdict(set)
for t in traces:
 for a,b in zip(t['route'],t['route'][1:]):
  if a['route_type']==b['route_type']=='wire' and a['layer']==b['layer'] and (a['x'],a['y'])!=(b['x'],b['y']):
   assert a['width']==b['width'] and a['width']in[.15,.25];la=a['layer'];segments[la].append(LineString([key(a['x'],a['y'],la)[:2],key(b['x'],b['y'],la)[:2]]));width_segments[la].append((segments[la][-1],a['width']));nodes[la].update([key(a['x'],a['y'],la)[:2],key(b['x'],b['y'],la)[:2]])
for v in vias:
 for l in ['top','inner1','inner2','bottom']:nodes[l].add(key(v['x'],v['y'],l)[:2])
edges=[]
for l,lines in segments.items():
 union=unary_union(lines);lines=list(union.geoms) if hasattr(union,'geoms') else [union]
 for line in lines:
  pts=[Point(p) for p in nodes[l] if line.distance(Point(p))<1e-8];parts=split(line,MultiPoint(pts)) if pts else [line]
  for part in parts.geoms if hasattr(parts,'geoms') else parts:
   if part.length>1e-8:
    mid=part.interpolate(.5,normalized=True);width=min(w for seg,w in width_segments[l] if seg.distance(mid)<1e-7);edges.append((key(*part.coords[0],l),key(*part.coords[-1],l),'wire',part.length,l,width))
scenarios=[{'name':'nominal_80C','outer_um':35,'inner_um':15.2,'barrel_um':20,'width_reduction_mm':0.,'temperature_C':80}, {'name':'thin_copper_85C','outer_um':25,'inner_um':12,'barrel_um':18,'width_reduction_mm':.02,'temperature_C':85}];cases=[]
for s in scenarios:
 rho=1.724e-8*(1+.00393*(s['temperature_C']-20));g=collections.defaultdict(list)
 for a,b,kind,length,l,width in edges:
  thickness=(s['outer_um'] if l in ['top','bottom'] else s['inner_um'])*1e-6;r=rho*(length*.001)/((width-s['width_reduction_mm'])*.001*thickness);g[a].append((b,r,length,0));g[b].append((a,r,length,0))
 for v in vias:
  points=[key(v['x'],v['y'],l) for l in ['top','inner1','inner2','bottom']];rv=rho*.0016/(math.pi*v['hole_diameter']*.001*s['barrel_um']*1e-6)
  for i,a in enumerate(points):
   for b in points[i+1:]:g[a].append((b,rv,0,1));g[b].append((a,rv,0,1))
 start=ports[('U60',45)];distance={start:0};paths={start:(0,0)};queue=[(0,start)]
 while queue:
  r,a=heapq.heappop(queue)
  if r>distance[a]+1e-12:continue
  for b,dr,length,vc in g[a]:
   nr=r+dr
   if nr<distance.get(b,float('inf'))-1e-12:distance[b]=nr;paths[b]=(paths[a][0]+length,paths[a][1]+vc);heapq.heappush(queue,(nr,b))
 sinks=[]
 for target in [('U60',23),('U60',50),('C611',1)]:
  p=ports[target];assert p in distance,('Disconnected analysis graph',target);res=distance[p];length,vc=paths[p];sinks.append({'target':f'{target[0]}.pin{target[1]}','path_resistance_ohm':res,'drop_at_100mA_V':.1*res,'path_wire_length_mm':length,'full_length_barrels_charged':vc,'routing_I2R_at_100mA_W':.1**2*res})
 cases.append({'assumptions':s,'sinks':sinks})
report={'input_sha256':hashlib.sha256(raw).hexdigest(),'method':'Shortest-resistance path through noded native wire centerlines and full-stack barrels; parallel-path benefit ignored; each via transition conservatively charged full 1.6mm barrel resistance','current_budget_A':.1,'nominal_rail_V':1.1,'allocated_routing_drop_budget_V':.022,'allocation_is_design_screen_not_datasheet_limit':True,'sources':{'regulator':'https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf','copper':'https://jlcpcb.com/help/article/user-guide-to-the-jlcpcb-impedance-calculator','capacitor':'https://product.samsungsem.com/mlcc/CL10A105KB8NNN.do'},'scenarios':cases,'passes_allocated_DC_budget':all(x['drop_at_100mA_V']<=.022 for c in cases for x in c['sinks']),'limitations':['Copper stress dimensions and barrel plating are analysis assumptions, not a verified fabrication guarantee','Pad spreading, solder/contact resistance, regulator tolerance and transient/AC behavior excluded','CTRL_3V3 load/thermal/regulation and local return-loop AC qualification remain open','No thermal/current certification; no hardware power or startup acceptance'],'hardware_accepted':False};(d/'core-dc-screen.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report,indent=2));assert report['passes_allocated_DC_budget']
