"""Netlist + part catalogue for the carrier's MIPI DSI panel (Formike KWH070KQ40-F07, 7" 1024x600 IPS, EK79007AD +
EK73215B): a 30-pin 0.5 mm FPC connector fed straight from the module's DSI1 (4 lanes), the panel bias rails from a
TPS65105 (AVDD, VGH, VGL, VCOM; the panel does not make them) and a TPS61165 constant-current backlight driver. Every
part is in JLCPCB stock; Basic-library parts wherever the value allows. All parts sit on the top side (single-sided
assembly). Shared by the placer, the planner and the verifier.

Panel datasheet (SPEC-KWH070KQ40-F07 v1.0, 2018-05-25) values used:
  AVDD 9.6 V (9.4-9.8), VGH 18 V (17-19), VGL -6.0 V (-6.6 to -5.4), VCOM 3.15 V (2.85-3.45), VDD 3.3 V (3.0-3.6;
  the pin table labels pins 28/29 "VDD(1.8V)" while the electrical table gives 3.0-3.6 V with 5.0 V absolute maximum:
  3.3 V is used, confirm with the vendor), backlight 27 LEDs, 180 mA, 8.4-10.2 V.
"""
import re
from pathlib import Path
R=Path(__file__).resolve().parents[1]
# part key -> (import path relative to studies/, exported symbol, footprint file, JLC part, Basic library?)
LIB={'FPC30':('../imports/display/C2856808','FPC_05F_30PH20','imports/display/C2856808.tsx','C2856808',False),
 'TPS65105':('../imports/display/C181658','TPS65105PWPR','imports/display/C181658.tsx','C181658',False),
 'TPS2051B':('../imports/models/C24593','TPS2051BDBVR','imports/models/C24593.tsx','C24593',False),
 'TPS61165':('../imports/backlight/C58756','TPS61165DBVR','imports/backlight/C58756.tsx','C58756',False),
 'BAT54S':('../imports/display/C8592','BAT54S_KL4','imports/display/C8592.tsx','C8592',False),
 'SS14':('../imports/SS14','SS14','imports/SS14.tsx','C2480',True),
 'L4u7':('../imports/SWPA6045S4R7MT','SWPA6045S4R7MT','imports/SWPA6045S4R7MT.tsx','C78804',False),
 'L22u':('../imports/backlight/C83454','SWPA6045S220MT','imports/backlight/C83454.tsx','C83454',False),
 'C100n':('../imports/models/C1525','CL05B104KO5NNNC','imports/models/C1525.tsx','C1525',True),
 'C220n':('../imports/display/C16772','CL05B224KO5NNNC','imports/display/C16772.tsx','C16772',True),
 'C220n50':('../imports/display/C5378','CL21B224KBFNNNE','imports/display/C5378.tsx','C5378',True),
 'C22u':('../imports/display/C45783','CL21A226MAQNNNE','imports/display/C45783.tsx','C45783',True),
 'C4u7':('../imports/display/C1779','CL21A475KAQNNNE','imports/display/C1779.tsx','C1779',True),
 'C1u':('../imports/models/C15849','CL10A105KB8NNNC','imports/models/C15849.tsx','C15849',True),
 'C1n':('../imports/display/C1523','A_0402B102K500NT','imports/display/C1523.tsx','C1523',True),
 'C2n2':('../imports/display/C1604','A_0603B222K500NT','imports/display/C1604.tsx','C1604',True),
 'C10p':('../imports/display/C32949','CL05C100JB5NNNC','imports/display/C32949.tsx','C32949',True),
 'R100k':('../imports/models/C25741','A_0402WGF1003TCE','imports/models/C25741.tsx','C25741',True),
 'R200k':('../imports/display/C25764','A_0402WGF2003TCE','imports/display/C25764.tsx','C25764',True),
 'R47k':('../imports/display/C25792','A_0402WGF4702TCE','imports/display/C25792.tsx','C25792',True),
 'R15k':('../imports/display/C25756','A_0402WGF1502TCE','imports/display/C25756.tsx','C25756',True),
 'R4k7':('../imports/display/C25900','A_0402WGF4701TCE','imports/display/C25900.tsx','C25900',True),
 'R348k':('../imports/display/C25780','A_0402WGF3483TCE','imports/display/C25780.tsx','C25780',False),
 'R499k':('../imports/display/C25793','A_0402WGF4993TCE','imports/display/C25793.tsx','C25793',False),
 'R205k':('../imports/display/C26997','A_0402WGF2053TCE','imports/display/C26997.tsx','C26997',False),
 'R1R1':('../imports/display/C2930139','FRC0603F1R10TS','imports/display/C2930139.tsx','C2930139',False),
 # bare 1.0 mm copper test pad (no part, nothing to assemble): SWD probe points
 'TP1':('../imports/testpad/TP1','TestPad1','imports/testpad/TP1.tsx','',False),
 'TP07':('../imports/testpad/TP07','TestPad07','imports/testpad/TP07.tsx','',False),
 'TP15':('../imports/testpad/TP15','TestPad15','imports/testpad/TP15.tsx','',False),
 'R10k':('../imports/models/C25744','A_0402WGF1002TCE','imports/models/C25744.tsx','C25744',True)}
