// Additive supply/clock and ground repair; old copper, pinouts and enables stay exact.
import React,{Children,cloneElement} from 'react';
import {readFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
import Base from './module-3v3';
import {savedLocalFanout} from '../scripts/saved_local_fanout';
const p=JSON.parse(readFileSync('evidence/power/usb-audio-supply-clock/paths.json','utf8'));
const g=JSON.parse(readFileSync('evidence/power/usb-audio-supply-clock/ground-paths.json','utf8'));
export default()=>{
 if(createHash('sha256').update(readFileSync('dist/module-3v3/circuit.json')).digest('hex')!==p.baseline_sha256||p.unrouted.length||p.paths.length!==13||g.paths.length!==4||g.feedback_input_sha256!=='b0697ce0aeb2f706a45cd41baad79bfa3f981591081373842230ec8686cff125')throw new Error('Incomplete USB audio plan');
 const nets=[...new Set<string>(p.paths.map((x:any)=>x.net))];
 if(nets.length!==4)throw new Error('Unexpected cluster nets');
 const b=Base();
 const additions=nets.map((net:string,i:number)=>{
  const paths=p.paths.filter((x:any)=>x.net===net),connections=[...new Set<string>(paths.flatMap((x:any)=>[x.source,x.destination].map(([ref,pin]:any)=>`.${ref} > .pin${pin}`)))];
  const plan={...p,net,paths,connections,trace_id_prefix:'usb_switch_'+net};
  return <autoroutingphase name={'usb-audio-'+net} phaseIndex={109+i} autorouter="fanout" connections={connections} algorithmFn={async(input:any)=>savedLocalFanout({...plan,net_source_trace_ids:input.connections.map((x:any)=>x.source_trace_id)})(input)}/>;
 });
 return cloneElement(b,{},...Children.toArray(b.props.children),...additions,<autoroutingphase name="usb-audio-ground-restoration" phaseIndex={113} autorouter="fanout" fanoutPourNetMap={{inner1:"GND"}} connections={g.connections} algorithmFn={async(input:any)=>savedLocalFanout({...g,net_source_trace_ids:input.connections.map((x:any)=>x.source_trace_id)})(input)}/>);
};
