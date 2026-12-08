"""Carrier display: ICN6211 DSI-to-RGB bridge (U230) and TPS65150 panel bias (U231) routing on carrier-display-parts.

Jobs, in order (each one a bounded A* search against every copper object placed so far, then an independent check):
  1. DSI1 (J2 module pins, top) -> U230 (bottom): 10 single-ended 0.15 mm lines, top/bottom, inner2 only if needed.
  2. RGB bus, sync and straps U230/R23xx -> J120 (bottom).
  3. Bias and bridge local nets (tree per net, pin to nearest connected pin).
  4. Pin-to-capacitor ties on GND/CTRL_3V3, then a via drop from every GND pad to the inner1 plane and every
     CTRL_3V3 pad to the inner2 plane (no via in pad: the drop is a stub plus a 0.30/0.45 via).
  5. SYS_5V feed of U232/C2309 from the nearest SYS_5V copper (phase 124).
Phases: CTRL_3V3 -> ctrl-3v3-final-escape (80), SYS_5V -> system-local-5v (124), LCD_VCOM -> relocated-display-vcom
(68), the rest -> aon-local-ground-restoration (127). Routes are cached in order (DISPLAY_CACHE) so a rerun replays
the jobs that already succeeded; every replayed route is checked again.
"""
from pathlib import Path
import json,hashlib,math,os,sys,time
sys.path.insert(0,str(Path(__file__).resolve().parent))
from local_routing_context import Context
from local_copper_router import solve as route1
from shapely.geometry import LineString,Point,Polygon,box
from shapely.ops import unary_union
import display_bridge_netlist as N
R=Path(__file__).resolve().parents[1];D=R/'dist/carrier-display-parts';E=R/'evidence/routing/carrier-display';RB=R/'dist/carrier-hdmi/circuit.json'
raw=(D/'circuit.json').read_bytes();sha=hashlib.sha256(raw).hexdigest();c=Context(D/'circuit.json',sha)
NEW=set(N.P)
# J120.7 carries the joined LCD_DVDD/CTRL_3V3 net: plan it (and C2307.1) as CTRL_3V3
for k,v in list(c.port_nets.items()):
 if 'LCD_DVDD' in v:
  c.port_nets[k]={'CTRL_3V3'}
  for o in c.objects:
   if o['kind']=='pad'and o['g'].distance(Point(c.ports[k][:2]))<1e-6:o['net']='CTRL_3V3'
rf={'USB_HOST_N','USB_HOST_P','HUB_UPSTREAM_N','HUB_UPSTREAM_P','CTRL_USB_N','CTRL_USB_P','CTRL_SWITCH_USB_N','CTRL_SWITCH_USB_P','AUDIO_USB_N','AUDIO_USB_P','USB_PORT3_N','USB_PORT3_P','USB_PORT2_N','USB_PORT2_P','USB_PORT7_N','USB_PORT7_P','AUDIO_XTI','AUDIO_XTO','HUB_XTAL1','HUB_XTAL2','CTRL_XIN','CTRL_XOUT','CTRL_XTAL_OUT'}
SLOW_HDMI=('HDMI_DDC_','HDMI_HPD','HDMI_CEC','HDMI_PORT_5V')
RF_EXTRA=.30
def reserve(route,net):
 for a,b in zip(route,route[1:]):
  if a['route_type']==b['route_type']=='wire'and a['layer']==b['layer']and a['layer']in['top','bottom']and(a['x'],a['y'])!=(b['x'],b['y']):
   L=LineString([(a['x'],a['y']),(b['x'],b['y'])]);w=max(a['width'],b['width'])/2
   c.objects.append({'id':'RF-reservation','kind':'wire','net':'GND_REFERENCE_RESERVATION','layers':{'inner1'if a['layer']=='top'else'inner2'},'g':L.buffer(w+.48)})
   c.objects.append({'id':'RF-same-layer-spacing','kind':'wire','net':'RF_SPACING_RESERVATION','layers':{a['layer']},'g':L.buffer(w+RF_EXTRA)})
for t in c.j:
 if t['type']!='pcb_trace':continue
 n=c.trace_nets[t['pcb_trace_id']]
 if not(n in rf or n.startswith(('MICROSD_','HDMI_','PCIE_','NVME_REFCLK','DSI_')))or n.startswith(SLOW_HDMI):continue
 reserve(t['route'],n)
for o in c.objects:
 if o['kind']=='via':o['g']=o['g'].buffer(.005)