V3='CTRL_3V3'
# J120: the panel's 30-pin tail (datasheet pin table). U/D low and L/R high as on the RGB design (scan direction is
# confirmed on the first panel); STBYB high (display on; the driver controls reset only); VDD on CTRL_3V3.
DSI=['DSI1_D3_P','DSI1_D3_N','DSI1_D2_P','DSI1_D2_N','DSI1_CLK_P','DSI1_CLK_N','DSI1_D1_P','DSI1_D1_N','DSI1_D0_P','DSI1_D0_N']
panel={1:'LCD_LED_A',2:'LCD_LED_A',3:'LCD_VGH',4:'LCD_VGL',5:'GND',6:V3,7:'LCD_LED_K',8:'LCD_LED_K',9:'LCD_AVDD',10:'GND',
 11:DSI[0],12:DSI[1],13:'GND',14:DSI[2],15:DSI[3],16:'GND',17:DSI[4],18:DSI[5],19:'GND',20:DSI[6],21:DSI[7],22:'GND',
 23:DSI[8],24:DSI[9],25:'GND',26:V3,27:'LCD_RESET_N',28:V3,29:V3,30:'LCD_VCOM'}
# TPS65105 (HTSSOP-24): boost VO1 = AVDD, negative charge pump VO2 = VGL (external BAT54S pair), positive charge pump
# VO3 = VGH in doubler mode (C2+ open, C2-/MODE grounded), VCOM buffer from an AVDD divider; the linear regulator
# controller is unused (BASE to VIN, ENR and FB4 grounded). Datasheet SLVS496D section 9.2.2:
#   VO1 = 1.146 (1 + 348k/47k) = 9.63 V          (Basic 47k; feed-forward 10 pF: zero at 1/(2 pi 348k 10p) = 46 kHz)
#   VO2 = -1.213 x 499k/100k = -6.05 V            (R4 = 100k within the 40-120k range)
#   VO3 = 1.214 (1 + 205k/15k) = 17.8 V           (doubler: 2 x 9.63 V less diode/switch drops keeps ~1 V headroom)
#   VCOM = 9.63 x 100k/(200k+100k) = 3.21 V       (Basic 200k/100k; 1 nF on VCOMIN, 1 uF on VCOM)
# The TPS65105 (1.37 A switch limit, smaller-load version of the TPS65100) has the better JLC stock; the panel's
# AVDD/VGH/VGL loads are tens of mA.
tps={1:'LCD_BIAS_FB',2:'GND',3:'LCD_BIAS_VIN',4:'LCD_BIAS_VIN',5:'LCD_BIAS_SW',6:'LCD_BIAS_SW',7:'GND',8:'GND',9:'LCD_AVDD',
 10:'LCD_VCOM',11:'LCD_VCOM_SET',12:'LCD_BIAS_FBP',13:'LCD_VGH',15:'GND',16:'LCD_VGH_C1P',17:'LCD_VGH_C1N',18:'LCD_BIAS_DRVN',
 19:'GND',20:'LCD_BIAS_REF',21:'LCD_BIAS_FBN',22:'LCD_BIAS_COMP',23:'GND',24:'LCD_BIAS_VIN',25:'GND'}
