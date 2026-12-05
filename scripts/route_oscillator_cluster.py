"""Bounded local grid search. Retain all copper outside named first-via escapes."""
import contextlib,io,sys,json,math,heapq,time,hashlib
from pathlib import Path
with contextlib.redirect_stdout(io.StringIO()):
 import plan_oscillator_cluster_rework as p
from shapely.geometry import Point,LineString
from shapely.strtree import STRtree
j=p.j;R=p.R;objects=[];retained={};changed={};trace=p.trace
# All changed pad positions and the proposed ground stitch, plus every unchanged pad/via.
objects.extend(o for o in p.objects if o['kind']=='pad')
objects.extend(o for o in p.objects if o['kind']=='via' and o['id'].startswith('pcb_via_'))
modified={'saved_phase_null_61_1','saved_phase_null_4_13','saved_phase_null_4_14','saved_phase_null_27_0','saved_phase_null_27_1'}
def emit(route,n,label):
 for i,(a,b) in enumerate(zip(route,route[1:])):
  if a['route_type']==b['route_type']=='wire' and a['layer']==b['layer'] and (a['x'],a['y'])!=(b['x'],b['y']):objects.append({'kind':'wire','id':f'{label}:{i}','g':LineString([(a['x'],a['y']),(b['x'],b['y'])]).buffer(.05),'layers':{a['layer']},'net':n})
 for i,v in enumerate(route):
  if v['route_type']=='via':objects.append({'kind':'via','id':f'{label}:via{i}','g':Point(v['x'],v['y']).buffer(.225),'layers':{'top','inner1','inner2','bottom'},'net':n})
for tid,t in trace.items():
 r=t['route'];n=p.tn[tid]
 if tid in modified:
  if '27_' in tid or tid=='saved_phase_null_61_1':continue
  ix=next(i for i,v in enumerate(r) if v['route_type']=='via')
  # Minus retains its original barrel. PLUS and RUN move that one barrel.
  r=r[ix:] if tid=='saved_phase_null_4_14' else r[ix+1:];retained[tid]=r
 emit(r,n,tid)
STEP=.05;X0=-6.;Y0=-29.;NX=241;NY=183

def solve(n,start,goal,layers,maxvias=0):
 begin=time.monotonic();obs=[o for o in objects if o['net']!=n];trees={l:STRtree([o['g'] for o in obs if l in o['layers']]) for l in layers};layobs={l:[o for o in obs if l in o['layers']] for l in layers};allobs=list(objects);vt=STRtree([o['g'] for o in allobs]);wc={};ec={};vc={}
 def xy(i,k):return (round(X0+i*STEP,8),round(Y0+k*STEP,8))
 def valid_point(i,k,l):
  key=(i,k,l)
  if key in wc:return wc[key]
  q=Point(*xy(i,k));oo=layobs[l];result=all(q.distance(oo[int(z)]['g'])>=(.176 if oo[int(z)]['kind']=='via' and l in ['inner1','inner2'] else .171 if oo[int(z)]['kind']=='via' else .17001) for z in trees[l].query(q.buffer(.181)));wc[key]=result;return result
 def edge(a,b,l):
  key=(a,b,l) if a<b else (b,a,l)
  if key in ec:return ec[key]
  g=LineString([a,b]);oo=layobs[l];result=all(g.distance(oo[int(z)]['g'])>=(.176 if oo[int(z)]['kind']=='via' and l in ['inner1','inner2'] else .171 if oo[int(z)]['kind']=='via' else .170001) for z in trees[l].query(g.buffer(.181)));ec[key]=result;return result
 def canvia(i,k):
  key=(i,k)
  if key in vc:return vc[key]
  q=Point(*xy(i,k));ok=True
  for z in vt.query(q.buffer(.61)):
   o=allobs[int(z)]
   if o['kind']=='pad':need=.22501 if o['net']==n else .37501
   elif o['kind']=='via':need=.376 # geometric distance to existing annulus -> center spacing .60
   elif o['net']==n:continue
   else:need=.35001 if {'inner1','inner2'}&o['layers'] else .34501
   if q.distance(o['g'])<need:ok=False;break
  vc[key]=ok;return ok
 def h(i,k,l):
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
  if l==goal[2] and math.dist(q,goal[:2])<.10001 and edge(q,tuple(goal[:2]),l):winner=s;break
  if expanded>600000 or time.monotonic()-begin>70:break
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
 if winner is None:raise RuntimeError(f'No bounded route {n}: {expanded} nodes, {time.monotonic()-begin:.1f}s')
 states=[];s=winner
 while s is not None:states.append(s);s=prev[s]
 states.reverse();raw=[p.wire(start[0],start[1],start[2])]
 for i,k,l,v in states:
  x,y=xy(i,k)
  if raw[-1].get('layer')!=l:raw += [p.via(x,y,raw[-1]['layer'],l),p.wire(x,y,l)]
  elif (raw[-1]['x'],raw[-1]['y'])!=(x,y):raw.append(p.wire(x,y,l))
 raw.append(p.wire(goal[0],goal[1],goal[2]));result=[]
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

