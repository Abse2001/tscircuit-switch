"""USB_PORT7 (hub U10 -> STM32 U97) and USB_PORT2 (hub U10 -> mux U113), on top of pcie-pairs.

The hub pins of both ports were sealed: pins 55/56 (top row) by HUB_3V3 copper under and above the row
(pin 57 drop and its bypass cap link), pins 3/4 (left row) by the pin-5/pin-64 HUB_3V3 drops, plus a
HUB_RBIAS strap, HUB_STRAP_50/47 inner runs and USB_PORT4_OVERCURRENT_N / USB_PORT4_POWER_EN sections under the pin rows.
Local HUB_3V3 re-layout (schematic unchanged): those traces are ripped up, the USB pins escape through via
pairs in the strip between the pin rows and the exposed pad, the ripped copper is re-laid between its own
end points (whole traces, or only the local section of the two long traces), then each USB pair is routed
as a 0.15/0.15 mm coupled corridor. Obstacle model as pcie-pairs. Geometry only: 90-ohm impedance,
intra-pair skew and hub power integrity of the re-laid 3.3 V drops are not qualified.
"""
from pathlib import Path
import json,hashlib,math,os
import numpy as np
from local_routing_context import Context
from local_copper_router import solve
from paired_corridor_router import solve as corridor
from shapely.geometry import LineString,Point
R=Path(__file__).resolve().parents[1];D=R/'dist/pcie-pairs';E=R/'evidence/routing/hub-usb-ports'
raw=(D/'circuit.json').read_bytes();sha=hashlib.sha256(raw).hexdigest();c=Context(D/'circuit.json',sha)
rf={'USB_HOST_N','USB_HOST_P','HUB_UPSTREAM_N','HUB_UPSTREAM_P','CTRL_USB_N','CTRL_USB_P','CTRL_SWITCH_USB_N','CTRL_SWITCH_USB_P','AUDIO_USB_N','AUDIO_USB_P','USB_PORT3_N','USB_PORT3_P','AUDIO_XTI','AUDIO_XTO','HUB_XTAL1','HUB_XTAL2','CTRL_XIN','CTRL_XOUT','CTRL_XTAL_OUT'}
RF_EXTRA=.30;GND_PAD_MARGIN=.45
for t in c.j:
 if t['type']!='pcb_trace':continue
 n=c.trace_nets[t['pcb_trace_id']]
 if not(n in rf or n.startswith(('MICROSD_','HDMI_','PCIE_','DSI_'))):continue
 for a,b in zip(t['route'],t['route'][1:]):
  if a['route_type']==b['route_type']=='wire'and a['layer']==b['layer']and a['layer']in['top','bottom']:
   L=LineString([(a['x'],a['y']),(b['x'],b['y'])]);w=max(a['width'],b['width'])/2
   c.objects.append({'id':'RF-reservation','kind':'wire','net':'GND_REFERENCE_RESERVATION','layers':{'inner1'if a['layer']=='top'else'inner2'},'g':L.buffer(w+.48)})
   c.objects.append({'id':'RF-same-layer-spacing','kind':'wire','net':'RF_SPACING_RESERVATION','layers':{a['layer']},'g':L.buffer(w+RF_EXTRA)})
for o in c.objects:
 if o['kind']=='via':o['g']=o['g'].buffer(.005)
for q in c.j:
 if q['type']=='pcb_hole':c.objects.append({'id':q['pcb_hole_id'],'kind':'wire','net':'NPTH_CLEARANCE_RESERVATION','layers':{'top','inner1','inner2','bottom'},'g':Point(q['x'],q['y']).buffer(q['hole_diameter']/2+.08)})
W=.15;GAP=.15;OFF=(W+GAP)/2;FIELD=.45;LEAD=.5
def wire(q,l,w=W):return{'route_type':'wire','x':round(q[0],6),'y':round(q[1],6),'width':w,'layer':l}
def via(q,f,t):return{'route_type':'via','x':round(q[0],6),'y':round(q[1],6),'from_layer':f,'to_layer':t,'via_diameter':.45,'via_hole_diameter':.3}
def gapfor(o,l,w):return w/2+(.126 if o['kind']=='via'and l in['inner1','inner2']else .121 if o['kind']=='via'else .12001)
def check(route,net,objs,W=W):
 bad=[]
 for u,v in zip(route,route[1:]):
  if u['route_type']==v['route_type']=='wire'and u['layer']==v['layer']:
   g=LineString([(u['x'],u['y']),(v['x'],v['y'])])if(u['x'],u['y'])!=(v['x'],v['y'])else Point(u['x'],u['y'])
   for o in objs:
    if o['net']!=net and u['layer']in o['layers']and g.distance(o['g'])<gapfor(o,u['layer'],max(W,u.get('width',W)))-1e-9:bad.append((u['layer'],o['id'],o['net'],round(u['x'],2),round(u['y'],2),round(v['x'],2),round(v['y'],2)));break
 for q in route:
  if q['route_type']=='via':
   p=Point(q['x'],q['y'])
   for o in objs:
    if o['kind']=='pad':need=.22501 if o['net']==net else .37501
    elif o['kind']=='via':
     if o['net']==net and p.distance(o['g'].centroid)<1e-6:continue # the same via, shared by two traces of one net
     need=.376
    elif o['net']==net:continue
    else:need=.35001 if{'inner1','inner2'}&o['layers']else .34501
    if p.distance(o['g'])<need-1e-9:bad.append(('via',o['id'],o['net'],round(q['x'],2),round(q['y'],2)));break
 return bad
