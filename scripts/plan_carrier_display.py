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
 'saved_phase_null_34_2':((31.88,-12.36,'bottom'),(-10.13,-38.34,'top')),
 # CTRL_RUN's inner1 hop (two vias at x 14.4, y -24.2/-25.0) sits inside the RGB bundle: its middle is re-laid round it
 'saved_phase_null_61_3':((14.47,-19.58,'top'),(14.1,-26.93,'top')),
 # ... and its west branch, whose inner1 hop under CTRL_BOOT_BUTTON is inside the bundle too
 'saved_phase_null_61_2':((9.9,-26.93,'top'),(1.8,-21.43,'top')),
 # CTRL_BTN_HOME_N's via (14.3,-31.0) and the old LCD_VCOM trace (y -31.37) box in J120's east pads from the south
 'saved_phase_null_4_2':((10.83,-30.96,'inner1'),(19.78,-36.49,'top')),'saved_phase_null_68_0':((-2.7,-30.15,'bottom'),(17.31,-30.29,'bottom'))}
LATE_RELAY={'saved_phase_null_34_2'}
RELAY_BOUNDS={'saved_phase_null_66_0':((-32.,-18.,-12.,8.),.05),'saved_phase_null_52_1':((-32.,-20.,0.,14.),.1),'saved_phase_null_34_2':((-14.,-42.,60.,-8.),.1),'saved_phase_null_61_3':((-14.,-42.,40.,-8.),.1),'saved_phase_null_61_2':((-14.,-42.,40.,-8.),.1),
 'saved_phase_null_4_2':((0.,-42.,40.,-20.),.1),'saved_phase_null_68_0':((-6.,-37.,22.,-29.),.05)}
RELAY_LAYERS={'saved_phase_null_4_2':['inner1','top','inner2','bottom']}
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
def gapfor(o,l,w):return w/2+(.1265 if o['kind']=='via'else .12001)   # track copper 0.351 from a via's centre (0.20 mm to its drill), every layer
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
DSI=['DSI1_D0_P','DSI1_D0_N','DSI1_CLK_N','DSI1_CLK_P','DSI1_D1_P','DSI1_D1_N']
def j2(net):return next(k for k in ports_of[net]if k[0]=='J2')
def newpin(net):return next(k for k in ports_of[net]if k[0]in NEW)
def jpad(net):return next(k for k in ports_of[net]if k[0]=='J120')
jobs=[]   # (kind, net, start_port, goal) goal: port key or None
# J120 ground pads drop to inner1 first: the strip between the comb stubs is the only via site for some of them, and
# a DSI inner2 leg passing under J120 would take it
for k in sorted(ports_of['GND']):
 if k[0]=='J120':jobs.append(('drop','GND',k,None))
# decoupling and pull-up drops next: each a short stub to a via beside its pad, before longer nets close round them
FIXED_DROP={('U230',3):[(0,1)],('U230',12):[(0,1),(.7071,.7071)],('U230',24):[(.7071,-.7071),(1,0)],('U230',13):[(.7071,.7071),(0,1)]}
tied=set()
for net in('GND','CTRL_3V3'):
 for k in sorted(ports_of[net]):
  if k[0]in NEW and k not in tied and k not in FIXED_DROP and k not in(('U230',49),('U230',8),('U230',35),('U231',25)):jobs.append(('drop',net,k,None))
# U230's enable and I2C nets leave the north face between its decoupling capacitors and pin 12's via: routed before
# the DSI lines, which would otherwise dive to inner2 right in front of them
BRIDGE_CTL=['LCD_BRIDGE_SDA','LCD_BRIDGE_EN','LCD_BRIDGE_SCL']   # middle pin (10) first
for n in BRIDGE_CTL:jobs.append(('tree',n,None,None))
for n in DSI:jobs.append(('sig',n,j2(n),newpin(n)))
for tid in RELAY:
 if tid not in LATE_RELAY:jobs.append(('relay',c.trace_nets[tid],tid,None))
