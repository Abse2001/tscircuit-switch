"""Validate isolated TLV431A DBZ pin graph and the proposed resistor network."""
from pathlib import Path
import json,collections,hashlib,math
r=Path(__file__).resolve().parents[1];d=r/'dist/charger-startup-limit'
expected={('U192',1):'CHG_LIMIT_REF',('U192',2):'CHG_LIMIT_REF',('U192',3):'GND',('R1920',1):'CHG_REGN_BOUNDARY',('R1920',2):'CHG_LIMIT_REF',('R1921',1):'CHG_LIMIT_REF',('R1921',2):'CHG_LIMIT_MID',('R1922',1):'CHG_LIMIT_MID',('R1922',2):'CHG_ILIM_HIZ_REVIEW',('R1923',1):'CHG_LIMIT_REF',('R1923',2):'CHG_ILIM_HIZ_REVIEW',('R1924',1):'CHG_ILIM_HIZ_REVIEW',('R1924',2):'GND'}
resistors={'R1920':(10000,'C25744'),'R1921':(1000,'C11702'),'R1922':(1000,'C11702'),'R1923':(47000,'C25792'),'R1924':(10000,'C25744')};checks={}
for mode in ['schematic','pcb']:
 raw=(d/f'{mode}.circuit.json').read_bytes();j=json.loads(raw);cs={x['source_component_id']:x for x in j if x['type']=='source_component'};sp={x['source_port_id']:x for x in j if x['type']=='source_port'};ns={x['source_net_id']:x['name'] for x in j if x['type']=='source_net'};pn=collections.defaultdict(set)
 for t in j:
  if t['type']=='source_trace':
   for p in t.get('connected_source_port_ids',[]):pn[p].update(ns[n] for n in t.get('connected_source_net_ids',[]))
 actual={(cs[p['source_component_id']]['name'],p['pin_number']):pn[key] for key,p in sp.items()};assert actual=={k:{v} for k,v in expected.items()},(mode,'pin graph');named={c['name']:c for c in cs.values()};assert named.keys()=={'U192',*resistors.keys()}
 assert named['U192']['manufacturer_part_number']=='TLV431AIDBZR' and named['U192']['supplier_part_numbers']['jlcpcb']==['C56765']
 for ref,(value,part) in resistors.items():assert named[ref]['resistance']==value and named[ref]['supplier_part_numbers']['jlcpcb']==[part]
 assert not [x for x in j if x['type'].endswith('_error')]
 if mode=='pcb':
  assert sum(x['type']=='pcb_smtpad' for x in j)==13;cad=[x for x in j if x['type']=='cad_component'];assert len(cad)==6 and all(x.get('model_obj_url') and x.get('model_step_url') for x in cad)
 checks[mode]={'sha256':hashlib.sha256(raw).hexdigest(),'native_errors':0}
top=1/(1/(named['R1921']['resistance']+named['R1922']['resistance'])+1/named['R1923']['resistance']);voltage=1.24*named['R1924']['resistance']/(top+named['R1924']['resistance']);analysis=json.loads((r/'evidence/usb-pd/cold-start-review.json').read_text());assert math.isclose(voltage,analysis['reference_candidate']['nominal_ILIM_V'])
out={'status':'PASS: isolated reference pin graph, resistor topology, values and supplier model references','checks':checks,'components':6,'conductive_pads':13,'TLV431A_DBZ_pins':{'1':'REF=cathode','2':'CATHODE=REF','3':'ANODE=GND'},'top_equivalent_ohms':top,'bottom_ohms':10000,'nominal_ILIM_HIZ_V':voltage,'analysis':'evidence/usb-pd/cold-start-review.json','hardware_accepted':False,'remaining':['Low-current reference DC error, charger pin loading/ADC/threshold error and stability remain unqualified','No connection to charger or carrier yet','Contract-current ramp, detach/watchdog fallback, CE control and actual cold-start need complete-design qualification']};(d/'verification.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
