// Final supply-escape trial: fixed MCU/clock geometry and one bottom-side capacitor.
import React,{Children,cloneElement,isValidElement} from 'react';
import {readFileSync} from 'node:fs';
import Board from './ctrl-3v3-repair';
import {savedLocalFanout} from '../scripts/saved_local_fanout';
const plan=JSON.parse(readFileSync('evidence/controller/ctrl-3v3-final-escape.json','utf8'));
const baseline=JSON.parse(readFileSync('dist/ctrl-3v3-repair/circuit.json','utf8'));
const originals=new Map(baseline.filter((x:any)=>x.type==='pcb_trace').map((x:any)=>[x.pcb_trace_id,x]));
export default()=>{
 if(plan.status!=='GEOMETRY_NATIVE_CHECKS_PENDING'||plan.baseline_sha256!=='d896160d22ef0e38329ed1503da8350d251c58efb5864852905da55601c48162')throw new Error('Invalid final escape plan');
 let flipped=0,replaced=0;
 function visit(v:React.ReactNode):React.ReactNode {
  if(!isValidElement(v))return v;
  const e=v as React.ReactElement<any>,p={...e.props};
  if(p.name==='C602'&&e.type==='capacitor'){p.layer='bottom';flipped++;}
  if(e.type==='autoroutingphase'&&p.pcbTracePaths)p.pcbTracePaths=p.pcbTracePaths.map((path:any)=>{
   const replacement=plan.signal_changes.find((c:any)=>{const old:any=originals.get(c.trace_id);return old&&Number(c.trace_id.split('_').at(-2))===p.phaseIndex&&path.route[0].x===old.route[0].x&&path.route[0].y===old.route[0].y;});
   if(replacement){replaced++;return {...path,route:replacement.route};}return path;
  });
  return cloneElement(e,p,...Children.toArray(p.children).map(visit));
 }
 const b=visit(Board()) as React.ReactElement<any>;
 if(flipped!==1||replaced!==3)throw new Error(`Unexpected final escape scope ${flipped}/${replaced}`);
 return cloneElement(b,{},...Children.toArray(b.props.children),<autoroutingphase name="ctrl-3v3-final-escape" phaseIndex={80} autorouter="fanout" fanoutPourNetMap={{inner1:'GND',inner2:'CTRL_3V3'}} connections={plan.paths.map((p:any)=>p.connection)} algorithmFn={savedLocalFanout(plan)}/>);
};
