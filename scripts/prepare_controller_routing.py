"""Route existing controller signals with unchanged endpoint sets and default phases."""
from pathlib import Path
import json,collections,hashlib
r=Path(__file__).resolve().parents[1]
def netmap(j):
 sc={x['source_component_id']:x['name'] for x in j if x['type']=='source_component'};sp={x['source_port_id']:x for x in j if x['type']=='source_port'};ns={x['source_net_id']:x['name'] for x in j if x['type']=='source_net'};out=collections.defaultdict(set)
 for t in j:
  if t['type']=='source_trace':
   for n in t.get('connected_source_net_ids',[]):
    for p in t.get('connected_source_port_ids',[]):
     s=sp[p];out[ns[n]].add((sc[s['source_component_id']],s['pin_number']))
 return out
current=netmap(json.loads((r/'dist/ground-stitched/circuit.json').read_text()));historical=netmap(json.loads((r/'evidence/schematic-406.circuit.json').read_text()))
selected=['CTRL_BOOT_BUTTON','CTRL_QSPI_CSN','CTRL_QSPI_SCLK','CTRL_QSPI_SD0','CTRL_QSPI_SD1','CTRL_QSPI_SD2','CTRL_QSPI_SD3','CTRL_RUN','CTRL_XIN','CTRL_XOUT','CTRL_XTAL_OUT','HUB_XTAL1','HUB_XTAL2','HUB_POWER_GOOD','HUB_SUPPLY_EN','POWER_BUTTON_N','POWER_MCU_BOOT0','POWER_NTC_ADC','POWER_USB_VBUS_SENSE','PACK_MCU_SCL','PACK_MCU_SDA','USB_MUX_OE_N','USB_MUX_SELECT_RECOVERY']
plan=json.loads((r/'evidence/sd/routing-plan.json').read_text());used={n for p in plan['phases'] for n in p['nets']};selected=[n for n in selected if n not in used];new=[]
excluded={n:{'current':sorted(current[n]),'historical':sorted(historical[n]),'reason':'Endpoint mismatch requires schematic review before routing'} for n in selected if current[n]!=historical[n]}
selected=[n for n in selected if n not in excluded]
for net in selected:
 assert current[net]==historical[net],(net,current[net],historical[net])
 assert 2<=len(current[net])<=6
 new.append({'name':f'controller-signals-{len(new)+1}','nets':[net],'phaseIndex':len(plan['phases'])+len(new),'connections':[f'.{ref} > .pin{pin}' for ref,pin in sorted(current[net])]})
plan['phases']+=new;plan['phases'].append({'name':'ground-pours-and-stitches','nets':['GND']});plan['excluded_endpoint_mismatches']=excluded;plan['status']='Isolated study; no electrical, clock timing or complete-board acceptance';plan['source_sha256']=hashlib.sha256((r/'index.tsx').read_bytes()).hexdigest();(r/'evidence/controller-routing-plan.json').write_text(json.dumps(plan,indent=2)+'\n')
rows=['import React,{Children,cloneElement} from "react";','import Board from "../index";','export default()=>{const base=Board();return cloneElement(base,{},...Children.toArray(base.props.children),']
for p in new:rows.append('<autoroutingphase name='+json.dumps(p['name'])+' phaseIndex={'+str(p['phaseIndex'])+'} connections={'+json.dumps(p['connections'])+'}/>,')
rows.append(');};');(r/'studies/controller-routing.tsx').write_text('\n'.join(rows)+'\n')
s=(r/'scripts/route_usb_control_repair.tsx').read_text().replace('../studies/usb-control-repair','../studies/controller-routing').replace("out='dist/usb-control-repair'","out='dist/controller-routing'");(r/'scripts/route_controller.tsx').write_text(s)
print('Excluded endpoint mismatches:',json.dumps(excluded));print('Prepared',len(new),'single-net default phases with historical endpoint equality')
