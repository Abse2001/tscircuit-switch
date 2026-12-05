"""Check supplier pin identity and support nets; not power-path acceptance."""
from pathlib import Path
import json,hashlib,collections,math
r=Path(__file__).resolve().parents[1];d=r/'dist/usb-pd-controller';plan=json.loads((r/'evidence/usb-pd/controller-review.json').read_text())
def read(path):
 raw=path.read_bytes();j=json.loads(raw);cs={x['source_component_id']:x for x in j if x['type']=='source_component'};ps={x['source_port_id']:x for x in j if x['type']=='source_port'};ns={x['source_net_id']:x['name'] for x in j if x['type']=='source_net'};nets=collections.defaultdict(set)
 for t in j:
  if t['type']=='source_trace':
   for p in t.get('connected_source_port_ids',[]):nets[cs[ps[p]['source_component_id']]['name'],ps[p]['pin_number']].update(ns[n] for n in t.get('connected_source_net_ids',[]))
 return j,{c['name']:c for c in cs.values()},nets,hashlib.sha256(raw).hexdigest()
reports={}
for mode in ['schematic','pcb']:
 j,cs,nets,sha=read(d/(mode+'.circuit.json'));assert len(cs)==10
 for pin,net in plan['pinmap'].items():assert nets['U90',int(pin)]==({net} if net else set()),(mode,pin,net,nets['U90',int(pin)])
 assert cs['U90']['manufacturer_part_number']=='STUSB4500QTR' and cs['U90']['supplier_part_numbers']['jlcpcb']==['C2678061']
 for ref,net in [('C1900','USB_C_INPUT_VBUS'),('C1901','AON_3V3'),('C1902','PD_REG_1V2'),('C1903','PD_REG_2V7')]:
  assert math.isclose(cs[ref]['capacitance'],1e-6);assert nets[ref,1]=={net} and nets[ref,2]=={'GND'};assert cs[ref]['supplier_part_numbers']['jlcpcb']==['C15849']
 for ref,net in [('R1900','PD_SCL'),('R1901','PD_SDA'),('R1902','PD_ALERT_N'),('R1903','PD_ATTACH_N')]:
  assert cs[ref]['resistance']==10000 and nets[ref,1]=={'AON_3V3'} and nets[ref,2]=={net}
 assert cs['R1904']['resistance']==10000 and nets['R1904',1]=={'PD_RESET'} and nets['R1904',2]=={'GND'}
 errors=[x for x in j if x['type'].endswith('_error')];assert not errors,errors
 reports[mode]={'sha256':sha,'components':10,'native_errors':len(errors)}
 if mode=='pcb':
  pads=[x for x in j if x['type']=='pcb_smtpad'];assert len(pads)==43
  models=[x for x in j if x['type']=='cad_component'];assert len(models)==10
  for model in models:assert 'modelcdn.tscircuit.com' in str(model),model
_,_,main,_=read(r/'dist/index/circuit.json')
links=[('J90',6,'PD_CC1'),('J90',12,'PD_CC2'),('J90',15,'USB_C_INPUT_VBUS'),('J90',16,'USB_C_INPUT_VBUS'),('U97',14,'PD_RESET'),('U97',15,'PD_ALERT_N'),('U97',16,'PD_ATTACH_N'),('U97',42,'PD_SCL'),('U97',43,'PD_SDA')]
for ref,pin,net in links:assert main[ref,pin]=={net},(ref,pin,net)
provenance=json.loads((d/'provenance.json').read_text());assert provenance['source_sha256']==hashlib.sha256((r/'studies/usb-pd-controller.tsx').read_bytes()).hexdigest()
out={'status':'PASS: controller support study only','outputs':reports,'manufacturer_pin_assignments_checked':25,'conductive_pads':43,'supplier_cad_components':10,'carrier_boundary_pin_names_checked':links,'carrier_has_been_modified':False,'hardware_accepted':False,'remaining':plan['required_before_integration']};(d/'verification.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps({k:v for k,v in out.items() if k not in ['remaining','carrier_boundary_pin_names_checked']},indent=2))