specs=[('CTRL_XOUT',[-.200152,-21.425063,'top'],[.432816,-24.1,'top'],['top'],0,'new-XOUT','.U60 > .pin21'),
 ('CTRL_XIN',[-.599948,-21.425063,'top'],[1.45,-25.625,'top'],['top','bottom'],2,'saved_phase_null_27_1','.U60 > .pin20'),
 ('CTRL_XIN',[3.179884,-25.3,'top'],[1.45,-25.625,'top'],['top'],0,'saved_phase_null_27_0','.C613 > .pin1'),
 ('CTRL_XTAL_OUT',[-.432816,-24.1,'top'],[-.85,-27.375,'top'],['top','bottom'],2,'new-XTAL1','.R602 > .pin2'),
 ('CTRL_XTAL_OUT',[-2.879884,-27.5,'top'],[-.85,-27.375,'top'],['top'],0,'new-XTAL2','.C614 > .pin1'),
 ('CTRL_BTN_PLUS_N',[-1.800098,-21.425063,'top'],[-1.792,-22.998,'inner1'],['top','inner1'],1,'saved_phase_null_4_13','.U60 > .pin17'),
 ('CTRL_BTN_MINUS_N',[-1.400048,-21.425063,'top'],[-3.4567311491782684,-22.955119783311474,'top'],['top','inner2'],2,'saved_phase_null_4_14','.U60 > .pin18'),
 ('CTRL_RUN',[1.799844,-21.425063,'top'],[trace['saved_phase_null_61_1']['route'][-1]['x'],trace['saved_phase_null_61_1']['route'][-1]['y'],'top'],['top','inner1'],2,'saved_phase_null_61_1','.U60 > .pin26')]
specs=[specs[3],specs[4],*specs[:3],*specs[5:]]
paths=[]
try:
 for n,s,g,ls,m,tid,connection in specs:
  r=solve(n,s,g,ls,m);emit(r,n,'new-'+tid)
  if tid in retained:r=r+retained[tid]
  paths.append({'trace_id':tid,'net':n,'connection':connection,'route':r})
 status='ROUTED_NATIVE_CHECKS_REQUIRED';error=None
except RuntimeError as e:status='BOUNDED_SEARCH_INCOMPLETE';error=str(e);print(error,flush=True)
report={'status':status,'error':error,'baseline_sha256':hashlib.sha256((p.a.directory/'circuit.json').read_bytes()).hexdigest(),'component_changes':p.changes,'ground_via_move':p.ground_move,'paths':paths,'scope':'Named clock routes, PLUS/MINUS first-via escapes and complete local CTRL_RUN branch; all other accepted copper and the PLUS/MINUS suffixes preserved','grid_mm':STEP,'hardware_accepted':False};(R/'evidence/controller/oscillator-cluster-routes.json').write_text(json.dumps(report,indent=2)+'\n')
