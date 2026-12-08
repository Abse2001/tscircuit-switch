"""Conservative virtual corridor router for a differential pair.

Planning only: virtual 1.35 mm via fields are never native PCB vias. Each field
contains two actual .45/.30 vias at .90 mm pitch, with annular clearance.
Derived from local_copper_router.py; does not change existing single-net searches.
"""
import time,math,heapq,json
from shapely.geometry import Point,LineString
from shapely.strtree import STRtree
def solve(objects,n,start,goal,layers,maxvias=0,width=.25,bounds=(-6.,-26.,7.,-9.4),step=.05,goal_is_plane=False,plane_geometry=None,max_nodes=600000,max_seconds=70,straight_vias=False,field=.45,via_cost=.7,straight_before=0,smooth=True,via_gap=None,max_turn=None,no_via=None,reverse_vias=False,via_dir=False,turn_cost=0.):
 STEP=step;X0,Y0,X1,Y1=bounds;NX=round((X1-X0)/STEP)+1;NY=round((Y1-Y0)/STEP)+1
 def wire(x,y,l):return {'route_type':'wire','x':x,'y':y,'width':width,'layer':l}
 def via(x,y,f,t):return {'route_type':'via','x':x,'y':y,'from_layer':f,'to_layer':t,'via_diameter':round(2*(field+.225),6),'via_hole_diameter':.3}
 def gap(o,l):return width/2+((via_gap or (.126 if l in ['inner1','inner2'] else .121)) if o['kind']=='via' else .12001)   # via_gap: track edge to a foreign via's annulus, every layer
 QUERY=width/2+.14
 viad={};begin=time.monotonic();obs=[o for o in objects if o['net']!=n];trees={l:STRtree([o['g'] for o in obs if l in o['layers']]) for l in layers};layobs={l:[o for o in obs if l in o['layers']] for l in layers};allobs=list(objects);vt=STRtree([o['g'] for o in allobs]);wc={};ec={};vc={}
 def xy(i,k):return (round(X0+i*STEP,8),round(Y0+k*STEP,8))
 def valid_point(i,k,l):
  key=(i,k,l)
  if key in wc:return wc[key]
  q=Point(*xy(i,k));oo=layobs[l];result=all(q.distance(oo[int(z)]['g'])>=(gap(oo[int(z)],l)) for z in trees[l].query(q.buffer(QUERY)));wc[key]=result;return result
 def edge(a,b,l):
  key=(a,b,l) if a<b else (b,a,l)
  if key in ec:return ec[key]
  g=LineString([a,b]);oo=layobs[l];result=all(g.distance(oo[int(z)]['g'])>=(gap(oo[int(z)],l)) for z in trees[l].query(g.buffer(QUERY)));ec[key]=result;return result
 def canvia(i,k,d=None):
  key=(i,k,d)
  if key in vc:return vc[key]
  q=Point(*xy(i,k));ok=not(no_via is not None and no_via.contains(q))   # no_via: sites excluded by the caller
  if ok and d is not None:
   # via_dir: the field's two real vias sit square to the corridor's arrival direction d, field either side of the
   # centre line; each needs .15 mm copper clearance beyond its .45 mm annulus (.225 to a pad of its own net)
   L=math.hypot(*d);px,py=-d[1]/L*field,d[0]/L*field
   for v in (Point(q.x+px,q.y+py),Point(q.x-px,q.y-py)):
    for z in vt.query(v.buffer(.6)):
     o=allobs[int(z)]
     if o['kind']=='pad':need=.22501 if o['net']==n else .37501
     elif o['net']==n:continue
     else:need=.37501
     if v.distance(o['g'])<need:ok=False;break
    if not ok:break
   vc[key]=ok;return ok
  for z in ([] if not ok else vt.query(q.buffer(field+.6))):
   o=allobs[int(z)]
   # field: half the spacing of the two real vias (default .45: a 1.35 mm virtual field, .90 mm via pitch)
   if o['kind']=='pad':need=field+(.22501 if o['net']==n else .37501)
   elif o['kind']=='via':need=field+.37501 # full virtual field radius plus .15 copper clearance
   elif o['net']==n:continue
   else:need=field+.37501
   if q.distance(o['g'])<need:ok=False;break
  vc[key]=ok;return ok
 def h(i,k,l):
  if goal_is_plane:return .7 if l!=goal[2] else 0.
  x,y=xy(i,k);return math.hypot(x-goal[0],y-goal[1])+(.4 if l!=goal[2] else 0)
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
  # straight_vias: after a layer change the corridor first runs 0.8 mm straight on along the move that reached
  # the via site, so a paired field never sits on a hairpin.
  din=viad.get(s) if straight_vias else None
  if straight_vias and din is None and prev.get(s) is not None and prev[s][:2]==(i,k):
   p1=prev[s];p2=prev.get(p1)
   if p2 is not None and p2[:2]!=(i,k):
    dx_,dy_=i-p2[0],k-p2[1];m_=max(abs(dx_),abs(dy_));din=(dx_//m_,dy_//m_)   # a straight approach may be one jump
  # max_turn=90: no move turns back more than 90 degrees from the move that reached s on this layer (a corridor
  # that doubles back has no offset pair)
  dlast=None
  if (max_turn is not None or turn_cost) and prev.get(s) is not None and prev[s][2]==l and prev[s][:2]!=(i,k):
   dx_,dy_=i-prev[s][0],k-prev[s][1];m_=max(abs(dx_),abs(dy_));dlast=(dx_/m_,dy_/m_)
  for di,dj in [(1,0),(-1,0),(0,1),(0,-1),(1,1),(1,-1),(-1,1),(-1,-1)]:
   if max_turn is not None and dlast and di*dlast[0]+dj*dlast[1]<-1e-9:continue
   # turn_cost: a small price per change of direction, so that of equal-length paths the straightest is kept (a
   # layer change needs a straight run into it)
   tc=turn_cost if dlast and (di,dj)!=(round(dlast[0]),round(dlast[1])) else 0.
   if din:
    # macro move: 8 steps straight on along the arrival direction
    if (di,dj)!=din and not(reverse_vias and (di,dj)==(-din[0],-din[1])):continue   # reverse_vias: or straight back
    ii,kk=i+8*di,k+8*dj
    if not (0<=ii<NX and 0<=kk<NY) or not all(valid_point(i+z*di,k+z*dj,l)for z in range(1,9)):continue
    qq=xy(ii,kk)
    if not edge(q,qq,l):continue
    ss=(ii,kk,l,vias);ng=g+8*STEP*math.hypot(di,dj)
    if ng>=cost.get(ss,1e100)-1e-9:continue
    cost[ss]=ng;prev[ss]=s;heapq.heappush(queue,(ng+h(ii,kk,l),counter,ng,ss));counter+=1;continue
   ii,kk=i+di,k+dj
   if not (0<=ii<NX and 0<=kk<NY) or not valid_point(ii,kk,l):continue
   qq=xy(ii,kk)
   if not edge(q,qq,l):continue
   ss=(ii,kk,l,vias);ng=g+STEP*math.hypot(di,dj)+tc
   if ng>=cost.get(ss,1e100)-1e-9:continue
   cost[ss]=ng;prev[ss]=s;heapq.heappush(queue,(ng+h(ii,kk,l),counter,ng,ss));counter+=1
  def straight_in(s,n):
   # the last n moves into s run straight on (a layer change on a straight run: its via pair sits square to it)
   if n<=0:return True
   d=None;t=s
   for _ in range(n):
    p_=prev.get(t)
    if p_ is None or p_[2]!=t[2]:return False
    dd=(t[0]-p_[0],t[1]-p_[1]);dd=(dd[0]//max(1,abs(dd[0]))if dd[0]else 0,dd[1]//max(1,abs(dd[1]))if dd[1]else 0)
    if d is not None and dd!=d:return False
    d=dd;t=p_
   return True
  dv=None
  if via_dir and prev.get(s) is not None and prev[s][2]==l and prev[s][:2]!=(i,k):
   dx_,dy_=i-prev[s][0],k-prev[s][1];m_=max(abs(dx_),abs(dy_));dv=(dx_//m_,dy_//m_)
  if vias<maxvias and len(layers)>1:
   # approaches to a layer change here: the path that reached s if it ran straight in; otherwise any straight run of
   # straight_before steps from a state reached no dearer (A* keeps one predecessor per point, and of equal paths
   # it may keep a bent one)
   cands=[]
   if straight_in(s,straight_before):
    if not via_dir or dv is not None:cands.append((s,g,dv))
    elif dv is None and prev.get(s) is not None and prev[s][2]==l and prev[s][:2]!=(i,k):
     dx_,dy_=i-prev[s][0],k-prev[s][1];m_=max(abs(dx_),abs(dy_));cands.append((s,g,(dx_//m_,dy_//m_)))
   elif straight_before>0:
    for di,dj in [(1,0),(-1,0),(0,1),(0,-1),(1,1),(1,-1),(-1,1),(-1,-1)]:
     nb=straight_before;bk=(i-nb*di,k-nb*dj,l,vias)
     if bk not in cost:continue
     gb=cost[bk]+nb*STEP*math.hypot(di,dj)
     if gb>g+.05:continue
     if not all(valid_point(i-z*di,k-z*dj,l)for z in range(1,nb))or not edge(xy(*bk[:2]),q,l):continue
     cands.append((bk,gb,(di,dj)))
   for bk,gb,dd in cands:
    if not canvia(i,k,dd if via_dir else None):continue
    for ll in layers:
     if ll==l or not valid_point(i,k,ll):continue
     ss=(i,k,ll,vias+1);ng=gb+via_cost
     if ng>=cost.get(ss,1e100)-1e-9:continue
     cost[ss]=ng;prev[ss]=bk;viad[ss]=dd;heapq.heappush(queue,(ng+h(i,k,ll),counter,ng,ss));counter+=1
 if winner is None:raise RuntimeError(f'No bounded route {n}: {expanded} nodes, {time.monotonic()-begin:.1f}s')
 if goal_is_plane:goal=(*xy(winner[0],winner[1]),goal[2])
 states=[];s=winner
 while s is not None:states.append(s);s=prev[s]
 states.reverse();raw=[wire(start[0],start[1],start[2])]
 for i,k,l,v in states:
  x,y=xy(i,k)
  if raw[-1].get('layer')!=l:
   if (raw[-1]['x'],raw[-1]['y'])!=(x,y):raw.append(wire(x,y,raw[-1]['layer']))   # a straight run jumped into the via
   raw += [via(x,y,raw[-1]['layer'],l),wire(x,y,l)]
  elif (raw[-1]['x'],raw[-1]['y'])!=(x,y):raw.append(wire(x,y,l))
 raw.append(wire(goal[0],goal[1],goal[2]));result=[]
 for t in raw:
  if len(result)>1 and t['route_type']==result[-1]['route_type']==result[-2]['route_type']=='wire' and t['layer']==result[-1]['layer']==result[-2]['layer']:
   a,b=result[-2:];cross=(b['x']-a['x'])*(t['y']-b['y'])-(b['y']-a['y'])*(t['x']-b['x'])
   if abs(cross)<1e-8:result.pop()
  result.append(t)
 # Visibility smoothing retains every layer change and endpoint; no rule relaxation. smooth=False keeps the
 # 45-degree grid path (straight runs into and out of every layer change stay straight).
 do_smooth=smooth;smooth=[];at=0
 while at<len(result):
  if result[at]['route_type']!='wire':smooth.append(result[at]);at+=1;continue
  end=at
  while end+1<len(result) and result[end+1]['route_type']=='wire' and result[end+1]['layer']==result[at]['layer']:end+=1
  smooth.append(result[at]);anchor=at;stop=end
  if do_smooth=='keep_vias':
   # the straight runs out of and into a layer change are kept as found (their via pairs sit square to them)
   if at>0 and result[at-1]['route_type']=='via' and at+1<=end:smooth.append(result[at+1]);anchor=at+1
   if end+1<len(result) and result[end+1]['route_type']=='via' and end-1>anchor:stop=end-1
  while anchor<stop:
   target=stop
   while target>anchor+1 and not edge((result[anchor]['x'],result[anchor]['y']),(result[target]['x'],result[target]['y']),result[anchor]['layer']):target-=1
   smooth.append(result[target]);anchor=target
  if stop<end:smooth.append(result[end])   # the kept run's end at the layer change
  at=end+1
 result=smooth if do_smooth else result
 print(json.dumps({'net':n,'nodes':expanded,'seconds':round(time.monotonic()-begin,2),'vias':sum(x['route_type']=='via' for x in result),'points':len(result)}),flush=True)
 return result
