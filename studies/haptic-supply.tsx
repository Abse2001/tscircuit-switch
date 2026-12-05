// Disabled/unqualified haptic branch: physical supply and REG bypass routing only.
import React,{Children,cloneElement} from 'react';
import {readFileSync} from 'node:fs';
import Board from './controller-5v';
import {savedLocalFanout} from '../scripts/saved_local_fanout';
const plan=JSON.parse(readFileSync('evidence/controller/haptic-supply/paths.json','utf8'));
const groundPlan=JSON.parse(readFileSync('evidence/controller/haptic-supply/ground-return.json','utf8'));
const ground=async(input:any)=>savedLocalFanout({...groundPlan,net_source_trace_ids:input.connections.map((x:any)=>x.source_trace_id)})(input);
const supply=async(input:any)=>savedLocalFanout({...plan,net_source_trace_ids:input.connections.map((x:any)=>x.source_trace_id)})(input);
export default()=>{
 const b=Board();const connections=['.U66 > .pin1',...plan.paths.map((p:any)=>p.connection)];
 return cloneElement(b,{},...Children.toArray(b.props.children),<autoroutingphase name="haptic-supply" phaseIndex={85} autorouter="fanout" connections={connections} algorithmFn={supply}/>,<autoroutingphase name="haptic-ground-return" phaseIndex={86} autorouter="fanout" connections={['.C642 > .pin2']} algorithmFn={ground}/>);
};
