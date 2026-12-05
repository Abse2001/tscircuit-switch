// Supply repair with explicitly bounded signal changes; manufacturing checks required.
import React,{Children,cloneElement,isValidElement} from 'react';
import {readFileSync} from 'node:fs';
import Board from './ctrl-3v3-placement';
import {savedLocalFanout} from '../scripts/saved_local_fanout';
const plan=JSON.parse(readFileSync('evidence/controller/ctrl-3v3-signal-repair-paths.json','utf8'));
const baseline=JSON.parse(readFileSync('dist/ctrl-3v3-local/circuit.json','utf8'));
const originals=new Map(baseline.filter((x:any)=>x.type==='pcb_trace').map((x:any)=>[x.pcb_trace_id,x]));
export default()=>{
 if(plan.status!=='JOINT_GEOMETRY_NATIVE_CHECKS_PENDING')throw new Error('Incomplete supply repair');
 let changed=0;
 function visit(v:React.ReactNode):React.ReactNode {
  if(!isValidElement(v))return v;
  const e=v as React.ReactElement<any>,p={...e.props};
  if(e.type==='autoroutingphase'&&p.pcbTracePaths)p.pcbTracePaths=p.pcbTracePaths.map((path:any)=>{
   const replacement=plan.signal_changes.find((c:any)=>{const old:any=originals.get(c.trace_id);return old&&Number(c.trace_id.split('_').at(-2))===p.phaseIndex&&path.route[0].x===old.route[0].x&&path.route[0].y===old.route[0].y;});
   if(!replacement)return path;changed++;return {...path,route:replacement.route};
  });
  return cloneElement(e,p,...Children.toArray(p.children).map(visit));
 }
 const b=visit(Board()) as React.ReactElement<any>;
 if(changed!==plan.signal_changes.length)throw new Error('Unexpected signal repair scope');
 return cloneElement(b,{},...Children.toArray(b.props.children),<autoroutingphase name="ctrl-3v3-west" phaseIndex={77} autorouter="fanout" fanoutPourNetMap={{inner1:'GND',inner2:'CTRL_3V3'}} connections={plan.paths.map((p:any)=>p.connection)} algorithmFn={savedLocalFanout(plan)}/>);
};