# U230's exposed pad joins GND pins 8 (north face) and 35 (south face) straight across (no via in pad); pin 13 (the
# east face's north corner) has a fixed drop
jobs.append(('tie','GND',('U230',49),('U230',8)));jobs.append(('tie','GND',('U230',49),('U230',35)))
# U231's exposed pad likewise joins its GND pins 7 (south row) and 19 (north row): a 0.65 mm pitch leaves no via site
# between the pins
jobs.append(('tie','GND',('U231',25),('U231',7)));jobs.append(('tie','GND',('U231',25),('U231',19)))
# RGB fan-out: fixed geometry (below), not searched. With the bridge's red/blue swap (display_bridge_netlist) and U230
# at rotation 90, U230's ring read counter-clockwise is B7..B2 (north face, east to west), B1..R7 (west face, north to
# south), R6..R0, DE, VS, HS, DCLK (south face, west to east): J120's pad order, so no line crosses another. The sync
# lines and the straps leave the bottom layer through fixed vias at both ends (sync) or at J120 (straps).
lcd_all=sorted({n for k,v in c.port_nets.items()if k[0]=='J120'for n in v if n.startswith('LCD_')},key=lambda n:c.ports[jpad(n)][0])
FAN=[n for n in lcd_all if n[4]in'RGB'and n[5:].isdigit()]+['LCD_DCLK']
SYNC=['LCD_DE','LCD_VSYNC','LCD_HSYNC'];STRAP=['LCD_MODE','LCD_LR','LCD_UD','LCD_DITHB']
assert len(FAN)==25 and set(lcd_all)==set(FAN+SYNC+STRAP+['LCD_VGH','LCD_VGL','LCD_AVDD','LCD_RESET_N','LCD_VCOM','LCD_LED_A','LCD_LED_K']),lcd_all
lcd=['LCD_MODE','LCD_HSYNC','LCD_VSYNC','LCD_DE']+STRAP[1:]   # west end: MODE (west) first, then the sync lines east to west
# VCORE first: its inner2 run from the via west of U230 south to C2305 is the one way out of the bundle's middle; the
# sync lines and rails then pass south of it
jobs.append(('vcore','LCD_BRIDGE_VCORE',('U230',40),('C2305',1)))
for n in lcd:
 if n=='LCD_LR':jobs.append(('tree','LCD_RESET_N',None,None))   # its capacitor sits among the strap resistors
 jobs.append(('sig',n,jpad(n),newpin(n)))
# multi-pin local nets: every pin joins the tree (start = the unconnected pin nearest the tree)
# U231's small-signal nets first (short links from its 0.65 mm pitch pins to their nearby dividers and capacitors,
# which the wide rails otherwise close over), then the rails, which may change layer and neck to 0.3 mm; the panel
# rails VGL and VGH before the charge-pump drive nets (DRVN and DRVP pass either side of D231 and D232)
SMALL=['LCD_BIAS_REF','LCD_BIAS_FB','LCD_BIAS_DLY2','LCD_BIAS_DLY1','LCD_VCOM_SET','LCD_BIAS_FBP','LCD_BIAS_FBN','LCD_BIAS_COMP','LCD_BIAS_ADJ','LCD_BIAS_FDLY']
# AVDD last: its wide run west to J120 otherwise loops round the VCOM / VCOM_SET / CPI parts before they are joined
TREES=SMALL+['LCD_BIAS_SW','LCD_BIAS_VIN','LCD_VGL','LCD_VGH','LCD_VGH_CPI','LCD_VGH_PUMP','LCD_VGL_PUMP','LCD_BIAS_DRVP','LCD_BIAS_DRVN','LCD_VCOM','LCD_AVDD']
# the boost output (D230's cathode to U231's AVDD pin) first and short: a 0.3 mm bottom link (0.4 cannot pass between
# the pins), kept out of rip-up; the AVDD tree grows from it
PRELINK={'LCD_AVDD':[(('D230',1),('U231',9))]}
for n_,ls_ in PRELINK.items():
 for a_,b_ in ls_:jobs.append(('link',n_,a_,b_))
