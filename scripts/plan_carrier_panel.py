"""Carrier MIPI DSI panel (J120, Formike KWH070KQ40-F07) routing on dist/carrier-display-parts.

Every part is on the top side (single-sided assembly); vias are 0.30/0.45 and never in a pad (JLCPCB standard 4-layer
rules: 0.20 mm drill to foreign copper, 0.12 mm track spacing).

Jobs, in order (each one a bounded A* search against every copper object placed so far, then an independent check):
  1. DSI1 lanes D0-D3 and the clock, J2 (module) -> J120 as coupled pairs (0.15 mm traces, 0.15 mm gap), routed
     by scripts/dsi_pairs.py (DISPLAY_DSI=0 skips them while the rest of the plan is worked on).
  2. Traces re-laid under their own ids: CTRL_BTN_HOME_N's top run through the panel supply area (now inner layers)
     and HDMI_DDC_SDA's top run along J2's west face (the DSI escapes take that strip).
  3. Ground and 3V3: U231's exposed pad joined to its GND pins, then a via drop from every GND pad to the inner1 plane
     and every CTRL_3V3 pad to the inner2 plane (a stub plus a via beside the pad; C602 included).
  4. Local nets of the bias supply (U231), backlight (U233) and panel rails: one tree per net, pin to nearest
     connected pin, small-signal nets first, then the rails, with rip-up and retry.
  5. Module GPIO lines: LCD_RESET_N (J1.45, GPIO24) and LCD_BL_PWM (J1.49, GPIO18).
  6. SYS_5V feeds of U232, U233 and their capacitors (phase 124).
  7. Late additions: two ground drops for parts the slow lines cut off, the touch glass J121 to the module (I2C on
     I2C1 J1.58/56, RESET J1.46, INT J1.48, the module's 3.3 V) with its 100 nF (the module pulls I2C1 up), and the SWD probe pads.
Phases: CTRL_3V3 -> ctrl-3v3-final-escape (80), SYS_5V -> system-local-5v (124), the rest ->
aon-local-ground-restoration (127). Routes are cached in order (DISPLAY_CACHE) so a rerun replays the jobs that
already succeeded; every replayed route is checked again.
"""
from pathlib import Path
import json,hashlib,math,os,sys,time
sys.path.insert(0,str(Path(__file__).resolve().parent))
from local_routing_context import Context
from local_copper_router import solve as route1
from shapely.geometry import LineString,Point,Polygon,box
from shapely.ops import unary_union
R=Path(__file__).resolve().parents[1];D=R/'dist/carrier-display-parts';E=R/'evidence/routing/carrier-display';RB=R/'dist/carrier-hdmi/circuit.json'
raw=(D/'circuit.json').read_bytes();sha=hashlib.sha256(raw).hexdigest();c=Context(D/'circuit.json',sha)
NL=json.loads((R/'evidence/display/dsi-panel/netlist.json').read_text());NEW=set(NL['parts'])|{'C602'}
rf={'USB_HOST_N','USB_HOST_P','HUB_UPSTREAM_N','HUB_UPSTREAM_P','CTRL_USB_N','CTRL_USB_P','CTRL_SWITCH_USB_N','CTRL_SWITCH_USB_P','AUDIO_USB_N','AUDIO_USB_P','USB_PORT3_N','USB_PORT3_P','USB_PORT2_N','USB_PORT2_P','USB_PORT7_N','USB_PORT7_P','AUDIO_XTI','AUDIO_XTO','HUB_XTAL1','HUB_XTAL2','CTRL_XIN','CTRL_XOUT','CTRL_XTAL_OUT'}
SLOW_HDMI=('HDMI_DDC_','HDMI_HPD','HDMI_CEC','HDMI_PORT_CEC','HDMI_PORT_5V')   # CEC (connector side too): ~400 bit/s, no RF margin
# PCIe sideband lines are slow open-drain/reset signals: no RF spacing or reference reservations
SLOW_PCIE=('PCIE_PERST_N','PCIE_CLKREQ_N','PCIE_WAKE_N')
RF_EXTRA=.30
# NVME_REFCLK's bottom -> inner2 change (both lines) moves 1.6 mm west: the bottom runs stop 1.6 mm short and the
# inner2 runs gain a 1.6 mm straight lead (pair spacing, lengths and skew unchanged). It widens the bottom gate south
# of J2 that the four DSI pairs share. Replayed in phase 127 under the traces' own ids.
SHIFT={'refclk_0':-1.6,'refclk_1':-1.6};SHIFT_OLD={}
import copy
for t in c.j:
 if t['type']=='pcb_trace'and t['pcb_trace_id']in SHIFT:
  r=t['route'];SHIFT_OLD[t['pcb_trace_id']]=copy.deepcopy(r);dx=SHIFT[t['pcb_trace_id']]
  i=next(i for i,q in enumerate(r)if q['route_type']=='via'and -30<q['x']<-25)
  assert r[i-3]['route_type']=='wire'and r[i-3]['layer']=='bottom'and abs(r[i-3]['x']+26.7)<1e-3 and r[i+3]['layer']=='inner2',t['pcb_trace_id']
  t['route']=r[:i-3]+[{**q,'x':round(q['x']+dx,6)}for q in r[i-3:i+4]]+[dict(r[i+3])]+r[i+4:]
