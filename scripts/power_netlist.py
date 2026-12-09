"""Netlist + part catalogue for the carrier's battery system (1S LiPo, 10 Ah class pack on a 2-pin JST PH lead).

  USB-C VBUS (5 V, up to 20 V from a PD source: the STUSB4500 asks for the highest voltage a source offers until its
  NVM is programmed) -> U300 BQ25798 buck-boost charger with power path (3.6-24 V in, 1S out)
     pack +/-  <- Q300 reverse-polarity N-FET in the return <- J98 (JST PH 2.0 mm, 2 pin) / SP301+SP302 solder pads for heavy leads
     BAT_SYS   -> U301 TPS61288 boost, 5.2 V -> U302 TPS22965 load switch -> SYS_5V (carrier loads)
                                              -> U305 TPS22965 load switch -> MODULE_5V (the module's 5 V pins)
               -> U303 TLV75533 LDO -> AON_3V3 (always on: power MCU U97, STUSB4500 logic)
  U304 MAX17048 fuel gauge on the pack, U300 and U304 on the module's I2C1 (CTP_SDA/CTP_SCL, pulled up on the module):
  Linux reads charge level from the gauge (0x36) and charger state from the BQ25798 (0x6B).
  PACK_BUS_EN (power MCU U97.25, 100k pull-up to AON_3V3) enables the boost and the load switch: the 5 V rail is on by
  default and the power MCU (power button SW97) can switch it off.

BQ25798 (SLUSDV2C, "single input, no ship FET" application): VAC1/VAC2 on VBUS, ACDRV1/2 grounded (no input FETs),
SDRV 1 nF to GND (no ship FET), CE grounded (charging enabled), D+ tied to D- (reads as a dedicated charging port:
3.25 A register limit), ILIM_HIZ = REGN x 100k/(47k+100k) = 3.4 V -> hardware input limit (3.4 V - 1 V)/0.8 ohm = 3.0 A,
PROG 4.7k = 1 cell, 750 kHz (2.2 uH inductor), defaults 4.2 V / 1 A charge / 3.5 V minimum system voltage (charge current
is raised over I2C), TS: 5.1k to REGN, 30k to GND, 10k B3435 NTC to GND (TI: 5.24k / 30.31k for a 103AT), STAT sinks the
charge LED from BAT_SYS (1k), BATP senses the pack through 100 ohm. QON and INT are left open (QON has an internal pull-up).
VBUS/PMID capacitors are 25 V (10 uF) and 50 V (1 uF) parts for a 20 V input.

TPS61288 (SLVSFX3): VOUT = 0.6 V x (1 + 100k / (15k || 100k)) = 5.20 V, 2.2 uH, 8 x 22 uF out, VCC 2.2 uF, BST 100 nF,
COMP 10k + 2 x 10 nF (studies/boost-5v.tsx). EN and the load switch's ON share PACK_BUS_EN.
TPS22965: VBIAS and VIN on the boost output, CT 10 nF (slow turn-on into the module's capacitors), 4 A.
AON7544 (30 V N-channel, DFN 3x3) in the battery's return: drain to the connector's - pin (LIPO_1S_NEG_ISOLATED),
source to GND, gate to the pack + node: a reversed pack leaves it off and its body diode blocks.
"""
import re,json
from pathlib import Path
R=Path(__file__).resolve().parents[1]
# part key -> (import path relative to studies/, exported symbol, footprint file, JLC part, Basic library?)
LIB={'BQ25798':('../imports/BQ25798RQMR','BQ25798RQMR','imports/BQ25798RQMR.tsx','C2876593',False),
 'TPS61288':('../imports/TPS61288LRQQR','TPS61288LRQQR','imports/TPS61288LRQQR.tsx','C7498841',False),
 'TPS22965':('../imports/power/C122837','TPS22965DSGR','imports/power/C122837.tsx','C122837',False),
 'TLV75533':('../imports/power/C404027','TLV75533PDBVR','imports/power/C404027.tsx','C404027',False),
 'MAX17048':('../imports/power/C2682616','MAX17048G_T10','imports/power/C2682616.tsx','C2682616',False),
 'AON7544':('../imports/power/AON7544_Q300','AON7544','imports/power/AON7544_Q300.tsx','C315567',False),
 'PH2':('../imports/power/PH2_J98','PH2_0mm_2P_WT_J98','imports/power/PH2_J98.tsx','C53055418',False),
 'L2u2':('../imports/power/C5349609','APH1040T2R2M','imports/power/C5349609.tsx','C5349609',False),
 'NTC10k':('../imports/power/C279801','SDNT1005X103F3435FTF','imports/power/C279801.tsx','C279801',False),
 'LEDR':('../imports/power/C2286','KT_0603R','imports/power/C2286.tsx','C2286',True),
 'C47n':('../imports/power/C314287','A_0402B473K250CT','imports/power/C314287.tsx','C314287',False),
 'C10u':('../imports/models/C15850','CL21A106KAYNNNE','imports/models/C15850.tsx','C15850',True),
 'C22u':('../imports/display/C45783','CL21A226MAQNNNE','imports/display/C45783.tsx','C45783',True),
 'C4u7':('../imports/display/C1779','CL21A475KAQNNNE','imports/display/C1779.tsx','C1779',True),
 'C2u2':('../imports/models/C23630','CL10A225KO8NNNC','imports/models/C23630.tsx','C23630',True),
 'C1u':('../imports/models/C15849','CL10A105KB8NNNC','imports/models/C15849.tsx','C15849',True),
 'C100n':('../imports/models/C1525','CL05B104KO5NNNC','imports/models/C1525.tsx','C1525',True),
 'C10n':('../imports/models/C15195','CL05B103KB5NNNC','imports/models/C15195.tsx','C15195',True),
 'C1n':('../imports/display/C1523','A_0402B102K500NT','imports/display/C1523.tsx','C1523',True),
 'R100':('../imports/power/C25076','A_0402WGF1000TCE','imports/power/C25076.tsx','C25076',True),
 'R1k':('../imports/power/C11702','A_0402WGF1001TCE','imports/power/C11702.tsx','C11702',True),
 'R4k7':('../imports/display/C25900','A_0402WGF4701TCE','imports/display/C25900.tsx','C25900',True),
 'R5k1':('../imports/power/C25905','A_0402WGF5101TCE','imports/power/C25905.tsx','C25905',True),
 'R10k':('../imports/models/C25744','A_0402WGF1002TCE','imports/models/C25744.tsx','C25744',True),
 'R15k':('../imports/display/C25756','A_0402WGF1502TCE','imports/display/C25756.tsx','C25756',True),
 'R30k':('../imports/power/C25776','A_0402WGF3002TCE','imports/power/C25776.tsx','C25776',True),
 'R47k':('../imports/display/C25792','A_0402WGF4702TCE','imports/display/C25792.tsx','C25792',True),
 'R100k':('../imports/models/C25741','A_0402WGF1003TCE','imports/models/C25741.tsx','C25741',True),
 'SP25':('../imports/testpad/SP25','SolderPad25','imports/testpad/SP25.tsx','',False)}
