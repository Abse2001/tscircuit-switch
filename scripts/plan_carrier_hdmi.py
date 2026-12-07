"""HDMI TMDS J2 (module, pins 70-90) -> U220/U221 ESD7104 flow-through -> J80, plus the J80/ESD ground vias, on top of
carrier-hdmi-parts (the carrier-refclk board with the ESD arrays, the 5 V switch U222 and C2220 placed and the J80
TMDS/CEC pins joined to the module nets).

Topology: the module pins run D2, D1, D0, CLK north to south on J2's east column; J80 runs them west to east. Leaving
J2 to the west and entering J80 from the south would mirror the bus, so the lanes drop through escape via pairs in
the J2 inter-column gap, run west and north on inner2 and reach a staggered row of via pairs under the ESD arrays
from the north (a pair turning off an eastbound bus to the south keeps D2 west and P west). Top legs run from each via
pair north through the ESD pads (pin 1 then pin 10) to J80, so the TVS diodes sit on the line with no stub.
Pairs: 0.15 mm traces, 0.15 mm gap, 1.2 mm lane pitch. Inter-pair skew: the module's lane lengths (D2 13.66 mm,
D0 9.05 mm, D1 2.73 mm shorter than CLK) are compensated with pair meanders in per-lane windows west of J2, so the
module + carrier totals match CLK. Geometry only: impedance and reference continuity are not qualified.
"""
from pathlib import Path
import json,hashlib,math,os,sys
from local_routing_context import Context
from local_copper_router import solve as route1
from shapely.geometry import LineString,Point
R=Path(__file__).resolve().parents[1];D=R/'dist/carrier-hdmi-parts';E=R/'evidence/routing/carrier-hdmi';RB=R/'dist/carrier-refclk/circuit.json'
raw=(D/'circuit.json').read_bytes();sha=hashlib.sha256(raw).hexdigest();c=Context(D/'circuit.json',sha)
PAIRS=['HDMI_D2','HDMI_D1','HDMI_D0','HDMI_CLK']
MODULE_SHORTER={'HDMI_D2':13.66,'HDMI_D1':2.73,'HDMI_D0':9.05,'HDMI_CLK':0.}
# J80 TMDS/CEC pads carry the joined net and the old port alias; plan on the module net
for k,v in c.port_nets.items():
 if k[0]=='J80'and len(v)==2:
  n=next(x for x in v if not x.startswith('HDMI_PORT_'));c.port_nets[k]={n}
  for o in c.objects:
   if o['kind']=='pad'and o['g'].distance(Point(c.ports[k][:2]))<1e-6:o['net']=n
rf={'USB_HOST_N','USB_HOST_P','HUB_UPSTREAM_N','HUB_UPSTREAM_P','CTRL_USB_N','CTRL_USB_P','CTRL_SWITCH_USB_N','CTRL_SWITCH_USB_P','AUDIO_USB_N','AUDIO_USB_P','USB_PORT3_N','USB_PORT3_P','USB_PORT2_N','USB_PORT2_P','USB_PORT7_N','USB_PORT7_P','AUDIO_XTI','AUDIO_XTO','HUB_XTAL1','HUB_XTAL2','CTRL_XIN','CTRL_XOUT','CTRL_XTAL_OUT'}
SLOW_HDMI=('HDMI_DDC_','HDMI_HPD','HDMI_CEC','HDMI_PORT_5V')
RF_EXTRA=.30
for t in c.j:
 if t['type']!='pcb_trace':continue
 n=c.trace_nets[t['pcb_trace_id']]
 if not(n in rf or n.startswith(('MICROSD_','HDMI_','PCIE_','NVME_REFCLK','DSI_')))or n.startswith(SLOW_HDMI):continue
 for a,b in zip(t['route'],t['route'][1:]):
  if a['route_type']==b['route_type']=='wire'and a['layer']==b['layer']and a['layer']in['top','bottom']:
   L=LineString([(a['x'],a['y']),(b['x'],b['y'])]);w=max(a['width'],b['width'])/2
   c.objects.append({'id':'RF-reservation','kind':'wire','net':'GND_REFERENCE_RESERVATION','layers':{'inner1'if a['layer']=='top'else'inner2'},'g':L.buffer(w+.48)})
   c.objects.append({'id':'RF-same-layer-spacing','kind':'wire','net':'RF_SPACING_RESERVATION','layers':{a['layer']},'g':L.buffer(w+RF_EXTRA)})
