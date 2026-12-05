from pathlib import Path
import json,collections
r=Path(__file__).resolve().parents[1]
def nets(path):
 j=json.loads(path.read_text());cs={x['source_component_id']:x for x in j if x['type']=='source_component'};ps={x['source_port_id']:x for x in j if x['type']=='source_port'};ns={x['source_net_id']:x['name'] for x in j if x['type']=='source_net'};out=collections.defaultdict(set)
 for t in j:
  if t['type']=='source_trace':
   for n in t.get('connected_source_net_ids',[]):
    for p in t.get('connected_source_port_ids',[]):
     port=ps[p];out[ns[n]].add((cs[port['source_component_id']]['name'],port['pin_number']))
 return out
cn=nets(r/'dist/index/circuit.json');hn=nets(r/'evidence/schematic-406.circuit.json');plan=json.loads((r/'evidence/routing-plan.json').read_text());used={n for p in plan['phases'] for n in p['nets']}
selected=[]
for n,pins in sorted(cn.items()):
 if n in used or not 2<=len(pins)<=6 or pins!=hn.get(n):continue
 allowed=(n.startswith('AUDIO_') and not any(t in n for t in ['USB','VCC','VDD','XTI','XTO'])) or (n.startswith('CTRL_') and any(t in n for t in ['HAPTIC','IMU','ADC','RUN','DISABLE','FAULT'])) or (n.startswith('USB_PORT') and any(t in n for t in ['OVERCURRENT','POWER_EN'])) or n in ['MIC_BIASED_INPUT','HEADPHONE_L','HEADPHONE_R']
 if allowed:selected.append(n)
existing_numbers=[int(p['name'].split('-')[-1]) for p in plan['phases'] if p['name'].startswith('local-signals-')]
start_number=max(existing_numbers,default=0)+1
new=[]
for i in range(0,len(selected),4):
 ns=selected[i:i+4];new.append({'name':f'local-signals-{start_number+i//4}','phaseIndex':len(plan['phases'])+i//4,'nets':ns,'connections':[f'.{ref} > .pin{pin}' for n in ns for ref,pin in sorted(cn[n])]})
plan['phases']+=new;plan['status']='STUDY: complete historical endpoint coverage, no electrical or full-board acceptance';(r/'evidence/routing-study-plan.json').write_text(json.dumps(plan,indent=2)+'\n')
rows=['import React, {cloneElement,Children} from "react";','import Board from "../index";','export default () => {const base=Board();return cloneElement(base,{},...Children.toArray(base.props.children),']
for p in new:
 checkpoint=r/'dist/routing-study/checkpoints'/(p['name']+'.paths.json')
 saved=' pcbTracePaths={'+checkpoint.read_text()+'}' if checkpoint.exists() else ''
 rows.append('<autoroutingphase name='+json.dumps(p['name'])+' phaseIndex={'+str(p['phaseIndex'])+'} connections={'+json.dumps(p['connections'])+'}'+saved+'/>, ')
rows += [');};'];(r/'studies/local-signal-routing.tsx').write_text('\n'.join(rows)+'\n');print(json.dumps({'added_nets':len(selected),'added_phases':len(new)}))
