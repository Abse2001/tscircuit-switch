// Bounded movement of two unrouted supply capacitors; retain every existing track/via.
import React,{Children,cloneElement,isValidElement} from 'react';
import {readFileSync} from 'node:fs';
import Board from './ctrl-3v3-local';
import {savedLocalFanout} from '../scripts/saved_local_fanout';
const plan=JSON.parse(readFileSync('evidence/controller/ctrl-3v3-placement-paths.json','utf8'));
export default()=>{
 if(plan.status!=='PLACEMENT_GEOMETRY_NATIVE_CHECKS_PENDING'||plan.baseline_sha256!=='5db054a71e9c48f2a8580431c330cac02c44b1cbdc73fdbf1a4fd1a32604de61')throw new Error('Invalid placement plan');
 let moved=0;
 function visit(v:React.ReactNode):React.ReactNode {
  if(!isValidElement(v))return v;
  const e=v as React.ReactElement<any>,p={...e.props},change=plan.component_changes[p.name];
  if(change&&e.type==='capacitor'){
   if(p.pcbX!==change.old_center[0]||p.pcbY!==change.old_center[1])throw new Error('Unexpected original capacitor placement');
   [p.pcbX,p.pcbY]=change.center;moved++;
  }
  return cloneElement(e,p,...Children.toArray(p.children).map(visit));
 }
 const b=visit(Board()) as React.ReactElement<any>;
 if(moved!==Object.keys(plan.component_changes).length)throw new Error('Unexpected placement scope');
 return cloneElement(b,{},...Children.toArray(b.props.children),
 <autoroutingphase name="ctrl-3v3-placement" phaseIndex={76} autorouter="fanout" fanoutPourNetMap={{inner1:'GND',inner2:'CTRL_3V3'}} connections={plan.paths.map((p:any)=>p.connection)} algorithmFn={savedLocalFanout(plan)}/>);
};