# TPS61165 (SOT-23-6): 1 VIN, 2 CTRL, 3 SW, 4 GND, 5 COMP, 6 FB. 200 mV / 1.1 ohm = 182 mA (panel: 180 mA typ).
# CTRL is the module's PWM pin (CM4 GPIO18, J1.49) with a 100k pull-down: backlight off until Linux drives it.
bl={1:'SYS_5V',2:'LCD_BL_PWM',3:'LCD_BL_SW',4:'GND',5:'LCD_BL_COMP',6:'LCD_LED_K'}
# name -> (part, {pin: net}, placement anchor: ('xy',x,y) or (component,pin))
# bias boost stage in U231's pin order (north row, east to west: FB, GND, VIN, VIN, SW, SW, GND, GND, AVDD, VCOM...):
# U231's west side: the VCOM_SET divider (R2317/R2318/C2327) in the pocket over pins 10-12 under the AVDD feed, the FBP
# divider (R2315/R2316) on U231's west edge, the rest where they routed before the bias stage moved west.
# backlight boost (U233, L231, D232) east of J120 beside the SYS_5V source (U71's input caps), on empty board: LED_A
# and LED_K run back to J120's west pins on the bottom under J120. L230 VIN pad east over pins 3-4 and SW pad over pins 5-6, D230 west of it (anode at L230's SW pad, cathode/AVDD
# west), so VIN, SW and AVDD reach their pins on top without crossing (the DSI lanes under this strip leave no room
# for vias north of the pin row); U232 and C2310 east by L230's VIN pad; the FB divider south-east of pin 1
P={'J120':('FPC30',panel,('xy',32.,-45.)),
 'U231':('TPS65105',tps,('xy',12.,-41.5,180)),
 'U232':('TPS2051B',{5:'SYS_5V',4:V3,1:'LCD_BIAS_VIN',2:'GND'},('xy',22.5,-33.5)),
 'L230':('L4u7',{1:'LCD_BIAS_VIN',2:'LCD_BIAS_SW'},('xy',14.6,-33.6,180)),
 'D230':('SS14',{2:'LCD_BIAS_SW',1:'LCD_AVDD'},('xy',7.45,-33.6,0)),
 'D231':('BAT54S',{1:'LCD_VGL',3:'LCD_VGL_PUMP',2:'GND'},('xy',6.01,-43.37,270)),
 'C2309':('C100n',{1:'SYS_5V',2:'GND'},('U232',5)),'C2310':('C22u',{1:'LCD_BIAS_VIN',2:'GND'},('xy',20.3,-33.6)),
 'C2311':('C100n',{1:'LCD_BIAS_VIN',2:'GND'},('U231',4)),
 'C2312':('C22u',{1:'LCD_AVDD',2:'GND'},('D230',1)),'C2313':('C22u',{1:'LCD_AVDD',2:'GND'},('D230',1)),
 'R2311':('R348k',{1:'LCD_AVDD',2:'LCD_BIAS_FB'},('xy',17.3,-40.2)),'R2312':('R47k',{1:'LCD_BIAS_FB',2:'GND'},('xy',17.3,-41.6)),
 'C2314':('C10p',{1:'LCD_AVDD',2:'LCD_BIAS_FB'},('xy',18.6,-40.2)),
 'R2319':('R4k7',{1:'LCD_BIAS_COMP',2:'LCD_BIAS_COMP_RC'},('xy',14.21,-46.12,0)),'C2316':('C2n2',{1:'LCD_BIAS_COMP_RC',2:'GND'},('xy',16.98,-44.87,90)),
 'C2321':('C220n',{1:'LCD_BIAS_REF',2:'GND'},('xy',12.47,-46.57,90)),
 'C2322':('C220n50',{1:'LCD_BIAS_DRVN',2:'LCD_VGL_PUMP'},('xy',9.76,-46.68,0)),'C2323':('C220n50',{1:'LCD_VGL',2:'GND'},('xy',3.2,-43.87,90)),
 'R2313':('R499k',{1:'LCD_VGL',2:'LCD_BIAS_FBN'},('xy',16.41,-46.89,0)),'R2314':('R100k',{1:'LCD_BIAS_FBN',2:'LCD_BIAS_REF'},('xy',17.61,-42.89,0)),
 'C2324':('C220n50',{1:'LCD_VGH_C1P',2:'LCD_VGH_C1N'},('xy',4.0,-46.7)),'C2326':('C220n50',{1:'LCD_VGH',2:'GND'},('xy',1.24,-45.37,90)),
 'R2315':('R205k',{1:'LCD_VGH',2:'LCD_BIAS_FBP'},('xy',7.2,-40.25,90)),'R2316':('R15k',{1:'LCD_BIAS_FBP',2:'GND'},('xy',5.6,-39.92,180)),
 'R2317':('R200k',{1:'LCD_AVDD',2:'LCD_VCOM_SET'},('xy',9.68,-36.3,270)),'R2318':('R100k',{1:'LCD_VCOM_SET',2:'GND'},('xy',8.53,-36.35,90)),
 'C2327':('C1n',{1:'LCD_VCOM_SET',2:'GND'},('xy',7.38,-36.4,90)),'C2328':('C1u',{1:'LCD_VCOM',2:'GND'},('xy',0.62,-41.35,0)),
 'U233':('TPS61165',bl,('xy',46.8,-41.0,0)),
 'L231':('L22u',{1:'SYS_5V',2:'LCD_BL_SW'},('xy',52.2,-37.0,270)),
 'D232':('SS14',{2:'LCD_BL_SW',1:'LCD_LED_A'},('xy',52.0,-42.8,180)),
 'C2329':('C4u7',{1:'SYS_5V',2:'GND'},('U233',1)),'C2330':('C1u',{1:'LCD_LED_A',2:'GND'},('D232',1)),
 'C2331':('C220n',{1:'LCD_BL_COMP',2:'GND'},('U233',5)),'R2320':('R1R1',{1:'LCD_LED_K',2:'GND'},('U233',6)),
 'R2321':('R100k',{1:'LCD_BL_PWM',2:'GND'},('U233',2)),
 'C2307':('C1u',{1:V3,2:'GND'},('J120',28)),'C2308':('C100n',{1:V3,2:'GND'},('J120',29)),
 'R2322':('R100k',{1:'LCD_RESET_N',2:'GND'},('J120',27))}
