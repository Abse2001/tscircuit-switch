"""PCIe x1 RX/TX pairs J2 (module) -> J30 (M.2), on top of remaining-nets-batch1.

P/N are swapped within each lane at J30 (pins 41<->43, 47<->49): the PCIe base spec requires every
receiver to support lane polarity inversion, and without the swap each pair must cross over.
Coupled pairs: 0.15 mm traces, 0.15 mm gap, >=0.37 mm edge spacing between the two pairs. One
centreline corridor per pair (paired_corridor_router) offset +/-0.15 mm; a corridor layer change
becomes two side-by-side 0.45/0.30 vias 0.90 mm apart. The pairs arrive at J2 on top (no via stub
there) and leave J30 through bottom-side escape vias.
Routing order: TX (inner pair) first with RX's outer lane reserved, then RX.
Two existing slow-signal traces are re-laid under their own trace ids, endpoints unchanged:
  CTRL_BTN_DPAD_LEFT_N   lifted under the J1 pads and given a bottom-side crossing south of J2;
  CTRL_BTN_LEFT_STICK_CLICK_N  inner1 tail no longer runs under the channel; via moved out of it.
Obstacle model as batch 1 (RF reference strips, 0.30 mm extra RF same-layer keep-out, ground-pad
margin away from endpoints, NPTH). Geometry only: impedance, intra-pair skew (about 1.5 mm P-N in
each lane, untuned), and the reference clock architecture remain open.
"""
from pathlib import Path
import json,hashlib,math,collections
from local_routing_context import Context
from local_copper_router import solve
from paired_corridor_router import solve as corridor
from shapely.geometry import LineString,Point
R=Path(__file__).resolve().parents[1];D=R/'dist/remaining-nets-batch1';E=R/'evidence/routing/pcie-pairs'
raw=(D/'circuit.json').read_bytes();sha=hashlib.sha256(raw).hexdigest();c=Context(D/'circuit.json',sha)
SWAP={41:43,43:41,47:49,49:47}
# Swapped J30 assignment; J2 side unchanged.
ends={}
for n in['PCIE_HOST_RX_P','PCIE_HOST_RX_N','PCIE_HOST_TX_P','PCIE_HOST_TX_N']:
 j2=[k for k,v in c.port_nets.items()if k[0]=='J2'and n in v];j30=[k for k,v in c.port_nets.items()if k[0]=='J30'and n in v];assert len(j2)==len(j30)==1
 ends[n]={'J2':j2[0],'J30':('J30',SWAP[j30[0][1]])}
newnet={('J30',p):n for n,e in ends.items()for p in[e['J30'][1]]}
for o in c.objects:
 if o['kind']=='pad':
  for k,n in newnet.items():
   if o['g'].distance(Point(c.ports[k][:2]))<1e-6 and o['net']in ends:o['net']=n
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
endpts=[Point(c.ports[e[k]][:2])for e in ends.values()for k in e]
for o in list(c.objects):
 if o['kind']=='pad'and o['net']=='GND'and min(o['g'].distance(p)for p in endpts)>2.5:c.objects.append({'id':'gnd-pad-margin','kind':'wire','net':'GND_PAD_POUR_RESERVATION','layers':set(o['layers']),'g':o['g'].buffer(GND_PAD_MARGIN-.12)})
W=.15;GAP=.15;OFF=(W+GAP)/2;FIELD=.45;EXIT=2.0
LEAD=.5
RX_LANE_Y=-14.6;RX_VIA_X=-57.0;RX_TOP_Y=-15.45
PAIR_SPACING=.25  # extra edge spacing between the RX and TX pairs (0.37 mm edge to edge in total)
def wire(q,l):return{'route_type':'wire','x':round(q[0],6),'y':round(q[1],6),'width':W,'layer':l}
def via(q,f,t):return{'route_type':'via','x':round(q[0],6),'y':round(q[1],6),'from_layer':f,'to_layer':t,'via_diameter':.45,'via_hole_diameter':.3}
def gapfor(o,l,w):return w/2+(.126 if o['kind']=='via'and l in['inner1','inner2']else .121 if o['kind']=='via'else .12001)
def check(route,net,objs,W=W):
 bad=[]
 for u,v in zip(route,route[1:]):
  if u['route_type']==v['route_type']=='wire'and u['layer']==v['layer']:
   g=LineString([(u['x'],u['y']),(v['x'],v['y'])])if(u['x'],u['y'])!=(v['x'],v['y'])else Point(u['x'],u['y'])
   for o in objs:
    if o['net']!=net and u['layer']in o['layers']and g.distance(o['g'])<gapfor(o,u['layer'],W)-1e-9:bad.append((u['layer'],o['id'],o['net']));break
 for q in route:
  if q['route_type']=='via':
   p=Point(q['x'],q['y'])
   for o in objs:
    if o['kind']=='pad':need=.22501 if o['net']==net else .37501
    elif o['kind']=='via':need=.376
    elif o['net']==net:continue
    else:need=.35001 if{'inner1','inner2'}&o['layers']else .34501
    if p.distance(o['g'])<need-1e-9:bad.append(('via',o['id'],o['net']));break
 return bad