OLD={t['pcb_trace_id']:t for t in c.j if t['type']=='pcb_trace'}
# re-laid traces: (kept prefix end, kept suffix start); None keeps nothing on that side
RELAY={
 # CTRL_BTN_HOME_N: inner1 from the MCU side to (10.83,-30.96), then a via and a top run along y -36.5 to x 97.9
 # straight through the panel supply parts: re-laid on the inner layers from the inner1 corner to the run's east part
 'saved_phase_null_4_2':((10.83,-30.96,'inner1'),(45.0,-36.49,'top')),
 # HDMI_DDC_SDA: bottom from the north to the via at (-25.3,-2.9), then a top run down J2's west face to pin 99:
 # the DSI escapes take that strip, so the top run is re-laid from the via
 'saved_phase_null_66_0':((-25.3,-2.9,'bottom'),None),
 # PD_SDA: its bottom run down x -21.6 beside J2 closes the only bottom-layer way east out of J2's pocket (the PCIe
 # lanes on top and the refclk on inner2 fence the other layers), and its diagonal from there to the via at
 # (-15.3,-35.2) closes the DSI pairs' way south-east from the gates: re-laid from that via's top side
 'saved_phase_null_52_1':((-15.28,-35.21,'top'),(-21.6,9.8,'bottom')),
 # CTRL_BTN_DPAD_UP_N: its bottom run along y -15.56 from x -15.8 to -80.2 closes the bottom-layer way south out of
 # J2's pocket (the DSI pairs' only way to J120): re-laid between the same two points after the DSI lanes
 'saved_phase_null_4_17':((-15.77,-15.56,'bottom'),(-80.21,-15.56,'bottom')),
 # CTRL_BTN_MINUS_N: its inner2 diagonal from (-33.7,-18.6) to (-73.4,21.1) crosses the only inner2-free ground west
 # of the HDMI lanes, where the DSI pairs change layer: re-laid between the same two points after the DSI lanes
 'saved_phase_null_4_14':((-33.71,-18.57,'inner2'),(-73.42,21.14,'inner2')),
 # PCIE_PERST_N: its top run from J2 down to y -7.7 and west to a via at x -45.3 caps the strip the outermost DSI
 # pair takes west of J2: re-laid (via included) from J2's pin stub to its inner2 run after the DSI lanes
 'saved_phase_null_42_0':((-25.08,5.7,'top'),(-45.65,-7.66,'inner2')),
 # POWER_BUTTON_N: its inner2 diagonal from (31.9,-12.4) to (-10.1,-38.3) cuts across the DSI lanes' rows west of J120
 # on the one layer the lanes can take past SPEAKER_L_N's bottom run: re-laid between its two vias after the DSI lanes
 'saved_phase_null_34_2':((31.88,-12.36,'inner2'),(-10.13,-38.34,'inner2')),
 # CTRL_BTN_DPAD_LEFT_N: its bottom hop under the PCIe lanes at y -13.8 crosses DSI1_D3's way south from J2: re-laid
 # from its top run west of J2 to its top run east of the hop after the DSI lanes
 'saved_phase_null_3_16':((-23.0,-13.83,'top'),(-15.05,-13.85,'top')),
 # HDMI_DDC_SCL: its via at (-22.3,-11.1) between J2's columns takes DSI1_D3's only layer change out of the east
 # column: re-laid from its inner2 run north of J2 to its pin after the DSI lanes
 'saved_phase_null_65_0':((-21.3,5.4,'inner2'),None)}

# CTRL_BTN_DPAD_LEFT_N: its kept top run along y -13.83 sits 0.15 mm inside the PCIe lanes' extra (planner, not fab)
# spacing, where no search can start: a stub north out of it to its via at the south edge of the one free via site
# below J2's east column (NVME_REFCLK's inner2 lines close the rest); HDMI_DDC_SCL, re-laid next, passes north of
# that via into its pin from the top channel west of J2
RELAY_START={'saved_phase_null_3_16':lambda w:[wire((-23.0,-13.83),'top',w),wire((-23.0,-13.3),'top',w),wire((-22.55,-12.95),'top',w),
 wire((-22.3,-12.75),'top',w),via((-22.3,-12.75),'top','bottom'),wire((-22.3,-12.75),'bottom',w)]}
# HDMI_DDC_SCL (100 kHz I2C) enters its pin between that via and DSI1_D3_P's via: within this box it may cross
# DSI1_D3's same-layer spacing reservation (a crosstalk margin, not copper; copper clearances still hold)
RELAY_EXEMPT={'saved_phase_null_65_0':('DSI_SPACING_RESERVATION',box(-23.0,-12.6,-21.4,-12.1))}
# its last 2.2 mm into the pin (level between the two vias, 0.02 mm over the via clearance each side, a gap the
# 0.05 mm search grid misses) are laid by hand: a fixed end in the
# top channel west of J2, searched to from north of J2 (relay goal)
RELAY_GOAL_SCL=((-23.6,-12.75,'top'),lambda w:[wire((-23.6,-12.75),'top',w),wire((-22.95,-12.337),'top',w),wire((-21.5,-12.337),'top',w)])
# HDMI_DDC_SDA's new way to pin 99 (the column's south end, which the DSI corridors wrap round): east into the gap
# between J2's pad columns to a via below the HDMI lane vias (west of DSI1_D3's vias, north of the pocket lanes'
# diagonals), then on the bottom between the columns north to its kept via: fixed end, searched bottom run (relay
# goal), routed before the DSI lanes
RELAY_GOAL={'saved_phase_null_66_0':((-23.05,-11.3,'bottom'),lambda w:[via((-23.05,-11.3),'bottom','top'),wire((-23.05,-11.3),'top',w),wire((-23.05,-11.95),'top',w),wire((-23.4,-12.3),'top',w),wire((-24.58,-12.3),'top',w)])}
# HDMI_DDC_SDA's bottom run keeps east of x -23.15 below y -4 (north between the HDMI via columns): the DSI gate
# south of J2 needs all the bottom between NVME_REFCLK's vias and the HDMI vias (search only)
RELAY_GOAL['saved_phase_null_65_0']=RELAY_GOAL_SCL
RELAY_FENCE={'saved_phase_null_66_0':[{'id':'ddc-fence','kind':'wire','net':'DSI_FENCE','layers':{'bottom'},'g':box(-26.5,-13.5,-23.25,-4.0)}]}
# POWER_BUTTON_N's inner1 hop (under the DSI band) keeps 1.2 mm from the board's inner1 tracks so the inner1 ground pour
# still flows between them: a narrower gap closed a pocket and cut off Y60/C613/C614/C609's ground vias
_in1=unary_union([LineString([(a_['x'],a_['y']),(b_['x'],b_['y'])]).buffer(1.2) for t_ in c.j if t_['type']=='pcb_trace' for a_,b_ in zip(t_['route'],t_['route'][1:])
 if a_.get('route_type')==b_.get('route_type')=='wire' and a_['layer']==b_['layer']=='inner1' and (a_['x'],a_['y'])!=(b_['x'],b_['y'])])
