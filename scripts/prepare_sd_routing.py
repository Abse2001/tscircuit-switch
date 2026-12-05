from pathlib import Path
import json,collections
r=Path(__file__).resolve().parents[1];j=json.loads((r/'dist/native-roundtrip.circuit.json').read_text())
cs={x['source_component_id']:x['name'] for x in j if x['type']=='source_component'};sp={x['source_port_id']:x for x in j if x['type']=='source_port'};ns={x['source_net_id']:x['name'] for x in j if x['type']=='source_net'};endpoints=collections.defaultdict(set)
for t in j:
 if t['type']=='source_trace':
  for n in t.get('connected_source_net_ids',[]):
   for p in t.get('connected_source_port_ids',[]):endpoints[ns[n]].add(f'.{cs[sp[p]["source_component_id"]]} > .pin{sp[p]["pin_number"]}')
plan=json.loads((r/'evidence/routing-plan.json').read_text());extra=[]
for name,names in [('sd-local-power',['ILIM','ILIM_MID','VDD','PWR_ON']),('sd-data-lower',['DAT0','DAT1','DAT2']),('sd-data-upper',['DAT3','CMD','CLK'])]:
 nets=['MICROSD_'+n for n in names];assert all(len(endpoints[n])>=2 for n in nets)
 extra.append({'name':name,'nets':nets,'phaseIndex':len(plan['phases'])+len(extra),'connections':sorted({s for n in nets for s in endpoints[n]})})
plan['phases']+=extra;plan['status']='SD routing candidate; validate electrically and geometrically before promotion';(r/'evidence/sd/routing-plan.json').write_text(json.dumps(plan,indent=2)+'\n')
rows=['import React,{Children,cloneElement} from "react";','import Board from "../index";','export default()=>{const base=Board();return cloneElement(base,{},...Children.toArray(base.props.children),']
for p in extra:
 cache=r/'dist/sd-routing/checkpoints'/(p['name']+'.paths.json');saved=' pcbTracePaths={'+cache.read_text()+'}' if cache.exists() else ''
 rows.append('<autoroutingphase name='+json.dumps(p['name'])+' phaseIndex={'+str(p['phaseIndex'])+'} connections={'+json.dumps(p['connections'])+'}'+saved+'/>,')
rows.append(');};');(r/'studies/sd-routing.tsx').write_text('\n'.join(rows)+'\n')
s=(r/'scripts/route_local_signal_study.tsx').read_text().replace('../studies/local-signal-routing','../studies/sd-routing').replace("out='dist/routing-study'","out='dist/sd-routing'");(r/'scripts/route_sd.tsx').write_text(s)
print('Prepared 10 SD signal/local-power nets across three default phases; global 3.3 V and GND remain separate')