for q in c.j:
 if q['type']=='pcb_hole':c.objects.append({'id':q['pcb_hole_id'],'kind':'wire','net':'NPTH_CLEARANCE_RESERVATION','layers':{'top','inner1','inner2','bottom'},'g':Point(q['x'],q['y']).buffer(q['hole_diameter']/2+.08)})
# HDMI_DDC_SDA (top, along the west face of the J2 column) blocks the DSI1 escapes: its tail is ripped here and re-laid
# after the DSI lines under the same trace id
OLD={t['pcb_trace_id']:t for t in c.j if t['type']=='pcb_trace'}
# PD_SDA (bottom, x -21.6 from y -15.1 to 9.8) closes the last bottom-layer exit of the J2 pocket (the PCIe lanes on
# top, their inner1 reference reservation and NVME_REFCLK_P on inner2 fence the other layers): its middle is re-laid too
RELAY={'saved_phase_null_66_0':((-25.3,-2.9,'bottom'),None),'saved_phase_null_52_1':((-21.6,-15.1,'bottom'),(-21.6,9.8,'bottom')),
 # POWER_BUTTON_N's inner2 diagonal (31.9,-12.4)->(5.9,-38.3) crosses U230's DSI vias and the RGB fan: re-laid last
 'saved_phase_null_34_2':((31.88,-12.36,'bottom'),(-10.13,-38.34,'top'))}
LATE_RELAY={'saved_phase_null_34_2'}
RELAY_BOUNDS={'saved_phase_null_66_0':((-32.,-18.,-12.,8.),.05),'saved_phase_null_52_1':((-32.,-20.,0.,14.),.1),'saved_phase_null_34_2':((-14.,-42.,60.,-8.),.1)}
relay_prefix={};relay_suffix={}
strip=lambda q:{k:v for k,v in q.items()if k not in('start_pcb_port_id','end_pcb_port_id','copper_pour_id','is_inside_copper_pour')}
for tid,(keep,tail) in RELAY.items():
 r=OLD[tid]['route'];at=lambda p_,first:[i for i,q in enumerate(r)if q['route_type']=='wire'and q['layer']==p_[2]and abs(q['x']-p_[0])<.06 and abs(q['y']-p_[1])<.06][0 if first else -1]
 i=at(keep,False);relay_prefix[tid]=[strip(q)for q in r[:i+1]]
 j=at(tail,True)if tail else None;relay_suffix[tid]=[strip(q)for q in r[j:]]if tail else[]
 c.objects=[o for o in c.objects if str(o['id']).split(':')[0]!=tid]
 net=c.trace_nets[tid]
ns={x['source_net_id']:x['name']for x in c.j if x['type']=='source_net'}
def pour_union(layer,net):
 gs=[]
 for x in c.j:
  if x['type']=='pcb_copper_pour'and x['layer']==layer and ns.get(x.get('source_net_id'))==net:
   b=x['brep_shape'];g=Polygon([(v['x'],v['y'])for v in b['outer_ring']['vertices']],[[(v['x'],v['y'])for v in r['vertices']]for r in b.get('inner_rings',[])])
   gs.append(g.buffer(0))
 return unary_union(gs)
PLANE={'GND':('inner1',pour_union('inner1','GND')),'CTRL_3V3':('inner2',pour_union('inner2','CTRL_3V3'))}
def wire(q,l,w):return{'route_type':'wire','x':round(q[0],6),'y':round(q[1],6),'width':w,'layer':l}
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
    else:need=.351   # 0.30 mm drill edge 0.20 mm from foreign track copper (JLCPCB), every layer
    if p.distance(o['g'])<need-1e-9:bad.append(('via',o['id'],o['net'],round(q['x'],2),round(q['y'],2)));break
 return bad
plen=lambda r:sum(math.dist((u['x'],u['y']),(v['x'],v['y']))for u,v in zip(r,r[1:])if u['route_type']==v['route_type']=='wire'and u['layer']==v['layer'])
def objs_of(route,net,tag):
 out=[]
 for q,r in zip(route,route[1:]+[None]):
  if q['route_type']=='via':out.append({'id':tag,'kind':'via','net':net,'layers':{'top','inner1','inner2','bottom'},'g':Point(q['x'],q['y']).buffer(.225)})
  elif r and r['route_type']=='wire'and q['layer']==r['layer']and(q['x'],q['y'])!=(r['x'],r['y']):out.append({'id':tag,'kind':'wire','net':net,'layers':{q['layer']},'g':LineString([(q['x'],q['y']),(r['x'],r['y'])]).buffer(q['width']/2)})
 return out
