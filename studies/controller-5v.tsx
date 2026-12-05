// Geometric supply candidate only: upstream startup/current/thermal qualification remains open.
import React,{Children,cloneElement} from 'react';
import {readFileSync} from 'node:fs';
import Board from './controller-thermal-ldo';
import {savedLocalFanout} from '../scripts/saved_local_fanout';
const plan=JSON.parse(readFileSync('evidence/controller/thermal-ldo/ctrl-sys-5v-paths.json','utf8'));
const algorithm=async(input:any)=>{
 const p={...plan,net_source_trace_ids:input.connections.map((x:any)=>x.source_trace_id)};
 return savedLocalFanout(p)(input);
};
const groundAlgorithm=async(input:any)=>savedLocalFanout({trace_id_prefix:'ldo_ground_return',net_source_trace_ids:input.connections.map((x:any)=>x.source_trace_id),paths:[plan.ground_return]})(input);
export default()=>{
 const b=Board();
 return cloneElement(b,{},...Children.toArray(b.props.children),<autoroutingphase name="controller-5v-feed" phaseIndex={83} autorouter="fanout" connections={['.U62 > .pin1','.U62 > .pin3','.C615 > .pin1','.U110 > .pin1','.C1101 > .pin1','.U66 > .pin6','.C630 > .pin1']} algorithmFn={algorithm}/>,<autoroutingphase name="ldo-ground-return" phaseIndex={84} autorouter="fanout" connections={['.U62 > .pin2']} algorithmFn={groundAlgorithm}/>);
};