VB='USB_C_INPUT_VBUS';G='GND';SYS='BAT_SYS';BAT=BP='LIPO_1S_POS_ISOLATED';BN='LIPO_1S_NEG_ISOLATED';B5='BOOST_5V';V5='SYS_5V';EN='PACK_BUS_EN'
chg={1:'CHG_STAT',2:VB,3:VB,4:'CHG_BTST1',5:'CHG_REGN',6:'CHG_DPDM',7:'CHG_DPDM',8:VB,9:VB,10:G,11:G,13:G,14:'CTP_SCL',15:'CTP_SDA',
 16:'CHG_TS',17:'CHG_ILIM',18:'CHG_BATP',19:'CHG_BTST2',20:'CHG_PROG',22:BAT,23:BAT,24:'CHG_SDRV',25:SYS,26:'CHG_SW2',27:G,28:'CHG_SW1',29:'CHG_PMID'}
bst={1:'BOOST_FB',2:'BOOST_COMP',3:G,4:'BOOST_SW',5:B5,6:EN,7:SYS,8:'BOOST_BST',9:'BOOST_SW',10:G,11:'BOOST_VCC'}
# name -> (part key, {pin: net})
P={'U300':('BQ25798',chg),'L300':('L2u2',{1:'CHG_SW1',2:'CHG_SW2'}),
 'C300':('C10u',{1:VB,2:G}),'C302':('C1u',{1:VB,2:G}),
 'C303':('C10u',{1:'CHG_PMID',2:G}),'C304':('C10u',{1:'CHG_PMID',2:G}),'C305':('C10u',{1:'CHG_PMID',2:G}),'C306':('C1u',{1:'CHG_PMID',2:G}),
 'C307':('C47n',{1:'CHG_BTST1',2:'CHG_SW1'}),'C308':('C47n',{1:'CHG_BTST2',2:'CHG_SW2'}),'C309':('C4u7',{1:'CHG_REGN',2:G}),
 'C310':('C22u',{1:SYS,2:G}),'C311':('C22u',{1:SYS,2:G}),'C312':('C22u',{1:SYS,2:G}),'C313':('C100n',{1:SYS,2:G}),
 'C314':('C10u',{1:BAT,2:G}),'C315':('C10u',{1:BAT,2:G}),'C316':('C1n',{1:'CHG_SDRV',2:G}),
 'R300':('R100',{1:BAT,2:'CHG_BATP'}),'R301':('R4k7',{1:'CHG_PROG',2:G}),
 'R302':('R47k',{1:'CHG_REGN',2:'CHG_ILIM'}),'R303':('R100k',{1:'CHG_ILIM',2:G}),
 'R304':('R5k1',{1:'CHG_REGN',2:'CHG_TS'}),'R305':('R30k',{1:'CHG_TS',2:G}),'TH300':('NTC10k',{1:'CHG_TS',2:G}),
 'R306':('R1k',{1:SYS,2:'CHG_LED_A'}),'D300':('LEDR',{1:'CHG_LED_A',2:'CHG_STAT'}),
 # battery input
 'SP301':('SP25',{1:BP}),'SP302':('SP25',{1:BN}),
 'Q300':('AON7544',{1:G,2:G,3:G,4:BP,5:BN,6:BN,7:BN,8:BN,9:BN}),
 # fuel gauge
 'U304':('MAX17048',{1:G,2:BAT,3:BAT,4:G,6:G,7:'CTP_SCL',8:'CTP_SDA',9:G}),'C317':('C100n',{1:BAT,2:G}),
 # 5 V boost
 'U301':('TPS61288',bst),'L301':('L2u2',{1:SYS,2:'BOOST_SW'}),
 'C320':('C22u',{1:SYS,2:G}),'C321':('C100n',{1:SYS,2:G}),'C322':('C2u2',{1:'BOOST_VCC',2:G}),'C323':('C100n',{1:'BOOST_BST',2:'BOOST_SW'}),
 **{f'C{324+i}':('C22u',{1:B5,2:G})for i in range(8)},
 'R320':('R100k',{1:B5,2:'BOOST_FB'}),'R321':('R15k',{1:'BOOST_FB',2:G}),'R322':('R100k',{1:'BOOST_FB',2:G}),
 'R323':('R10k',{1:'BOOST_COMP',2:'BOOST_COMP_RC'}),'C334':('C10n',{1:'BOOST_COMP_RC',2:G}),'C335':('C10n',{1:'BOOST_COMP_RC',2:G}),
 # 5 V load switch and on/off
 'U302':('TPS22965',{1:B5,2:B5,3:EN,4:B5,5:G,6:'SW5_CT',7:V5,8:V5,9:G}),'C336':('C10n',{1:'SW5_CT',2:G}),'C337':('C22u',{1:V5,2:G}),
 'U305':('TPS22965',{1:B5,2:B5,3:EN,4:B5,5:G,6:'SW5M_CT',7:'MODULE_5V',8:'MODULE_5V',9:G}),'C340':('C10n',{1:'SW5M_CT',2:G}),'C341':('C22u',{1:'MODULE_5V',2:G}),
 'R324':('R100k',{1:'AON_3V3',2:EN}),
 # always-on 3.3 V
 'U303':('TLV75533',{1:SYS,2:G,3:SYS,5:'AON_3V3'}),'C338':('C1u',{1:SYS,2:G}),'C339':('C1u',{1:'AON_3V3',2:G})}
# J98, the battery connector: the 3.96 mm VH header (no circuit behind it) becomes a JST PH 2.0 mm 2-pin connector under
# the same name, opening to the south edge. Its pins keep their nets (pin 1 LIPO_1S_POS_ISOLATED = the pack + node,
# pin 2 LIPO_1S_NEG_ISOLATED = the pack - node ahead of Q300), so the saved phases keep their net, trace and port
# numbering; the two solder tabs are mechanical pads without a pin.
SWAP={'J98':('PH2',{1:BP,2:BN})}
REPOINT={}
if __name__=='__main__':
 d=R/'evidence/power/battery-system';d.mkdir(parents=True,exist_ok=True)
 (d/'netlist.json').write_text(json.dumps({'parts':{k:{'key':v[0],'nets':{str(p):n for p,n in v[1].items()}}for k,v in P.items()},
  'lib':{k:{'import':v[0],'symbol':v[1],'jlc':v[3],'basic':v[4]}for k,v in LIB.items()},'repoint':REPOINT,'swap':{k:{'key':v[0],'nets':{str(p):n for p,n in v[1].items()}}for k,v in SWAP.items()}},indent=1)+'\n')
 print(len(P),'parts',len({n for v in P.values()for n in v[1].values()}),'nets')