plen=lambda r:sum(math.dist((u['x'],u['y']),(v['x'],v['y']))for u,v in zip(r,r[1:])if u['route_type']==v['route_type']=='wire'and u['layer']==v['layer'])
def gnd_margin(endp):return[{'id':'gnd-pad-margin','kind':'wire','net':'GND_PAD_POUR_RESERVATION','layers':set(o['layers']),'g':o['g'].buffer(GND_PAD_MARGIN-.12)}for o in c.objects if o['kind']=='pad'and o['net']=='GND'and min(o['g'].distance(p)for p in endp)>2.5]
tracks={t['pcb_trace_id']:t for t in c.j if t['type']=='pcb_trace'}
# 1) rip-up: whole traces, and sections (i0, i1) of two long ones whose ends are kept.
WHOLE=['hub_3v3_11','hub_bypass_supply_5','hub_3v3_15','hub_3v3_17','hub_bypass_supply_6','saved_phase_null_0_14']
SECTION={'saved_phase_null_0_5':(9,11),'saved_phase_null_16_4':(5,11),'saved_phase_null_0_10':(2,14),'saved_phase_null_16_5':(65,73),'saved_phase_null_5_1':(1,3)}
expect={'saved_phase_null_5_1':'CTRL_BTN_VOLUME_DOWN_N','hub_3v3_11':'HUB_3V3','hub_bypass_supply_5':'HUB_3V3','hub_3v3_15':'HUB_3V3','hub_3v3_17':'HUB_3V3','hub_bypass_supply_6':'HUB_3V3','saved_phase_null_0_14':'HUB_RBIAS','saved_phase_null_0_5':'HUB_STRAP_50','saved_phase_null_16_4':'USB_PORT4_OVERCURRENT_N','saved_phase_null_0_10':'HUB_STRAP_47','saved_phase_null_16_5':'USB_PORT4_POWER_EN'}
assert all(c.trace_nets[t]==n for t,n in expect.items()),{t:c.trace_nets[t]for t in expect}
for tid in WHOLE+list(SECTION):c.objects=[o for o in c.objects if not str(o['id']).startswith(tid+':')]
for tid,(i0,i1)in SECTION.items():
 r=tracks[tid]['route'];c.emit(r[:i0+1],c.trace_nets[tid],'keep-'+tid+'-a');c.emit(r[i1:],c.trace_nets[tid],'keep-'+tid+'-b')
