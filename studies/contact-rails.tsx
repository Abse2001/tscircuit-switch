// Physical existing-net interconnects only; upstream sources and loads unqualified.
import React,{Children,cloneElement} from 'react';
import {readFileSync} from 'node:fs';
import Board from './haptic-supply';
import {savedLocalFanout} from '../scripts/saved_local_fanout';
const plan=JSON.parse(readFileSync('evidence/power/contact-rails/paths.json','utf8'));
export default()=>{
 if(plan.baseline_sha256!=='3adfe47d2b0e3f5d88edbfe27642e8a8943f9f43ad0a418e738764c608dd79f0')throw new Error('Wrong contact rail baseline');
 const b=Board();const clusters=plan.clusters.filter((c:any)=>c.paths.length&&!c.pending.length);
 return cloneElement(b,{},...Children.toArray(b.props.children),...clusters.map((c:any,i:number)=><autoroutingphase name={'contacts-'+c.net} phaseIndex={87+i} autorouter="fanout" connections={['.'+c.paths[0].destination[0]+' > .pin'+c.paths[0].destination[1],...c.paths.map((p:any)=>p.connection)]} algorithmFn={async(input:any)=>savedLocalFanout({...c,net_source_trace_ids:input.connections.map((x:any)=>x.source_trace_id)})(input)}/>));
};
