# Jobs of scripts/plan_carrier_power.py (exec'd there): H hand route, A search, Dr ground drops.
VB='USB_C_INPUT_VBUS';G='GND';SYS='BAT_SYS';BP='LIPO_1S_POS_ISOLATED';BN='LIPO_1S_NEG_ISOLATED';B5='BOOST_5V';V5='SYS_5V';EN='PACK_BUS_EN';M5='MODULE_5V'
STAGE=int(os.environ.get('POWER_STAGE_N','99'))
def island_pad(net,comps):
 """the pad of these parts nearest to the net's copper routed so far"""
 ks=[k for k,v in c.port_nets.items()if net in v and k[0]in comps]
 return min(ks,key=lambda k:math.dist(P(k)[:2],nearest(net,P(k))[:2]))
def J(net,comps,widths,**kw):
 k=island_pad(net,comps);n=len(failures)
 for w in widths:
  if A(net,k,None,w=w,tag=f'w{w}',fat=w<.6,**kw):del failures[n:];return True
 return False
# ---- 1. charger power stage (U300 rotated 270: PMID/SW1/GND/SW2/SYS pads face east, VBUS north, BAT south) ----------
# VBUS: C300 sits on the pin column; a 0.6 mm trace down to pins 2/3 (pin 2 leaves on a 0.1 mm stub: the corner pad 1
# is 0.07 mm from it in the land pattern)
H(VB,('C300',1),.6,[(-90.5,-36.75)])
H(VB,('U300',3),.2,[(-90.7,-36.9)])
H(VB,('U300',2),.1,[(-90.3,-37.1),(-90.42,-36.85)])
# PMID: neck out of the pad, 0.8 mm up to C303, a 0.6 mm bus south of the capacitor row to C304/C305/C306
H('CHG_PMID',('U300',29),.22,[(-89.1,-38.4),(-88.45,-37.75),(-88.25,-37.55)])
H('CHG_PMID',('C303',1),.8,[(-88.25,-37.55)])
H('CHG_PMID',('C304',1),.6,[(-84.3,-34.6),(-88.25,-34.6)])
H('CHG_PMID',('C305',1),.6,[(-80.35,-34.6),(-84.3,-34.6)])
H('CHG_PMID',('C306',1),.4,[(-76.7,-34.6),(-80.35,-34.6)])
# SW1 straight east to L300 pad 1
H('CHG_SW1',('U300',28),.22,[(-87.6,-38.85)])
H('CHG_SW1',('L300',1),.7,[(-83.0,-38.85),(-87.6,-38.85)])
# SYS: neck east, then 0.8 mm south to its capacitors C310/C311
H(SYS,('U300',25),.22,[(-88.9,-40.2),(-88.6,-40.5),(-88.5,-40.9)])
H(SYS,('C310',1),.8,[(-88.5,-43.0),(-88.5,-40.9)])
H(SYS,('C311',1),.8,[(-87.95,-43.6)])
# SW2: neck east past the SYS turn, then 1 mm round the south of L300 pad 1 and under the inductor body to pad 2
H('CHG_SW2',('U300',26),.22,[(-87.6,-39.75),(-87.3,-40.1)])
H('CHG_SW2',('L300',2),1.0,[(-75.0,-39.35),(-77.85,-42.2),(-85.2,-42.2),(-87.2,-40.2)])
# BAT: 0.8 mm from C314 up the channel between R301 and C316 to pins 22/23 (pin 23 on a 0.1 mm stub beside corner pad 24)
H(BP,('C314',1),.8,[(-90.5,-42.3)])
H(BP,('U300',22),.2,[(-90.7,-41.75),(-90.6,-41.95)])
H(BP,('U300',23),.1,[(-90.3,-41.5),(-90.42,-41.85),(-90.45,-41.97)])
# ground under the chip: pin 27 and the grounded control pins 10/11/13 to three plane vias
H(G,('U300',27),.22,[(-90.95,-39.3),('v','inner1')])
H(G,('U300',27),.22,[(-91.62,-39.3),('v','inner1')])
H(G,('U300',27),.22,[(-92.3,-39.3),('v','inner1')])
H(G,('U300',13),.15,[(-92.9,-39.5),(-92.7,-39.3),(-92.3,-39.3)])
H(G,('U300',11),.15,[(-92.85,-38.7),(-92.3,-39.25)])
H(G,('U300',10),.2,[(-93.4,-38.7)])
H('CHG_DPDM',('U300',6),.2,[(-91.9,-36.85),(-92.3,-36.85)])
H('CHG_DPDM',('U300',7),.2,[(-92.3,-36.85)])
# ---- 2. boost power stage (U301 rotated 90) -------------------------------------------------------------------------
H('BOOST_SW',('U301',4),.4,[(-49.25,-39.3),(-49.6,-39.05),(-50.85,-39.05)])
H('BOOST_SW',('U301',9),.25,[(-50.5,-39.05)])
H('BOOST_SW',('L301',2),1.0,[(-51.6,-39.05),(-50.85,-39.05)])
# output: pin 5's leg east to C324 and its bar north to the 1.2 mm bus between the two capacitor rows
H(B5,('C324',1),1.2,[(-46.1,-37.33),(-40.4,-37.33)])
# (U301's L-shaped pads 1/3/5/7 have their port off the copper, which tscircuit's fanout phase rejects as an endpoint:
# their traces start at the other end and finish on the pad)
H(B5,('C324',1),.4,[(-46.1,-38.65),(-47.6,-38.65)])
H(B5,('C328',1),.4,[(-46.1,-37.33),(-48.1,-37.33),(-48.5,-37.75),(-48.5,-38.2)])
for i,x in enumerate([-44.2,-42.3,-40.4]):H(B5,(f'C{325+i}',1),.8,[(x,-37.33)])
for i,x in enumerate([-46.1,-44.2,-42.3,-40.4]):H(B5,(f'C{328+i}',1),.8,[(x,-37.33)])
H(G,('C324',2),.4,[(-46.1,-39.95),(-47.6,-39.95)])
H(G,('C322',2),.25,[(-48.55,-41.6),(-48.55,-40.8)])
H(G,('C324',2),.8,[(-46.1,-39.95)])
# ---- 3. bottom-layer trunks -----------------------------------------------------------------------------------------
# battery +: J98 pin 1 -> four vias west of the pad -> 2 mm bottom trunk (north of the cable notch) -> 1.4 mm along the
# board edge under C310/C311 and the gauge U304 (ground vias sit north of it) -> four vias at C314
H(BP,('J98',1),.5,[(-29.0,-38.6),('v','bottom'),(-29.0,-39.0),(-31.5,-43.6),(-46.9,-43.6),(-49.5,-46.2),(-77.0,-46.2)],bw=2.0)
for y in(-37.9,-37.2,-36.5):H(BP,('J98',1),.5,[(-29.0,y),('v','bottom'),(-29.0,-38.6)],bw=2.0)
H(BP,('C314',1),.6,[(-89.35,-46.45),('v','bottom'),(-89.0,-46.9),(-78.5,-46.9),(-77.0,-46.2)],bw=1.4)
H(BP,('C314',1),.6,[(-89.35,-45.75),('v','bottom'),(-89.35,-46.45)],bw=.8)
H(BP,('C314',1),.5,[(-90.5,-44.75),(-91.25,-44.75),('v','bottom'),(-90.3,-46.6),(-89.0,-46.9)],bw=.8)
H(BP,('C314',1),.45,[(-90.5,-47.15),('v','bottom'),(-89.0,-46.9)],bw=.8)
# system rail: L301 pad 1 -> five vias west of the pad -> 2 mm bottom trunk -> four vias round C310/C311
H(SYS,('L301',1),.5,[(-65.65,-39.4),('v','bottom'),(-65.65,-41.25),(-68.0,-43.6),(-87.0,-43.6)],bw=2.0)
for y in(-40.8,-40.1,-38.7,-38.0):H(SYS,('L301',1),.5,[(-65.65,y),('v','bottom'),(-65.65,-39.4)],bw=2.0)
H(SYS,('C310',1),.5,[(-86.975,-43.25),('v','bottom')])
H(SYS,('C311',1),.5,[(-86.975,-43.95),('v','bottom')])
H(SYS,('C311',1),.5,[(-85.05,-43.25),('v','bottom')])
H(SYS,('C311',1),.5,[(-85.05,-43.95),('v','bottom')])
# battery -: Q300 drain east through the slot between SP301 and J98 pin 1 to J98 pin 2 and SP302
H(BN,('J98',2),1.0,[(-26.1,-34.775),(-32.2,-34.775)])
H(BN,('SP302',1),1.0,[(-26.1,-34.775)])
for i,x in enumerate([-32.275,-32.925,-33.575,-34.225]):H(BN,('Q300',5+i),.4,[(x,-33.3)])
H(BN,('Q300',9),1.0,[(-32.2,-34.775)])
# ground of C316, the gauge U304 and C317 (the only via sites between the trunks)
H(G,('C316',2),.2,[(-89.5,-43.95),('v','inner1')])
H(G,('R301',2),.2,[(-91.95,-43.75),('v','inner1')])
H('CHG_PROG',('U300',20),.15,[(-91.5,-42.0),(-91.3,-42.77)])
H(G,('U304',9),.3,[(-82.6,-45.05),('v','inner1')]);H(G,('U304',4),.2,[(-82.1,-45.3),(-82.6,-45.05)])
H(G,('U304',6),.2,[(-82.9,-45.8)]);H(G,('U304',1),.2,[(-82.3,-46.55)])
H(G,('C317',2),.25,[(-79.48,-45.4),('v','inner1')])
if STAGE>=4:
 # ---- 4. boost input capacitors, load switches ------------------------------------------------------------------
 A(SYS,('C312',1),('L301',1),w=.8);A(SYS,('C320',1),('C312',1),w=.8);A(SYS,('C313',1),('L301',1),w=.4)
 # ground of the small parts over the battery trunk (no via site of their own once the signals are in)
 H(G,('C335',2),.2,[(-49.98,-45.7)]);Dr(('C334',2),w=.2);Dr(('C340',2),w=.2);Dr(('C336',2),w=.2)
 # load switches U302/U305 (0.5 mm pitch, by hand). ON (pin 3) leaves west to a via in the channel beside the output
 # capacitors and runs on the bottom under the chips; VBIAS (pin 4) joins the input: directly at U302, by a bottom
 # hop round the ON via at U305; the exposed pads and pin 5 share one plane via between the chips and one south
 H(EN,('U305',3),.15,[(-39.25,-39.7),('v','bottom'),(-38.6,-39.1),(-38.6,-37.8),(-39.25,-37.15)])
 H(EN,('U302',3),.15,[(-39.25,-37.15),('v','bottom')])
 H(B5,('U302',4),.2,[(-39.9,-37.8)])
 H(B5,('U305',4),.15,[(-39.25,-40.4),('v','bottom'),(-39.95,-40.4),(-39.95,-39.0),(-39.25,-38.75),('v','top')])
 H(B5,('U305',1),.28,[(-39.25,-38.75),(-39.9,-38.75)]);H(B5,('U305',2),.28,[(-39.25,-38.95),(-39.9,-38.8)])
 H(G,('U302',9),.3,[(-37.6,-38.175),('v','inner1')]);H(G,('U305',9),.3,[(-37.6,-38.175)])
 H(G,('U305',9),.3,[(-37.6,-40.85),('v','inner1')])
 H(G,('U302',5),.2,[(-37.3,-37.5)]);H(G,('U305',5),.2,[(-37.3,-40.05)])
 # module 5 V: two vias east of U305, then the trunk to the module connector's 5 V pins J1.77-87 (one copper strip)
 H(M5,('U305',7),.28,[(-36.0,-39.25),('v','bottom'),(-35.95,-38.55)],bw=.8)
 # bottom north out of the strip, inner2 under the speaker pair, bottom north-west to (-63.5,-17.5). The band
 # y -17..-11 is full on every layer (button lines on top, PCIe lanes and the NVMe clock on the bottom with inner2
 # as their reference): the trunk crosses it on inner1, west of the PCIe via field where the top carries only two
 # button lines, then rises west of the pins. Three vias at every layer change.
 H(M5,('U305',8),.5,[(-35.95,-38.55),('v','bottom'),(-35.0,-37.6),(-35.0,-34.0),(-35.4,-33.0),('v','inner2'),(-35.4,-29.5),('v','bottom'),(-37.5,-28.6),(-63.5,-17.5),('v','inner1'),
  (-63.5,-11.0),(-61.5,-9.0),(-60.4,-9.0),('v','top'),(-58.5,-8.9)],bw=.8,twins=2)
 # system 5 V out of U302: two vias east of pins 7/8
 H(V5,('U302',8),.28,[(-35.95,-36.05),('v','bottom'),(-35.95,-36.7)],bw=.5)
 H(V5,('U302',7),.28,[(-35.95,-36.7),('v','bottom')])
 A('SW5M_CT',('U305',6),('C340',1),w=.15,m=4,maxvias=3);A('SW5_CT',('U302',6),('C336',1),w=.15,m=4,maxvias=3)
 A('CHG_LED_A',('R306',2),('D300',1),w=.15,m=3);A(SYS,('R306',1),None,w=.2,m=4,step=.1)
 A(B5,('U302',1),('C331',1),w=.28);A(B5,('U302',2),('C331',1),w=.28)
 J(V5,('C337',),(.5,.3),m=4,layers=TBI,maxvias=3,twins=1)
 A(M5,('C341',1),('U305',7),w=.3,m=3)
 A(BP,('SP301',1),(-29.0,-36.5,'bottom'),w=.6,twins=2,m=3)
 A(BP,('C315',1),None,w=.6,twins=1,m=3);A(BP,('Q300',4),None,w=.2)