# 2) escapes: for each pair, the shortest legal pair of straight top stubs + via pairs ~0.9 mm apart in the
# strip inside the pin row (searched on a 0.05 mm grid).
PAIRS={'USB_PORT7':{'box':(-.5,20.9,2.0,21.6),'dest':'U97'},'USB_PORT2':{'box':(-3.6,18.4,-2.8,21.0),'dest':'U113'}}
# corridors: PORT2 first (outer layers only possible after the volume-down re-lay); PORT7 can fall back to inner2
ORDER=['USB_PORT2','USB_PORT7'];PAIR_RF_RELIEF=.15
# the pair's own escape copper is an obstacle to its corridor, so the corridor cannot fold back past the escape vias
START_LEAD=LEAD
relieved=lambda objs:[{**o,'g':o['g'].buffer(-PAIR_RF_RELIEF)}if o['net']=='RF_SPACING_RESERVATION'else o for o in objs]
def pin(net,comp):return c.ports[next(k for k,v in c.port_nets.items()if net in v and k[0]==comp)]
esc={};escape_report={};anchors={}
# HUB_3V3 pin 57 sits between the PORT7 pair and the HUB_UPSTREAM via above it: it escapes into the strip too.
ANCHOR={'USB_PORT7':('U10',57,'HUB_3V3',(-1.0,20.9,0.4,21.6))}
# re-lays that start/end at an anchored pin begin at its strip via instead
ANCHORED={'hub_3v3_11':('start',('U10',57)),'hub_bypass_supply_5':('end',('U10',57))}
for pr,cfg in PAIRS.items():
 Pn,Nn=pr+'_P',pr+'_N';pP,pN=pin(Pn,'U10'),pin(Nn,'U10');bx=cfg['box']
 grid=[(round(bx[0]+i*.05,3),round(bx[1]+k*.05,3))for i in range(int(round((bx[2]-bx[0])/.05))+1)for k in range(int(round((bx[3]-bx[1])/.05))+1)]
 stub=lambda p,q:[wire(p[:2],'top'),wire(q,'top'),via(q,'top','bottom'),wire(q,'bottom')]
 okP=[(math.dist(pP[:2],q),q)for q in grid if not check(stub(pP,q),Pn,c.objects)];okN=[(math.dist(pN[:2],q),q)for q in grid if not check(stub(pN,q),Nn,c.objects)]
 cand=[]
 for dp,qp in okP:
  for dn,qn in okN:
   if not .88<=math.dist(qp,qn)<=1.0:continue
   sP,sN=LineString([pP[:2],qp]),LineString([pN[:2],qn])
   if sP.distance(sN)<W+.12001 or sP.distance(Point(qn))<W/2+.225+.121 or sN.distance(Point(qp))<W/2+.225+.121:continue
   cand.append((dp+dn,qp,qn))
 assert cand,('no escape',pr,len(okP),len(okN))
 cand.sort()
 if pr in ANCHOR:
  # A supply pin sealed by the pair's escape gets its own stub+via in the same strip.
  comp,pinno,anet,abox=ANCHOR[pr];pA=c.ports[(comp,pinno)]
  ag=[(round(abox[0]+i*.05,3),round(abox[1]+k*.05,3))for i in range(int(round((abox[2]-abox[0])/.05))+1)for k in range(int(round((abox[3]-abox[1])/.05))+1)]
  # The original pin-57 drop sat beside pin 58's HUB_UPSTREAM trace at the 0.5 mm pin pitch; the planner's extra RF
  # keep-out cannot hold next to a pin there, so this stub keeps only the real 0.12 mm clearance.
  astub=lambda p,q:[wire(p[:2],'top',.2),wire(q,'top',.2),via(q,'top','bottom'),wire(q,'bottom',.2)]
  aobjs=[o for o in c.objects if o['net']!='RF_SPACING_RESERVATION']
  okA=sorted((math.dist(pA[:2],q),q)for q in ag if not check(astub(pA,q),anet,aobjs,W=.2))
  pick=None
  for _,qp,qn in cand:
   sP,sN=LineString([pP[:2],qp]),LineString([pN[:2],qn])
   for da,qa in okA:
    sA=LineString([pA[:2],qa])
    if min(math.dist(qa,qp),math.dist(qa,qn))<.83 or min(sA.distance(sP),sA.distance(sN))<W/2+.1+.12001 or min(sA.distance(Point(qp)),sA.distance(Point(qn)))<.1+.225+.121 or min(sP.distance(Point(qa)),sN.distance(Point(qa)))<W/2+.225+.121:continue
    pick=(qp,qn,qa);break
   if pick:break
  assert pick,('no escape with anchor',pr,len(okA),okA[:5],cand[:3])
  qp,qn,qa=pick;anchors[(comp,pinno)]=astub(pA,qa);c.emit(anchors[(comp,pinno)],anet,'anchor-'+comp+str(pinno))
 else:_,qp,qn=cand[0]
 esc[Pn]=stub(pP,qp);esc[Nn]=stub(pN,qn);escape_report[pr]={'P_via':qp,'N_via':qn,**({'supply_anchor_via':qa}if pr in ANCHOR else{})}
 for n in(Pn,Nn):c.emit(esc[n],n,'escape-'+n)
print('escapes',escape_report,flush=True)
viaxy=lambda n:next((q['x'],q['y'])for q in esc[n]if q['route_type']=='via')
def lead_dir(pr):
 a,b=viaxy(pr+'_P'),viaxy(pr+'_N');m=((a[0]+b[0])/2,(a[1]+b[1])/2);d=(b[0]-a[0],b[1]-a[1]);L=math.hypot(*d);n=(-d[1]/L,d[0]/L)
 t=pin(pr+'_P',PAIRS[pr]['dest']);return m,(n if(t[0]-m[0])*n[0]+(t[1]-m[1])*n[1]>0 else(-n[0],-n[1]))
EXIT=2.0;exits=[]
# U113 pins 1/2 face south into a pocket the CTRL_BTN_VOLUME_DOWN_N diagonal used to seal on top: keep the
# arrival strip and the lane south-west to open board free while that section is re-laid.
ARRIVAL={'USB_PORT2':[(9.9,-15.175),(9.9,-16.6),(8.6,-18.0),(8.6,-20.75)]}
for pr,pts in ARRIVAL.items():
 exits.append({'id':'arrival-reservation','kind':'wire','net':'PAIR_EXIT_RESERVATION','layers':{'top'},'g':LineString(pts).buffer(W+GAP/2+.12)})
for pr in PAIRS:
 m,d=lead_dir(pr)
 for d in(d,(-d[0],-d[1])):
  exits.append({'id':'exit-reservation','kind':'wire','net':'PAIR_EXIT_RESERVATION','layers':{'bottom','inner1','inner2','top'},'g':LineString([m,(m[0]+d[0]*EXIT,m[1]+d[1]*EXIT)]).buffer(W+GAP/2+.05)})