for n in TREES:jobs.append(('tree',n,None,None))
# plane nets: J120.7 (LCD_DVDD) to its capacitor, then a drop per pad. U230's power pins inside the fan-out have fixed
# drops (below); its decoupling capacitors drop to the planes beside it
TIES=[]
for a,ap,b,bp in TIES:jobs.append(('tie',net_of((a,ap)),(a,ap),(b,bp)))
assert all(net_of((a,ap))==net_of((b,bp))for a,ap,b,bp in TIES)
tied={(b,bp)for a,ap,b,bp in TIES}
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
# pin 3's via lands in the inner2 plane's clearance void round POWER_BUTTON_N's old inner2 diagonal, which is re-laid
# (LATE_RELAY) away from U230; the plane is poured again at build, and the build's connectivity check covers it
NOPLANE={('U230',3)}
def place_fixed(k,net,to,dirs,dmin=.7):
 x,y,_=P(*k)
 for d in[round(dmin+.05*i,2)for i in range(30)]:
  for ux,uy in dirs:
   e=(round(x+ux*d,3),round(y+uy*d,3));r=stub([(x,y),e],e,to,.2)
   if net in PLANE and k not in NOPLANE and not PLANE[net][1].covers(Point(e).buffer(.225)):continue
   if not check(r,net,c.objects):emit(r,net,'ufix-%s-%d'%k);return r
 e=(round(x+dirs[0][0]*.7,3),round(y+dirs[0][1]*.7,3));raise AssertionError(('no fixed escape',k,net in PLANE and PLANE[net][1].covers(Point(e).buffer(.225)),check(stub([(x,y),e],e,to,.2),net,c.objects)[:3]))
for k,dirs in FIXED_DROP.items():
 net=net_of(k);r=place_fixed(k,net,PLANE[net][0],dirs)
 fixed_paths.append({'net':net,'connection':conn(k),'width_mm':.2,'kind':'drop','phase':phase_of(net),'route':r})
vcore_stub=place_fixed(('U230',40),'LCD_BRIDGE_VCORE','inner2',[(-1,0)])
print('U230 fixed',{k:(r[-1]['x'],r[-1]['y'])for k,r in [*zip(FIXED_DROP,[p_['route']for p_ in fixed_paths]),(('U230',40),vcore_stub)]},flush=True)
paths.extend(fixed_paths)
# DSI face (east, 0.4 mm pitch): each pin gets a stub east to a via onto inner2, in two staggered columns; positions
# found by a small backtracking search over clear candidates
stub_u={}
dsi_w2e=sorted(DSI,key=lambda n:-P(*newpin(n))[1])
def fan(i):
 if i==len(dsi_w2e):return True
 n=dsi_w2e[i];x,y,_=P(*newpin(n))
 others=[o for m,rr in stub_u.items()for o in objs_of(rr,m,'ustub-'+m)]
 for vx in(round(x+.7,2),round(x+1.35,2)):
  for dy in sorted([round(.05*j,2)for j in range(-24,25)],key=abs):
   v=(vx,round(y+dy,2));knee=(round(max(x+.3,vx-abs(dy)),3),y)
   pts=[(x,y),knee,v]if abs(dy)>1e-9 else[(x,y),v];r=stub(pts,v)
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
# sync pins (south face, between R0 and DCLK): fixed stubs south to vias onto inner2, in the pocket between R0's and
# DCLK's columns (DE west, VS lower in the middle, HS east: each via 0.45 mm from the lines either side)
def bstub(pts,to='inner2',w=.15):return stub(pts,pts[-1],to,w)
stub_s={'LCD_DE':bstub([P('U230',28)[:2],(28.0,-26.1),(27.95,-26.55)]),'LCD_VSYNC':bstub([P('U230',27)[:2],(28.4,-27.0)]),
 'LCD_HSYNC':bstub([P('U230',26)[:2],(28.8,-26.1),(29.15,-26.55)])}