RELAY_FENCE['saved_phase_null_34_2']=[{'id':'inner1-pour-fence','kind':'wire','net':'DSI_FENCE','layers':{'inner1'},'g':_in1}]
RELAY_BOUNDS={'saved_phase_null_65_0':((-50.,-14.5,-17.,8.),.05),'saved_phase_null_3_16':((-30.,-20.,-12.,-9.),.1),'saved_phase_null_34_2':((-14.,-46.,46.,-8.),.1),'saved_phase_null_42_0':((-50.,-14.,-22.,10.),.1),'saved_phase_null_4_14':((-76.,-22.,-30.,24.),.1),'saved_phase_null_4_17':((-84.,-42.,-10.,-8.),.1),'saved_phase_null_52_1':((-32.,-40.,0.,14.),.1),'saved_phase_null_4_2':((0.,-47.5,60.,-20.),.1),'saved_phase_null_66_0':((-26.5,-13.,-22.,-2.),.05)}
RELAY_LAYERS={'saved_phase_null_65_0':['inner2','top','bottom','inner1'],'saved_phase_null_3_16':['top','bottom','inner1','inner2'],'saved_phase_null_34_2':['inner2','inner1','bottom','top'],'saved_phase_null_42_0':['top','inner2','bottom'],'saved_phase_null_4_14':['inner2','bottom','top'],'saved_phase_null_4_17':['bottom','top','inner2'],'saved_phase_null_52_1':['bottom','top','inner2'],'saved_phase_null_4_2':['inner1','inner2','bottom','top'],'saved_phase_null_66_0':['bottom']}
for t in c.j:
 if t['type']!='pcb_trace':continue
 n=c.trace_nets[t['pcb_trace_id']]
 if not(n in rf or n.startswith(('MICROSD_','HDMI_','PCIE_','NVME_REFCLK')))or n.startswith(SLOW_HDMI)or n in SLOW_PCIE:continue
 for a,b in zip(t['route'],t['route'][1:]):
  if a['route_type']==b['route_type']=='wire'and a['layer']==b['layer']and a['layer']in['top','bottom']:
   L=LineString([(a['x'],a['y']),(b['x'],b['y'])]);w=max(a['width'],b['width'])/2
   c.objects.append({'id':'RF-reservation','kind':'wire','net':'GND_REFERENCE_RESERVATION','layers':{'inner1'if a['layer']=='top'else'inner2'},'g':L.buffer(w+.48)})
   c.objects.append({'id':'RF-same-layer-spacing','kind':'wire','net':'RF_SPACING_RESERVATION','layers':{a['layer']},'g':L.buffer(w+RF_EXTRA)})
for o in c.objects:
 if o['kind']=='via':o['g']=o['g'].buffer(.005)
for q in c.j:
 if q['type']=='pcb_hole':c.objects.append({'id':q['pcb_hole_id'],'kind':'wire','net':'NPTH_CLEARANCE_RESERVATION','layers':{'top','inner1','inner2','bottom'},'g':Point(q['x'],q['y']).buffer(q['hole_diameter']/2+.08)})
# board edge: the build's DRC keeps copper 0.35 mm inside the outline (0.12 mm track gap + this 0.25 mm band)
_bd=[q for q in c.j if q['type']=='pcb_board'][0];_hw,_hh=_bd['width']/2,_bd['height']/2
c.objects.append({'id':'board-edge','kind':'wire','net':'BOARD_EDGE_RESERVATION','layers':{'top','inner1','inner2','bottom'},'g':box(-_hw-5,-_hh-5,_hw+5,_hh+5).difference(box(-_hw+.25,-_hh+.25,_hw-.25,_hh-.25))})
strip=lambda q:{k:v for k,v in q.items()if k not in('start_pcb_port_id','end_pcb_port_id','copper_pour_id','is_inside_copper_pour')}
relay_prefix={};relay_suffix={}
for tid,(keep,tail) in RELAY.items():
 r=OLD[tid]['route']
 def at(p_,first):
  ks=[i for i,q in enumerate(r)if q['route_type']=='wire'and q['layer']==p_[2]and abs(q['x']-p_[0])<.06 and abs(q['y']-p_[1])<.06]
  if not ks:   # a point inside a straight run: split the run there
   for i,(u,v)in enumerate(zip(r,r[1:])):
    if u['route_type']==v['route_type']=='wire'and u['layer']==v['layer']==p_[2]and LineString([(u['x'],u['y']),(v['x'],v['y'])]).distance(Point(p_[:2]))<.02:
     r.insert(i+1,{**u,'x':p_[0],'y':p_[1]});return i+1
   raise AssertionError(('relay point',tid,p_))
  return ks[0 if first else -1]
 i=at(keep,False);relay_prefix[tid]=[strip(q)for q in r[:i+1]]
 j=at(tail,True)if tail else None;relay_suffix[tid]=[strip(q)for q in r[j:]]if tail else[]
 c.objects=[o for o in c.objects if str(o['id']).split(':')[0]!=tid]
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
# a new pad on a net a saved phase already routes joins that phase (a later phase taking one of the net's ports would
# take the whole net from it, dropping its copper)
OWNER={'CTRL_3V3':'ctrl-3v3-final-escape','SYS_5V':'system-local-5v','HUB_3V3':'hub-3v3-distribution','MODULE_3V3':'module-3v3-distribution',
 'AON_3V3':'aon-local-3v3','AON_FAULT_N':'reconstructed-aon-fault-n','HAPTIC_3V3':'haptic-supply'}
