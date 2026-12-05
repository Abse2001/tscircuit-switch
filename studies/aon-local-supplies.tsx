import {cloneElement} from 'react';
import {readFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
import Base from './system-local-supplies';
import {savedLocalFanout} from '../scripts/saved_local_fanout';
const p=JSON.parse(readFileSync('evidence/power/aon-local-supplies/paths.json','utf8'));
const g=JSON.parse(readFileSync('evidence/power/aon-local-supplies/ground-paths.json','utf8'));
export default()=>{
 if(createHash('sha256').update(readFileSync('dist/system-local-supplies/circuit.json')).digest('hex')!==p.baseline_sha256||p.paths.length!==19||p.unrouted.length)throw Error('Incomplete AON local plan');
 if(p.paths.some((x:any)=>x.net!=='AON_3V3'))throw Error('Unexpected AON net');
 const connections=[...new Set<string>(p.paths.flatMap((x:any)=>[x.source,x.destination].map(([r,k]:any)=>`.${r} > .pin${k}`)))];
 if(connections.length!==21)throw Error('Unexpected AON endpoint count');
 const plan={...p,net:'AON_3V3',connections,trace_id_prefix:'aon_local_3v3'};
 if(g.paths.length!==4||g.feedback_input_sha256!=='a62c56631739f4f9a750e68af5efdca3bd79a20f4d0f31fe2037e5f9774702ee')throw Error('Incomplete AON ground restoration');
 const ground={...g,trace_id_prefix:'aon_local_ground'};
 const b=Base();
 return cloneElement(b,{},...b.props.children,<autoroutingphase name="aon-local-3v3" phaseIndex={126}
  autorouter="fanout" connections={connections}
  algorithmFn={async(input:any)=>savedLocalFanout({...plan,net_source_trace_ids:input.connections.map((x:any)=>x.source_trace_id)})(input)}/>,
  <autoroutingphase name="aon-local-ground-restoration" phaseIndex={127} autorouter="fanout"
   fanoutPourNetMap={{inner1:'GND'}} connections={g.connections}
   algorithmFn={async(input:any)=>savedLocalFanout({...ground,net_source_trace_ids:input.connections.map((x:any)=>x.source_trace_id)})(input)}/>);
};
