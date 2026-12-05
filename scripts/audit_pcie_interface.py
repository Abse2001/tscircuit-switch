"""Audit exact RK-module PCIe graph and current carrier pins, without changing nets."""
import json,hashlib
from pathlib import Path
r=Path(__file__).resolve().parents[1]
def graph(path):
 raw=path.read_bytes();j=json.loads(raw);cs={x['source_component_id']:x for x in j if x['type']=='source_component'};ps={x['source_port_id']:x for x in j if x['type']=='source_port'};ns={x['source_net_id']:x['name'] for x in j if x['type']=='source_net'};parent={}
 def find(k):
  parent.setdefault(k,k)
  if parent[k]!=k:parent[k]=find(parent[k])
  return parent[k]
 for t in j:
  if t['type']!='source_trace':continue
  keys=t.get('connected_source_port_ids',[])+t.get('connected_source_net_ids',[])
  for k in keys[1:]:parent[find(k)]=find(keys[0])
 ports={(cs[p['source_component_id']]['name'],p['name']):p for p in ps.values() if p['source_component_id'] in cs};numbers={(cs[p['source_component_id']]['name'],p.get('pin_number')):p for p in ps.values() if p['source_component_id'] in cs}
 def details(p):
  root=find(p['source_port_id']);return {'nets':sorted(n for k,n in ns.items() if find(k)==root),'members':[{'component':cs[v['source_component_id']]['name'],'port':v['name'],'pin':v.get('pin_number')} for k,v in ps.items() if v['source_component_id'] in cs and find(k)==root]}
 return raw,cs,ports,numbers,find,details
raw,cs,ports,nums,find,details=graph(r/'evidence/module-0.1.26.circuit.json')
expected={2:'1B13',9:'B26',10:'1K19',12:'1K20',16:'AB37',18:'AB38'};rows=[]
for pin,ball in expected.items():
 a,b=nums['J2',pin],ports['U1',ball];assert find(a['source_port_id'])==find(b['source_port_id']),(pin,ball)
 rows.append({'global_pin':pin+100,'rk_ball':ball,**details(a)})
for pin,cap,ball in [(22,'C145','AA37'),(24,'C146','AA38')]:
 assert find(nums['J2',pin]['source_port_id'])==find(nums[cap,2]['source_port_id'])
 assert find(ports['U1',ball]['source_port_id'])==find(nums[cap,1]['source_port_id'])
 c=next(c for c in cs.values() if c['name']==cap);assert abs(c['capacitance']-1e-7)<1e-15
 rows.append({'global_pin':pin+100,'rk_ball':ball,'series_capacitor':cap,'capacitance_f':c['capacitance'],**details(nums['J2',pin])})
bank=details(ports['U1','1D13']);assert bank['nets']==['VCC_3V3']
assert find(nums['R42',1]['source_port_id'])==find(nums['J2',2]['source_port_id']);assert find(nums['R42',2]['source_port_id'])==find(ports['U1','1D13']['source_port_id']);assert next(c for c in cs.values() if c['name']=='R42')['resistance']==10000
carrier,_,_,cp,cf,cd=graph(r/'dist/index/circuit.json')
data_map=[(16,43),(18,41),(22,49),(24,47)]
for a,b in data_map:assert cf(cp['J2',a]['source_port_id'])==cf(cp['J30',b]['source_port_id']),(a,b)
control_map=[(2,52),(9,50),(10,55),(12,53)]
links=[{'host_global_pin':a+100,'ssd_pin':b,'host':cd(cp['J2',a]),'ssd':cd(cp['J30',b]),'logically_joined':cf(cp['J2',a]['source_port_id'])==cf(cp['J30',b]['source_port_id'])} for a,b in control_map]
out={'module_sha256':hashlib.sha256(raw).hexdigest(),'carrier_sha256':hashlib.sha256(carrier).hexdigest(),'result':'GRAPH_AUDIT_PASS_NOT_HARDWARE_ACCEPTANCE','module_pcie':rows,'control_bank_supply':bank,'clkreq_pullup':{'reference':'R42','ohms':10000,'rail':'VCC_3V3'},'carrier_data_pin_pairs':data_map,'carrier_unfinished_control_and_clock_links':links,'hardware_accepted':False,'remaining':['Complete reset/CLKREQ links after explicit net-change review; configure RK M2 mux and reset direction in firmware','Qualify one clock coupling/termination architecture for AC-coupled CM4 and direct RK reference clock outputs','Select and qualify SSD power supply, inrush, sequencing, decoupling and module','Resolve differential stackup, intra-pair skew and return paths; no default-width high-speed acceptance','No dedicated PCIe WAKE on CM4 connector: suspend/wake policy requires review','Connector mating, mounting and module keepouts remain unqualified']}
(r/'dist/pcie-interface-review.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps({k:v for k,v in out.items() if k not in ['module_pcie','control_bank_supply','carrier_unfinished_control_and_clock_links']},indent=2))
