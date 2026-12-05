// Module-output 3V3 routing candidate; source, pin assignments and enables unchanged.
import React,{Children,cloneElement} from 'react';
import {readFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
import Base from './controller-usb-reference';
import {savedLocalFanout} from '../scripts/saved_local_fanout';
const p=JSON.parse(readFileSync('evidence/power/module-3v3/paths.json','utf8'));
const g=JSON.parse(readFileSync('evidence/power/module-3v3/ground-paths.json','utf8'));
export default()=>{
 const raw=readFileSync('dist/controller-usb-reference/circuit.json');
 if(createHash('sha256').update(raw).digest('hex')!==p.baseline_sha256||p.unrouted.length||p.paths.length!==9||g.paths.length!==1)throw new Error('Incomplete module3V3 plan');
 const b=Base();
 return cloneElement(b,{},...Children.toArray(b.props.children),<autoroutingphase name="module-3v3-distribution" phaseIndex={107} autorouter="fanout" connections={p.connections} algorithmFn={async(input:any)=>savedLocalFanout({...p,net_source_trace_ids:input.connections.map((x:any)=>x.source_trace_id)})(input)}/>,<autoroutingphase name="module-mux-ground-restoration" phaseIndex={108} autorouter="fanout" fanoutPourNetMap={{inner1:"GND"}} connections={g.connections} algorithmFn={async(input:any)=>savedLocalFanout({...g,net_source_trace_ids:input.connections.map((x:any)=>x.source_trace_id)})(input)}/>);
};