def net_of(k):v=c.port_nets[k];assert len(v)==1,(k,v);return next(iter(v))
def P(comp,pin):x,y,l=c.ports[(comp,pin)];return(x,y,l)
def conn(k):return f'.{k[0]} > .pin{k[1]}'
def phase_of(net):return{'CTRL_3V3':'ctrl-3v3-final-escape','SYS_5V':'system-local-5v','LCD_VCOM':'relocated-display-vcom'}.get(net,'aon-local-ground-restoration')
WIDTH={'LCD_BIAS_SW':.5,'LCD_BIAS_VIN':.5,'LCD_AVDD':.4,'SYS_5V':.4,'LCD_VGH':.3,'LCD_VGL':.3,'LCD_VGH_CPI':.3,'LCD_VGH_PUMP':.3,'LCD_VGL_PUMP':.3,'LCD_BIAS_DRVP':.3,'LCD_BIAS_DRVN':.3,'LCD_VCOM':.3,'GND':.3,'CTRL_3V3':.3,'LCD_BRIDGE_VCORE':.3}
def width(net):return WIDTH.get(net,.15)
# ---------------------------------------------------------------- jobs --------------------------------------------
ports_of={}
for k,v in c.port_nets.items():
 for n in v:ports_of.setdefault(n,[]).append(k)
# DSI1 routing order (two data lanes, see display_bridge_netlist.LANES)
DSI=['DSI1_D0_P','DSI1_D0_N','DSI1_CLK_N','DSI1_CLK_P','DSI1_D1_N','DSI1_D1_P']
def j2(net):return next(k for k in ports_of[net]if k[0]=='J2')
def newpin(net):return next(k for k in ports_of[net]if k[0]in NEW)
def jpad(net):return next(k for k in ports_of[net]if k[0]=='J120')
jobs=[]   # (kind, net, start_port, goal) goal: port key or None
# J120 ground pads drop to inner1 first: the strip between the comb stubs is the only via site for some of them, and
# a DSI inner2 leg passing under J120 would take it
for k in sorted(ports_of['GND']):
 if k[0]=='J120':jobs.append(('drop','GND',k,None))
for n in DSI:jobs.append(('sig',n,j2(n),newpin(n)))
for tid in RELAY:
 if tid not in LATE_RELAY:jobs.append(('relay',c.trace_nets[tid],tid,None))
# U230's exposed pad joins GND pins 13 (corner, no drop of its own: top-side pads and vias crowd its corner) and 8
# (fixed drop) straight across (no via in pad)
jobs.append(('tie','GND',('U230',49),('U230',13)));jobs.append(('tie','GND',('U230',49),('U230',8)))
# RGB fan-out, J120 west to east. With the bridge's red/blue swap (display_bridge_netlist) U230's ring, read
# counter-clockwise, is B7..B0 (west face, then the south face's west end), G7..G0, R7 (south face), R6..R0 (east
# face), DCLK: the order of J120's pads, so each line is laid just outside the one before and none crosses. The sync
# lines (J120's west end, U230's east face) and the straps (to resistors south of J120) leave the bottom layer.
lcd_all=sorted({n for k,v in c.port_nets.items()if k[0]=='J120'for n in v if n.startswith('LCD_')},key=lambda n:c.ports[jpad(n)][0])
FAN=[n for n in lcd_all if n[4]in'RGB'and n[5:].isdigit()]+['LCD_DCLK']
SYNC=['LCD_DE','LCD_VSYNC','LCD_HSYNC'];STRAP=['LCD_MODE','LCD_LR','LCD_UD','LCD_DITHB']
lcd=STRAP[:1]+FAN+SYNC+STRAP[1:]
assert set(lcd)<=set(lcd_all)and len(FAN)==25,FAN
for n in lcd:jobs.append(('sig',n,jpad(n),newpin(n)))
jobs.append(('vcore','LCD_BRIDGE_VCORE',('U230',40),('C2305',1)))
# multi-pin local nets: every pin joins the tree (start = the unconnected pin nearest the tree)
TREES=['LCD_BIAS_SW','LCD_BIAS_VIN','LCD_AVDD','LCD_VGH_CPI','LCD_VGH_PUMP','LCD_VGL_PUMP','LCD_BIAS_DRVP','LCD_BIAS_DRVN','LCD_VGL','LCD_VGH','LCD_VCOM','LCD_RESET_N',
 'LCD_BIAS_FB','LCD_BIAS_FBN','LCD_BIAS_FBP','LCD_BIAS_REF','LCD_VCOM_SET','LCD_BIAS_COMP','LCD_BIAS_DLY1','LCD_BIAS_DLY2','LCD_BIAS_ADJ','LCD_BIAS_FDLY',
 'LCD_BRIDGE_EN','LCD_BRIDGE_SCL','LCD_BRIDGE_SDA']
