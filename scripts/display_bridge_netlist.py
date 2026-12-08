"""Netlist + part catalogue for the carrier display bridge (ICN6211, DSI1 -> 24-bit RGB on J120) and the LCD bias
supply (TPS65150 from SYS_5V through a TPS2051B switch). Shared by the placer, the planner and the verifier."""
import re
from pathlib import Path
R=Path(__file__).resolve().parents[1]
# part key -> (import path relative to studies/, exported symbol, footprint file, value note)
LIB={'ICN6211':('../imports/display/C246085','ICN6211','imports/display/C246085.tsx','C246085'),
 'TPS65150':('../imports/display/C140349','TPS65150PWPR','imports/display/C140349.tsx','C140349'),
 'TPS2051B':('../imports/models/C24593','TPS2051BDBVR','imports/models/C24593.tsx','C24593'),
 'BAT54S':('../imports/display/C8592','BAT54S_KL4','imports/display/C8592.tsx','C8592'),
 'SS14':('../imports/SS14','SS14','imports/SS14.tsx','C2480'),
 'L4u7':('../imports/SWPA6045S4R7MT','SWPA6045S4R7MT','imports/SWPA6045S4R7MT.tsx','C78804'),
 'C100n':('../imports/models/C1525','CL05B104KO5NNNC','imports/models/C1525.tsx','C1525'),
 'C10n':('../imports/models/C15195','CL05B103KB5NNNC','imports/models/C15195.tsx','C15195'),
 'C1u':('../imports/models/C15849','CL10A105KB8NNNC','imports/models/C15849.tsx','C15849'),
 'C10u':('../imports/models/C15850','CL21A106KAYNNNE','imports/models/C15850.tsx','C15850'),
 'C330n':('../imports/display/C7419419','FCC0603B334K500CT','imports/display/C7419419.tsx','C7419419'),
 'C220n':('../imports/display/C16772','CL05B224KO5NNNC','imports/display/C16772.tsx','C16772'),
 'C22p':('../imports/display/C70464','CL05C220JB5NNNC','imports/display/C70464.tsx','C70464'),
 'C2n2':('../imports/display/C84703','CL05B222KB5NNNC','imports/display/C84703.tsx','C84703'),
 'C1n':('../imports/display/C14442','CL05B102KB5NNNC','imports/display/C14442.tsx','C14442'),
 'R10k':('../imports/models/C25744','A_0402WGF1002TCE','imports/models/C25744.tsx','C25744'),
 'R100k':('../imports/models/C25741','A_0402WGF1003TCE','imports/models/C25741.tsx','C25741'),
 'R560k':('../imports/display/C132339','A_0402WGF5603TCE','imports/display/C132339.tsx','C132339'),
 'R75k':('../imports/display/C25798','A_0402WGF7502TCE','imports/display/C25798.tsx','C25798'),
 'R750k':('../imports/display/C122545','A_0402WGF7503TCE','imports/display/C122545.tsx','C122545'),
 'R150k':('../imports/display/C25755','A_0402WGF1503TCE','imports/display/C25755.tsx','C25755'),
 'R56k':('../imports/display/C25796','A_0402WGF5602TCE','imports/display/C25796.tsx','C25796'),
 'R330k':('../imports/display/C25778','A_0402WGF3303TCE','imports/display/C25778.tsx','C25778'),
 'R180k':('../imports/display/C25760','A_0402WGF1803TCE','imports/display/C25760.tsx','C25760')}