plen=lambda r:sum(math.dist((u['x'],u['y']),(v['x'],v['y']))for u,v in zip(r,r[1:])if u['route_type']==v['route_type']=='wire'and u['layer']==v['layer'])
# 0) Local lift of CTRL_BTN_DPAD_LEFT_N under the J1 pads: its 45-degree drop to y=-13.83 at x=-57.8
# left a single pair corridor between it and the CTRL_BTN_LEFT_STICK_CLICK_N via at (-56.9,-15.15).
# Same trace id and endpoints; it now drops at x=-55..-53.9 instead.
DPAD='saved_phase_null_3_16';replacements=[]
t0=next(t for t in c.j if t['type']=='pcb_trace'and t['pcb_trace_id']==DPAD);r0=t0['route']
assert c.trace_nets[DPAD]=='CTRL_BTN_DPAD_LEFT_N'and[(round(q['x'],2),round(q['y'],2))for q in r0[2:4]]==[(-59.94,-11.69),(-57.8,-13.83)],'unexpected DPAD baseline'
dw=r0[2]['width'];lift=[dict(r0[2],x=-58.89,y=-12.74),dict(r0[2],x=-55.0,y=-12.74),dict(r0[2],x=-53.91,y=-13.83)]
# ...and let it cross under the pairs' path south of J2 on the bottom (x=-21.0..-17.5, between PD_SDA and
# PD_ATTACH_N) instead of only east of its top-run end at x=-15.05, where a single pair fits between its vias.
yd=r0[3]['y'];vv=lambda x,f,t:{'route_type':'via','x':x,'y':yd,'from_layer':f,'to_layer':t,'via_diameter':.45,'via_hole_diameter':.3}
cross=[dict(r0[4],x=-21.0),vv(-21.0,'top','bottom'),dict(r0[4],x=-21.0,layer='bottom'),dict(r0[4],x=-17.5,layer='bottom'),vv(-17.5,'bottom','top'),dict(r0[4],x=-17.5)]
nr=[dict(q)for q in r0[:3]]+lift+cross+[dict(q)for q in r0[4:]]
c.objects=[o for o in c.objects if not str(o['id']).startswith(DPAD+':')]
bad=check(nr,'CTRL_BTN_DPAD_LEFT_N',c.objects,W=dw);assert not bad,('DPAD lift',bad)
c.emit(nr,'CTRL_BTN_DPAD_LEFT_N','reroute-'+DPAD)
replacements.append({'replaces_track':DPAD,'net':'CTRL_BTN_DPAD_LEFT_N','width_mm':dw,'route':nr,'length_mm':round(plen(nr),6),'old_length_mm':round(plen(r0),6),'vias':sum(q['route_type']=='via'for q in nr)})
# CTRL_BTN_LEFT_STICK_CLICK_N ran 13 mm on inner1 at y=-15.16 directly under the D-pad channel and dropped
# to the bottom at (-56.89,-15.16), inside it. Re-lay its tail (inner1 corner -> bottom diagonal) so the
# inner1 run crosses the channel once and the via lands outside it. Same trace id, same end points.
STICK='saved_phase_null_69_0';ts=next(t for t in c.j if t['type']=='pcb_trace'and t['pcb_trace_id']==STICK);rs=ts['route'];sn=c.trace_nets[STICK]
assert sn=='CTRL_BTN_LEFT_STICK_CLICK_N'
i0=next(i for i,q in enumerate(rs)if q['route_type']=='wire'and q['layer']=='inner1'and(round(q['x'],2),round(q['y'],2))==(-30.53,-28.16))
i1=next(i for i,q in enumerate(rs)if q['route_type']=='wire'and q['layer']=='bottom'and(round(q['x'],2),round(q['y'],2))==(-73.0,.94))
c.objects=[o for o in c.objects if not str(o['id']).startswith(STICK+':')]
c.emit(rs[:i0+1],sn,'keep-'+STICK+'-a');c.emit(rs[i1:],sn,'keep-'+STICK+'-b')
from shapely.geometry import box
band={'id':'pcie-channel','kind':'wire','net':'PCIE_CHANNEL_RESERVATION','layers':{'top'},'g':box(-75,-16.4,-14,-12.5)}
mid=solve(c.objects+[band],sn,(rs[i0]['x'],rs[i0]['y'],'inner1'),(rs[i1]['x'],rs[i1]['y'],'bottom'),['inner1','bottom'],1,width=rs[i0]['width'],bounds=(-80,-32,-25,5),step=.1)
# Octilinear cleanup (as in plan_aon_short_trunk): a same-layer span >5 mm off a 45-degree multiple becomes a
# straight run plus a 45-degree jog, accepted only at the router's own clearance.
sw_=rs[i0]['width'];sobs=[o for o in c.objects if o['net']!=sn]
def s_clear(a,b,l):
 g=LineString([a,b]);return all(g.distance(o['g'])>=sw_/2+(.126 if o['kind']=='via'and l in['inner1','inner2']else .121 if o['kind']=='via'else .12001)for o in sobs if l in o['layers']and g.distance(o['g'])<1)