def phase_of(net):return OWNER.get(net,'aon-local-ground-restoration')
# rail widths: boost switch nodes and inputs 0.5 mm (TPS65105 and TPS61165 inductor current up to about 0.8 A
# peak), backlight anode/cathode and the panel rails 0.3 mm (tens of mA), signals 0.15 mm
WIDTH={'LCD_BIAS_SW':.5,'LCD_BIAS_VIN':.5,'LCD_BL_SW':.5,'SYS_5V':.5,'LCD_AVDD':.4,'LCD_LED_A':.3,'LCD_LED_K':.3,'LCD_VGH':.3,'LCD_VGL':.3,
 'LCD_VGH_C1P':.3,'LCD_VGH_C1N':.3,'LCD_VGL_PUMP':.3,'LCD_BIAS_DRVN':.3,'LCD_VCOM':.3,'GND':.3,'CTRL_3V3':.3,'MODULE_3V3':.2,'HAPTIC_LEFT_OUT_P':.25,'HAPTIC_LEFT_OUT_N':.25,'HAPTIC_RIGHT_OUT_P':.25,'HAPTIC_RIGHT_OUT_N':.25}
FLOOR={'LCD_BIAS_SW':.3,'LCD_BIAS_VIN':.3,'LCD_BL_SW':.3,'SYS_5V':.3,'LCD_AVDD':.2,'LCD_LED_A':.2,'LCD_LED_K':.2}
def width(net):return WIDTH.get(net,.15)
ports_of={}
for k,v in c.port_nets.items():
 for n in v:ports_of.setdefault(n,[]).append(k)
# ---------------------------------------------------------------- jobs --------------------------------------------
jobs=[]
EARLY=['saved_phase_null_66_0']
for tid in EARLY:jobs.append(('relay',c.trace_nets[tid],tid,None))
if os.environ.get('DISPLAY_DSI','1')=='1':jobs.append(('dsi',None,None,None))
for tid in RELAY:
 if tid not in EARLY:jobs.append(('relay',c.trace_nets[tid],tid,None))
# U231's exposed pad joins its GND pins 7 (south row) and 19 (north row) straight across (no via in pad)
jobs.append(('tie','GND',('U231',25),('U231',7)));jobs.append(('tie','GND',('U231',25),('U231',19)))
EP={('U231',25)}
# parts added after the panel plan was finished (touch decoupling, SWD pads): their jobs go last so the cache replays
LATE={k for k in NEW if k.startswith('TP')}|{'C2332','R2325'}
for net in('GND','CTRL_3V3'):
 for k in sorted(ports_of[net]):
  if k[0]in NEW and k[0]not in LATE and k not in EP:jobs.append(('drop',net,k,None))
SMALL=['LCD_BIAS_FB','LCD_BIAS_REF','LCD_BIAS_FBN','LCD_BIAS_FBP','LCD_VCOM_SET','LCD_BIAS_COMP','LCD_BIAS_COMP_RC','LCD_BL_COMP','LCD_VGH_C1P','LCD_VGH_C1N','LCD_BIAS_DRVN','LCD_VGL_PUMP']
RAILS=['LCD_BIAS_SW','LCD_BIAS_VIN','LCD_BL_SW','LCD_VGL','LCD_VGH','LCD_VCOM','LCD_LED_K','LCD_LED_A','LCD_AVDD']
# the boost output (D230's cathode to U231's AVDD pin) first and short
PRELINK={'LCD_AVDD':[(('D230',1),('U231',9))]}
for n_,ls_ in PRELINK.items():
 for a_,b_ in ls_:jobs.append(('link',n_,a_,b_))
TREES=SMALL+RAILS+['LCD_BL_PWM','LCD_RESET_N']   # module GPIO18 (J1.49) and GPIO24 (J1.45), across the board
for n in TREES:jobs.append(('tree',n,None,None))
jobs.append(('sys',None,None,None))
# existing parts whose only ground was a top-pour sliver that the panel's slow lines now cross: a short drop (last, after the cached jobs) of their own
jobs.append(('drop','GND',('Y60',2),None))
jobs.append(('drop','GND',('C609',2),None))   # C609: the nearest via room is past C602's pads (wider box below)
# debug: DISPLAY_PROBE=[[net,[x,y,layer]|[ref,pin],[x,y,layer]|[ref,pin],margin,hw],...] runs bounded searches here and exits
if os.environ.get('DISPLAY_PROBE'):jobs.append(('probe',None,None,None))
# touch glass J121 to the module (J1): I2C, reset, interrupt and the module's 3.3 V (nearest MODULE_3V3 pin), then
# its decoupling; SWD probe pads to their MCU pins (supply/reset to the nearest pin of the net)
# J121's west pins first, so each trace east of it nests outside the one before (INT first boxed SDA/SCL in)
# 125 mm each: one search over the board runs out of nodes, so each goes leg by leg through the corridor an earlier
# INT route found (top x~50 above the hub, x~1 and x~-42 at y~-3.9), each waypoint a 2.5 mm region the four share
TOUCH_WP=[(49.8,-2.2,'top'),(0.8,-3.9,'top'),(-42.2,-3.9,'top')]
for n_,a_,b_ in(('CTP_SDA',('J121',2),('J1',58)),('CTP_SCL',('J121',3),('J1',56)),('CTP_RESET',('J121',4),('J1',46))):
 jobs.append(('chain',n_,a_,(b_,TOUCH_WP)))