V3='CTRL_3V3'
# Two DSI1 data lanes (D0, D1) plus the clock: the ER-TFT070-6 is 1024x600; at ~51 MHz x 24 bpp that is ~1.23 Gbps,
# ~650 Mbps per lane with packet overhead (ICN6211: up to 1 Gbps per lane; data-lanes = <1 2> in the device tree). The
# module's DSI1 lane rate must reach that too. U230 pins 20-23 (D2/D3) and
# the module's DSI1_D2/D3 pins stay unconnected: ten lines did not fit out of the J2 pocket with one-at-a-time routing.
LANES=2
DSI=['DSI1_D0_P','DSI1_D0_N','DSI1_D1_P','DSI1_D1_N','DSI1_CLK_P','DSI1_CLK_N','DSI1_D2_P','DSI1_D2_N','DSI1_D3_P','DSI1_D3_N']
DATA_PINS=[29,30,31,32,33,34,36,37,38,39,41,42,43,44,45,46,47,48,1,2,4,5,6,7]   # ICN6211 DATA0..DATA23
# Red and blue are swapped at the bridge: DATA0..7 drive the panel's R0..R7 and DATA16..23 its B0..B7, and the driver
# swaps them back (devicetree `blue-and-red-swap` in the upstream chipone-icn6211 driver; confirm the target kernel has it). With the swap the bridge's
# pin ring, read counter-clockwise on the board, runs B7..B0 G7..G0 R7..R0 DE VSYNC HSYNC, the order of J120's pads,
# so the fan-out between them needs no crossings; without it the colour groups cross each other.
RGB=[f'LCD_R{i}'for i in range(8)]+[f'LCD_G{i}'for i in range(8)]+[f'LCD_B{i}'for i in range(8)]
icn={3:V3,12:V3,24:V3,35:'GND',49:'GND',8:'GND',13:'GND',40:'LCD_BRIDGE_VCORE',11:'LCD_BRIDGE_EN',9:'LCD_BRIDGE_SCL',10:'LCD_BRIDGE_SDA',
 25:'LCD_DCLK',26:'LCD_HSYNC',27:'LCD_VSYNC',28:'LCD_DE',**{14+i:n for i,n in enumerate(DSI[:LANES*2+2])},**dict(zip(DATA_PINS,RGB))}
tps={1:'LCD_BIAS_FB',2:'LCD_BIAS_DLY1',3:'LCD_BIAS_DLY2',4:'LCD_BIAS_VIN',5:'LCD_BIAS_SW',6:'LCD_BIAS_SW',7:'GND',8:'GND',9:'LCD_AVDD',10:'LCD_VCOM',
 11:'LCD_VCOM_SET',12:'LCD_BIAS_FBP',13:'LCD_BIAS_VIN',14:'LCD_BIAS_ADJ',15:'LCD_VGH',16:'LCD_VGH_CPI',17:'LCD_BIAS_DRVP',18:'LCD_BIAS_DRVN',19:'GND',
 20:'LCD_BIAS_REF',21:'LCD_BIAS_FBN',22:'LCD_BIAS_COMP',24:'LCD_BIAS_FDLY',25:'GND'}
