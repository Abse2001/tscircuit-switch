// Joint control fanout replaces only two obstructing strap routes.
import React,{Children,cloneElement,isValidElement} from 'react';
import {readFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
import Base from './usb-remaining-branches';
import {savedLocalFanout} from '../scripts/saved_local_fanout';
const p=JSON.parse(readFileSync('evidence/power/hub-control-escape/complete-paths.json','utf8'));
const replaced=new Set(['.U10 > .pin40','.R123 > .pin1','.U10 > .pin45','.R124 > .pin1']);
export default()=>{
 if(createHash('sha256').update(readFileSync('dist/usb-remaining-branches/circuit.json')).digest('hex')!==p.baseline_sha256||p.unrouted_count||p.paths.length!==10)throw new Error('Incomplete hub control fanout');
 const nets=[...new Set<string>(p.paths.map((x:any)=>x.net))];if(nets.length!==6)throw new Error('Unexpected hub control nets');
 const b=Base();let changed=0;
 const children=Children.toArray(b.props.children).map((child:any)=>{
  if(!isValidElement(child)||child.type!=='autoroutingphase'||(child.props as any).name!=='hub-straps')return child;
  const props=child.props as any;changed++;
  return cloneElement(child as any,{connections:props.connections.filter((s:string)=>!replaced.has(s)),pcbTracePaths:props.pcbTracePaths.filter((x:any)=>!replaced.has(x.connection))});
 });
 if(changed!==1)throw new Error('Expected one original hub strap phase');
 const additions=nets.map((net:string,i:number)=>{
  const paths=p.paths.filter((x:any)=>x.net===net),connections=[...new Set<string>(paths.flatMap((x:any)=>[x.source,x.destination].map(([r,k]:any)=>`.${r} > .pin${k}`)))];
  const plan={...p,net,paths,connections,trace_id_prefix:'hub_control_'+net};
  return <autoroutingphase name={'hub-control-'+net} phaseIndex={117+i} autorouter="fanout" connections={connections} algorithmFn={async(input:any)=>savedLocalFanout({...plan,net_source_trace_ids:input.connections.map((x:any)=>x.source_trace_id)})(input)}/>;
 });
 return cloneElement(b,{},...children,...additions);
};