# capacitive touch glass on J121 (10-pin 0.5 mm FPC, GT911 controller; the F07 panel itself has no touch): its I2C
# is the module's I2C1 (GPIO2 SDA J1.58, GPIO3 SCL J1.56: Linux i2c-1), INT on GPIO27 (J1.48), RESET on GPIO22
# (J1.46). (SDA0/SCL0 J1.82/80 and GPIO23 J1.47 have no free escape past the module 3.3 V and LCD copper.) VDD from the module's 3.3 V output (J1.84/86), so the glass is unpowered
# whenever the module is and never back-feeds the module's I2C pins. No carrier pull-ups: the module pulls GPIO2/3 up
# with 1.8k to VCCIO6 (= GPIO_VREF J1.78 = MODULE_3V3 here), as a CM4 does; 100 nF at the connector. J121's nets are
# renamed onto the module's in the study (REMAP).
P.update({'C2332':('C100n',{1:'MODULE_3V3',2:'GND'},('xy',73.11,-1.47,0))})   # above pins 7-9, clear of 2-5's exits
REMAP={'J121':{2:'CTP_SDA',3:'CTP_SCL',4:'CTP_RESET',5:'CTP_INT',7:'MODULE_3V3',8:'MODULE_3V3'}}
# SWD probe pads beside the STM32 power MCU (bare copper, top side): clock, data, reset, its supply (probe reference)
# and ground; NRST sits on AON_FAULT_N (with PA8). SWDIO's pad sits right above PA13 (pin 34), inside the USB pair's
# escapes, where the placer's spot (past them) had no way in: a 0.7 mm disk (TP07) right of the column above VSS pin 35,
# which keeps a 0.15 mm ground line from pin 35 up to C932's ground pad (the DSI pair below forbids a via there), fixed ('fix'). The RP2040 (U60) gets none: its SWCLK/SWDIO pins (24/25) sit
# between their neighbours' escape vias with no room out, and it is flashed over USB (BOOTSEL, SW60/SW61) anyway.
for _n,_m in(('TP97',[('POWER_SWCLK',('U97',37)),('POWER_SWDIO',('fix',-13.72,-29.35,0)),('AON_FAULT_N',('U97',29)),('AON_3V3',('U97',36)),('GND',('U97',37))]),):
 for _i,(_net,_anc) in enumerate(_m):P[f'{_n}{_i+1}']=('TP07'if _net=='POWER_SWDIO'else'TP1',{1:_net},_anc)
