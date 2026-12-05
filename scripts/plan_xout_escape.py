"""Find a planar manual escape after the default route placed a via in R602's pad.
Same .1mm width/.12mm trace-to-pad clearance; native checks still mandatory.
"""
import analyze_ground_islands as a
from shapely.geometry import Point,LineString,Polygon,box
from shapely.strtree import STRtree
import json,heapq,math
j=a.j;sc=a.sc;sp=a.sp;pp=a.pp;ns=a.ns;ports={}
for p in pp.values():
 s=sp[p['source_port_id']]
 if s['source_component_id'] in sc:ports[(sc[s['source_component_id']],s.get('pin_number'))]=p
startp=ports['U60',21];endp=ports['R602',1];start=(startp['x'],startp['y']);end=(endp['x'],endp['y']);own={startp['pcb_port_id'],endp['pcb_port_id']}
st={t['source_trace_id']:t for t in j if t['type']=='source_trace'}
def xout(t):return any(ns[n]=='CTRL_XOUT' for n in st.get(t.get('source_trace_id'),{}).get('connected_source_net_ids',[])) or ns.get(t.get('source_trace_id'))=='CTRL_XOUT'
excluded={t['pcb_trace_id'] for t in j if t['type']=='pcb_trace' and xout(t)};assert excluded
obs=[]
for x in j:
 if x['type'] in ['pcb_smtpad','pcb_plated_hole'] and x.get('pcb_port_id') not in own and 'top' in x.get('layers',[x.get('layer')]):obs.append(a.pad_shape(x).buffer(.17001))
 elif x['type']=='pcb_via' and x.get('pcb_trace_id') not in excluded:obs.append(Point(x['x'],x['y']).buffer(x['outer_diameter']/2+.17001))
 elif x['type']=='pcb_trace' and x['pcb_trace_id'] not in excluded:
  for u,v in zip(x['route'],x['route'][1:]):
   if u['route_type']=='wire' and v['route_type']=='wire' and u['layer']==v['layer']=='top':obs.append(LineString([(u['x'],u['y']),(v['x'],v['y'])]).buffer(max(u['width'],v['width'])/2+.17001))
 elif x['type']=='pcb_hole':obs.append(Point(x['x'],x['y']).buffer(x.get('hole_diameter',x.get('diameter',max(x.get('hole_width',0),x.get('hole_height',0))))/2+.3))
tree=STRtree(obs)
def legal(p,q):
 line=LineString([p,q]);return not any(obs[int(k)].intersects(line) for k in tree.query(line))
step=.05;target=(round((end[0]-start[0])/step),round((end[1]-start[1])/step));bounds=(min(0,target[0])-100,max(0,target[0])+100,min(0,target[1])-100,max(0,target[1])+100)
def pos(v):return (start[0]+v[0]*step,start[1]+v[1]*step)
origin=(0,0);heap=[(math.dist(start,end),0,origin)];cost={origin:0};prev={};closed=set();finish=None
while heap:
 _,distance,v=heapq.heappop(heap)
 if v in closed:continue
 closed.add(v);p=pos(v)
 if math.dist(p,end)<.15 and legal(p,end):finish=v;break
 for dx,dy in [(1,0),(-1,0),(0,1),(0,-1),(1,1),(1,-1),(-1,1),(-1,-1)]:
  w=(v[0]+dx,v[1]+dy)
  if w in closed or not(bounds[0]<=w[0]<=bounds[1] and bounds[2]<=w[1]<=bounds[3]):continue
  value=distance+math.hypot(dx,dy)*step
  if value>=cost.get(w,1e99) or not legal(p,pos(w)):continue
  cost[w]=value;prev[w]=v;heapq.heappush(heap,(value+math.dist(pos(w),end),value,w))
assert finish is not None,('No planar escape',len(closed))
points=[end,pos(finish)];v=finish
while v!=origin:v=prev[v];points.append(pos(v))
points.reverse();clean=[]
for p in points:
 if clean and math.dist(clean[-1],p)<1e-8:continue
 if len(clean)>1:
  u,v=clean[-2:]
  if abs((v[0]-u[0])*(p[1]-v[1])-(v[1]-u[1])*(p[0]-v[0]))<1e-10:clean[-1]=p;continue
 clean.append(p)
assert all(legal(p,q) for p,q in zip(clean,clean[1:]));out={'status':'MANUAL_CANDIDATE_ONLY','net':'CTRL_XOUT','width_mm':.1,'trace_to_pad_clearance_mm':.12,'grid_mm':step,'length_mm':sum(math.dist(p,q) for p,q in zip(clean,clean[1:])),'points':clean,'visited_nodes':len(closed),'hardware_accepted':False};(a.r/'evidence/xout-manual-escape.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
paths=[{'connection':'.U60 > .pin21','route':[{'route_type':'wire','x':p[0],'y':p[1],'width':.1,'layer':'top'} for p in clean]}];(a.directory/'xout-manual.paths.json').write_text(json.dumps(paths,separators=(',',':')))
