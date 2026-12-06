"""Pin/function and default-control contract; no USB functional acceptance."""
from pathlib import Path
import json,gzip,hashlib
R=Path(__file__).resolve().parents[1];E=R/'evidence/controller/module-usb-pair';E.mkdir(parents=True,exist_ok=True)
raw=(R/'dist/outer-drill-repair/circuit.json').read_bytes();mr=gzip.decompress((R/'evidence/module-0.1.26.circuit.json.gz').read_bytes())
assert hashlib.sha256(raw).hexdigest()=='70dd660a036fb033ce55cc48ecf9d6e1fa9fc05767c6501cbf3ff1640b4d829b'
assert hashlib.sha256(mr).hexdigest()=='6f8fee300fea33b9c559b555e1edd67e28abf0248dfb34e9e97abe47419008f0'
def topology(data):
 cs={x['source_component_id']:x for x in data if x['type']=='source_component'};ps={x['source_port_id']:x for x in data if x['type']=='source_port'};parent={}
 def find(k):
  parent.setdefault(k,k)
  if parent[k]!=k:parent[k]=find(parent[k])
  return parent[k]
 for t in data:
  if t['type']!='source_trace':continue
  ids=t.get('connected_source_port_ids',[])+t.get('connected_source_net_ids',[])
  for k in ids[1:]:parent[find(k)]=find(ids[0])
 nets={};members={};pins={}
 for n in data:
  if n['type']=='source_net':nets.setdefault(find(n['source_net_id']),set()).add(n['name'])
 for pid,p in ps.items():
  if p['source_component_id']not in cs:continue
  c=cs[p['source_component_id']];q={'component':c['name'],'pin':p.get('pin_number'),'name':p['name']};members.setdefault(find(pid),[]).append(q);pins[(c['name'],p.get('pin_number'))]=pid
 def at(ref,pin):
  root=find(pins[(ref,pin)]);return {'nets':sorted(nets.get(root,[])),'members':sorted(members.get(root,[]),key=lambda q:(q['component'],str(q['pin'])))}
 return at,{c['name']:c for c in cs.values()}
c,cc=topology(json.loads(raw));m,mc=topology(json.loads(mr));official=json.loads((R/'evidence/cm4-official-pin-comparison.json').read_text());assert official['manufacturer_pdf_sha256']==hashlib.sha256((R/'evidence/cm4/cm4-datasheet.pdf').read_bytes()).hexdigest();official={q['pin']:q for q in official['pins']};rk=(R/'evidence/sd/RK3566-datasheet-V1.5.txt').read_text()
rows=[]
for absolute,local,mux,net,rknet,ball,u1pin,signal in [(103,3,7,'USB_HOST_N','USB_OTG0_DM','R38',307,'USB_N'),(105,5,8,'USB_HOST_P','USB_OTG0_DP','R37',306,'USB_P')]:
 assert c('J2',local)['nets']==c('U50',mux)['nets']==[net]
 assert c('J2',local)['members']==sorted([{'component':'J2','pin':local,'name':c('J2',local)['members'][0]['name']},{'component':'U50','pin':mux,'name':c('U50',mux)['members'][1]['name']}],key=lambda q:(q['component'],str(q['pin'])))
 assert m('J2',local)['nets']==m('U1',u1pin)['nets']==[rknet]
 assert next(p for p in m('J2',local)['members']if p['component']=='U1')['name']==ball
 assert official[absolute]['signal']==signal and any(ball in line and rknet in line for line in rk.splitlines())
 rows.append({'absolute_contact':absolute,'connector_local_pin':local,'switch_pin':mux,'carrier_net':net,'CM4_signal':signal,'RK_net':rknet,'RK_ball':ball,'module_members':m('J2',local)['members']})
assert cc['U50']['manufacturer_part_number']=='TS3USB221ERSER'
assert cc['R500']['resistance']==10000 and c('R500',1)['nets']==['MODULE_3V3'] and c('R500',2)['nets']==c('U50',6)['nets']==['USB_MUX_OE_N']
assert cc['R501']['resistance']==100000 and c('R501',2)['nets']==['GND'] and c('R501',1)['nets']==c('U50',9)['nets']==['USB_MUX_SELECT_RECOVERY']
assert len(c('J2',1)['members'])==1 and c('J2',1)['nets']==['USB_HOST_ID']
assert m('J2',1)['nets']==m('U1',309)['nets']==['USB_OTG0_ID']
assert mc['R46']['resistance']==10000 and m('R46',1)['nets']==m('U1',310)['nets']==['USB_OTG0_VBUSDET'] and m('R46',2)['nets']==['VCC_3V3']
for absolute in [76,104,106]:assert not c('J1'if absolute<101 else'J2',absolute if absolute<101 else absolute-100)['nets']
result={'status':'PASS_STATIC_USB_PIN_CONTRACT_FUNCTION_AND_ROUTING_UNQUALIFIED','carrier_sha256':hashlib.sha256(raw).hexdigest(),'module_sha256':hashlib.sha256(mr).hexdigest(),'frozen_module_revision':'0.1.26, not a latest revision claim','manufacturer_files_sha256':{p:hashlib.sha256((R/p).read_bytes()).hexdigest()for p in ['evidence/cm4/cm4-datasheet.pdf','evidence/sd/RK3566-datasheet-V1.5.pdf']},'pair':rows,'mux_OE':c('U50',6),'mux_select':c('U50',9),'ID_contact':{'carrier':c('J2',1),'RK':m('J2',1)},'RK_VBUSDET':m('R46',1),'findings':['D-/D+ contact polarity and exact RK balls agree with archived manufacturer tables; this is not electrical or functional qualification.','R500 10kohm pulls active-low OE to MODULE_3V3. No active enable driver is present: connecting copper alone leaves the switch disabled under normal powered conditions. Preserve safe default until host/recovery sequencing is qualified.','R501 100kohm selects hub branch when OE is eventually enabled; recovery branch has no external connector implementation.','Carrier ID contact101 is connector-only; CM4 host configuration and RK OTG ID/role/BSP behavior must be qualified before installing a shared role strap.','RK VBUSDET ball T38 is pulled to module VCC_3V3 through R46 10kohm; it does not sense the carrier input connector. Validate host/device role and detach behavior in the actual BSP.','No stackup/90ohm/skew/ESD/eye/enumeration/backpower or actual-mating acceptance.'], 'carrier_changed':False,'functional_USB_accepted':False,'order_ready':False}
(E/'pin-control-contract.json').write_text(json.dumps(result,indent=2)+'\n');print(result['status'])
