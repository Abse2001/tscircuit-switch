"""Local multilayer path search with explicit copper width and fabrication checks.
Source derived from the checked clock search; caller supplies all immutable obstacles.
Optional via_obstacles separates new-route reference shadows from physical via
clearance checks. Callers must retain all physical copper and old return-path
reservations, then independently check each new signal transition/reference.
Omitting it preserves the previous search behavior.
Optional via_wire_gap overrides the via-centre to foreign-wire-copper distance (e.g. .351 keeps the 0.30 mm drill
0.20 mm from track copper), for new vias and for new track passing existing vias; omitted, the previous
.345/.350 limits apply.
"""
import time,math,heapq,json
from shapely.geometry import Point,LineString
from shapely.strtree import STRtree
def solve(objects,n,start,goal,layers,maxvias=0,width=.25,bounds=(-6.,-26.,7.,-9.4),step=.05,goal_is_plane=False,plane_geometry=None,via_obstacles=None,max_nodes=600000,max_seconds=70,via_wire_gap=None,hweight=1.,goal_xy=None,goal_r=0.):
 STEP=step;X0,Y0,X1,Y1=bounds;NX=round((X1-X0)/STEP)+1;NY=round((Y1-Y0)/STEP)+1
 def wire(x,y,l):return {'route_type':'wire','x':x,'y':y,'width':width,'layer':l}
 def via(x,y,f,t):return {'route_type':'via','x':x,'y':y,'from_layer':f,'to_layer':t,'via_diameter':.45,'via_hole_diameter':.3}
 VG=via_wire_gap-.2245 if via_wire_gap else 0.   # a foreign via's drill keeps via_wire_gap from track copper on every layer
 def gap(o,l):return width/2+(max(VG,.126 if l in ['inner1','inner2'] else .121) if o['kind']=='via' else .12001)
 QUERY=width/2+.14
 begin=time.monotonic();obs=[o for o in objects if o['net']!=n];trees={l:STRtree([o['g'] for o in obs if l in o['layers']]) for l in layers};layobs={l:[o for o in obs if l in o['layers']] for l in layers};allobs=list(objects if via_obstacles is None else via_obstacles);vt=STRtree([o['g'] for o in allobs]);wc={};ec={};vc={}
 def xy(i,k):return (round(X0+i*STEP,8),round(Y0+k*STEP,8))
 def valid_point(i,k,l):
  key=(i,k,l)
  if key in wc:return wc[key]
  q=Point(*xy(i,k));oo=layobs[l];result=all(q.distance(oo[int(z)]['g'])>=(gap(oo[int(z)],l)) for z in trees[l].query(q.buffer(QUERY)));wc[key]=result;return result
 def edge(a,b,l):
  key=(a,b,l) if a<b else (b,a,l)
  if key in ec:return ec[key]
  g=LineString([a,b]);oo=layobs[l];result=all(g.distance(oo[int(z)]['g'])>=(gap(oo[int(z)],l)) for z in trees[l].query(g.buffer(QUERY)));ec[key]=result;return result
 def canvia(i,k):
  key=(i,k)
  if key in vc:return vc[key]
  q=Point(*xy(i,k));ok=True
  for z in vt.query(q.buffer(.61)):
   o=allobs[int(z)]
   if o['kind']=='pad':need=.22501 if o['net']==n else .37501
   elif o['kind']=='via':need=.376 # geometric distance to existing annulus -> center spacing .60
   elif o['net']==n:continue
   else:need=via_wire_gap if via_wire_gap else .35001 if {'inner1','inner2'}&o['layers'] else .34501
   if q.distance(o['g'])<need:ok=False;break
  vc[key]=ok;return ok
 def h(i,k,l):
  if goal_is_plane and goal_xy:x,y=xy(i,k);return hweight*max(0.,math.hypot(x-goal_xy[0],y-goal_xy[1])-goal_r)+(.4 if l!=goal[2] else 0)   # a region goal: steer to it
  if goal_is_plane:return .7 if l!=goal[2] else 0.
  x,y=xy(i,k);return hweight*math.hypot(x-goal[0],y-goal[1])+(.4 if l!=goal[2] else 0)   # hweight>1: weighted A*, for long routes
 si,sj=round((start[0]-X0)/STEP),round((start[1]-Y0)/STEP);queue=[];cost={};prev={};counter=0
 for i in range(si-1,si+2):
  for k in range(sj-1,sj+2):
   if not (0<=i<NX and 0<=k<NY) or not valid_point(i,k,start[2]) or not edge(tuple(start[:2]),xy(i,k),start[2]):continue
   state=(i,k,start[2],0);g=math.dist(start[:2],xy(i,k));cost[state]=g;prev[state]=None;heapq.heappush(queue,(g+h(i,k,start[2]),counter,g,state));counter+=1
 winner=None;expanded=0
 while queue:
  _,_,g,s=heapq.heappop(queue)
  if g>cost[s]+1e-9:continue
  i,k,l,vias=s;expanded+=1;q=xy(i,k)
  if l==goal[2] and ((goal_is_plane and (plane_geometry is None or plane_geometry.covers(Point(*q).buffer(.225)))) or (not goal_is_plane and math.dist(q,goal[:2])<.10001 and edge(q,tuple(goal[:2]),l))):winner=s;break
  if expanded>max_nodes or time.monotonic()-begin>max_seconds:break
  for di,dj in [(1,0),(-1,0),(0,1),(0,-1),(1,1),(1,-1),(-1,1),(-1,-1)]:
   ii,kk=i+di,k+dj
   if not (0<=ii<NX and 0<=kk<NY) or not valid_point(ii,kk,l):continue
   qq=xy(ii,kk)
   if not edge(q,qq,l):continue
   ss=(ii,kk,l,vias);ng=g+STEP*math.hypot(di,dj)
   if ng>=cost.get(ss,1e100)-1e-9:continue
   cost[ss]=ng;prev[ss]=s;heapq.heappush(queue,(ng+h(ii,kk,l),counter,ng,ss));counter+=1
  if vias<maxvias and len(layers)>1 and canvia(i,k):
   for ll in layers:
    if ll==l or not valid_point(i,k,ll):continue
    ss=(i,k,ll,vias+1);ng=g+.7
    if ng>=cost.get(ss,1e100)-1e-9:continue
    cost[ss]=ng;prev[ss]=s;heapq.heappush(queue,(ng+h(i,k,ll),counter,ng,ss));counter+=1
 if winner is None and expanded==0:
  near=sorted({(str(o['kind']),str(o['net']),str(o.get('id'))[:40]) for o in layobs.get(start[2],[]) if Point(*start[:2]).distance(o['g'])<width/2+.3})
  raise RuntimeError(f'No bounded route {n}: start blocked at {start[:3]} near {near[:8]}')
 if winner is None:raise RuntimeError(f'No bounded route {n}: {expanded} nodes, {time.monotonic()-begin:.1f}s')
 if goal_is_plane:goal=(*xy(winner[0],winner[1]),goal[2])
 states=[];s=winner
 while s is not None:states.append(s);s=prev[s]
 states.reverse();raw=[wire(start[0],start[1],start[2])]
 for i,k,l,v in states:
  x,y=xy(i,k)
  if raw[-1].get('layer')!=l:raw += [via(x,y,raw[-1]['layer'],l),wire(x,y,l)]
  elif (raw[-1]['x'],raw[-1]['y'])!=(x,y):raw.append(wire(x,y,l))
 raw.append(wire(goal[0],goal[1],goal[2]));result=[]
 for t in raw:
  if len(result)>1 and t['route_type']==result[-1]['route_type']==result[-2]['route_type']=='wire' and t['layer']==result[-1]['layer']==result[-2]['layer']:
   a,b=result[-2:];cross=(b['x']-a['x'])*(t['y']-b['y'])-(b['y']-a['y'])*(t['x']-b['x'])
   if abs(cross)<1e-8:result.pop()
  result.append(t)
 # Visibility smoothing retains every layer change and endpoint; no rule relaxation.
 smooth=[];at=0
 while at<len(result):
  if result[at]['route_type']!='wire':smooth.append(result[at]);at+=1;continue
  end=at
  while end+1<len(result) and result[end+1]['route_type']=='wire' and result[end+1]['layer']==result[at]['layer']:end+=1
  smooth.append(result[at]);anchor=at
  while anchor<end:
   target=end
   while target>anchor+1 and not edge((result[anchor]['x'],result[anchor]['y']),(result[target]['x'],result[target]['y']),result[anchor]['layer']):target-=1
   smooth.append(result[target]);anchor=target
  at=end+1
 result=smooth
 print(json.dumps({'net':n,'nodes':expanded,'seconds':round(time.monotonic()-begin,2),'vias':sum(x['route_type']=='via' for x in result),'points':len(result)}),flush=True)
 return result