def s_off(u,v):ang=math.degrees(math.atan2(v['y']-u['y'],v['x']-u['x']))%45;return min(ang,45-ang)>4 and math.dist((u['x'],u['y']),(v['x'],v['y']))>5
changed=True
while changed:
 changed=False
 for i,(u,v)in enumerate(zip(mid,mid[1:])):
  if u['route_type']==v['route_type']=='wire'and u['layer']==v['layer']and s_off(u,v):
   dx,dy=v['x']-u['x'],v['y']-u['y'];d=min(abs(dx),abs(dy));sx,sy=math.copysign(1,dx),math.copysign(1,dy)
   S=(dx-sx*d,0.)if abs(dx)>abs(dy)else(0.,dy-sy*d);Dg=(sx*d,sy*d)
   for t in(0,1,.5,.25,.75,.1,.9,.4,.6,.2,.8,.3,.7):
    k1=(round(u['x']+S[0]*t,6),round(u['y']+S[1]*t,6));k2=(round(k1[0]+Dg[0],6),round(k1[1]+Dg[1],6));pts=[(u['x'],u['y']),k1,k2,(v['x'],v['y'])]
    pts=[q for j,q in enumerate(pts)if j==0 or math.dist(q,pts[j-1])>1e-6]
    if all(s_clear(a,b,u['layer'])for a,b in zip(pts,pts[1:])):
     mid[i+1:i+1]=[{'route_type':'wire','x':q[0],'y':q[1],'width':sw_,'layer':u['layer']}for q in pts[1:-1]];changed=True;break
   if changed:break
assert not any(s_off(u,v)for u,v in zip(mid,mid[1:])if u['route_type']==v['route_type']=='wire'and u['layer']==v['layer']),'stick reroute off-angle'
sr=[dict(q)for q in rs[:i0]]+mid+[dict(q)for q in rs[i1+1:]]
c.objects=[o for o in c.objects if not str(o['id']).startswith('keep-'+STICK)]
bad=check(sr,sn,c.objects,W=rs[i0]['width']);assert not bad,('stick reroute',bad)
c.emit(sr,sn,'reroute-'+STICK)
replacements.append({'replaces_track':STICK,'net':sn,'width_mm':rs[i0]['width'],'route':sr,'length_mm':round(plen(sr),6),'old_length_mm':round(plen(rs),6),'vias':sum(q['route_type']=='via'for q in sr)})
# 1) escapes for all eight pins first, so one pair cannot seal the other in.
esc={}
for comp in['J2','J30']:
 for n in['PCIE_HOST_RX_P','PCIE_HOST_RX_N','PCIE_HOST_TX_P','PCIE_HOST_TX_N']:
  a=c.ports[ends[n][comp]];r=solve(c.objects,n,a,(a[0],a[1],'bottom'),['top','bottom'],1,width=W,bounds=(a[0]-3,a[1]-3,a[0]+3,a[1]+3),step=.05,goal_is_plane=True)
  c.emit(r,n,f'escape-{n}-{comp}');esc[(n,comp)]=r