for n in TREES:jobs.append(('tree',n,None,None))
# plane nets: J120.7 (LCD_DVDD) to its capacitor, then a drop per pad. U230's power pins inside the fan-out have fixed
# drops (below); its decoupling capacitors drop to the planes beside it
TIES=[('J120',7,'C2307',1)]
for a,ap,b,bp in TIES:jobs.append(('tie',net_of((a,ap)),(a,ap),(b,bp)))
assert all(net_of((a,ap))==net_of((b,bp))for a,ap,b,bp in TIES)
tied={(b,bp)for a,ap,b,bp in TIES}
FIXED_DROP={('U230',3):[(-1,0)],('U230',8):[(-1,0)],('U230',12):[(-1,0),(-.7071,.7071)],('U230',35):[(1,0)],('U230',24):[(0,1),(.7071,.7071)]}
for net in('GND','CTRL_3V3'):
 for k in sorted(ports_of[net]):
  if(k[0]in NEW or k==('J120',7))and k not in tied and k not in FIXED_DROP and k not in(('U230',49),('U230',13)):jobs.append(('drop',net,k,None))
jobs.append(('sys',None,None,None))
for tid in LATE_RELAY:jobs.append(('relay',c.trace_nets[tid],tid,None))
# ---------------------------------------------------------------- run ---------------------------------------------
CACHE=Path(os.environ.get('DISPLAY_CACHE',str(E/'route-cache.json')))
cache=json.loads(CACHE.read_text())if CACHE.exists()else[]
def emit(route,net,tag):c.objects.extend(objs_of(route,net,tag))
paths=[];tree_done={};failures=[];replacements=[];SI=[0]   # SI: index of the next cached search
def expand(r,w):
 out=[]
 for q in r:
  if q['route_type']=='via':
   if not(out and out[-1]['route_type']=='wire'and out[-1]['layer']==q['from_layer']and(out[-1]['x'],out[-1]['y'])==(q['x'],q['y'])):out.append(wire((q['x'],q['y']),q['from_layer'],w))
   out+=[q,wire((q['x'],q['y']),q['to_layer'],w)]
  elif not(out and out[-1]['route_type']=='wire'and out[-1]['layer']==q['layer']and(out[-1]['x'],out[-1]['y'])==(q['x'],q['y'])and out[-2:-1]and out[-2]['route_type']=='via'):out.append(q)
 return out
for tid,pre in relay_prefix.items():emit(pre,c.trace_nets[tid],tid);emit(relay_suffix[tid],c.trace_nets[tid],tid+'-tail')
# DSI1 escapes are fixed, not searched: adjacent J2 pads (0.4 mm pitch) box each other in when each line picks its own
# exit. The inner2 HDMI lanes run west from J2 at 1.2 mm pitch, so through vias sit in the bands between them
# (y -7.0, -8.2, -9.4, -10.6). Each DSI pad (all in the west column): a top stub west, then a via, alternating
# x -25.5 / -26.4 in each band so no stub passes within 0.42 mm of another line's via.
SLOT={'DSI1_D0_N':(-25.5,-7.0),'DSI1_D0_P':(-25.5,-8.2),'DSI1_D1_N':(-26.4,-8.2),'DSI1_D1_P':(-25.5,-9.4),'DSI1_CLK_N':(-26.4,-9.4),
 'DSI1_CLK_P':(-25.5,-10.6)}
ESC={}
for n,v in SLOT.items():
 x,y,_=P(*j2(n));knee=(v[0]+.3,y)if v[0]>-26 else(v[0],y)
 ESC[n]=([(x,y),knee,v]if knee!=v else[(x,y),v],v)
esc_route={n:[wire(q,'top',.15)for q in pts]+[via(v,'top','bottom'),wire(v,'bottom',.15)]for n,(pts,v)in ESC.items()}
for n,r in esc_route.items():
 others=[o for m,rr in esc_route.items()if m!=n for o in objs_of(rr,m,'esc-'+m)]
 bad=check(r,n,c.objects+others);assert not bad,('DSI escape',n,bad[:3])