if STAGE>=5:
 # ---- 5. local small signals ------------------------------------------------------------------------------------
 A('CHG_BTST1',('U300',4),('C307',1),w=.15);A('CHG_SW1',('C307',2),(-85.0,-38.85,'top'),w=.2,m=3)
 A('CHG_REGN',('U300',5),('C309',1),w=.2);A('CHG_REGN',('R304',1),None,w=.2);A('CHG_REGN',('R302',1),None,w=.2,m=4)
 A('CTP_SCL',('U304',7),('U300',14),w=.15,m=4,layers=TBI,maxvias=4);A('CTP_SDA',('U304',8),('U300',15),w=.15,m=4,layers=TBI,maxvias=4)
 A('CHG_TS',('U300',16),('R305',1),w=.15);A('CHG_TS',('R304',2),None,w=.15);A('CHG_TS',('TH300',1),None,w=.15)
 A('CHG_ILIM',('U300',17),('R302',2),w=.15);A('CHG_ILIM',('R303',1),None,w=.15)
 A('CHG_BATP',('U300',18),('R300',2),w=.15);A(BP,('R300',1),None,w=.2)
 A('CHG_BTST2',('U300',19),('C308',1),w=.15);A('CHG_SW2',('C308',2),(-84.0,-42.2,'top'),w=.2,m=3)
 A('CHG_SDRV',('U300',24),('C316',1),w=.2)
 A(VB,('U300',8),None,w=.15);A(VB,('C302',1),('U300',9),w=.2,m=3);A(VB,('C302',1),None,w=.4)
 A('BOOST_BST',('U301',8),('C323',1),w=.2);A('BOOST_SW',('C323',2),(-52.6,-38.0,'top'),w=.2)
 A('BOOST_VCC',('U301',11),('C322',1),w=.2)
 A('BOOST_COMP',('U301',2),('R323',1),w=.15);A('BOOST_COMP_RC',('R323',2),('C334',1),w=.15);A('BOOST_COMP_RC',('C335',1),None,w=.15)
 A('BOOST_FB',('R320',2),(-49.65,-40.55,'top'),w=.15);A('BOOST_FB',('R321',1),None,w=.15);A('BOOST_FB',('R322',1),None,w=.15)
 A(B5,('R320',1),None,w=.2)
 A(EN,('R324',2),None,w=.15,m=3);A(EN,('U301',6),None,w=.15,m=3)
 A(SYS,('C321',1),(-49.65,-38.05,'top'),w=.2,tag='pin7');A(SYS,('C321',1),None,w=.3,m=3,step=.1)
 A(SYS,('U303',3),None,w=.4,m=8,step=.1,layers=TBI,maxvias=4,secs=600);A(SYS,('U303',1),None,w=.4,m=4);A(SYS,('C338',1),None,w=.4,m=4)
 A('AON_3V3',('U303',5),('C339',1),w=.4);A('AON_3V3',('R324',1),None,w=.2,m=3)
 A(BP,('U304',3),('U304',2),w=.2);A(BP,('U304',2),('C317',1),w=.2);A(BP,('C317',1),None,w=.3,m=3)
