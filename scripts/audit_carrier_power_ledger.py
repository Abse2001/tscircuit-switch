"""Audit actual carrier power endpoints; missing supplies and unknown loads remain explicit."""
from pathlib import Path
import json,hashlib,collections,sys
R=Path(__file__).resolve().parents[1];path=R/(sys.argv[1]if len(sys.argv)>1 else'dist/usb-audio-supply-clock/circuit.json');raw=path.read_bytes();sha=hashlib.sha256(raw).hexdigest();assert sha in {'ce519b6fb57a7d844fc315e541d5659c3950225c8a68b8992f36a57876ab766e','e77e41647b79cbe31c50716bfba84aad48ca7a3ec3538bb9aa1fb19a025fed19'}
j=json.loads(raw);cs={x['source_component_id']:x for x in j if x['type']=='source_component'};ns={x['source_net_id']:x['name']for x in j if x['type']=='source_net'};sp={x['source_port_id']:x for x in j if x['type']=='source_port'};pn=collections.defaultdict(set)
for t in j:
 if t['type']=='source_trace':
  for p in t.get('connected_source_port_ids',[]):pn[p].update(ns[n]for n in t.get('connected_source_net_ids',[]))
ports={};by_name={x['name']:x for x in cs.values()}
for pid,p in sp.items():
 if p['source_component_id']not in cs:continue
 ports[(cs[p['source_component_id']]['name'],p.get('pin_number'))]=pn[pid]
def check(ref,pin,net):assert ports[(ref,pin)]=={net},(ref,pin,net,ports[(ref,pin)])
flows=[]
def flow(ref,mpn,inp,in_net,out,out_net,kind):
 assert by_name[ref]['manufacturer_part_number']==mpn;check(ref,inp,in_net);check(ref,out,out_net)
 flows.append({'component':ref,'mpn':mpn,'input_pin':inp,'input_rail':in_net,'output_pin':out,'output_rail':out_net,'kind':kind,'draw_A':None,'all_state_power_flow_and_load_accepted':False})
flow('U110','TPS2051BDBVR',5,'SYS_5V',1,'CTRL_SYS_5V','load_switch');check('U110',4,'SYS_5V')
flow('U62','TLV75533PDYDR',1,'CTRL_SYS_5V',5,'CTRL_3V3','LDO')
flow('U66','TLV75533PDRVR',6,'CTRL_SYS_5V',1,'HAPTIC_3V3','LDO')
flow('U73','TLV75533PDBVR',1,'USB_PORT3_VBUS',5,'HP_3V3','LDO')
flow('U140','TPS2553DBVR',1,'MODULE_3V3',6,'MICROSD_VDD','load_switch')
assert by_name['U15']['manufacturer_part_number']=='TPS62162DSGR';check('U15',2,'SYS_5V');check('U15',7,'HUB_BUCK_SW');check('L15',1,'HUB_BUCK_SW');check('L15',2,'HUB_3V3')
flows.append({'component':'U15+L15','mpn':'TPS62162DSGR+SRN3015-2R2M','input_rail':'SYS_5V','output_rail':'HUB_3V3','kind':'buck_with_actual_switch_inductor_path','draw_A':None,'all_state_power_flow_and_load_accepted':False})
for number in range(1,8):
 ref='U20'if number<=4 else'U21';pin={1:15,2:14,3:11,4:10,5:15,6:14,7:11}[number];check(ref,2,'SYS_5V');check(ref,6,'SYS_5V')
 flow(ref,'TPS2054BDR',2 if number in [1,2,5,6]else 6,'SYS_5V',pin,f'USB_PORT{number}_VBUS','one_of_seven_USB_switch_outputs')