viaxy=lambda n,comp:next((q['x'],q['y'])for q in esc[(n,comp)]if q['route_type']=='via')
def route_lane(lane,attempt):
 global paths,report
 maxv,bounds=attempt
 P,N=f'PCIE_HOST_{lane}_P',f'PCIE_HOST_{lane}_N';pair='PAIR_'+lane
 saved=c.objects;c.objects=[{**o,'net':pair}if o['net']in(P,N)else o for o in c.objects]
 s=[(a+b)/2 for a,b in zip(viaxy(P,'J2'),viaxy(N,'J2'))];e=[(a+b)/2 for a,b in zip(viaxy(P,'J30'),viaxy(N,'J30'))]
 objs=[{**o,'g':o['g'].buffer(PAIR_SPACING)}if str(o['id']).startswith('pcie-')else o for o in c.objects]
 # Leave each via pair perpendicular to its axis (J2 vias stack north-south: leave east; J30 vias sit in a
 # row: leave south) with a fixed lead-in, so P/N sides are unambiguous.
 s1=(s[0]+LEAD,s[1]);e1=(e[0],e[1]-LEAD)
 mid=corridor(objs,pair,(*s1,'top'),(*e1,'bottom'),['bottom','top'],maxv,width=2*W+GAP,bounds=bounds,step=.1)
 center=[{'route_type':'wire','x':s[0],'y':s[1],'width':2*W+GAP,'layer':'top'}]+mid+[{'route_type':'wire','x':e[0],'y':e[1],'width':2*W+GAP,'layer':'bottom'}]
 c.objects=saved
 groups=[{'layer':'top','coords':[]}];fields=[]
 for q in center:
  if q['route_type']=='via':fields.append(q);groups.append({'layer':q['to_layer'],'coords':[]})
  else:
   xy=(q['x'],q['y'])
   if not groups[-1]['coords']or math.dist(xy,groups[-1]['coords'][-1])>1e-9:groups[-1]['coords'].append(xy)
 groups=[g for g in groups if len(g['coords'])>=2]or groups
 def normal(a,b):dx,dy=b[0]-a[0],b[1]-a[1];L=math.hypot(dx,dy);return(-dy/L,dx/L)
 # side of P at each end relative to the corridor's left normal; must agree (polarity swap makes it so)
 g0,g1=groups[0]['coords'],groups[-1]['coords'];n0=normal(g0[0],g0[1]);n1=normal(g1[-2],g1[-1])
 sideP0=1 if (viaxy(P,'J2')[0]-s[0])*n0[0]+(viaxy(P,'J2')[1]-s[1])*n0[1]>0 else -1
 sideP1=1 if (viaxy(P,'J30')[0]-e[0])*n1[0]+(viaxy(P,'J30')[1]-e[1])*n1[1]>0 else -1
 assert sideP0==sideP1,('pair would cross',lane,sideP0,sideP1)
 legs={}
 for net,sign in((P,sideP0),(N,-sideP0)):
  e0=esc[(net,'J2')];route=[dict(q)for q in e0[:next(i for i,q in enumerate(e0)if q['route_type']=='via')]]  # top-layer stub only: the pair arrives on top
  for i,g in enumerate(groups):
   off=LineString(g['coords']).offset_curve(sign*OFF,join_style='mitre',mitre_limit=3);assert off.geom_type=='LineString'
   pts=list(off.coords)
   route+= [wire(p,g['layer'])for p in pts]
   if i<len(fields):
    f=fields[i];a=normal(*g['coords'][-2:]);b=normal(*groups[i+1]['coords'][:2]);d=(a[0]+b[0],a[1]+b[1]);L=math.hypot(*d);fn=(d[0]/L,d[1]/L)
    xy=(f['x']+fn[0]*sign*FIELD,f['y']+fn[1]*sign*FIELD);route+=[wire(xy,g['layer']),via(xy,g['layer'],groups[i+1]['layer']),wire(xy,groups[i+1]['layer'])]
  tail=[dict(q)for q in reversed(esc[(net,'J30')])]
  for q in tail:
   if q['route_type']=='via':q['from_layer'],q['to_layer']=q['to_layer'],q['from_layer']
  route+=tail
  for q in route:
   if q['route_type']=='wire':q['width']=W
  legs[net]=route
 for net,route in legs.items():
  objs=[o for o in c.objects if o['net']!='GND_PAD_POUR_RESERVATION'or min(o['g'].distance(p)for p in endpts)>2.5]
  other=[o for o in objs if not str(o['id']).startswith(('escape-'+P,'escape-'+N))]
  bad=check(route,net,other+[{'id':'pair-mate','kind':'wire','net':m,'layers':{q['layer']},'g':LineString([(q['x'],q['y']),(r['x'],r['y'])]).buffer(W/2)}for m,rr in legs.items()if m!=net for q,r in zip(rr,rr[1:])if q['route_type']==r['route_type']=='wire'and q['layer']==r['layer']and(q['x'],q['y'])!=(r['x'],r['y'])])
  report[net]={'length_mm':round(plen(route),4),'vias':sum(q['route_type']=='via'for q in route),'violations':bad[:10],'violation_count':len(bad)}
 for net,route in legs.items():
  c.objects=[o for o in c.objects if not str(o['id']).startswith('escape-'+net)];c.emit(route,net,'pcie-'+net)
  e2=ends[net];paths.append({'net':net,'source':list(e2['J2']),'destination':list(e2['J30']),'connection':f'.J2 > .pin{e2["J2"][1]}','width_mm':W,'route':route})
 report[lane]={'center_length_mm':round(plen(center),3),'P_minus_N_mm':round(report[P]['length_mm']-report[N]['length_mm'],4),'corridor_layer_changes':len(fields)}