for n,r in esc_route.items():emit(r,n,'esc-'+n)
def rev(r):return[({**q,'from_layer':q['to_layer'],'to_layer':q['from_layer']}if q['route_type']=='via'else q)for q in r[::-1]]
def stub(pts,end,to='inner2',w=.15):return[wire(q,'bottom',w)for q in pts]+[via(end,'bottom',to),wire(end,to,w)]
fixed_paths=[]
# U230 power pins and VCORE sit between RGB pins: each gets a straight stub out of the face to a via (GND -> inner1,
# CTRL_3V3 -> inner2, VCORE -> inner2 and on to C2305), shortest that clears; the RGB lines then pass either side
def place_fixed(k,net,to,dirs):
 x,y,_=P(*k)
 for d in[round(.7+.05*i,2)for i in range(30)]:
  for ux,uy in dirs:
   e=(round(x+ux*d,3),round(y+uy*d,3));r=stub([(x,y),e],e,to,.2)
   if net in PLANE and not PLANE[net][1].covers(Point(e).buffer(.225)):continue
   if not check(r,net,c.objects):emit(r,net,'ufix-%s-%d'%k);return r
 raise AssertionError(('no fixed escape',k))
for k,dirs in FIXED_DROP.items():
 net=net_of(k);r=place_fixed(k,net,PLANE[net][0],dirs)
 fixed_paths.append({'net':net,'connection':conn(k),'width_mm':.2,'kind':'drop','phase':phase_of(net),'route':r})
vcore_stub=place_fixed(('U230',40),'LCD_BRIDGE_VCORE','inner2',[(0,-1)])
print('U230 fixed',{k:(r[-1]['x'],r[-1]['y'])for k,r in [*zip(FIXED_DROP,[p_['route']for p_ in fixed_paths]),(('U230',40),vcore_stub)]},flush=True)
paths.extend(fixed_paths)
# DSI face (north, 0.4 mm pitch): each pin gets a stub north to a via onto inner2, in two staggered rows between the pad
# ends and the CTRL_BTN_B_N inner1 line (y -18.2); positions found by a small backtracking search over clear candidates
stub_u={}
dsi_w2e=sorted(DSI,key=lambda n:P(*newpin(n))[0])
def fan(i):
 if i==len(dsi_w2e):return True
 n=dsi_w2e[i];x,y,_=P(*newpin(n))
 others=[o for m,rr in stub_u.items()for o in objs_of(rr,m,'ustub-'+m)]
 for vy in(round(y+.64,2),-18.62):
  for dx in sorted([round(.05*j,2)for j in range(-24,25)],key=abs):
   v=(round(x+dx,2),vy);knee=(x,round(max(y+.3,vy-abs(dx)),3))
   pts=[(x,y),knee,v]if abs(dx)>1e-9 else[(x,y),v];r=stub(pts,v)
   if check(r,n,c.objects+others):continue
   stub_u[n]=r
   if fan(i+1):return True
   del stub_u[n]
 return False
assert fan(0),'no clear DSI stub fan'
for n,r in stub_u.items():emit(r,n,'ustub-'+n)
print('U230 DSI stubs',{n:(r[-1]['x'],r[-1]['y'])for n,r in stub_u.items()},flush=True)
# J120 side: its pads are 1.8 mm long at 0.5 mm pitch; each line leaves from its pad's north end (a stub to the pad
# end, where the search starts). The fan keep-out columns below keep each line clear of the pad ends still to come.
# no copper runs under U230 between its pad ends and the exposed pad, except GND (the exposed-pad ties)
UC=P('U230',49)[:2]
c.objects.append({'id':'U230-body-keepout','kind':'wire','net':'GND','layers':{'bottom'},'g':box(UC[0]-2.45,UC[1]-2.45,UC[0]+2.45,UC[1]+2.45)})
def face_normal(k):
 x,y,_=P(*k);dx,dy=x-UC[0],y-UC[1];return(1 if dx>0 else -1,0)if abs(dx)>abs(dy)else(0,1 if dy>0 else -1)