for pin in [77,79,81,83,85,87]:check('J1',pin,'MODULE_5V')
for pin in [78,84,86]:check('J1',pin,'MODULE_3V3')
rails=['MODULE_5V','SYS_5V','AON_3V3','NVME_3V3','MODULE_3V3','HUB_3V3','CTRL_SYS_5V','CTRL_3V3','HAPTIC_3V3','HP_3V3','MICROSD_VDD']+[f'USB_PORT{k}_VBUS'for k in range(1,8)]+['LCD_DVDD','LCD_AVDD','LCD_VGH','LCD_VGL','LCD_LED_A','LCD_LED_K']
required_missing=['MODULE_5V','SYS_5V','AON_3V3','NVME_3V3','LCD_DVDD','LCD_AVDD','LCD_VGH','LCD_VGL','LCD_LED_A']
providers=collections.defaultdict(list)
for f in flows:providers[f['output_rail']].append(f['component'])
providers['MODULE_3V3']=['Installed compute module viaJ1.84/86; module5V source missing']
entries=[]
for net in rails:
 members=[]
 for pid,p in sp.items():
  if net not in pn[pid]or p['source_component_id']not in cs:continue
  c=cs[p['source_component_id']];members.append({'component':c['name'],'pin':p.get('pin_number'),'name':p['name'],'mpn':c.get('manufacturer_part_number'),'kind':c.get('ftype')})
 entries.append({'rail':net,'all_logical_members':members,'distinct_components':sorted({m['component']for m in members}),'source_topology':providers.get(net,[]),'required_local_source_missing':net in required_missing,'qualified_total_current_A':None,'note':'Multiple pins of one part are not independent loads; source identification does not prove a rated power path'})
for net in required_missing:
 assert not providers[net],('Declared missing source actually found',net)
assert {m['component']for e in entries if e['rail']=='NVME_3V3'for m in e['all_logical_members']}=={'J30'}
assert {m['component']for e in entries if e['rail']=='MODULE_5V'for m in e['all_logical_members']}=={'J1'}
scenarios=[]
for module_A in [1.4,3.]:
 for auxiliary_A in [.25,.5,1.,2.]:
  total=module_A+auxiliary_A
  scenarios.append({'module5V_input_A':module_A,'module_value_kind':'manufacturer_typical_excludes_external3V3_1V8_loads'if module_A==1.4 else'engineering_allocation_not_manufacturer_maximum','assumed_extra5V_equivalent_A':auxiliary_A,'total_assumed5V_A':total,'exceeds_old3A_boost_design_hypothesis':total>3,'input_A_at3V_5p25Voutput_85pct_assumed_efficiency':5.25*total/(3*.85),'none_of_these_load_or_efficiency_values_are_accepted_limits':True})
out={'status':'POWER_TOPOLOGY_AUDITED_COMPLETE_BUDGET_AND_SOURCES_MISSING','input_sha256':sha,'rails':entries,'functional_flows':flows,'missing_required_sources':required_missing,'U110_enable_follows_SYS5V':True,'scenarios':scenarios,'load_budget_complete':False,'unknown_loads_treated_as_zero':False,'important_boundaries':['CM4typical1.4A excludes loads on its3V3/1V8outputs; add external rail power through appropriate efficiency when using that typical figure','Do not separately add module-derived peripheral loads when a chosen module-input envelope already includes them','Do not count hub supply pins, USB switch pins or amplifier supply pins as separate full-chip loads','USB switch and regulator output-current ratings are capacities, not expected consumption or guaranteed protection ceilings','NVME3V3 connectivity to nine socket contacts is not a voltage source, SSD current allocation or storage usability proof','LCD bridge/bias/backlight and WiFi/Bluetooth hardware need actual designs and allocations; missing hardware is not a zero load','The3A boost study is a converter-design hypothesis, not a full-carrier power budget','Actual pack/PCM/wiring/JSTVH/charger path, efficiency, thermal conditions and source transitions remain unqualified'],'carrier_changed':False,'manufacturing_ready':False,'hardware_accepted':False}
p=R/('evidence/power/system-budget/topology.json'if sha.startswith('e77e4164')else'evidence/power/carrier-ledger/topology.json');p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(out,indent=2)+'\n');print(json.dumps({'input_sha256':sha,'rails_audited':len(entries),'functional_flows':len(flows),'required_sources_missing':required_missing,'load_budget_complete':False},indent=2))