# 3) re-lay the ripped copper between its own end points (narrower, more layers and more vias only if needed).
import pickle
CACHE=os.environ.get('PLAN_CACHE')
if CACHE and os.path.exists(CACHE):
 c.objects,replacements,failures=pickle.load(open(CACHE,'rb'))
 def relax(objs,pts,r=.8):
  from shapely.ops import unary_union
  holes=unary_union([Point(p).buffer(r)for p in pts]);out=[]
  for o in objs:
   if o['net']=='RF_SPACING_RESERVATION'and o['g'].intersects(holes):
    g=o['g'].difference(holes)
    if not g.is_empty:out.append({**o,'g':g})
   else:out.append(o)
  return out
else:
 replacements=[];failures=[]
 # Re-laid copper re-enters fine-pitch pins next to RF pins exactly where the original copper was: the planner's
 # extra RF same-layer keep-out is cut back within 0.8 mm of a re-lay's own end points (real clearance unchanged).
 def relax(objs,pts,r=.8):
  from shapely.ops import unary_union
  holes=unary_union([Point(p).buffer(r)for p in pts]);out=[]
  for o in objs:
   if o['net']=='RF_SPACING_RESERVATION'and o['g'].intersects(holes):
    g=o['g'].difference(holes)
    if not g.is_empty:out.append({**o,'g':g})
   else:out.append(o)
  return out
 jobs=[(tid,0,len(tracks[tid]['route'])-1)for tid in WHOLE]+[(tid,*SECTION[tid])for tid in SECTION]
 for tid,i0,i1 in sorted(jobs,key=lambda j:math.dist((tracks[j[0]]['route'][j[1]]['x'],tracks[j[0]]['route'][j[1]]['y']),(tracks[j[0]]['route'][j[2]]['x'],tracks[j[0]]['route'][j[2]]['y']))):
  r0=tracks[tid]['route'];net=c.trace_nets[tid];A,B=r0[i0],r0[i1];w=A['width'];a=(A['x'],A['y'],A['layer']);b=(B['x'],B['y'],B['layer']);nr=None
  anc=ANCHORED.get(tid);st=anchors[anc[1]]if anc else None
  if anc:
   pa=c.ports[anc[1]];assert math.dist(pa[:2],(a if anc[0]=='start'else b)[:2])<1e-6,(tid,'anchor end')
   va=(st[2]['x'],st[2]['y'],'bottom')
   if anc[0]=='start':a=va
   else:b=va
  objs=relax(c.objects,[a[:2],b[:2]])+exits+gnd_margin([Point(a[:2]),Point(b[:2])])
  for layers,mv,pad,ww in((['top','bottom','inner1','inner2'],2,3,w),(['top','bottom','inner1','inner2'],4,6,w),(['top','bottom','inner1','inner2'],4,6,min(w,.2)),(['top','bottom','inner1','inner2'],6,10,min(w,.15))):
   ls=sorted({a[2],b[2]}|set(layers),key=['top','inner1','inner2','bottom'].index)
   try:nr=solve(objs,net,a,b,ls,mv,width=ww,bounds=(min(a[0],b[0])-pad,min(a[1],b[1])-pad,max(a[0],b[0])+pad,max(a[1],b[1])+pad),step=.05);break
   except RuntimeError as e:failures.append({'track':tid,'layers':ls,'vias':mv,'width':ww,'reason':str(e)[-60:]})
  assert nr,('re-lay failed',tid,failures[-1])
  for q in nr:
   if q['route_type']=='wire':q['width']=ww
  if anc and anc[0]=='start':nr=[dict(q)for q in st[:-1]]+nr
  if anc and anc[0]=='end':
   back=[dict(q)for q in reversed(st[:-1])]
   for q in back:
    if q['route_type']=='via':q['from_layer'],q['to_layer']=q['to_layer'],q['from_layer']
   nr=nr+back
  full=[dict(q)for q in r0[:i0]]+nr+[dict(q)for q in r0[i1+1:]]
  c.objects=[o for o in c.objects if not str(o['id']).startswith('keep-'+tid)];c.emit(full,net,'reroute-'+tid)
  replacements.append({'replaces_track':tid,'net':net,'width_mm':ww,'section':[i0,i1],'route':full,'length_mm':round(plen(full),6),'old_length_mm':round(plen(r0),6),'vias':sum(q['route_type']=='via'for q in full),'old_vias':sum(q['route_type']=='via'for q in r0)})
  print('re-laid',tid,net,'w',ww,round(plen(nr),2),'mm section, vias',sum(q['route_type']=='via'for q in nr),flush=True)

 if CACHE:pickle.dump((c.objects,replacements,failures),open(CACHE,'wb'))
