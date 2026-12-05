"""Independent pin-table and domain check for the isolated auxiliary supply study.

Not a power, transient, USB compliance or manufactured-board acceptance test.
"""
from pathlib import Path
import json,collections,hashlib,math
r=Path(__file__).resolve().parents[1];d=r/'dist/auxiliary-startup'
expected={}
def pins(ref,nets):
 for pin,net in enumerate(nets,1):expected[ref,pin]=net
# Diodes Inc DS41326 Rev3-2 p2 and fixed-output Fig21, TI SLVS696D pin table.
pins('U193',['AUX_USB_3V3_REVIEW','PD_SWITCHED_VBUS_BOUNDARY','PD_SWITCHED_VBUS_BOUNDARY','GND','AUX_SW','AUX_BST'])
pins('U191',['AON_3V3_REVIEW','AON_SW2','GND','AON_SW1','AON_OR_INPUT_REVIEW','AON_OR_INPUT_REVIEW','GND','AON_OR_INPUT_REVIEW','GND','AON_3V3_REVIEW','GND'])
pins('L193',['AUX_SW','AUX_USB_3V3_REVIEW']);pins('L191',['AON_SW1','AON_SW2'])
# Real C2480 import: pin1 cathode, pin2 anode. Both cathodes face AON input.
pins('D193',['AON_OR_INPUT_REVIEW','AUX_USB_3V3_REVIEW']);pins('D194',['AON_OR_INPUT_REVIEW','PROTECTED_PACK_BOUNDARY'])
for ref in ['C1930','C1931','C1935']:pins(ref,['PD_SWITCHED_VBUS_BOUNDARY','GND'])
pins('C1932',['AUX_BST','AUX_SW'])
for ref in ['C1933','C1934']:pins(ref,['AUX_USB_3V3_REVIEW','GND'])
for ref in ['C1910','C1911','C1914']:pins(ref,['AON_OR_INPUT_REVIEW','GND'])
for ref in ['C1912','C1913']:pins(ref,['AON_3V3_REVIEW','GND'])
bom={'U193':('AP63203WU-7','C780769'),'L193':('SWPA6045S4R7MT','C78804'),'D193':('SS14','C2480'),'D194':('SS14','C2480'),'U191':('TPS63031DSKR','C15516'),'L191':('SPM6530T-1R5M100','C76854')}
for ref in ['C1930','C1931']:bom[ref]=('CL31A106KBHNNNE','C13585')
for ref in ['C1933','C1934']:bom[ref]=('CL21A226MAQNNNE','C45783')
for ref in ['C1910','C1912','C1913','C1914']:bom[ref]=('CL21A106KAYNNNE','C15850')
for ref in ['C1911','C1932','C1935']:bom[ref]=('CL05B104KO5NNNC','C1525')
checks={}
for mode in ['schematic','pcb']:
 raw=(d/f'{mode}.circuit.json').read_bytes();j=json.loads(raw)
 cs={x['source_component_id']:x for x in j if x['type']=='source_component'};sp={x['source_port_id']:x for x in j if x['type']=='source_port'};ns={x['source_net_id']:x['name'] for x in j if x['type']=='source_net'};pn=collections.defaultdict(set)
 for t in j:
  if t['type']=='source_trace':
   for p in t.get('connected_source_port_ids',[]):pn[p].update(ns[n] for n in t.get('connected_source_net_ids',[]))
 actual={(cs[p['source_component_id']]['name'],p['pin_number']):pn[k] for k,p in sp.items()}
 assert actual=={k:{v} for k,v in expected.items()},(mode,'Pin/domain mismatch')
 named={c['name']:c for c in cs.values()};assert named.keys()==bom.keys()
 for ref,(mpn,sku) in bom.items():assert named[ref]['manufacturer_part_number']==mpn and named[ref]['supplier_part_numbers']['jlcpcb']==[sku],ref
 for ref,c in named.items():
  if ref.startswith('C'):
   val=1e-7 if ref in ['C1911','C1932','C1935'] else 22e-6 if ref in ['C1933','C1934'] else 10e-6
   assert math.isclose(c['capacitance'],val),ref
 assert math.isclose(named['L193']['inductance'],4.7e-6)
 assert math.isclose(named['L191']['inductance'],1.5e-6)
 assert not [x for x in j if x['type'].endswith('_error')]
 if mode=='pcb':
  pads=[x for x in j if x['type']=='pcb_smtpad'];assert len(pads)==47
  ports={x['pcb_port_id']:x for x in j if x['type']=='pcb_port'}
  touched=collections.Counter()
  for pad in pads:
   p=sp[ports[pad['pcb_port_id']]['source_port_id']];k=cs[p['source_component_id']]['name'],p['pin_number'];touched[k]+=1
  assert touched==collections.Counter({k:1 for k in expected}),'Every pin must have exactly one conductive pad'
  cad=[x for x in j if x['type']=='cad_component'];assert len(cad)==17
  for c in cad:
   sku=bom[cs[c['source_component_id']]['name']][1]
   for key,ext in [('model_obj_url','obj'),('model_step_url','step')]:assert f'/assets/{sku}.{ext}?' in c[key]
 checks[mode]={'sha256':hashlib.sha256(raw).hexdigest(),'native_errors':0}
# Explicit boundaries: no charger-dependent SYS or MCU-driven enable required.
assert not any('CHG_' in v or 'SYS_1S' in v for v in expected.values())
out={'status':'PASS: isolated supplier/pin/domain/footprint checks only','components':17,'conductive_pads':47,'supplier_CAD_references':17,'checks':checks,'autonomous_paths':['PD switched/protected VBUS -> AP63203 -> D193 -> TPS63031 -> AON3V3','Protected battery -> D194 -> TPS63031 -> AON3V3'],'no_charger_or_MCU_start_dependency_in_this_fixture':True,'hardware_accepted':False,'remaining':['PD input FETs, inrush/transient/discharge and USB pre-contract current budget remain unqualified','Diode reverse leakage into battery and disabled buck, cold-temperature drop, pack UVLO/ship control require qualification','DC-bias capacitance, inductor saturation/temperature and converter dynamics need complete review','Actual CAD retrieval/dimensions, compact switching-loop layout and physical routing remain','Charging, main loads and firmware remain disabled/unimplemented; this fixture is NOT integrated into the carrier']}
(d/'verification.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