# INT, last, finds the x~1..-42 stretch full: it takes the northern way an earlier INT route found (x~-15 y~6, then
# inner1 x~-28 y~6) into J1.48
jobs.append(('chain','CTP_INT',('J121',5),(('J1',48),TOUCH_WP[:2]+[(-15.1,5.7,'top'),(-27.6,6.1,'inner1')])))
# the glass's 3.3 V: the nearest module 3.3 V pin off J121 is R500 (U50's pull-up), ~90 mm west
jobs.append(('chain','MODULE_3V3',('J121',7),(('R500',1),TOUCH_WP[:2])))
for n_,a_,b_ in(('MODULE_3V3',('J121',8),('J121',7)),('MODULE_3V3',('C2332',1),('J121',8))):jobs.append(('link2',n_,a_,b_))
jobs.append(('drop','GND',('C2332',2),None))
# TP972 (SWDIO) sits above PA13 inside the STM32's USB pair (PA11/12) escape spacing: a 1 mm stub straight down to
# pin 34, debug-only, beside the pair just as pin 34 itself is
# ground pins between the debug and haptic pads' pins (STM32 VSS pin 35 beside SWDIO/SWCLK; DRV2605L pin 8 between
# OUT+/OUT-; C633 beside the haptic pads) drop first: once the pad links are laid they box these pins in
for s_ in(('U64',8),('U65',8),('C633',2)):jobs.append(('drop','GND',s_,'down'if s_[0]in('U64','U65')else None))
# no via room at all beside STM32 VSS pin 35 (DSI pair underneath) or DRV2605L GND pin 8 (C633/TP641 alongside): a top
# line from each to its decoupling cap's ground pad, which has its own way down
jobs.append(('stub','GND',('U97',35),('C932',2)))
jobs.append(('stub','POWER_SWDIO',('TP972',1),('U97',34)))
for t_,g_ in(('TP971',('U97',37)),('TP973',None),('TP974',None)):
 jobs.append(('link2',net_of((t_,1)),(t_,1),g_))
for t_ in('TP975',):jobs.append(('drop',net_of((t_,1)),(t_,1),None))
# haptic motor pads to the DRV2605L outputs; the hub's VBUS_DET pull-up
for t_,g_ in(('TP641',('U64',7)),('TP642',('U64',9)),('TP651',('U65',7)),('TP652',('U65',9)),('R2325',('U10',44))):
 jobs.append(('link2',net_of((t_,1)),(t_,1),g_))
jobs.append(('link2','HUB_3V3',('R2325',2),None))
# ground pads whose top-pour sliver the touch lines, the SWD stub and the haptic pad links now cut off (run 21
# ground-island check): a drop each; J1's six module-side grounds are one island, so one drop from the first pin with room
# the touch lines' inner2 runs fence off RP2040's side of the CTRL_3V3 plane (U60.1, C600/605/607, R604/606/607): a
# short CTRL_3V3 jumper from that side to a pin on the main side (first pair that routes)
# HAPTIC_3V3 ran U66 -> U65 pin 6 -> (bridge) -> pin 10 -> C635/C647 -> U64 pin 6 -> (bridge) -> pin 10 -> C633: with the
# bridges gone, a jumper each (any layer, round the driver) from pin 6 to the next cap rejoins the chain
jobs.append(('bridge','HAPTIC_3V3',[(('U65',6),('C635',1)),(('U65',6),('C647',1)),(('C631',1),('U65',10))],.25))
jobs.append(('bridge','HAPTIC_3V3',[(('U64',6),('C633',1)),(('U64',6),('C646',1)),(('C647',1),('U64',10))],.25))
jobs.append(('bridge','CTRL_3V3',[(('R606',1),('U61',8)),(('C607',1),('U60',48)),(('C607',1),('U60',49)),(('R607',1),('U61',8))],None))
for s_ in(('C623',2),[('J1',43),('J1',33),('J1',23),('J1',13),('J1',7),('J1',1)]):
 jobs.append(('drop','GND',s_,None))
if os.environ.get('DSI_ONLY')=='1':jobs=[j for j in jobs if j[0]in('dsi','relay')]
# ---------------------------------------------------------------- run ---------------------------------------------
CACHE=Path(os.environ.get('DISPLAY_CACHE',str(E/'route-cache.json')))
cache=json.loads(CACHE.read_text())if CACHE.exists()else[]
if cache and cache[0].get('key')!='panel-v1':cache=[]
if not cache:cache=[{'key':'panel-v1','route':[]}]
def emit(route,net,tag):c.objects.extend(objs_of(route,net,tag))
paths=[];failures=[];replacements=[];SI=[1]   # SI: index of the next cached search
for tid in SHIFT:
 t=OLD[tid];net=c.trace_nets[tid]
 c.objects=[o for o in c.objects if str(o['id']).split(':')[0]!=tid]+objs_of(t['route'],net,tid)
 replacements.append({'replaces_track':tid,'net':net,'phase':127,'width_mm':.15,'route':[{k:v for k,v in q.items()if k not in('start_pcb_port_id','end_pcb_port_id')}for q in t['route']],
  'old_length_mm':round(plen(SHIFT_OLD[tid]),3),'length_mm':round(plen(t['route']),3),'old_vias':sum(q['route_type']=='via'for q in SHIFT_OLD[tid]),'vias':sum(q['route_type']=='via'for q in t['route'])})
def expand(r,w):
 out=[]
 for q in r:
  if q['route_type']=='via':
   if not(out and out[-1]['route_type']=='wire'and out[-1]['layer']==q['from_layer']and(out[-1]['x'],out[-1]['y'])==(q['x'],q['y'])):out.append(wire((q['x'],q['y']),q['from_layer'],w))
   out+=[q,wire((q['x'],q['y']),q['to_layer'],w)]
  elif not(out and out[-1]['route_type']=='wire'and out[-1]['layer']==q['layer']and(out[-1]['x'],out[-1]['y'])==(q['x'],q['y'])and out[-2:-1]and out[-2]['route_type']=='via'):out.append(q)
 return out