def waypoint_corridor(objs,pair,s1,e1,LS,B=(-22,-42,16,28)):
 # Free space per layer for the corridor centreline; via sites need the router's .825 mm field clearance on
 # every layer. Dijkstra over (component, via site); then one 0-via corridor search per component.
 from shapely.geometry import box
 from shapely.ops import unary_union
 import heapq,numpy as np
 Wd=2*W+GAP;bb=box(*B);obs=[o for o in objs if o['net']!=pair]
 vok=bb.difference(unary_union([o['g'].buffer(.825)for o in obs]))
 comps={}
 for l in LS:
  fr=bb.difference(unary_union([o['g'].buffer(Wd/2+.05+(.121 if o['kind']=='via'else .12))for o in obs if l in o['layers']]))
  comps[l]=[g for g in getattr(fr,'geoms',[fr])if g.area>.05]
 nodes=[(l,i)for l in LS for i in range(len(comps[l]))];adj={n:[]for n in nodes}
 for a in nodes:
  for b in nodes:
   if a<b and a[0]!=b[0]:
    x=comps[a[0]][a[1]].intersection(comps[b[0]][b[1]]).intersection(vok)
    if x.is_empty or x.area<1e-4:continue
    xb=x.bounds;pts=[(float(u),float(v))for u in np.arange(xb[0],xb[2]+.5,.5)for v in np.arange(xb[1],xb[3]+.5,.5)if x.buffer(-.05).contains(Point(u,v))]
    if not pts:continue
    adj[a].append((b,pts));adj[b].append((a,pts))
 find=lambda pt,l:next(((l,i)for i,g in enumerate(comps[l])if g.distance(Point(pt))<.06),None)
 s,t=find(s1,'bottom'),find(e1,'top')
 if not s or not t:
  near=lambda pt,l:min(((g.distance(Point(pt)),(l,i))for i,g in enumerate(comps[l])),default=(9,None));ds,s=near(s1,'bottom');dt,t=near(e1,'top');s=s if ds<.3 else None;t=t if dt<.3 else None
 if not s or not t:raise RuntimeError('waypoint: end not in free space')
 dist={(s,tuple(s1)):0};pq=[(0,s,tuple(s1))];prv={(s,tuple(s1)):None};best=None
 while pq:
  g,u,p=heapq.heappop(pq)
  if g>dist[(u,p)]+1e-9:continue
  if u==t:
   if best is None or g+math.dist(p,e1)<best[0]:best=(g+math.dist(p,e1),(u,p))
   continue
  for v,pts in adj[u]:
   for q in pts:
    ng=g+math.dist(p,q)*1.15+1.0
    if ng<dist.get((v,q),1e9):dist[(v,q)]=ng;prv[(v,q)]=(u,p);heapq.heappush(pq,(ng,v,q))
 if not best:raise RuntimeError('waypoint: no component path')
 st=best[1];hops=[]
 while prv[st]:hops.append((st[0][0],st[1]));st=prv[st]
 hops.reverse()
 # Each via site is crossed straight: the centreline arrives along a 1 mm lead and leaves along its extension,
 # so the field's two vias sit square to both legs (a sharp turn at a field puts a via against the other leg).
 LEADV=1.0
 def lead_ok(pt,l):
  k=find(pt,l);return k is not None and comps[l][k[1]].buffer(-.05).contains(Point(pt))
 def straight(l0,p,l1,nxt):
  base=math.atan2(nxt[1]-p[1],nxt[0]-p[0])
  for k in range(0,360,15):
   for sg in(1,-1):
    th=base+sg*math.radians(k);X=(math.cos(th),math.sin(th));A=(p[0]-X[0]*LEADV,p[1]-X[1]*LEADV);Bq=(p[0]+X[0]*LEADV,p[1]+X[1]*LEADV)
    if lead_ok(A,l0)and lead_ok(Bq,l1)and find(A,l0)==find(p,l0)and find(Bq,l1)==find(p,l1):return A,Bq
  raise RuntimeError(f'waypoint: no straight crossing at {p}')
 out=[];cur=(*s1,'bottom');pts=hops+[('top',tuple(e1))]
 for h,(l,p) in enumerate(pts):
  last=(p[0],p[1])==tuple(e1)
  if last:A=p
  else:A,Bq=straight(cur[2],p,l,pts[h+1][1])
  cb=comps[cur[2]][find(cur[:2],cur[2])[1]].bounds
  seg=corridor(objs,pair,cur,(A[0],A[1],cur[2]),[cur[2]],0,width=Wd,bounds=(max(B[0],cb[0]-.5),max(B[1],cb[1]-.5),min(B[2],cb[2]+.5),min(B[3],cb[3]+.5)),step=.1)
  out+=seg if not out else seg[1:]
  if last:break
  out+=[{'route_type':'wire','x':p[0],'y':p[1],'width':Wd,'layer':cur[2]},{'route_type':'via','x':p[0],'y':p[1],'from_layer':cur[2],'to_layer':l,'via_diameter':1.35,'via_hole_diameter':.3},{'route_type':'wire','x':p[0],'y':p[1],'width':Wd,'layer':l},{'route_type':'wire','x':Bq[0],'y':Bq[1],'width':Wd,'layer':l}]
  cur=(Bq[0],Bq[1],l)
 print('waypoints',pair,[(l,tuple(round(v,2)for v in p))for l,p in hops],flush=True)
 return out