# name -> (part, {pin: net}, placement anchor: ('xy',x,y) or (component,pin))
# U230 sits east of J120 (rotation 180: DSI face north, RGB faces west/south/east) so the 24 RGB lines fan out on the
# bottom layer over J120 without crossings (see the red/blue swap note above); the bias cluster moves east of it
P={'U230':('ICN6211',icn,('xy',27.,-22.8)),   # north face 0.8 mm below the CTRL_BTN_B_N inner1 line's via limit
 'U231':('TPS65150',tps,('xy',50.,-24.)),
 'U232':('TPS2051B',{5:'SYS_5V',4:V3,1:'LCD_BIAS_VIN',2:'GND'},('xy',46.,-31.)),
 'L230':('L4u7',{1:'LCD_BIAS_VIN',2:'LCD_BIAS_SW'},('U231',5)),
 'D230':('SS14',{2:'LCD_BIAS_SW',1:'LCD_AVDD'},('U231',6)),
 'D231':('BAT54S',{1:'LCD_VGL',3:'LCD_VGL_PUMP',2:'GND'},('U231',18)),
 'D232':('BAT54S',{1:'LCD_AVDD',3:'LCD_VGH_PUMP',2:'LCD_VGH_CPI'},('U231',17)),
 'C2301':('C100n',{1:V3,2:'GND'},('U230',3)),'C2302':('C100n',{1:V3,2:'GND'},('U230',12)),'C2303':('C100n',{1:V3,2:'GND'},('U230',24)),
 'C2304':('C10u',{1:V3,2:'GND'},('U230',12)),'C2305':('C1u',{1:'LCD_BRIDGE_VCORE',2:'GND'},('xy',23.6,-29.6)),
 'R2301':('R100k',{1:V3,2:'LCD_BRIDGE_EN'},('xy',29.3,-15.6)),'C2306':('C1u',{1:'LCD_BRIDGE_EN',2:'GND'},('xy',27.4,-14.6)),
 'R2302':('R10k',{1:V3,2:'LCD_BRIDGE_SCL'},('xy',27.6,-16.3)),'R2303':('R10k',{1:V3,2:'LCD_BRIDGE_SDA'},('xy',28.6,-16.4)),
 'C2307':('C1u',{1:'LCD_DVDD',2:'GND'},('J120',7)),'R2304':('R10k',{1:V3,2:'LCD_MODE'},('J120',8)),'R2305':('R10k',{1:V3,2:'LCD_DITHB'},('J120',47)),
 'R2306':('R10k',{1:V3,2:'LCD_LR'},('J120',39)),'R2307':('R10k',{1:'LCD_UD',2:'GND'},('J120',40)),'R2308':('R10k',{1:V3,2:'LCD_RESET_N'},('J120',44)),
 'C2308':('C1u',{1:'LCD_RESET_N',2:'GND'},('J120',44)),
 'C2309':('C100n',{1:'SYS_5V',2:'GND'},('U232',5)),'C2310':('C10u',{1:'LCD_BIAS_VIN',2:'GND'},('U231',4)),'C2311':('C100n',{1:'LCD_BIAS_VIN',2:'GND'},('U231',4)),
 'C2312':('C10u',{1:'LCD_AVDD',2:'GND'},('D230',1)),'C2313':('C10u',{1:'LCD_AVDD',2:'GND'},('D230',1)),'C2314':('C22p',{1:'LCD_AVDD',2:'LCD_BIAS_FB'},('U231',1)),
 'R2311':('R560k',{1:'LCD_AVDD',2:'LCD_BIAS_FB'},('U231',1)),'R2312':('R75k',{1:'LCD_BIAS_FB',2:'GND'},('U231',1)),'C2315':('C1u',{1:'LCD_AVDD',2:'GND'},('U231',9)),
 'C2316':('C2n2',{1:'LCD_BIAS_COMP',2:'GND'},('U231',22)),'C2317':('C10n',{1:'LCD_BIAS_DLY1',2:'GND'},('U231',2)),'C2318':('C10n',{1:'LCD_BIAS_DLY2',2:'GND'},('U231',3)),
 'C2319':('C22p',{1:'LCD_BIAS_ADJ',2:'GND'},('U231',14)),'C2320':('C100n',{1:'LCD_BIAS_FDLY',2:'LCD_BIAS_VIN'},('U231',24)),'C2321':('C220n',{1:'LCD_BIAS_REF',2:'GND'},('U231',20)),
 'C2322':('C330n',{1:'LCD_BIAS_DRVN',2:'LCD_VGL_PUMP'},('U231',18)),'C2323':('C330n',{1:'LCD_VGL',2:'GND'},('D231',1)),
 'R2313':('R750k',{1:'LCD_VGL',2:'LCD_BIAS_FBN'},('U231',21)),'R2314':('R150k',{1:'LCD_BIAS_FBN',2:'LCD_BIAS_REF'},('U231',21)),
 'C2324':('C330n',{1:'LCD_BIAS_DRVP',2:'LCD_VGH_PUMP'},('U231',17)),'C2325':('C330n',{1:'LCD_VGH_CPI',2:'GND'},('U231',16)),
 'R2315':('R750k',{1:'LCD_VGH_CPI',2:'LCD_BIAS_FBP'},('U231',12)),'R2316':('R56k',{1:'LCD_BIAS_FBP',2:'GND'},('U231',12)),'C2326':('C330n',{1:'LCD_VGH',2:'GND'},('U231',15)),
 'R2317':('R330k',{1:'LCD_AVDD',2:'LCD_VCOM_SET'},('U231',11)),'R2318':('R180k',{1:'LCD_VCOM_SET',2:'GND'},('U231',11)),'C2327':('C1n',{1:'LCD_VCOM_SET',2:'GND'},('U231',11)),
 'C2328':('C1u',{1:'LCD_VCOM',2:'GND'},('U231',10))}
# J120 LCD_DVDD joins CTRL_3V3 (panel logic supply on the bridge's 3.3 V rail)
JOINS=[('.J120 > .pin7','net.CTRL_3V3')]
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
