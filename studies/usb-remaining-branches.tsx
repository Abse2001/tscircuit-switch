// Add only previously unrouted USB power branches .
import React,{Children,cloneElement} from 'react';
import {readFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
import Base from './usb-audio-supply-clock';
import {savedLocalFanout} from '../scripts/saved_local_fanout';
const p=JSON.parse(readFileSync('evidence/power/usb-remaining-branches/paths.json','utf8'));
export default()=>{
 if(createHash('sha256').update(readFileSync('dist/usb-audio-supply-clock/circuit.json')).digest('hex')!==p.baseline_sha256||p.unrouted.length||p.paths.length!==3)throw new Error('Incomplete remaining USB branch plan');
 const nets=[...new Set<string>(p.paths.map((x:any)=>x.net))];
 if(nets.length!==3)throw new Error('Unexpected remaining USB nets');
 const b=Base();
 const additions=nets.map((net:string,i:number)=>{
  const paths=p.paths.filter((x:any)=>x.net===net),connections=[...new Set<string>(paths.flatMap((x:any)=>[x.source,x.destination].map(([ref,pin]:any)=>`.${ref} > .pin${pin}`)))];
  const plan={...p,net,paths,connections,trace_id_prefix:'usb_remaining_'+net};
  return <autoroutingphase name={'usb-remaining-'+net} phaseIndex={114+i} autorouter="fanout" connections={connections} algorithmFn={async(input:any)=>savedLocalFanout({...plan,net_source_trace_ids:input.connections.map((x:any)=>x.source_trace_id)})(input)}/>;
 });
 return cloneElement(b,{},...Children.toArray(b.props.children),...additions);
};