# J120's signal pads west of DCLK are left only from their north ends: a line leaving south runs under the housing
# and round the connector's end, outside every line still to come from the north. GND drops may go south (a short
# stub to a tented via under the housing): the strip carries the GND net so only they pass
# gap at J120.6: the old LCD_VCOM trace leaves south there
for x0_,x1_ in((-5.6,-2.95),(-1.95,-1.6),(0.13,13.0)):c.objects.append({'id':'J120-south-keepout','kind':'wire','net':'GND','layers':{'bottom'},'g':box(x0_,-31.0,x1_,-30.21)})
# J120.7 (panel logic supply, CTRL_3V3) drops straight south through the strip's gap to a via onto the inner2 plane;
# its capacitor C2307 drops to the planes on its own
j7=place_fixed(('J120',7),'CTRL_3V3','inner2',[(0,-1)],dmin=2.0)
paths.append({'net':'CTRL_3V3','connection':conn(('J120',7)),'width_mm':.2,'kind':'drop','phase':phase_of('CTRL_3V3'),'route':j7});print('J120.7 via',j7[-1]['x'],j7[-1]['y'],flush=True)
# the sync pads (between them) drop south to vias under the housing: north of them the crystal's top-side pads and the
# MCU's vias leave no via site, and a line climbing past them seals its neighbours
stub_js={'LCD_DE':bstub([P(*jpad('LCD_DE'))[:2],(-1.2,-30.3),(-1.15,-30.7)]),'LCD_VSYNC':bstub([P(*jpad('LCD_VSYNC'))[:2],(-0.7,-31.2)]),
 'LCD_HSYNC':bstub([P(*jpad('LCD_HSYNC'))[:2],(-0.2,-30.3),(-0.25,-30.7)])}
# J120's east pads (straps and panel rails) sit under the RGB bundle (DCLK, north; the top-side USB_PORT7_VBUS line
# and switch pads leave no via room there): each gets a fixed stub south to a via under the housing, in staggered
# rows (positions by a small backtracking search). The old LCD_VCOM trace and CTRL_BTN_HOME_N's via there are re-laid
# (RELAY) round them. J120.46 (VCOM) is already joined by the old trace.
EASTN=['LCD_LR','LCD_UD','LCD_VGH','LCD_VGL','LCD_AVDD','LCD_RESET_N','LCD_DITHB'];stub_e={}
def efan(i):
 if i==len(EASTN):return True
 n=EASTN[i];x,y,_=P(*jpad(n));w=.25 if width(n)>.15 else .15
 others=[o for m,rr in stub_e.items()for o in objs_of(rr,m,'estub-'+m)]
 for vy in(-30.65,-31.1,-31.55):
  for dx in(0,-.1,.1,-.2,.2):
   v=(round(x+dx,2),vy);pts=[(x,y),(x,-30.3),v]if dx else[(x,y),v];r=stub(pts,v,'inner2',w)
   if check(r,n,c.objects+others):continue
   stub_e[n]=r
   if efan(i+1):return True
   del stub_e[n]
 return False
assert efan(0),'no clear J120 east-pad via fan'
for n,r in stub_e.items():emit(r,n,'estub-'+n)
VIRT={jpad(n):(r[-1]['x'],r[-1]['y'],'inner2')for n,r in stub_e.items()}
print('J120 east vias',{n:(r[-1]['x'],r[-1]['y'])for n,r in stub_e.items()},flush=True)
# MODE and the sync lines (west end): a plain stub to the pad's north end, where the search starts (the crystal and
# the MCU's vias above them leave no fixed via site)
stub_j={n:[wire(P(*jpad(n))[:2],'bottom',.15),wire((P(*jpad(n))[0],-28.35),'bottom',.15)]for n in['LCD_MODE']}
# RGB bundle (fixed): each line leaves its J120 pad's north end at slope 0.73 (0.295 mm between neighbours at the
# 0.5 mm pad pitch; 0.75 would pass 0.38 mm from CTRL_CORE_1V1's via), turns east into its row (rows 0.30 mm apart, B7 at y -19.95: north of it are the LDO ground vias
# and CTRL_BTN_PLUS_N), and from x 19.6 each group bends at 45 degrees to its face: B7..B2 up to rows north of U230 and
# down columns into the north face; B1..R7 to the west face's pin heights; R6..DCLK down to rows south of U230 and up
# columns into the south face. A bend's start moves 0.124 mm (0.30 tan 22.5) per line so 45-degree runs keep
# 0.30 mm. The 3V3 via of pin 3 sits between B3's and B4's columns, the VCORE via of pin 40 between G2's and G1's
# rows, the sync vias between R0's and DCLK's columns: those lines step 0.05 mm aside there.
A0=B0=19.6;SL=.73
COLN=[27.15,26.8,26.4,26.05,25.15,24.8]
ROWW={'LCD_B1':-20.6,'LCD_B0':-21.0,'LCD_G7':-21.4,'LCD_G6':-21.8,'LCD_G5':-22.2,'LCD_G4':-22.6,'LCD_G3':-23.0,'LCD_G2':-23.35,
 'LCD_G1':-24.25,'LCD_G0':-24.6,'LCD_R7':-25.0}