for o in c.objects:
 if o['kind']=='via':o['g']=o['g'].buffer(.005)
for q in c.j:
 if q['type']=='pcb_hole':c.objects.append({'id':q['pcb_hole_id'],'kind':'wire','net':'NPTH_CLEARANCE_RESERVATION','layers':{'top','inner1','inner2','bottom'},'g':Point(q['x'],q['y']).buffer(q['hole_diameter']/2+.08)})
# HDMI_DDC_SCL (inner2 diagonal through the J80 via field), HDMI_DDC_SDA (bottom diagonal over the ESD ground via) and
# HDMI_HPD (top run under J80 pin 18, which the 5 V feed needs; inner1 run over the lanes) are re-laid under their own
# trace ids
RIP={'saved_phase_null_65_0':'HDMI_DDC_SCL','saved_phase_null_66_0':'HDMI_DDC_SDA','saved_phase_null_67_0':'HDMI_HPD'}
c.objects=[o for o in c.objects if not str(o['id']).startswith(tuple(RIP))]
W=.15;GAP=.15;OFF=(W+GAP)/2
def wire(q,l,w=W):return{'route_type':'wire','x':round(q[0],6),'y':round(q[1],6),'width':w,'layer':l}
def via(q,f,t):return{'route_type':'via','x':round(q[0],6),'y':round(q[1],6),'from_layer':f,'to_layer':t,'via_diameter':.45,'via_hole_diameter':.3}
def gapfor(o,l,w):return w/2+(.126 if o['kind']=='via'and l in['inner1','inner2']else .121 if o['kind']=='via'else .12001)
def check(route,net,objs):
 bad=[]
 for u,v in zip(route,route[1:]):
  if u['route_type']==v['route_type']=='wire'and u['layer']==v['layer']:
   g=LineString([(u['x'],u['y']),(v['x'],v['y'])])if(u['x'],u['y'])!=(v['x'],v['y'])else Point(u['x'],u['y'])
   for o in objs:
    if o['net']!=net and u['layer']in o['layers']and g.distance(o['g'])<gapfor(o,u['layer'],max(u['width'],v['width']))-1e-9:bad.append((u['layer'],o['id'],o['net'],round(u['x'],2),round(u['y'],2),round(v['x'],2),round(v['y'],2)));break
 for q in route:
  if q['route_type']=='via':
   p=Point(q['x'],q['y'])
   for o in objs:
    if o['kind']=='pad':need=.22501 if o['net']==net else .37501
    elif o['kind']=='via':
     if o['net']==net and p.distance(o['g'].centroid)<1e-6:continue
     need=.376
    elif o['net']==net:continue
    else:need=.35001 if{'inner1','inner2'}&o['layers']else .34501
    if p.distance(o['g'])<need-1e-9:bad.append(('via',o['id'],o['net'],round(q['x'],2),round(q['y'],2)));break
 return bad
plen=lambda r:sum(math.dist((u['x'],u['y']),(v['x'],v['y']))for u,v in zip(r,r[1:])if u['route_type']==v['route_type']=='wire'and u['layer']==v['layer'])
def objs_of(route,net,tag):
 out=[]
 for q,r in zip(route,route[1:]+[None]):
  if q['route_type']=='via':out.append({'id':tag,'kind':'via','net':net,'layers':{'top','inner1','inner2','bottom'},'g':Point(q['x'],q['y']).buffer(.225)})
  elif r and r['route_type']=='wire'and q['layer']==r['layer']and(q['x'],q['y'])!=(r['x'],r['y']):out.append({'id':tag,'kind':'wire','net':net,'layers':{q['layer']},'g':LineString([(q['x'],q['y']),(r['x'],r['y'])]).buffer(q['width']/2)})
 return out