# sync pins (east face, between R0 and DCLK): fixed stubs east to vias onto inner2, placed before the fan so DCLK passes
# outside them; the sync lines arrive off the bottom layer
stub_s={}
sync_n2s=sorted(SYNC,key=lambda n:-P(*newpin(n))[1])
def sfan(i):
 if i==len(sync_n2s):return True
 n=sync_n2s[i];x,y,_=P(*newpin(n))
 others=[o for m,rr in stub_s.items()for o in objs_of(rr,m,'sstub-'+m)]
 for vx in(round(x+.8,2),round(x+1.45,2)):
  for dy in sorted([round(.05*j,2)for j in range(0,13)],key=abs):   # never south of the pin: R0 enters just below DE
   v=(vx,round(y+dy,2));knee=(round(x+.5,3),y);r=stub([(x,y),knee,v],v)
   if check(r,n,c.objects+others):continue
   stub_s[n]=r
   if sfan(i+1):return True
   del stub_s[n]
 return False
assert sfan(0),'no clear sync stub fan'
for n,r in stub_s.items():emit(r,n,'sstub-'+n)
print('U230 sync stubs',{n:(r[-1]['x'],r[-1]['y'])for n,r in stub_s.items()},flush=True)
# J120's signal pads are left only from their north ends: a line leaving south runs under the housing and round the
# connector's end, outside every line still to come from the north. GND drops may go south (a short stub to a tented
# via under the housing): the strip carries the GND net so only they pass
c.objects.append({'id':'J120-south-keepout','kind':'wire','net':'GND','layers':{'bottom'},'g':box(-5.6,-31.0,19.6,-30.21)})
# the RGB bundle's envelope (J120's west end rising at the bundle's slope to U230's west face): lines searched before
# the fan (DSI) may cross it on inner2 but put no via in it. A pad-kind object on no layer: only via checks see it
FANZONE={'id':'fan-via-keepout','kind':'pad','net':'FAN_VIA_KEEPOUT','layers':set(),'g':Polygon([(-.2,-27.3),(19.6,-27.3),(23.6,-25.8),(23.6,-18.9),(12.8,-18.9)])}
# ... nor any bottom-layer copper from J120's pad ends up: the fan starts there
FANZONE_B={'id':'fan-bottom-keepout','kind':'wire','net':'FAN_KEEPOUT','layers':{'bottom'},'g':Polygon([(-.6,-28.45),(19.8,-28.45),(23.6,-25.8),(23.6,-18.9),(12.8,-18.9),(-.6,-27.0)])}
stub_j={}
for n in lcd:
 k=jpad(n);x,y,_=P(*k);stub_j[n]=[wire((x,y),'bottom',.15),wire((x,-28.35),'bottom',.15)]
for n,r in stub_j.items():
 others=[o for m,rr in stub_j.items()if m!=n for o in objs_of(rr,m,'jstub-'+m)]
 bad=check(r,n,c.objects+others);assert not bad,('J120 stub',n,bad[:3])
for n,r in stub_j.items():emit(r,n,'jstub-'+n)
def add(net,route,start,kind):
 bad=check(route,net,[o for o in c.objects if not(net in('GND','CTRL_3V3')and o['net']=='GND_REFERENCE_RESERVATION'and False)])
 assert not bad,(net,start,bad[:4])
 emit(route,net,f'display-{net}-{len(paths)}')
 paths.append({'net':net,'connection':conn(start),'width_mm':route[0]['width'],'kind':kind,'phase':phase_of(net),'route':route})
ALL=['top','inner1','inner2','bottom'];TB=['top','bottom'];TBI=['top','inner2','bottom']
def search(net,a,b,layers,maxvias,bounds,step,plane=None,secs=900,extra=(),w=None,tag=''):
 key=json.dumps([net+tag,[round(v,4)if isinstance(v,float)else v for v in a],b if b is None else[round(v,4)if isinstance(v,float)else v for v in b]])
 i=SI[0]
 if i<len(cache)and cache[i]['key']==key and not check(cache[i]['route'],net,c.objects):SI[0]+=1;return cache[i]['route']   # replayed only if still clear
 t=time.monotonic()
 if plane:r=route1(c.objects+list(extra),net,a,(a[0],a[1],plane[0]),layers,maxvias,width=w or width(net),bounds=bounds,step=step,goal_is_plane=True,plane_geometry=plane[1],max_nodes=3_000_000,max_seconds=secs,via_wire_gap=.351)
 else:r=route1(c.objects+list(extra),net,a,b,layers,maxvias,width=w or width(net),bounds=bounds,step=step,max_nodes=12_000_000,max_seconds=secs,via_wire_gap=.351)
 del cache[i:];cache.append({'key':key,'route':r});SI[0]+=1;CACHE.parent.mkdir(parents=True,exist_ok=True);CACHE.write_text(json.dumps(cache))
 return r