COLS=[24.8,25.6,26.0,26.4,26.8,27.2,27.5,29.6]
def fan_route(i,n):
 x0=P(*jpad(n))[0];ym=round(-19.95-.3*i,3);xc=x0+(28.35+ym)/SL;pin=P(*newpin(n))[:2]
 pts=[P(*jpad(n))[:2],(x0,-28.35),(xc,ym)]
 def bend(dy):
  if dy>1e-9:a=A0+.124*i;return[(a,ym),(a+dy,ym+dy)]
  if dy<-1e-9:b=B0+.124*(24-i);return[(b,ym),(b-dy,ym+dy)]
  return[]
 if i<=5:yN=round(-17.6-.3*i,3);pts+=bend(yN-ym)+[(COLN[i],yN),(COLN[i],-19.5)]
 elif i<=16:pts+=bend(ROWW[n]-ym)+[(23.6,ROWW[n])]
 else:k=i-17;yS=round(-26.3-.3*k,3);pts+=bend(yS-ym)+[(COLS[k],yS),(COLS[k],-26.1)]
 pts.append(pin);out=[]
 for q in pts:
  q=(round(q[0],4),round(q[1],4))
  if not out or math.dist(out[-1],q)>1e-6:out.append(q)
 return[wire(q,'bottom',.15)for q in out]
fan_r={n:fan_route(i,n)for i,n in enumerate(FAN)}
FIXED={**{n:r for n,r in fan_r.items()},**{n+'@u':r for n,r in stub_s.items()},
 **{n+'@m':r for n,r in stub_j.items()},**{n+'@j':r for n,r in stub_js.items()}}
bad_any=[]
for key,r in FIXED.items():
 n=key.split('@')[0];others=[o for m,rr in FIXED.items()if m!=key and m.split('@')[0]!=n for o in objs_of(rr,m.split('@')[0],'fx-'+m)]
 bad=check(r,n,c.objects+others)
 if bad:bad_any.append((key,bad[:3]))
for b_ in bad_any:print('FIXED CLASH',*b_,flush=True)
assert not bad_any,'fixed fan geometry clashes'
for key,r in FIXED.items():emit(r,key.split('@')[0],'fx-'+key)
for n,r in fan_r.items():paths.append({'net':n,'connection':conn(jpad(n)),'width_mm':.15,'kind':'signal','phase':phase_of(n),'route':r})
for n,r in stub_e.items():paths.append({'net':n,'connection':conn(jpad(n)),'width_mm':r[0]['width'],'kind':'signal'if width(n)==.15 else'power','phase':phase_of(n),'route':r})
# DSI lines may not run on inner2 under the bundle (broadside coupling to the RGB lines, and they would wall in the
# sync and VCORE vias): they reach U230's east face round the bundle's north side
FAN_IN2={'id':'fan-inner2-keepout','kind':'wire','net':'FAN_KEEPOUT','layers':{'inner2'},
 'g':unary_union([LineString([(q['x'],q['y'])for q in r]).buffer(.45)for r in fan_r.values()])}