def chamfer(pts,r):
 """45-degree cut of size r at every interior corner of an axis/diagonal polyline."""
 out=[pts[0]]
 for a,b,cc in zip(pts,pts[1:],pts[2:]):
  u=(b[0]-a[0],b[1]-a[1]);v=(cc[0]-b[0],cc[1]-b[1]);lu,lv=math.hypot(*u),math.hypot(*v)
  if abs(u[0]*v[1]-u[1]*v[0])/(lu*lv)<1e-9:out.append(b);continue
  rr=min(r,lu/2.01,lv/2.01);out+=[(b[0]-u[0]/lu*rr,b[1]-u[1]/lu*rr),(b[0]+v[0]/lv*rr,b[1]+v[1]/lv*rr)]
 return out+[pts[-1]]
# ---------------------------------------------------------------- geometry ----------------------------------------
K=range(4);PITCH=1.2;PM=1.5;CH=.3;BEND=1.0
j2pin=lambda net:next(k for k,v in c.port_nets.items()if net in v and k[0]=='J2')
yP=[c.ports[j2pin(pr+'_P')][1]for pr in PAIRS];yc=[y-.1 for y in yP]
VJ={'P':(-22.45,.05),'N':(-23.35,-.4)}             # J2 escape vias relative to the P pad (x, dy); lane starts at -23.65
X80=[-14.,-12.5,-11.,-9.5]                          # J80 pair centres (shield pin between P and N)
L0=float(os.environ.get('HDMI_L0','26.5'));LE=[L0+PITCH*k for k in K]     # eastbound lane heights (D2 south)
VY=[y-1.4 for y in LE]                              # J80-side via rows (staggered)
COL=[float(v)for v in os.environ.get('HDMI_COLS','-28.45,-33.5,-38.55,-41.6').split(',')]   # northbound columns
# NE diagonals y-x=c: D2/D1 pass south-east of the module mounting hole (-23.5,24), D0/CLK north-west of it, and CLK
# stays clear of the CTRL_BTN_MINUS_N inner2 diagonal (y-x=54.85)
CD=json.loads(os.environ.get('HDMI_CD','[43.1,44.8,50.2,51.9]'))
WIN=json.loads(os.environ.get('HDMI_WIN','[[[-5.2,4.1],[9.8,13.4]],[[-6.2,10.0]],[[-7.4,10.4]],[]]'))   # meander windows (y)
DP=float(os.environ.get('HDMI_DP','0.74'))         # P via drop at J80: offsets the 270 deg of right turns (P inner)
AMAX=json.loads(os.environ.get('HDMI_AMAX','[3.0,1.9,1.9,0]'))
def chamfer(pts,r):
 out=[pts[0]]
 for a,b,cc in zip(pts,pts[1:],pts[2:]):
  u=(b[0]-a[0],b[1]-a[1]);v=(cc[0]-b[0],cc[1]-b[1]);lu,lv=math.hypot(*u),math.hypot(*v)
  if abs(u[0]*v[1]-u[1]*v[0])/(lu*lv)<1e-9:out.append(b);continue
  rr=min(r,lu/2.01,lv/2.01);out+=[(b[0]-u[0]/lu*rr,b[1]-u[1]/lu*rr),(b[0]+v[0]/lv*rr,b[1]+v[1]/lv*rr)]
 return out+[pts[-1]]
def center(k,A=0.):
 x=COL[k];yt=CD[k]+x;xe=LE[k]-CD[k]
 head=[(-23.65,yc[k]),(x,yc[k])];tail=[(x,yt),(xe,LE[k]),(X80[k],LE[k]),(X80[k],VY[k]+.35)]
 if A<=1e-9 or not WIN[k]:return chamfer(head+tail,BEND)
 out=chamfer(head+[(x,WIN[k][0][0])],BEND)[:-1]
 for y0,y1 in WIN[k]:
  n=int((y1-y0)/PM+1e-9);sq=[(x,y0)];s=1
  for i in range(n):sq+=[(x+s*A,y0+i*PM),(x+s*A,y0+(i+1)*PM)];s=-s
  out+=chamfer(sq+[(x,y0+n*PM)],CH)
 return out+chamfer([out[-1]]+tail,BEND)[1:]