# 4) coupled corridors from each escape via pair to the destination pins (arriving on top, perpendicular).
def normal(a,b):dx,dy=b[0]-a[0],b[1]-a[1];L=math.hypot(dx,dy);return(-dy/L,dx/L)
paths=[];report={}
for pr in ORDER:
 cfg=PAIRS[pr];Pn,Nn=pr+'_P',pr+'_N';pair='PAIR_'+pr;m,d=lead_dir(pr)
 tP,tN=pin(Pn,cfg['dest']),pin(Nn,cfg['dest']);e=((tP[0]+tN[0])/2,(tP[1]+tN[1])/2)
 ax=(tN[0]-tP[0],tN[1]-tP[1]);L=math.hypot(*ax);en=(-ax[1]/L,ax[0]/L)
 # Arrive perpendicular to the pin row, from outside the package (away from its pad centroid).
 cp=[v for k,v in c.ports.items()if k[0]==cfg['dest']];cx,cy=sum(v[0]for v in cp)/len(cp),sum(v[1]for v in cp)/len(cp)
 if(e[0]-cx)*en[0]+(e[1]-cy)*en[1]<0:en=(-en[0],-en[1])
 e1=(e[0]+en[0]*1.2,e[1]+en[1]*1.2)
 # Outer layers first; if the D-pad/PCIe walls leave no outer-only path, allow an inner stripline
 # section (recorded in the report) rather than moving any further foreign copper.
 # Corridor-only RF relief: the planner's extra same-layer RF keep-out is halved (0.30 -> 0.15 mm beyond real
 # clearance) for these USB 2.0 pairs; with the full margin the only paths loop north round the hub (>90 mm).
 # Both leads square to the escape via pair are tried (the destination-facing one can be walled in by the
 # hub's own via field); the shorter corridor wins.
 # The escape vias pass through every layer, so the corridor may leave them on bottom, inner1 or inner2 (a
 # field via for a layer change has no room next to the hub). Outer-only is preferred: inner starts carry a
 # 10 mm penalty in the comparison.
 BIG=dict(max_nodes=8_000_000,max_seconds=900,straight_vias=True);best=None;cands_=[]
 for dd_ in(d,(-d[0],-d[1])):
  s1=(m[0]+dd_[0]*START_LEAD,m[1]+dd_[1]*START_LEAD)
  objs=[{**o,'net':pair}if o['net']in(Pn,Nn)else o for o in c.objects]+gnd_margin([Point(m),Point(e)])
  objs=relieved(objs)
  objs=[{**o,'net':'PAIR_ESCAPE_KEEPOUT'}if str(o['id']).startswith(('escape-'+Pn,'escape-'+Nn))else o for o in objs]
  for L0,LS in(('bottom',['bottom','top']),('bottom',['top','inner1','inner2','bottom']),('inner1',['top','inner1','inner2','bottom']),('inner2',['top','inner1','inner2','bottom'])):
   inner=len(LS)>2
   if any(not k[3]for k in cands_)and inner:continue
   try:mid=corridor(objs,pair,(*s1,L0),(*e1,'top'),LS,4,width=2*W+GAP,bounds=(-22,-42,16,28),step=.1,**BIG)
   except RuntimeError as ex:print('lead',tuple(round(v,2)for v in dd_),L0,len(LS),'failed',str(ex)[-30:],flush=True);continue
   inner=any(q['route_type']=='wire'and q['layer']in('inner1','inner2')for q in mid)
   sc=plen(mid)+(10 if inner else 0)
   print('lead',tuple(round(v,2)for v in dd_),L0,len(LS),'corridor',round(plen(mid),1),'mm inner',inner,flush=True)
   cands_.append((sc,dd_,mid,inner,s1,L0))
 assert cands_,('no corridor',pr)
 # every corridor candidate (shortest first) is turned into P/N legs; the first with clean legs is kept
 esc0={n_:list(esc[n_])for n_ in(Pn,Nn)};chosen=False
 for sc,d,mid,inner,s1,L0 in sorted(cands_,key=lambda k:k[0]):
  esc[Pn],esc[Nn]=list(esc0[Pn]),list(esc0[Nn])
  for n_ in(Pn,Nn):
   if L0!='bottom':q_=(esc[n_][-2]['x'],esc[n_][-2]['y']);esc[n_]=esc[n_][:-2]+[via(q_,'top',L0),wire(q_,L0)]
  try:
    center=[wire(m,L0,2*W+GAP)]+mid+[wire(e,'top',2*W+GAP)]
    groups=[{'layer':L0,'coords':[]}];fields=[]
    for q in center:
     if q['route_type']=='via':fields.append(q);groups.append({'layer':q['to_layer'],'coords':[]})
     else:
      xy=(q['x'],q['y'])
      if not groups[-1]['coords']or math.dist(xy,groups[-1]['coords'][-1])>1e-9:groups[-1]['coords'].append(xy)
    groups=[g for g in groups if len(g['coords'])>=2]
    g0,g1=groups[0]['coords'],groups[-1]['coords'];n0=normal(g0[0],g0[1]);n1=normal(g1[-2],g1[-1])
    sP0=1 if(viaxy(Pn)[0]-m[0])*n0[0]+(viaxy(Pn)[1]-m[1])*n0[1]>0 else -1
    sP1=1 if(tP[0]-e[0])*n1[0]+(tP[1]-e[1])*n1[1]>0 else -1
    # P/N order at U10 and at the destination can disagree with any planar ribbon: then P (the leg on side sP0)
    # takes one 2-via hop to the other outer layer on a straight outer-layer run while N crosses over it.
    TW_H,TW_O=.9,.35
    # Field via axis: the averaged normal fails on sharp layer-change turns; sweep it and keep the first axis whose
    # via pair clears the other leg's last incoming and first outgoing segments.
    fcache={}
    def fieldfn(i,sp):
     if(i,sp)in fcache:return fcache[(i,sp)]
     cs,ns,f=groups[i]['coords'],groups[i+1]['coords'],fields[i];a=normal(*cs[-2:]);b=normal(*ns[:2]);F=(f['x'],f['y'])
     add=lambda p,v,k:(p[0]+v[0]*k,p[1]+v[1]*k);base=math.atan2(a[1]+b[1],a[0]+b[0]);pick=None
     for dth in[0]+[s_*k for k in range(5,90,5)for s_ in(1,-1)]:
      fn=(math.cos(base+math.radians(dth)),math.sin(base+math.radians(dth)));sides={}
      for sg in(sp,-sp):
       v=add(F,fn,sg*FIELD);sides[sg]=(v,[LineString([add(cs[-2],a,sg*OFF),add(cs[-1],a,sg*OFF),v]),LineString([v,add(ns[0],b,sg*OFF),add(ns[1],b,sg*OFF)])])
      ok=True
      for sg in(sp,-sp):
       v,_=sides[sg];_,segs=sides[-sg]
       if min(Point(v).distance(g)for g in segs)<.225+W/2+.13:ok=False
      if ok and sides[sp][1][0].distance(sides[-sp][1][0])<W+.125:ok=False
      if ok and sides[sp][1][1].distance(sides[-sp][1][1])<W+.125:ok=False
      if ok:pick=fn;break
     if pick is None:dd=(a[0]+b[0],a[1]+b[1]);LL=math.hypot(*dd);pick=(dd[0]/LL,dd[1]/LL)
     fcache[(i,sp)]=pick;return pick
    def build(tw):
     legs={}
     for net,sign in((Pn,sP0),(Nn,-sP0)):
      route=list(esc[net])
      for i,g in enumerate(groups):
       cs=g['coords']
       if tw and tw[0]==i:
        j,tc=tw[1],tw[2];A,Bp=cs[j],cs[j+1];L=math.dist(A,Bp);t=((Bp[0]-A[0])/L,(Bp[1]-A[1])/L);n=(-t[1],t[0])
        C=(A[0]+t[0]*tc,A[1]+t[1]*tc);pre=cs[:j+1]+[(C[0]-t[0]*(TW_H+.6),C[1]-t[1]*(TW_H+.6))];post=[(C[0]+t[0]*(TW_H+.6),C[1]+t[1]*(TW_H+.6))]+cs[j+1:]
        o1=LineString(pre).offset_curve(sign*OFF,join_style='mitre',mitre_limit=3);route+=[wire(q,g['layer'])for q in o1.coords]
        P0=lambda k,sg,oo:(C[0]+t[0]*k*TW_H+n[0]*sg*oo,C[1]+t[1]*k*TW_H+n[1]*sg*oo)
        a1,a2=P0(-1,sign,TW_O),P0(1,-sign,TW_O)
        if sign==sP0:
         other='bottom'if g['layer']=='top'else'top';route+=[wire(a1,g['layer']),via(a1,g['layer'],other),wire(a1,other),wire(a2,other),via(a2,other,g['layer']),wire(a2,g['layer'])]
        else:route+=[wire(a1,g['layer']),wire(a2,g['layer'])]
        o2=LineString(post).offset_curve(-sign*OFF,join_style='mitre',mitre_limit=3);route+=[wire(q,g['layer'])for q in o2.coords]
        sign=-sign
       else:
        off=LineString(cs).offset_curve(sign*OFF,join_style='mitre',mitre_limit=3);assert off.geom_type=='LineString'
        route+=[wire(q,g['layer'])for q in off.coords]
       if i<len(fields):
        f=fields[i];fn=fieldfn(i,sign if net==Pn else -sign)
        xy=(f['x']+fn[0]*sign*FIELD,f['y']+fn[1]*sign*FIELD);route+=[wire(xy,g['layer']),via(xy,g['layer'],groups[i+1]['layer']),wire(xy,groups[i+1]['layer'])]
      t_=pin(net,cfg['dest']);route+=[wire(t_[:2],'top')]
      legs[net]=route
     return legs
    def legcheck(legs,detail=False):
     tot=0;bads=[]
     for net,route in legs.items():
      mate=[{'id':'pair-mate','kind':'via'if q['route_type']=='via'else'wire','net':mm,'layers':{'top','inner1','inner2','bottom'}if q['route_type']=='via'else{q['layer']},'g':Point(q['x'],q['y']).buffer(.225)if q['route_type']=='via'else LineString([(q['x'],q['y']),(r['x'],r['y'])]).buffer(W/2)}for mm,rr in legs.items()if mm!=net for q,r in zip(rr,rr[1:])if(q['route_type']=='via')or(q['route_type']==r['route_type']=='wire'and q['layer']==r['layer'])]
      bb=check(route,net,relieved([o for o in c.objects if not str(o['id']).startswith('escape-'+net)])+mate);tot+=len(bb);bads+=bb
     return (tot,bads)if detail else tot
    twist=None
    if sP0!=sP1:
     cands=[]
     for i,g in enumerate(groups):
      if g['layer']not in('top','bottom'):continue
      for j,(A,Bp)in enumerate(zip(g['coords'],g['coords'][1:])):
       L=math.dist(A,Bp)
       for tc in np.arange(TW_H+.8,L-TW_H-.8+1e-9,.2):cands.append((i,j,float(tc)))
     base=legcheck(build(None),True);print('untwisted violations',base[0],base[1][:4],flush=True)
     bestc=None
     for tw in cands:
      r_=legcheck(build(tw),True)
      if r_[0]==0:twist=tw;break
      if bestc is None or r_[0]<bestc[0]:bestc=(r_[0],tw,r_[1][:6])
     if not twist:print('best twist',bestc,flush=True)
     assert twist,('pair would cross and no clean twist site',pr,len(cands))
    legs=build(twist)
  except AssertionError as ex:print('candidate',round(sc,1),'rejected',str(ex)[:100],flush=True);continue
  nv=legcheck(legs,True);print('candidate',round(sc,1),L0,'leg violations',nv[0],nv[1][:3],flush=True)
  if nv[0]==0:chosen=True;break
 assert chosen,('no clean corridor candidate',pr)
 for net,route in legs.items():
  mate=[{'id':'pair-mate','kind':'wire','net':mm,'layers':{q['layer']},'g':LineString([(q['x'],q['y']),(r['x'],r['y'])]).buffer(W/2)}for mm,rr in legs.items()if mm!=net for q,r in zip(rr,rr[1:])if q['route_type']==r['route_type']=='wire'and q['layer']==r['layer']and(q['x'],q['y'])!=(r['x'],r['y'])]
  bad=check(route,net,relieved([o for o in c.objects if not str(o['id']).startswith('escape-'+net)])+mate)
  report[net]={'length_mm':round(plen(route),4),'vias':sum(q['route_type']=='via'for q in route),'violations':bad[:10],'violation_count':len(bad)}
 for net,route in legs.items():
  c.objects=[o for o in c.objects if not str(o['id']).startswith('escape-'+net)];c.emit(route,net,'usb-'+net)
  src=next(k for k,v in c.port_nets.items()if net in v and k[0]=='U10');dst=next(k for k,v in c.port_nets.items()if net in v and k[0]==cfg['dest'])
  paths.append({'net':net,'source':list(src),'destination':list(dst),'connection':f'.U10 > .pin{src[1]}','width_mm':W,'route':route})
 report[pr]={'center_length_mm':round(plen(center),3),'P_minus_N_mm':round(report[Pn]['length_mm']-report[Nn]['length_mm'],4),'corridor_layer_changes':len(fields),'pn_twist':bool(twist),'inner_layer_section':inner,'corridor_layers':sorted({q['layer']for q in center if q['route_type']=='wire'})}
 print(pr,report[pr],flush=True)
 if os.environ.get('DUMP'):json.dump(paths,open(os.environ['DUMP'],'w'))