# ... nor just south of it (under J120, its strap/rail and sync vias and U230's sync and VCORE vias, which they would
# wall in): they may pass below y -34 and come up east of x 32
DSI_SOUTH={'id':'dsi-inner2-south-keepout','kind':'wire','net':'FAN_KEEPOUT','layers':{'inner2'},'g':box(-30.,-34.,32.,-25.8)}
# ... nor (with the sync lines) through the band between J120's east-pad vias and the strap resistors south of them,
# on any layer: that is where the straps and the panel rails leave their vias
JE_BAND={'id':'j120-east-band-keepout','kind':'wire','net':'FAN_KEEPOUT','layers':{'top','inner2','bottom'},'g':box(12.4,-37.5,20.3,-30.85)}
# ... and at J2 they leave the escape vias eastward: a line wrapping round the via grid's west side seals the next lane
J2_WEST={'id':'dsi-j2-west-keepout','kind':'wire','net':'FAN_KEEPOUT','layers':{'bottom'},'g':box(-30.,-12.,-26.8,-5.)}
# U231 (TPS65150, 0.65 mm pitch): every pin keeps a lane straight out from its pad's outer end, and each small-signal
# pin a via site at the lane's end, both owned by the pin's net. Without them the wide rails routed first close over
# the small pins (DLY2, REF, VCOM_SET, ADJ found sealed). Lanes and sites are reservations only: nothing is emitted.
def lanes(comp,pins,length=1.0,site=.95,lw=None,dx={},short={}):
 out=[];cy=P(comp,max(k[1]for k in c.ports if k[0]==comp))[1]   # the exposed pad (last pin) is the centre
 for pin in pins:
  x,y,l=P(comp,pin);net=net_of((comp,pin))
  pad=next(o for o in c.objects if o['kind']=='pad'and l in o['layers']and o['g'].contains(Point(x,y)))
  x0,y0,x1,y1=pad['g'].bounds;sgn=1 if y>cy else -1;end=y1 if sgn>0 else y0
  if lw:x0,x1=x+dx.get(pin,0)-lw/2,x+dx.get(pin,0)+lw/2
  foreign=unary_union([o['g']for o in c.objects if o['kind']=='pad'and o['net']!=net and l in o['layers']and o['g'].distance(Point(x,y))<3])
  g_=box(x0,min(end,end+sgn*length),x1,max(end,end+sgn*length)).difference(foreign.buffer(.25))   # never over another net's pad
  if pin in short:g_=g_.intersection(box(x0-1,end-short[pin],x1+1,end+short[pin]))
  out.append({'id':f'lane-{comp}-{pin}','kind':'wire','net':net,'layers':{l},'g':g_})
  if site and width(net)==.15 and net!='GND'and foreign.distance(Point(x,end+sgn*site))>.6:out.append({'id':f'site-{comp}-{pin}','kind':'wire','net':net,'layers':{'top','inner1','inner2','bottom'},'g':Point(x,end+sgn*site).buffer(.23)})
 return out