def esd_pins(net):
 ks=sorted((k for k,v in c.port_nets.items()if net in v and k[0]in('U220','U221')),key=lambda k:c.ports[k][1]);assert len(ks)==2,(net,ks);return ks
def pair_routes(k,A=0.):
 pr=PAIRS[k];cl=center(k,A);out={}
 for net,sg in((pr+'_P',-1),(pr+'_N',1)):
  off=list(LineString(cl).offset_curve(sg*OFF,join_style='mitre',mitre_limit=3).coords)
  pad=c.ports[j2pin(net)][:2];vj=(VJ[net[-1]][0],yP[k]+VJ[net[-1]][1]);vx=(X80[k]+sg*.45,VY[k]-(DP if sg<0 else 0));X=X80[k]
  r=[wire(pad,'top'),wire(vj,'top'),via(vj,'top','inner2'),wire(vj,'inner2')]+[wire(q,'inner2')for q in off]
  r+=[wire(vx,'inner2'),via(vx,'inner2','top'),wire(vx,'top')]
  lo,hi=esd_pins(net)
  r+=[wire(q,'top')for q in[(X+sg*.45,31.2),(X+sg*.25,31.4),c.ports[lo][:2],c.ports[hi][:2],(X+sg*.25,33.75),(X+sg*.5,34.0),(X+sg*.5,c.ports[('J80',1)][1])]]
  out[net]=r
 return out
avg=lambda rs:sum(plen(r)for r in rs.values())/2
base={k:avg(pair_routes(k))for k in K}
target={k:base[3]+MODULE_SHORTER[PAIRS[k]]for k in K}
print('base lengths',{PAIRS[k]:round(base[k],3)for k in K},'targets',{PAIRS[k]:round(target[k],3)for k in K},flush=True)
amp={3:0.}
for k in(0,1,2):
 if target[k]<=base[k]+1e-6:amp[k]=0.;continue
 lo,hi=0.,AMAX[k]
 if avg(pair_routes(k,hi))<target[k]:print('window too short',PAIRS[k],avg(pair_routes(k,hi)),target[k]);amp[k]=hi;continue
 for _ in range(60):
  m=(lo+hi)/2
  if avg(pair_routes(k,m))<target[k]:lo=m
  else:hi=m
 amp[k]=hi
routes={};report={}
for k in K:routes.update(pair_routes(k,amp[k]))
allbad=[]
for net,r in routes.items():
 others=[o for m,rr in routes.items()if m!=net for o in objs_of(rr,m,'new-'+m)]
 bad=check(r,net,c.objects+others);allbad+=bad
 report[net]={'length_mm':round(plen(r),4),'vias':sum(q['route_type']=='via'for q in r),'violations':bad[:8],'violation_count':len(bad)}
for k in K:
 pr=PAIRS[k];report[pr]={'amplitude_mm':round(amp[k],4),'carrier_length_mm':round(avg({n:routes[n]for n in(pr+'_P',pr+'_N')}),3),'P_minus_N_mm':round(report[pr+'_P']['length_mm']-report[pr+'_N']['length_mm'],4),'module_shorter_than_CLK_mm':MODULE_SHORTER[pr]}
for k in K:
 pr=PAIRS[k];report[pr]['module_plus_carrier_minus_CLK_mm']=round(report[pr]['carrier_length_mm']-MODULE_SHORTER[pr]-report['HDMI_CLK']['carrier_length_mm'],4)
print(json.dumps({k:v for k,v in report.items()},indent=0)[:4000],flush=True)
if os.environ.get('HDMI_STOP')=='tmds':
 json.dump({'routes':routes},open(os.environ.get('HDMI_DUMP','/tmp/hdmi-tmds.json'),'w'));sys.exit(0)