for tid,pre in relay_prefix.items():emit(pre,c.trace_nets[tid],tid);emit(relay_suffix[tid],c.trace_nets[tid],tid+'-tail')
def add(net,route,start,kind,skip=()):
 bad=check(route,net,[o for o in c.objects if o['net']not in skip]);assert not bad,(net,start,bad[:4])
 emit(route,net,f'display-{net}-{len(paths)}')
 paths.append({'net':net,'connection':conn(start),'width_mm':route[0]['width'],'kind':kind,'phase':phase_of(net),'route':route})
TB=['top','bottom'];TBI=['top','inner2','bottom'];ALL=['top','inner1','inner2','bottom']
def search(net,a,b,layers,maxvias,bounds,step,plane=None,secs=900,extra=(),w=None,tag='',hw=1.,region=None,skip=()):
 OB=[o for o in c.objects if o['net']not in skip]if skip else c.objects   # skip: reservation nets this search may enter
 key=json.dumps([net+tag,[round(v,4)if isinstance(v,float)else v for v in a],b if b is None else[round(v,4)if isinstance(v,float)else v for v in b]])
 i=SI[0]
 if i<len(cache)and cache[i]['key']==key and not check(cache[i]['route'],net,OB):SI[0]+=1;return cache[i]['route']   # replayed only if still clear
 if region:r=route1(OB+list(extra),net,a,(region[0],region[1],region[2]),layers,maxvias,width=w or width(net),bounds=bounds,step=step,goal_is_plane=True,plane_geometry=Point(region[0],region[1]).buffer(region[3]),max_nodes=12_000_000,max_seconds=secs,via_wire_gap=.351,hweight=hw,goal_xy=region[:2],goal_r=region[3])
 elif plane:r=route1(OB+list(extra),net,a,(a[0],a[1],plane[0]),layers,maxvias,width=w or width(net),bounds=bounds,step=step,goal_is_plane=True,plane_geometry=plane[1],max_nodes=3_000_000,max_seconds=secs,via_wire_gap=.351)
 else:r=route1(OB+list(extra),net,a,b,layers,maxvias,width=w or width(net),bounds=bounds,step=step,max_nodes=12_000_000,max_seconds=secs,via_wire_gap=.351,hweight=hw)
 del cache[i:];cache.append({'key':key,'route':r});SI[0]+=1;CACHE.parent.mkdir(parents=True,exist_ok=True);CACHE.write_text(json.dumps(cache))
 return r
