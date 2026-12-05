"""Retain completed study phases; exclude the two failed/unqualified USB phases.
No copper is accepted by this export. Native replay and independent checks follow.
"""
from pathlib import Path
import json,collections
r=Path(__file__).resolve().parents[1];j=json.loads((r/'dist/routing-study/circuit.json').read_text())
plan=json.loads((r/'evidence/routing-study-plan.json').read_text());excluded={'local-signals-11','local-signals-12'};plan['phases']=[p for p in plan['phases'] if p['name'] not in excluded]
plan['excluded_study_phases']={'local-signals-11':'New USB5/6 vias violate original hub trace clearances','local-signals-12':'Default router failed to complete USB7 enable/overcurrent'}
plan['status']='Native replay candidate; independent validation required'
(r/'evidence/routing-recovery-plan.json').write_text(json.dumps(plan,indent=2)+'\n')
sc={x['source_component_id']:x['name'] for x in j if x['type']=='source_component'};sp={x['source_port_id']:x for x in j if x['type']=='source_port'};pp={x['pcb_port_id']:x for x in j if x['type']=='pcb_port'};st={x['source_trace_id']:x for x in j if x['type']=='source_trace'};ns={x['source_net_id']:x['name'] for x in j if x['type']=='source_net'}
np={n:p for p in plan['phases'] for n in p['nets']};paths=collections.defaultdict(list)
for t in j:
 if t['type']!='pcb_trace':continue
 names=[ns[n] for n in st.get(t['source_trace_id'],{}).get('connected_source_net_ids',[])];name=ns.get(t.get('connection_name')) or next(iter(names),None) or ns.get(t['source_trace_id'])
 if name not in np or not np[name]['name'].startswith('local-signals-'):continue
 ids=[v for p in t['route'] for k,v in p.items() if k in ['start_pcb_port_id','end_pcb_port_id']]+t.get('connectsTo',[])
 port=next((sp[pp[x]['source_port_id']] for x in ids if x in pp),None)
 if port:selector=f'.{sc[port["source_component_id"]]} > .pin{port["pin_number"]}'
 else:
  source=st.get(t['source_trace_id']);assert source and source.get('connected_source_port_ids'),t['pcb_trace_id'];port=sp[source['connected_source_port_ids'][0]];selector=f'.{sc[port["source_component_id"]]} > .pin{port["pin_number"]}'
 route=[{k:v for k,v in p.items() if k not in ['start_pcb_port_id','end_pcb_port_id']} for p in t['route']]
 paths[np[name]['name']].append({'connection':selector,'route':route})
rows=['import React,{Children,cloneElement} from "react";','import Board from "../index";','export default()=>{const base=Board();return cloneElement(base,{},...Children.toArray(base.props.children),']
for p in plan['phases']:
 if not p['name'].startswith('local-signals-'):continue
 rows.append('<autoroutingphase name='+json.dumps(p['name'])+' phaseIndex={'+str(p['phaseIndex'])+'} connections={'+json.dumps(p['connections'])+'} pcbTracePaths={'+json.dumps(paths[p['name']],separators=(',',':'))+'}/>,')
rows.append(');};');(r/'studies/routing-recovery.tsx').write_text('\n'.join(rows)+'\n');print({k:len(v) for k,v in paths.items()})