# haptic motors (LRA or ERM, wired): 1.5 mm solder pads on the DRV2605L outputs, beside each driver
for _n,_u,_side in(('TP64','U64','LEFT'),('TP65','U65','RIGHT')):
 P[_n+'1']=('TP15',{1:f'HAPTIC_{_side}_OUT_P'},(_u,7));P[_n+'2']=('TP15',{1:f'HAPTIC_{_side}_OUT_N'},(_u,9))
# USB2517 VBUS_DET (U10.44, HUB_ATTACH_ENABLE): the hub sits behind the module's always-present host port, so it is
# pulled up to the hub's 3.3 V (10k) and attaches as soon as it is powered
P['R2325']=('R10k',{1:'HUB_ATTACH_ENABLE',2:'HUB_3V3'},('U10',44))
# module pins: panel reset on CM4 GPIO24 (J1.45), backlight PWM on CM4 GPIO18 (J1.49, PWM0); touch RESET on GPIO22
# (J1.46), INT on GPIO27 (J1.48), I2C1 SDA/SCL on GPIO2/GPIO3 (J1.58/J1.56)
JOINS=[('.J1 > .pin45','net.LCD_RESET_N'),('.J1 > .pin49','net.LCD_BL_PWM'),('.J1 > .pin46','net.CTP_RESET'),('.J1 > .pin48','net.CTP_INT'),('.J1 > .pin58','net.CTP_SDA'),('.J1 > .pin56','net.CTP_SCL')]
def pads(part):
 """smtpad list [(pin,x,y,w,h)] in footprint coordinates, from the imported TSX"""
 src=(R/LIB[part][2]).read_text();out=[]
 for m in re.finditer(r'<smtpad ([^>]*)/>',src):
  a=m.group(1);g=lambda k:re.search(k+r'="([-0-9.]+)mm"',a)
  pin=int(re.search(r'portHints=\{\["pin(\d+)"',a).group(1))
  if g('width'):w,h=float(g('width').group(1)),float(g('height').group(1))
  else:w=h=2*float(g('radius').group(1))
  out.append((pin,float(g('pcbX').group(1)),float(g('pcbY').group(1)),w,h))
 return out
def courtyard(part):
 """courtyard outline [(x,y)] in footprint coordinates"""
 import json as _j
 src=(R/LIB[part][2]).read_text();m=re.search(r'<courtyardoutline outline=\{(\[[^\]]*\])\}',src)
 return [(q['x'],q['y']) for q in _j.loads(m.group(1))]