assert not allbad,'TMDS violations'
def emit(route,net,tag):
 c.objects.extend(objs_of(route,net,tag))
 for u,v in zip(route,route[1:]):
  if u['route_type']==v['route_type']=='wire'and u['layer']==v['layer']and(u['x'],u['y'])!=(v['x'],v['y'])and net.startswith(tuple(PAIRS)):
   # keep the inner1 reference under the top legs and above the inner2 lanes free of new crossings
   c.objects.append({'id':'TMDS-reference','kind':'wire','net':'GND_REFERENCE_RESERVATION','layers':{'inner1'},'g':LineString([(u['x'],u['y']),(v['x'],v['y'])]).buffer(u['width']/2+.3)})
paths=[];JY=c.ports[('J80',1)][1]
def add(net,route,conn,w,kind='signal',phase='aon-local-ground-restoration'):
 bad=check(route,net,[o for o in c.objects if not(net=='GND'and o['net']=='GND_REFERENCE_RESERVATION')]);assert not bad,(net,conn,bad[:4]);emit(route,net,f'new-{net}-{len(paths)}')
 paths.append({'net':net,'connection':conn,'width_mm':w,'kind':kind,'phase':phase,'route':route})
for net,r in routes.items():   # already checked against the board and each other above
 # three tracks per leg so every pad is a track end (core's port check): J2 -> lower ESD pad -> upper ESD pad -> J80
 emit(r,net,f'new-{net}');lo,hi=esd_pins(net)
 at=lambda k:next(i for i,q in enumerate(r)if q['route_type']=='wire'and q['layer']=='top'and math.dist((q['x'],q['y']),c.ports[k][:2])<1e-6)
 i,j=at(lo),at(hi)
 for seg,conn in((r[:i+1],f'.J2 > .pin{j2pin(net)[1]}'),(r[i:j+1],f'.{lo[0]} > .pin{lo[1]}'),(r[j:],f'.{hi[0]} > .pin{hi[1]}')):
  paths.append({'net':net,'connection':conn,'width_mm':W,'kind':'tmds','phase':'aon-local-ground-restoration','route':seg})
# ground: a via beside each J80 shield pin (enclosed by its pair's legs) and one between the ESD ground pads
for i,X in enumerate(X80):
 pin=2+3*i;add('GND',[wire(c.ports[('J80',pin)][:2],'top',.2),wire((X,34.45),'top',.2),via((X,34.45),'top','bottom'),wire((X,34.45),'bottom',.2)],f'.J80 > .pin{pin}',.2,'ground')
for comp in('U220','U221'):
 x3,y3=c.ports[(comp,3)][:2];y8=c.ports[(comp,8)][1];m=(x3,31.9)   # below pin 3, between the two pairs' legs
 add('GND',[wire((x3,y3),'top',.25),wire(m,'top',.25),via(m,'top','bottom'),wire(m,'bottom',.25)],f'.{comp} > .pin3',.25,'ground')
 add('GND',[wire((x3,y8),'top',.25),wire((x3,y3),'top',.25)],f'.{comp} > .pin8',.25,'ground')
print('tmds + ground vias placed',flush=True)
# slow HDMI signals and the 5 V feed (local A* router, all copper above as obstacles)
old={t['pcb_trace_id']:t for t in c.j if t['type']=='pcb_trace'}
def wtrack(tid):return min(q['width']for q in old[tid]['route']if q.get('width'))
BIG=(-31.,-14.,20.,38.)
def r1(net,a,b,w,layers,maxvias,bounds=BIG,step=.1):
 return route1(c.objects,net,a,b,layers,maxvias,width=w,bounds=bounds,step=step,max_nodes=8_000_000,max_seconds=1200)