def around(*pts,m=4.):xs=[p[0]for p in pts];ys=[p[1]for p in pts];return(min(xs)-m,min(ys)-m,max(xs)+m,max(ys)+m)
BIG=(-34.,-40.,45.,15.)
STOP=os.environ.get('DISPLAY_STOP')
for job in jobs:
 kind,net,s,g=job
 if STOP and len(paths)>=int(STOP):break
 try:
  if kind=='sig':
   a,b=P(*s),P(*g)
   if net.startswith('DSI'):
    pre=esc_route[net];v=(pre[-1]['x'],pre[-1]['y'],'bottom');su=stub_u[net];e=(su[-1]['x'],su[-1]['y'],'inner2')
    try:r=search(net,v,e,['bottom','inner2','top'],3,BIG,.1,extra=[FANZONE,FANZONE_B],tag='+fzb')
    except RuntimeError as e_:print('retry',net,e_,flush=True);r=search(net,v,e,['bottom','inner2','top'],5,BIG,.1,extra=[FANZONE,FANZONE_B],tag='+fzb')
    add(net,pre+r[1:]+rev(su)[1:],s,'dsi');print('ok',len(paths),kind,net,s,flush=True);continue
   sj=stub_j[net];a=(sj[-1]['x'],sj[-1]['y'],'bottom')
   if net in SYNC:
    su=stub_s[net];b=(su[-1]['x'],su[-1]['y'],'inner2');tries=[(TBI,4,around(a,b,m=6),.1),(TBI,6,around(a,b,m=8),.05)]
   elif net in STRAP:tries=[(['bottom'],0,around(a,b,m=3),.05),(TBI,4,around(a,b,m=6),.05)]
   else:   # the box spans the whole bundle: the westmost lines climb to y -19.7 before turning to U230
    fb=lambda m:(min(a[0],b[0])-m,-31.,max(a[0],b[0])+m,-17.)
    tries=[(['bottom'],0,fb(3),.05),(TB,2,fb(5),.05),(TBI,4,fb(8),.05)]
   # all fan lines stack into one bundle east of J120, so a line must clear every pad end east of it by 0.36 mm per
   # pad still to come (the rising bundle's slope is ~0.72: 0.36 mm vertical keeps 0.29 mm between line centres, room
   # for the 0.05 mm search grid over the 0.27 mm minimum) (a temporary keep-out column over each, bottom layer only); without it a line runs east low
   # and seals the next tips
   ko=[]
   if net in FAN:
    i=FAN.index(net)
    for j in range(i+1,len(FAN)):
     xj=P(*jpad(FAN[j]))[0];ko.append({'id':'fan-keepout','kind':'wire','net':'FAN_KEEPOUT','layers':{'bottom'},'g':LineString([(xj,-28.4),(xj,-28.3+.36*(j-i)-.195)])})
     # and at U230 the same in front of every later pin: a block out of the face, 0.1 mm either side (wider closes
     # the gap beside the fixed drop vias), so a line arrives level with its own pin and cannot sweep across the pins still to be reached
     k=newpin(FAN[j]);x,y,_=P(*k);nx,ny=face_normal(k);e=.4+max(.05,.36*(j-i)-.195)
     ko.append({'id':'fan-keepout','kind':'wire','net':'FAN_KEEPOUT','layers':{'bottom'},'g':LineString([(x+nx*.4,y+ny*.4),(x+nx*e,y+ny*e)]).buffer(.1,cap_style=2)})
   for li,(layers,mv,bd,st)in enumerate(tries):
    try:r=search(net,a,b,layers,mv,bd,st,extra=ko+([FANZONE]if net in FAN else[]),tag='+ko36z'if ko else'');break
    except RuntimeError as e:
     print('retry',net,e,flush=True)
     if li==len(tries)-1:raise
   add(net,sj+r[1:]+(rev(stub_s[net])[1:]if net in SYNC else[]),s,'signal')
  elif kind=='relay':
   tid=s;pre=relay_prefix[tid];w=min(q['width']for q in OLD[tid]['route']if q.get('width'));a=(pre[-1]['x'],pre[-1]['y'],pre[-1]['layer']);e_=(relay_suffix[tid]or OLD[tid]['route'][-1:])[0];b=(e_['x'],e_['y'],e_['layer'])
   WIDTH[net]=w;bd,st=RELAY_BOUNDS[tid];r=search(net,a,b,['top','inner2','bottom'],4,bd,st)
   bad=check(r,net,c.objects);assert not bad,(net,bad[:4]);emit(r,net,'relay-'+tid)
   full=pre+expand(r,w)[1:]+(relay_suffix[tid][1:]if relay_suffix[tid]else[]);replacements.append({'replaces_track':tid,'net':net,'width_mm':w,'route':full,'old_length_mm':round(plen(OLD[tid]['route']),3),'length_mm':round(plen(full),3),'old_vias':sum(q['route_type']=='via'for q in OLD[tid]['route']),'vias':sum(q['route_type']=='via'for q in full)})
   print('relay',net,replacements[-1]['old_length_mm'],'->',replacements[-1]['length_mm'],flush=True);continue
  elif kind=='vcore':
   v=(vcore_stub[-1]['x'],vcore_stub[-1]['y'],'inner2');b=P(*g);r=search(net,v,b,['inner2','bottom'],1,around(v,b,m=3),.05)
   add(net,vcore_stub+r[1:],s,'power')
  elif kind=='tie':
   a,b=P(*s),P(*g);r=search(net,a,b,TB,2,around(a,b,m=3),.05);add(net,r,s,'power')
  elif kind=='tree':
   pins=sorted([k for k in ports_of[net]if k!=('J120',6)],key=lambda k:(k[0]not in('U231','U230'),k));done=[pins[0]];left=pins[1:]
   while left:
    k=min(left,key=lambda k:min(math.dist(c.ports[k][:2],c.ports[d][:2])for d in done));d=min(done,key=lambda d:math.dist(c.ports[k][:2],c.ports[d][:2]))
    a,b=P(*k),P(*d)
    try:r=search(net,a,b,TB if net!='LCD_VCOM'else TBI,2,around(a,b,m=4),.05)
    except RuntimeError:r=search(net,a,b,TBI,4,around(a,b,m=8),.05)
    add(net,r,k,'power'if width(net)>.15 else'signal');done.append(k);left.remove(k)
  elif kind=='drop':
   a=P(*s);pl=PLANE[net];layers=[a[2],pl[0]]
   jw=.2 if s[0]=='J120'else None   # J120 pads: 0.2 mm (pad width) between the comb stubs
   r=search(net,a,None,layers,1,around(a,m=2.5),.05,plane=pl,secs=120,w=jw,tag='w.2'if jw else'');add(net,r,s,'drop')
  elif kind=='sys':
   for k in[('U232',5),('C2309',1)]:
    a=P(*k);src=[q for q in ports_of['SYS_5V']if q[0]not in NEW]
    q=min(src,key=lambda q:math.dist(c.ports[q][:2],a[:2]))
    if k==('C2309',1):q=('U232',5)
    b=P(*q);r=search('SYS_5V',a,b,TB,2,around(a,b,m=4),.05);add('SYS_5V',r,k,'power')
  print('ok',len(paths),kind,net,s,flush=True)
 except(RuntimeError,AssertionError)as e:
  print('FAIL',kind,net,s,g,str(e)[:300],flush=True);failures.append({'job':[kind,net,list(s)if s else None,list(g)if g else None],'error':str(e)[:400]})
  if os.environ.get('DISPLAY_KEEP_GOING')!='1':break