base_objects=list(c.objects);best=None
for lanes in(['TX','RX'],):
 for attempt in[(2,(-80,-30,-12,15)),(4,(-90,-35,-8,20))]:
  c.objects=list(base_objects);paths=[];report={};failed=None
  try:
   for i,lane in enumerate(lanes):
    if i==0:
     # TX is the inner pair of the two (west at J2, north along the D-pad channel, east at J30) and is
     # routed first, so its shortest path takes the inner lane. RX's escape vias sit outside TX's at
     # both connectors; keep RX's way out (around TX) free while TX is routed.
     assert lanes==['TX','RX']
     m2=[(a+b)/2 for a,b in zip(viaxy('PCIE_HOST_RX_P','J2'),viaxy('PCIE_HOST_RX_N','J2'))]
     m30=[(a+b)/2 for a,b in zip(viaxy('PCIE_HOST_RX_P','J30'),viaxy('PCIE_HOST_RX_N','J30'))]
     # RX's outer lane: bottom from J30 at y=-14.6, layer change at x=-57 (where the lifted D-pad trace
     # leaves room for a staggered second via pair), top along y=-15.45; east of TX at J2.
     rx_lane=[('bottom',[m30,(m30[0],RX_LANE_Y),(RX_VIA_X,RX_LANE_Y)]),('top',[(RX_VIA_X,RX_LANE_Y),(-55.6,RX_LANE_Y),(-54.75,RX_TOP_Y),(-16,RX_TOP_Y)]),('top',[m2,(m2[0]+1.5,m2[1]),(m2[0]+1.5,m2[1]-3)])]
     for L,line in rx_lane:c.objects.append({'id':'exit-reservation','kind':'wire','net':'PAIR_EXIT_RESERVATION','layers':{L},'g':LineString(line).buffer(W+GAP/2+PAIR_SPACING)})
     c.objects.append({'id':'exit-reservation','kind':'wire','net':'PAIR_EXIT_RESERVATION','layers':{'top','inner1','inner2','bottom'},'g':Point(RX_VIA_X,RX_LANE_Y).buffer(FIELD+.225+PAIR_SPACING)})
    route_lane(lane,attempt)
    c.objects=[o for o in c.objects if o['id']!='exit-reservation']
  except(RuntimeError,AssertionError)as ex:failed=str(ex)
  if failed is None:best=(lanes,attempt);break
  print('attempt failed',lanes,attempt[0],failed[:80],flush=True)
 if best:break
assert best,'no PCIe pair plan'
print('lanes',best,flush=True)
ok=all(v.get('violation_count',0)==0 for v in report.values())
out={'status':'UNAPPLIED_PCIE_PAIRS_REQUIRE_NATIVE_AND_ALL_CHECKS','baseline_sha256':sha,'j30_polarity_swap':{'pins':[[41,43],[47,49]],'reason':'PCIe receivers must support lane polarity inversion; avoids a crossover in each pair'},'endpoints':{n:{k:list(v)for k,v in e.items()}for n,e in ends.items()},'connections':sorted({f'.{p["source"][0]} > .pin{p["source"][1]}'for p in paths}|{f'.{p["destination"][0]} > .pin{p["destination"][1]}'for p in paths}),'j30_port_swap':{'.J30 > .imported_pcb_port_80':'.J30 > .imported_pcb_port_82','.J30 > .imported_pcb_port_82':'.J30 > .imported_pcb_port_80','.J30 > .imported_pcb_port_86':'.J30 > .imported_pcb_port_88','.J30 > .imported_pcb_port_88':'.J30 > .imported_pcb_port_86'},'paths':paths if ok else[],'replacements':replacements if ok else[],'report':report,'incomplete':not ok,'pair_width_mm':W,'pair_gap_mm':GAP,'impedance_skew_refclk_accepted':False}
(E/'routing-plan.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(report,indent=1))
