// Additive USB power/control routing; no source, startup, enable or pinout changes.
import React,{Children,cloneElement} from 'react';
import {readFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
import Base from './module-3v3';
import {savedLocalFanout} from '../scripts/saved_local_fanout';
const p=JSON.parse(readFileSync('evidence/power/usb-switch-cluster/paths.json','utf8'));
export default()=>{
 if(createHash('sha256').update(readFileSync('dist/module-3v3/circuit.json')).digest('hex')!==p.baseline_sha256||p.unrouted.length||p.paths.length!==15)throw new Error('Incomplete USB switch cluster');
 const nets=[...new Set<string>(p.paths.map((x:any)=>x.net))];
 if(nets.length!==6)throw new Error('Unexpected cluster nets');
 const b=Base();
 return cloneElement(b,{},...Children.toArray(b.props.children),...nets.map((net:string,i:number)=>{
  const paths=p.paths.filter((x:any)=>x.net===net),connections=[...new Set<string>(paths.flatMap((x:any)=>[x.source,x.destination].map(([ref,pin]:any)=>`.${ref} > .pin${pin}`)))];
  const plan={...p,net,paths,connections,trace_id_prefix:'usb_switch_'+net};
  return <autoroutingphase key={net} name={'usb-switch-'+net} phaseIndex={109+i} autorouter="fanout" connections={connections} algorithmFn={async(input:any)=>savedLocalFanout({...plan,net_source_trace_ids:input.connections.map((x:any)=>x.source_trace_id)})(input)}/>;
 }));
};
