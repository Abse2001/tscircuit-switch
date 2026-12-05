import {cloneElement} from 'react';
import {readFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
import Base from './hub-control-escape';
import {savedLocalFanout} from '../scripts/saved_local_fanout';
const p=JSON.parse(readFileSync('evidence/power/system-local-supplies/paths.json','utf8'));
const g=JSON.parse(readFileSync('evidence/power/system-local-supplies/ground-paths.json','utf8'));
export default()=>{
 if(createHash('sha256').update(readFileSync('dist/hub-control-escape/circuit.json')).digest('hex')!==p.baseline_sha256||p.paths.length!==14||p.unrouted.length)throw Error('Incomplete local supply plan');
 if(p.paths.some((x:any)=>x.net!=='SYS_5V'))throw Error('Unexpected supply net');
 const connections=[...new Set<string>(p.paths.flatMap((x:any)=>[x.source,x.destination].map(([r,k]:any)=>`.${r} > .pin${k}`)))];
 if(connections.length!==21)throw Error('Unexpected supply endpoint count');
 const plan={...p,net:'SYS_5V',connections,trace_id_prefix:'system_local_5v'};
 if(g.paths.length!==4||g.feedback_input_sha256!=='391f01987f5aacca53d0ca2c2c059a604268901062cfb07cdceba6644093da41')throw Error('Incomplete ground restoration');
 const ground={...g,trace_id_prefix:'system_local_ground'};
 const b=Base();
 return cloneElement(b,{},...b.props.children,<autoroutingphase name="system-local-5v" phaseIndex={124}
  autorouter="fanout" connections={connections}
  algorithmFn={async(input:any)=>savedLocalFanout({...plan,net_source_trace_ids:input.connections.map((x:any)=>x.source_trace_id)})(input)}/>,
  <autoroutingphase name="system-local-ground-restoration" phaseIndex={125} autorouter="fanout"
   fanoutPourNetMap={{inner1:'GND'}} connections={g.connections}
   algorithmFn={async(input:any)=>savedLocalFanout({...ground,net_source_trace_ids:input.connections.map((x:any)=>x.source_trace_id)})(input)}/>);
};