# pins 1-3 face L230 0.9 mm away: short lanes leave a channel along the inductor for DLY2 to run east under pins 2 and 1
c.objects+=lanes('U231',[k[1]for k in c.ports if k[0]=='U231'and k[1]!=25 and len(c.port_nets.get(k,()))==1],short={1:.3,2:.3,3:.3})
# U230's I2C and enable pins (north face, 0.4 mm pitch: no via sites) keep 0.15 mm lanes north past the face
c.objects+=lanes('U230',[9,10,11],length=1.2,site=None,lw=.15,dx={11:-.05})   # EN's lane 0.45 mm from pin 12's via
print('RGB bundle fixed:',len(fan_r),'lines',round(sum(plen(r)for r in fan_r.values()),1),'mm',flush=True)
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
RIPPABLE=set(TREES);RIP=[40];RIPPED={};TREE_PATHS=[];TREE_DONE=set()
PENDING={j[2]for j in jobs if j[0]=='drop'and j[2][0]!='J120'}   # 2-pin parts' pads awaiting their drop: a drop does not wrap round them
JI=[-1]
for job in jobs:
 JI[0]+=1
 kind,net,s,g=job
 PENDING.discard(s)if kind=='drop'else None
 if STOP and len(paths)>=int(STOP):break
 try:
  if kind=='sig':
   a,b=P(*s),P(*g)
   if net.startswith('DSI'):
    pre=esc_route[net];v=(pre[-1]['x'],pre[-1]['y'],'bottom');su=stub_u[net];e=(su[-1]['x'],su[-1]['y'],'inner2')
    try:r=search(net,v,e,['bottom','inner2','top'],3,BIG,.1,extra=[FAN_IN2,DSI_SOUTH,JE_BAND,J2_WEST],tag='+r90d')
    except RuntimeError as e_:print('retry',net,e_,flush=True);r=search(net,v,e,['bottom','inner2','top'],5,BIG,.1,extra=[FAN_IN2,DSI_SOUTH,JE_BAND,J2_WEST],tag='+r90d')
    add(net,pre+r[1:]+rev(su)[1:],s,'dsi');print('ok',len(paths),kind,net,s,flush=True);continue
   if net in SYNC:   # inner2 between the fixed vias under J120 and at U230
    sj=stub_js[net];su=stub_s[net];a=(sj[-1]['x'],sj[-1]['y'],'inner2');b=(su[-1]['x'],su[-1]['y'],'inner2')
    try:r=search(net,a,b,['inner2'],0,around(a,b,m=7),.05,extra=[JE_BAND],tag='+jb')
    except RuntimeError as e_:print('retry',net,e_,flush=True);r=search(net,a,b,TBI,4,around(a,b,m=9),.05,extra=[JE_BAND],tag='+jb')
    add(net,sj+r[1:]+rev(su)[1:],s,'signal')
   elif net in stub_e:   # straps from their J120 via
    a=VIRT[s];r=search(net,a,b,TBI,3,around(a,b,m=4),.05);add(net,r,g,'signal')
   else:
    sj=stub_j[net];a=(sj[-1]['x'],sj[-1]['y'],'bottom')
    try:r=search(net,a,b,['bottom'],0,around(a,b,m=3),.05)
    except RuntimeError as e_:print('retry',net,e_,flush=True);r=search(net,a,b,TBI,4,around(a,b,m=6),.05)
    add(net,sj+r[1:],s,'signal')
  elif kind=='relay':
   tid=s;pre=relay_prefix[tid];w=min(q['width']for q in OLD[tid]['route']if q.get('width'));a=(pre[-1]['x'],pre[-1]['y'],pre[-1]['layer']);e_=(relay_suffix[tid]or OLD[tid]['route'][-1:])[0];b=(e_['x'],e_['y'],e_['layer'])
   WIDTH[net]=w;bd,st=RELAY_BOUNDS[tid];r=search(net,a,b,RELAY_LAYERS.get(tid,['top','inner2','bottom']),4,bd,st)
   bad=check(r,net,c.objects);assert not bad,(net,bad[:4]);emit(r,net,'relay-'+tid)
   full=pre+expand(r,w)[1:]+(relay_suffix[tid][1:]if relay_suffix[tid]else[]);replacements.append({'replaces_track':tid,'net':net,'width_mm':w,'route':full,'old_length_mm':round(plen(OLD[tid]['route']),3),'length_mm':round(plen(full),3),'old_vias':sum(q['route_type']=='via'for q in OLD[tid]['route']),'vias':sum(q['route_type']=='via'for q in full)})
   print('relay',net,replacements[-1]['old_length_mm'],'->',replacements[-1]['length_mm'],flush=True);continue
  elif kind=='vcore':
   v=(vcore_stub[-1]['x'],vcore_stub[-1]['y'],'inner2');b=P(*g);r=search(net,v,b,['inner2','bottom'],1,around(v,b,m=3),.05)
   add(net,vcore_stub+r[1:],s,'power')
  elif kind=='tie':
   a,b=P(*s),P(*g);r=search(net,a,b,TB,2,around(a,b,m=3),.05);add(net,r,s,'power')
  elif kind=='tree':
   if net in TREE_DONE:print('skip',net,'(already joined)',flush=True);continue
   pins=sorted([k for k in ports_of[net]if k not in(('J120',6),('J120',46))],key=lambda k:(k[0]not in('U231','U230'),k));done=[pins[0]];left=pins[1:]
   if net in PRELINK:done=sorted({q for l_ in PRELINK[net]for q in l_});left=[k for k in pins if k not in done]
   PV=lambda k:VIRT.get(k)or P(*k)
   while left:
    k=min(left,key=lambda k:min(math.dist(PV(k)[:2],PV(d)[:2])for d in done));d=min(done,key=lambda d:math.dist(PV(k)[:2],PV(d)[:2]))
    a,b=PV(k),PV(d)
    print('seg',net,k,d,flush=True)
    def seg():
     try:return search(net,a,b,TBI if net=='LCD_VCOM'or'inner2'in(a[2],b[2])else TB,2,around(a,b,m=4),.05,secs=240)
     except RuntimeError:
      try:return search(net,a,b,TBI,4,around(a,b,m=8),.05,secs=240)
      except RuntimeError:
       # rails: a neck (0.3, then 0.2, then 0.15 mm) where the full width cannot reach a fine-pitch pin; the
       # necks are reported (paths' width_mm); the boost's switch and input never go below 0.3, AVDD below 0.2
       for nw in(.3,.2,.15):
        if nw>=width(net)or nw<{'LCD_BIAS_SW':.3,'LCD_BIAS_VIN':.3,'LCD_AVDD':.2}.get(net,.15):continue   # boost switch/input stay >= 0.3
        print('retry',net,'at',nw,'mm',flush=True)
        try:return search(net,a,b,TBI,4,around(a,b,m=8),.05,w=nw,tag='w.3'if nw==.3 else'w%g'%nw,secs=240)
        except RuntimeError:pass
       raise
    # rip-up and retry: a link that cannot be found removes the bias trees crossing its corridor (most copper there
    # first, at most three per link, each net at most twice), is routed, and the removed trees are routed again later
    tries=0
    while True:
     try:r=seg();break
     except RuntimeError:
      if tries>=3 or RIP[0]<=0:raise
      zone=LineString([a[:2],b[:2]]).buffer(1.2)
      cand={}
      for o in c.objects:
       n_=o['net']
       if n_ in RIPPABLE and n_!=net and RIPPED.get(n_,0)<3 and str(o['id']).startswith('display-%s-'%n_)and o['g'].intersects(zone):cand[n_]=cand.get(n_,0)+o['g'].intersection(zone).area
      if not cand:raise
      v=max(cand,key=cand.get);tries+=1;RIP[0]-=1;RIPPED[v]=RIPPED.get(v,0)+1
      c.objects[:]=[o for o in c.objects if not str(o['id']).startswith('display-%s-'%v)]
      paths[:]=[p_ for p_ in paths if not(p_['net']==v and p_ in TREE_PATHS)]
      print('rip',v,'for',net,k,d,flush=True);TREE_DONE.discard(v)
      if not any(j_==('tree',v,None,None)for j_ in jobs[JI[0]+1:]):jobs.append(('tree',v,None,None))
    add(net,r,k,'power'if width(net)>.15 else'signal');TREE_PATHS.append(paths[-1]);done.append(k);left.remove(k)
   TREE_DONE.add(net)
  elif kind=='link':
   a,b=P(*s),P(*g);r=search(net,a,b,['bottom'],0,around(a,b,m=2),.05,w=.3,tag='link')
   bad=check(r,net,c.objects);assert not bad,(net,bad[:3]);emit(r,net,'link-%s-%d'%(net,len(paths)))
   paths.append({'net':net,'connection':conn(s),'width_mm':.3,'kind':'power','phase':phase_of(net),'route':r})
  elif kind=='drop':
   a=P(*s);pl=PLANE[net];layers=[a[2],pl[0]]
   jw=.2 if s[0]=='J120'else None   # J120 pads: 0.2 mm (pad width) between the comb stubs
   guard=[{'id':'pending-pad','kind':'wire','net':'PAD_GUARD','layers':{a[2]},'g':Point(P(*q)[:2]).buffer(.55)}for q in PENDING if q!=s and .8<math.dist(P(*q)[:2],a[:2])<3]
   r=search(net,a,None,layers,1,around(a,m=2.5),.05,plane=pl,secs=120,w=jw,extra=guard,tag=('w.2'if jw else'')+'+pp');add(net,r,s,'drop')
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