replacements=[]
JOBS=json.loads(os.environ.get('HDMI_JOBS','["CEC","SCL","SDA","HPD","5V","SYS"]'))
ALL=['top','inner1','inner2','bottom']
for job in JOBS:
 if job=='CEC':
  a=c.ports[('J80',13)];b=c.ports[j2pin('HDMI_CEC')];r=r1('HDMI_CEC',(*a[:2],'top'),(*b[:2],'top'),.1,ALL,4);add('HDMI_CEC',r,'.J80 > .pin13',.1)
 elif job in('SCL','SDA','HPD'):
  tid=next(t for t,n in RIP.items()if n.endswith(job));o=old[tid]['route'];w=wtrack(tid);net=RIP[tid]
  r=r1(net,(o[0]['x'],o[0]['y'],'top'),(o[-1]['x'],o[-1]['y'],'top'),w,ALL,4)
  bad=check(r,net,c.objects);assert not bad,(net,bad[:4]);emit(r,net,'relay-'+net)
  replacements.append({'replaces_track':tid,'net':net,'width_mm':w,'route':r,'old_length_mm':round(plen(o),3),'length_mm':round(plen(r),3)})
 elif job=='5V':
  a=c.ports[('J80',18)];b=c.ports[('U222',1)];r=r1('HDMI_PORT_5V',(*a[:2],'top'),(*b[:2],'top'),.3,ALL,2);add('HDMI_PORT_5V',r,'.J80 > .pin18',.3,'power')
 elif job=='SYS':
  p5,p4,cp=c.ports[('U222',5)],c.ports[('U222',4)],c.ports[('C2220',1)]
  # SYS_5V paths go into the replayed system-local-5v phase (124): core drops a net from every earlier phase plan once a
  # later phase selects one of its ports, so selecting U222's SYS_5V pins in the host phase would empty phase 124
  src=min((k for k,v in c.port_nets.items()if'SYS_5V'in v and k[0]not in('U222','C2220')),key=lambda k:math.dist(c.ports[k][:2],cp[:2]))
  print('SYS_5V source',src,c.ports[src],flush=True)
  r=r1('SYS_5V',(*cp[:2],'top'),(*c.ports[src][:2],'top'),.4,ALL,2,bounds=(6.,24.,26.,40.),step=.05)
  add('SYS_5V',[wire(p5[:2],'top',.4),wire(cp[:2],'top',.4)],'.U222 > .pin5',.4,'power','system-local-5v')
  add('SYS_5V',r,'.C2220 > .pin1',.4,'power','system-local-5v')
  add('SYS_5V',[wire(p5[:2],'top',.3),wire(p4[:2],'top',.3)],'.U222 > .pin5',.3,'power','system-local-5v')
 print('routed',job,flush=True)
for r in replacements:report[r['net']]={k:r[k]for k in('replaces_track','old_length_mm','length_mm')}
for p_ in paths:
 if p_['kind']in('signal','power'):report.setdefault(p_['net'],{})['length_mm']=round(report.get(p_['net'],{}).get('length_mm',0)+plen(p_['route']),3)
out={'status':'UNAPPLIED_CARRIER_HDMI_REQUIRES_NATIVE_AND_ALL_CHECKS','baseline_sha256':sha,'replay_baseline_sha256':hashlib.sha256(RB.read_bytes()).hexdigest(),
 'connections':sorted({p_['connection']for p_ in paths if p_['phase']=='aon-local-ground-restoration'}),
 'sys_connections':sorted({p_['connection']for p_ in paths if p_['phase']=='system-local-5v'}),'paths':[p_ for p_ in paths if p_['phase']=='aon-local-ground-restoration'],
 'sys_paths':[p_ for p_ in paths if p_['phase']=='system-local-5v'],'replacements':replacements,'report':report,
 'incomplete':set(JOBS)!={'CEC','SCL','SDA','HPD','5V','SYS'},'pair_width_mm':W,'pair_gap_mm':GAP,'lane_pitch_mm':PITCH,
 'module_lane_shorter_than_CLK_mm':MODULE_SHORTER,'schematic_changed':True,'impedance_skew_accepted':False}
E.mkdir(parents=True,exist_ok=True);(E/'routing-plan.json').write_text(json.dumps(out,indent=1)+'\n');print('written',len(paths),'paths',len(replacements),'replacements',flush=True)