if STAGE>=6:
 # ---- 6. ground drops (after the signals: a drop only needs a free via site near its pad) -------------------------------------------------------------------------------------------
 two={'C300','C303','C304','C305','C306','C310','C311','C314','C312','C320','C337','C341','C315'}|{f'C{i}'for i in range(324,332)}
 done={('U301',3),('R301',2),('C316',2),('U304',9),('U304',4),('U304',6),('U304',1),('C317',2),('U302',9),('U305',9),('U302',5),('U305',5),('U300',27),('U300',13),('U300',11),('U300',10),('C335',2),('C334',2),('C340',2),('C336',2)}
 gp=sorted(k for k,v in c.port_nets.items()if k[0]in NEW and'GND'in v and k not in done)
 for k in gp:Dr(k,n=2 if k[0]in two or k in(('Q300',1),('Q300',3),('U301',3))else 1,w=.3 if k[0][0]=='C'else .2)
if STAGE>=7:
 # ---- 7. long rails ---------------------------------------------------------------------------------------------
 LONG=dict(layers=TBI,maxvias=6,step=.1,secs=1500,hw=1.6)
 # module 5 V: U305 -> the module connector's 5 V pins J1.77-87 (their pads are one copper strip already)
 # system 5 V: U302 -> audio/display island -> U110 -> U15/U222 -> U20 -> U21
 for comps in[('U71','U232','U233','L231','C744','C745','C746','C747','C2309','C2329'),('U110','C1100'),('U15','U222','C150','C151','C2220'),('C200',),('C201',),('C202',),('C203',)]:
  J(V5,comps,(.8,.6,.5,.4,.3),m=10,twins=1,**LONG)
 # USB-C VBUS -> charger input
 A(VB,('C1900',1),None,w=.6,m=10,twins=0,**LONG)
 # always-on 3.3 V -> the power MCU's rail (C934)
 A('AON_3V3',('C339',1),('C934',1),w=.4,m=6,layers=TB,maxvias=4,step=.1,secs=900)
 A(EN,('U97',25),('R324',2),w=.15,m=8,layers=TBI,maxvias=8,step=.1,secs=900,hw=2.)
 A('CHG_STAT',('U300',1),('D300',2),w=.15,m=5,layers=TBI,maxvias=6,step=.1,secs=900,hw=1.3)
 # charger I2C on the module's I2C1 (the touch panel's bus); the gauge taps the charger's pins
 for n,pc,pg,pj in(('CTP_SCL',14,7,56),('CTP_SDA',15,8,58)):
  # the goal is the bus copper already on the board, never this plan's own gauge link
  NETPTS[n]=list((q['x'],q['y'],q['layer'])for t in c.j if t['type']=='pcb_trace'and c.trace_nets[t['pcb_trace_id']]==n for q in t['route']if q['route_type']=='wire'and q['layer']in('top','bottom')and q['x']<-30)
  # the tap is a searched route kept in i2c-tap-routes.json (scripts/plan_power_i2c_tap.py): two legs over the bottom layer
  if os.environ.get('POWER_DUMP'):continue
  add(n,('U300',pc),json.loads((E/'i2c-tap-routes.json').read_text())[n],'search')
if STAGE>=8:
 # ---- 8. old ground islands the new copper cut off from the pour: one plane via per island ------------------------
 # (tscircuit's pour check wants every ground pin in one copper island; found with scripts/list_ground_islands.mts)
 for isl in[('C615','C710','C711','C1103'),('C1100','C634','C644'),('C202','C203'),('C640','C647'),('C200',)]:
  for comp in isl:
   a=P((comp,2))
   try:r=route1(c.objects,'GND',a,(a[0],a[1],'inner1'),['top','inner1'],1,width=.25,bounds=(a[0]-3,a[1]-3,a[0]+3,a[1]+3),step=.05,goal_is_plane=True,plane_geometry=GNDPLANE,max_nodes=2_000_000,max_seconds=120,via_wire_gap=.351);add('GND',(comp,2),r,'drop');break
   except(RuntimeError,AssertionError):pass
  else:fail(f'island {isl}',RuntimeError('no plane via site'))
if os.environ.get('POWER_DUMP'):
 import pickle;pickle.dump(c.objects,open(os.environ['POWER_DUMP'],'wb'))