def around(*pts,m=4.):xs=[p[0]for p in pts];ys=[p[1]for p in pts];return(min(xs)-m,min(ys)-m,max(xs)+m,max(ys)+m)
STOP=os.environ.get('DISPLAY_STOP')
RIPPABLE=set(TREES)-{'LCD_RESET_N','LCD_BL_PWM'};RIP=[40];RIPPED={};TREE_PATHS=[];TREE_DONE=set()
PENDING={j[2]for j in jobs if j[0]=='drop'and not isinstance(j[2],list)}   # 2-pin parts' pads awaiting their drop: a drop does not wrap round them
dsi_report={}
JI=[-1]
while JI[0]+1<len(jobs):
 JI[0]+=1;job=jobs[JI[0]]
 kind,net,s,g=job
 if kind=='probe':
  for pn,pa,pb,pm,phw in json.loads(os.environ['DISPLAY_PROBE']):
   A=tuple(pa)if len(pa)==3 else P(*pa);B=tuple(pb)if len(pb)==3 else P(*pb)
   try:r=search(pn,A,B,ALL,8,around(A,B,m=pm),.1,secs=900,tag='probe',hw=phw);print('PROBE ok',pn,pa,pb,len(r),flush=True)
   except RuntimeError as e_:print('PROBE fail',pn,pa,pb,str(e_)[:200],flush=True)
   L_=LineString([A[:2],B[:2]])
   for o in c.objects:
    if o['net']!=pn and A[2]in o['layers']and o['g'].distance(L_)<.35:print('  near',o['kind'],o['net'],str(o.get('id'))[:50],round(o['g'].distance(L_),3),flush=True)
  sys.exit(0)
 PENDING.discard(s)if kind=='drop'and not isinstance(s,list)else None
 if STOP and len(paths)>=int(STOP):break
 try:
  if kind=='dsi':
   import dsi_pairs
   out_=dsi_pairs.plan(c,check,objs_of,cache,SI,CACHE)
   for p_ in out_['paths']:paths.append({**p_,'phase':phase_of(p_['net'])})   # checked and emitted by dsi_pairs
   for o in out_.get('reservations',[]):c.objects.append(o)
   dsi_report=out_['report']
  elif kind=='relay':
   tid=s;pre=relay_prefix[tid];w=min(q['width']for q in OLD[tid]['route']if q.get('width'));a=(pre[-1]['x'],pre[-1]['y'],pre[-1]['layer'])
   e_=(relay_suffix[tid]or OLD[tid]['route'][-1:])[0];b=(e_['x'],e_['y'],e_['layer'])
   WIDTH[net]=w;bd,st=RELAY_BOUNDS[tid]
   if tid in RELAY_GOAL:b=RELAY_GOAL[tid][0]
   if os.environ.get('RELAY_DUMP')==tid:   # debug: the copper this relay's search sees, for a picture
    import pickle;pickle.dump([(o['kind'],o['net'],sorted(o['layers']),o['g'])for o in c.objects if o['g'].intersects(box(*bd))],open(os.environ['RELAY_DUMP_FILE'],'wb'));print('relay dump',a,b,flush=True)
   stub=RELAY_START[tid](w)if tid in RELAY_START else[]
   kept_=[]
   if tid in RELAY_EXEMPT:
    en_,eb_=RELAY_EXEMPT[tid]
    for o in c.objects:
     if o['net']==en_ and o['g'].intersects(eb_):kept_.append((o,o['g']));o['g']=o['g'].difference(eb_)
   if stub:a=(stub[-1]['x'],stub[-1]['y'],stub[-1]['layer'])
   r=stub+search(net,a,b,RELAY_LAYERS[tid],4 if len(RELAY_LAYERS[tid])>1 else 0,bd,st,extra=RELAY_FENCE.get(tid,()),tag='-f4'if tid in RELAY_FENCE else'')
   if tid in RELAY_GOAL:r=r+RELAY_GOAL[tid][1](w)
   # a stub leaves the kept run at right angles: checked against all copper but the RF spacing the kept run sits in
   bad=(check(stub,net,[o for o in c.objects if o['net']!='RF_SPACING_RESERVATION'])if stub else[])+check(r[max(len(stub)-1,0):],net,c.objects)
   for o,g_ in kept_:o['g']=g_
   assert not bad,(net,bad[:4]);emit(r,net,'relay-'+tid)
   full=pre+expand(r,w)[1:]+(relay_suffix[tid][1:]if relay_suffix[tid]else[])
   replacements.append({'replaces_track':tid,'net':net,'width_mm':w,'route':full,'old_length_mm':round(plen(OLD[tid]['route']),3),'length_mm':round(plen(full),3),'old_vias':sum(q['route_type']=='via'for q in OLD[tid]['route']),'vias':sum(q['route_type']=='via'for q in full)})
   print('relay',net,replacements[-1]['old_length_mm'],'->',replacements[-1]['length_mm'],flush=True);continue
  elif kind=='tie':
   a,b=P(*s),P(*g);r=search(net,a,b,['top'],0,around(a,b,m=2),.05,w=.25);add(net,r,s,'power')
  elif kind=='tree':
   if net in TREE_DONE:print('skip',net,'(already joined)',flush=True);continue
   pins=sorted(ports_of[net],key=lambda k:(k[0]not in('U231','U233'),k));done=[pins[0]];left=pins[1:]
   if net in PRELINK:done=sorted({q for l_ in PRELINK[net]for q in l_});left=[k for k in pins if k not in done]
   PV=lambda k:P(*k)
   while left:
    k=min(left,key=lambda k:min(math.dist(PV(k)[:2],PV(d)[:2])for d in done));d=min(done,key=lambda d:math.dist(PV(k)[:2],PV(d)[:2]))
    a,b=PV(k),PV(d);far=math.dist(a[:2],b[:2])>15
    print('seg',net,k,d,flush=True)
    def seg():
     if far:
      try:return search(net,a,b,TBI,6,around(a,b,m=10),.1,secs=900)
      except RuntimeError:return search(net,a,b,ALL,8,around(a,b,m=18),.1,secs=2400,tag='wide')   # long module lines: any layer, wider box
     try:return search(net,a,b,TB,2,around(a,b,m=4),.05,secs=240)
     except RuntimeError:
      try:return search(net,a,b,TBI,4,around(a,b,m=8),.05,secs=240)
      except RuntimeError:
       # rails: a neck where the full width cannot reach a fine-pitch pin (reported in the paths' width_mm)
       for nw in(.3,.2,.15):
        if nw>=width(net)or nw<FLOOR.get(net,.15):continue
        print('retry',net,'at',nw,'mm',flush=True)
        try:return search(net,a,b,TBI,4,around(a,b,m=8),.05,w=nw,tag='w%g'%nw,secs=240)
        except RuntimeError:pass
       raise
    # rip-up and retry: a link that cannot be found removes the trees crossing its corridor (most copper there
    # first, at most three per link, each net at most three times); the removed trees are routed again later
    tries=0
    while True:
     try:r=seg();break
     except RuntimeError:
      if tries>=3 or RIP[0]<=0 or far:raise   # a long line's straight corridor says nothing about what blocks it
      zone=LineString([a[:2],b[:2]]).buffer(1.2);cand={}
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
   a,b=P(*s),P(*g);r=search(net,a,b,['top'],0,around(a,b,m=2),.05,w=.3,tag='link')
   bad=check(r,net,c.objects);assert not bad,(net,bad[:3]);emit(r,net,'link-%s-%d'%(net,len(paths)))
   paths.append({'net':net,'connection':conn(s),'width_mm':.3,'kind':'power','phase':phase_of(net),'route':r})
  elif kind=='bridge':
   for k_,(s1,g1) in enumerate(s):
    a,b=P(*s1),P(*g1)
    bw=g or .15
    try:r=search(net,a,b,['top'],0,around(a,b,m=2),.025,w=bw,secs=120,tag='br0')
    except RuntimeError:
     try:r=search(net,a,b,ALL,2,around(a,b,m=3),.05,w=bw,secs=300,tag='br2')
     except RuntimeError:
      if k_==len(s)-1:raise
      continue
    add(net,r,s1,'power');break
  elif kind=='drop'and isinstance(s,list):   # first pad of one island that has room for a drop
   pl=PLANE[net]
   for k_,s1 in enumerate(s):
    a=P(*s1)
    try:r=search(net,a,None,[a[2],pl[0]],1,around(a,m=2.5),.05,plane=pl,secs=120,tag='any+pp');add(net,r,s1,'drop');break
    except RuntimeError:
     if k_==len(s)-1:raise
  elif kind=='drop':
   a=P(*s);pl=PLANE[net];layers=[a[2],pl[0]]
   jw=.2 if s[0]=='J120'else .15 if s==('C609',2)else None   # J120 pads: 0.2 mm out of the 0.5 mm pitch row
   if g=='down':guard0=[{'id':'keep-up','kind':'wire','net':'PAD_GUARD','layers':{a[2]},'g':box(a[0]-1.4,a[1]+.8,a[0]+1.4,a[1]+3.5)}]   # leave the pins' outer side to OUT+/OUT-
   else:guard0=[]
   guard=[{'id':'pending-pad','kind':'wire','net':'PAD_GUARD','layers':{a[2]},'g':Point(P(*q)[:2]).buffer(.55)}for q in PENDING if q!=s and .8<math.dist(P(*q)[:2],a[:2])<3]+guard0
   r=search(net,a,None,layers,1,around(a,m=5. if s==('C609',2) else 2.5),.05,plane=pl,secs=120,w=jw,extra=guard,tag=('w.2'if jw else'')+'+pp');add(net,r,s,'drop')
  elif kind=='chain':   # a long link through waypoint regions (one bounded search per leg), joined into one route
   g,wps=g;a=P(*s);r=[]
   for k_,wp in enumerate(list(wps)+[None]):
    b=P(*g)if wp is None else wp
    seg=search(net,a,b if wp is None else None,ALL,8,around(a,b,m=6),.1,secs=900,tag=f'c{k_}',hw=1.6,region=None if wp is None else(*wp,2.5))
    r=seg if not r else r+seg[1:];a=(r[-1]['x'],r[-1]['y'],r[-1]['layer'])
   print('chain',net,s,g,len(r),flush=True);add(net,r,s,'signal')
  elif kind=='stub':   # a short probe-pad stub allowed inside the USB pairs' extra spacing (normal clearances still hold)
   a,b=P(*s),P(*g);SK={'RF_SPACING_RESERVATION'}
   try:r=search(net,a,b,TB,0,around(a,b,m=1),.025,secs=120,skip=SK,w=.15)   # 0.15 mm: out of a 0.5 mm pitch pin row
   except RuntimeError:   # say what walls it in: top copper of other nets within 0.6 mm of the straight line
    B_=box(*around(a,b,m=.3))
    for o in c.objects:
     if o['net']!=net and o['net']not in SK and a[2]in o['layers']and o['g'].intersects(B_):print('  near',o['kind'],o['net'],str(o.get('id'))[:50],[round(v,2)for v in o['g'].bounds],flush=True)
    raise
   add(net,r,s,'signal',skip=SK)
  elif kind=='link2':
   if g is None:g=min((q for q in ports_of[net]if q[0]not in NEW and q[0]!=s[0]),key=lambda q:math.dist(c.ports[q][:2],c.ports[s][:2]))
   a,b=P(*s),P(*g);d_=math.dist(a[:2],b[:2]);print('link2',net,s,g,round(d_,1),flush=True)
   try:r=search(net,a,b,TB,2,around(a,b,m=3),.05,secs=240)if d_<15 else search(net,a,b,TBI,6,around(a,b,m=10),.1,secs=1500)if d_<40 else search(net,a,b,ALL,8,around(a,b,m=14),.1,secs=1500,tag='w',hw=1.6)
   except RuntimeError:
    try:r=search(net,a,b,TBI if d_<15 else ALL,8,around(a,b,m=6 if d_<15 else 18),.05 if d_<15 else .1,secs=600 if d_<15 else 2400,tag='wide',hw=1. if d_<15 else 1.6)
    except RuntimeError:r=search(net,a,b,ALL,10,around(a,b,m=24),.1,secs=2400,tag='greedy',hw=2.5)   # long module lines: weighted A* (not shortest, still DRC-checked)
   add(net,r,s,'signal'if width(net)<=.15 else'power')
  elif kind=='sys':
   src=[q for q in ports_of['SYS_5V']if q[0]not in NEW]
   for k in sorted(q for q in ports_of['SYS_5V']if q[0]in NEW):
    a=P(*k);q=min(src+[x for x in ports_of['SYS_5V']if x[0]in NEW and x!=k and any(p_['connection']==conn(x)for p_ in paths)],key=lambda q:math.dist(c.ports[q][:2],a[:2]))
    b=P(*q);r=search('SYS_5V',a,b,TBI,4,around(a,b,m=6),.05);add('SYS_5V',r,k,'power')
  print('ok',len(paths),kind,net,s,flush=True)
 except(RuntimeError,AssertionError)as e:
  import traceback;print('FAIL',kind,net,s,g,str(e)[:300]or traceback.format_exc()[-1500:],flush=True);failures.append({'job':[kind,net,list(s)if isinstance(s,tuple)else s,list(g)if g else None],'error':str(e)[:400]})
  if os.environ.get('DISPLAY_KEEP_GOING')!='1':break