# Final: every re-laid track against the finished board.
for r in replacements:
 r0=r['route'];others=relax([o for o in c.objects if not str(o['id']).startswith('reroute-'+r['replaces_track'])],[(r0[0]['x'],r0[0]['y']),(r0[-1]['x'],r0[-1]['y'])]+[(r0[i]['x'],r0[i]['y'])for i in r['section']if i<len(r0)])
 # only the new copper is judged (kept ends are the baseline's); each wire at its own width (the HUB_3V3 anchor
 # stub is 0.2 mm), and the anchor's own via is the same copper.
 n_old=len(tracks[r['replaces_track']]['route']);i0,i1=r['section'];span=r0[i0:len(r0)-(n_old-1-i1)]
 others=[o for o in others if not str(o['id']).startswith('anchor-')]
 r['violations']=check(span,r['net'],others,W=0);report[r['replaces_track']]={'violation_count':len(r['violations']),'violations':r['violations'][:6]}
ok=all(v.get('violation_count',0)==0 for v in report.values())
out={'status':'UNAPPLIED_HUB_USB_PORTS_REQUIRE_NATIVE_AND_ALL_CHECKS','baseline_sha256':sha,'escapes':escape_report,'connections':sorted({p['connection']for p in paths}|{f'.{p["destination"][0]} > .pin{p["destination"][1]}'for p in paths}),'paths':paths if ok else[],'replacements':replacements if ok else[],'relay_attempt_failures':failures,'report':report,'incomplete':not ok,'pair_width_mm':W,'pair_gap_mm':GAP,'schematic_changed':False,'impedance_skew_accepted':False}
E.mkdir(parents=True,exist_ok=True);(E/'routing-plan.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps({k:v for k,v in report.items()},indent=1))
