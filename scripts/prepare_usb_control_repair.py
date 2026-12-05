"""Retry the six failed USB control nets separately with the default router."""
from pathlib import Path
import json,collections
r=Path(__file__).resolve().parents[1];j=json.loads((r/'dist/index/circuit.json').read_text());plan=json.loads((r/'evidence/routing-plan.json').read_text())
cs={x['source_component_id']:x['name'] for x in j if x['type']=='source_component'};sp={x['source_port_id']:x for x in j if x['type']=='source_port'};ns={x['source_net_id']:x['name'] for x in j if x['type']=='source_net'};ends=collections.defaultdict(set)
for t in j:
 if t['type']=='source_trace':
  for n in t.get('connected_source_net_ids',[]):
   for p in t.get('connected_source_port_ids',[]):ends[ns[n]].add(f'.{cs[sp[p]["source_component_id"]]} > .pin{sp[p]["pin_number"]}')
new=[]
for port in [5,6,7]:
 for signal in ['OVERCURRENT_N','POWER_EN']:
  net=f'USB_PORT{port}_{signal}';assert len(ends[net])==3
  new.append({'name':f'usb-control-repair-{len(new)+1}','nets':[net],'phaseIndex':len(plan['phases'])+len(new),'connections':sorted(ends[net])})
plan['phases']+=new;plan['status']='Isolated USB routing study; not accepted';(r/'evidence/usb-control-repair-plan.json').write_text(json.dumps(plan,indent=2)+'\n')
rows=['import React,{Children,cloneElement} from "react";','import Board from "../index";','export default()=>{const base=Board();return cloneElement(base,{},...Children.toArray(base.props.children),']
for p in new:
 checkpoint=r/'dist/usb-control-repair/checkpoints'/(p['name']+'.paths.json');saved=' pcbTracePaths={'+checkpoint.read_text()+'}' if checkpoint.exists() else ''
 rows.append('<autoroutingphase name='+json.dumps(p['name'])+' phaseIndex={'+str(p['phaseIndex'])+'} connections={'+json.dumps(p['connections'])+'}'+saved+'/>,')
rows.append(');};');(r/'studies/usb-control-repair.tsx').write_text('\n'.join(rows)+'\n')
s=(r/'scripts/route_local_signal_study.tsx').read_text().replace('../studies/local-signal-routing','../studies/usb-control-repair').replace("out='dist/routing-study'","out='dist/usb-control-repair'");(r/'scripts/route_usb_control_repair.tsx').write_text(s)
print('Prepared six one-net default phases; accepted 106-net source unchanged')