report={}
for p_ in paths:report.setdefault(p_['net'],{'length_mm':0,'vias':0});report[p_['net']]['length_mm']=round(report[p_['net']]['length_mm']+plen(p_['route']),3);report[p_['net']]['vias']+=sum(q['route_type']=='via'for q in p_['route'])
GRP={'ctrl-3v3-final-escape':'ctrl','system-local-5v':'sys','aon-local-ground-restoration':'host','hub-3v3-distribution':'hub',
 'module-3v3-distribution':'mod','aon-local-3v3':'aon','reconstructed-aon-fault-n':'fault','haptic-supply':'hap'}
groups={g:{'connections':sorted({p_['connection']for p_ in paths if GRP[p_['phase']]==g}),'paths':[p_ for p_ in paths if GRP[p_['phase']]==g]}for g in GRP.values()}
groups['vcom']={'connections':[],'paths':[]}
out={'status':'UNAPPLIED_CARRIER_DISPLAY_REQUIRES_NATIVE_AND_ALL_CHECKS','baseline_sha256':sha,'replay_baseline_sha256':hashlib.sha256(RB.read_bytes()).hexdigest(),
 'groups':groups,'replacements':replacements,'report':report,'dsi':dsi_report,'failures':failures,'incomplete':bool(failures)or len(paths)==0 or bool(STOP)or os.environ.get('DISPLAY_DSI','1')!='1'or bool(os.environ.get('DSI_ONLY'))or bool(os.environ.get('DSI_LANES')),'jobs':len(jobs),'paths':len(paths)}
E.mkdir(parents=True,exist_ok=True);(E/('routing-plan.json'if not out['incomplete']else'routing-plan.partial.json')).write_text(json.dumps(out,indent=1)+'\n')
print('written',len(paths),'paths',len(failures),'failures',flush=True)