report={}
for p_ in paths:report.setdefault(p_['net'],{'length_mm':0,'vias':0});report[p_['net']]['length_mm']=round(report[p_['net']]['length_mm']+plen(p_['route']),3);report[p_['net']]['vias']+=sum(q['route_type']=='via'for q in p_['route'])
GRP={'ctrl-3v3-final-escape':'ctrl','system-local-5v':'sys','aon-local-ground-restoration':'host','relocated-display-vcom':'vcom'}
groups={g:{'connections':sorted({p_['connection']for p_ in paths if GRP[p_['phase']]==g}),'paths':[p_ for p_ in paths if GRP[p_['phase']]==g]}for g in GRP.values()}
out={'status':'UNAPPLIED_CARRIER_DISPLAY_REQUIRES_NATIVE_AND_ALL_CHECKS','baseline_sha256':sha,'replay_baseline_sha256':hashlib.sha256(RB.read_bytes()).hexdigest(),
 'groups':groups,'replacements':replacements,'report':report,'failures':failures,'incomplete':bool(failures)or len(paths)==0 or bool(STOP),'jobs':len(jobs),'paths':len(paths)}
E.mkdir(parents=True,exist_ok=True);(E/('routing-plan.json'if not failures and not STOP else'routing-plan.partial.json')).write_text(json.dumps(out,indent=1)+'\n')
print('written',len(paths),'paths',len(failures),'failures',flush=True)
