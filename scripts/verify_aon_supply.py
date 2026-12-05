"""Check isolated AON netlist against TI's fixed3.3V pin table and supplier BOM."""
from pathlib import Path
import json,collections,hashlib,math
r=Path(__file__).resolve().parents[1];d=r/'dist/aon-supply'
expected={('U191',1):'AON_3V3_REVIEW',('U191',2):'AON_SW2',('U191',3):'GND',('U191',4):'AON_SW1',('U191',5):'AON_SYS_1S_BOUNDARY',('U191',6):'AON_SYS_1S_BOUNDARY',('U191',7):'GND',('U191',8):'AON_SYS_1S_BOUNDARY',('U191',9):'GND',('U191',10):'AON_3V3_REVIEW',('U191',11):'GND',('L191',1):'AON_SW1',('L191',2):'AON_SW2'}
for ref,net in [('C1914','AON_SYS_1S_BOUNDARY'),('C1910','AON_SYS_1S_BOUNDARY'),('C1911','AON_SYS_1S_BOUNDARY'),('C1912','AON_3V3_REVIEW'),('C1913','AON_3V3_REVIEW')]:expected[ref,1]=net;expected[ref,2]='GND'
bom={'C1914':('CL21A106KAYNNNE','C15850'),'U191':('TPS63031DSKR','C15516'),'L191':('SPM6530T-1R5M100','C76854'),'C1910':('CL21A106KAYNNNE','C15850'),'C1911':('CL05B104KO5NNNC','C1525'),'C1912':('CL21A106KAYNNNE','C15850'),'C1913':('CL21A106KAYNNNE','C15850')}
checks={}
for mode in ['schematic','pcb']:
 raw=(d/f'{mode}.circuit.json').read_bytes();j=json.loads(raw);cs={x['source_component_id']:x for x in j if x['type']=='source_component'};sp={x['source_port_id']:x for x in j if x['type']=='source_port'};ns={x['source_net_id']:x['name'] for x in j if x['type']=='source_net'};pn=collections.defaultdict(set)
 for t in j:
  if t['type']=='source_trace':
   for p in t.get('connected_source_port_ids',[]):pn[p].update(ns[n] for n in t.get('connected_source_net_ids',[]))
 actual={(cs[p['source_component_id']]['name'],p['pin_number']):pn[key] for key,p in sp.items()};assert actual=={k:{v} for k,v in expected.items()},(mode,'pin graph')
 named={c['name']:c for c in cs.values()};assert named.keys()==bom.keys()
 for ref,(mpn,part) in bom.items():assert named[ref]['manufacturer_part_number']==mpn and named[ref]['supplier_part_numbers']['jlcpcb']==[part]
 for ref,value in [('C1914',1e-5),('C1910',1e-5),('C1911',1e-7),('C1912',1e-5),('C1913',1e-5)]:assert math.isclose(named[ref]['capacitance'],value)
 assert math.isclose(named['L191']['inductance'],1.5e-6)
 errors=[x for x in j if x['type'].endswith('_error')];assert not errors,(mode,errors)
 if mode=='pcb':
  assert sum(x['type']=='pcb_smtpad' for x in j)==23
  cad=[x for x in j if x['type']=='cad_component'];assert len(cad)==7
  for c in cad:
   part=bom[cs[c['source_component_id']]['name']][1]
   for key,ext in [('model_obj_url','obj'),('model_step_url','step')]:assert f'/assets/{part}.{ext}?' in c[key]
 checks[mode]={'sha256':hashlib.sha256(raw).hexdigest(),'native_errors':0}
vin=2.4;vout=3.3;load=.15;efficiency=.8;inductance=1.5e-6*.8;frequency=2.5e6;duty=(vout-vin)/vout;ipeak=load/(efficiency*(1-duty))+vin*duty/(2*inductance*frequency)
out={'status':'PASS: isolated pin graph, values, supplier IDs and model references','source':'https://www.ti.com/lit/ds/symlink/tps63031.pdf','manufacturer_revision':'SLVS696D','checks':checks,'components':7,'conductive_pads':23,'actual_supplier_model_references':7,'input_domain':'Protected1S chargerSYS only;1.8–5.5V regulator range, never rawUSB VBUS','output_V':3.3,'autonomous_enable':'EN tied to input; upstream pack UVLO/shipping isolation still required','illustrative_current_calculation':{'not_a_verified_load_budget':True,'Vin_V':vin,'Vout_V':vout,'Iout_A':load,'assumed_efficiency':efficiency,'L_min_H':inductance,'assumed_frequency_Hz':frequency,'calculated_peak_A':ipeak,'with_20pct_margin_A':ipeak*1.2},'hardware_accepted':False,'remaining':['Resolve complete PD/charger/AON cold-start chain including input current limit','Protected pack UVLO/shipping/wake behavior and max input transients','Verified AON load/current budget over temperatures and modes','MLCC effective capacitance and regulator dynamics at bias/temperature','Compact switching-loop placement, power routing, thermal/core loss and EMI','Actual supplier CAD dimensions and connector/enclosure interference checks','Live JLC stock/price confirmation; indexed catalog data is not reservation']}
(d/'verification.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
