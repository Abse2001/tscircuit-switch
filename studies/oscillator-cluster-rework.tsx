// Bounded oscillator cluster trial: independent DRC/ground and clock qualification required.
import React,{Children,cloneElement,isValidElement} from 'react';
import {readFileSync} from 'node:fs';
import Board from './manufacturer-cad-repair';
const plan=JSON.parse(readFileSync('evidence/controller/oscillator-cluster-routes.json','utf8'));
const original=JSON.parse(readFileSync('dist/manufacturer-cad-repair/circuit.json','utf8'));
const oldTraces=new Map(original.filter((x:any)=>x.type==='pcb_trace').map((x:any)=>[x.pcb_trace_id,x]));
export default()=>{
 if(plan.status!=='ROUTED_NATIVE_CHECKS_REQUIRED')throw new Error('Incomplete clock routing trial');
 let moves=0,ground=0,paths=0;
 function visit(v:React.ReactNode):React.ReactNode {
  if(!isValidElement(v))return v;
  const e=v as React.ReactElement<any>,p={...e.props},change=plan.component_changes[p.name];
  if(change&&['chip','resistor','capacitor'].includes(e.type as string)){
   [p.pcbX,p.pcbY]=change.center;p.pcbRotation=change.rotation+'deg';moves++;
  }
  if(e.type==='via'&&p.pcbX===plan.ground_via_move.old_xy[0]&&p.pcbY===plan.ground_via_move.old_xy[1]){
   [p.pcbX,p.pcbY]=plan.ground_via_move.new_xy;ground++;
  }
  if(e.type==='autoroutingphase'&&p.pcbTracePaths){
   p.pcbTracePaths=p.pcbTracePaths.map((t:any)=>{
    const q=plan.paths.find((q:any)=>{
     const old:any=oldTraces.get(q.trace_id);
     return old&&Number(q.trace_id.split('_').at(-2))===p.phaseIndex&&t.route[0].x===old.route[0].x&&t.route[0].y===old.route[0].y;
    });
    if(!q)return t;paths++;return {...t,route:q.route};
   });
  }
  return cloneElement(e,p,...Children.toArray(p.children).map(visit));
 }
 const b=visit(Board()) as React.ReactElement<any>;
 if(moves!==4||ground!==1||paths!==5)throw new Error(`Unexpected cluster scope: ${moves}/${ground}/${paths}`);
 return cloneElement(b,{},...Children.toArray(b.props.children),
 <autoroutingphase name="oscillator-cluster-XOUT" phaseIndex={71} connections={[".U60 > .pin21",".R602 > .pin1"]} pcbTracePaths={plan.paths.filter((p:any)=>p.trace_id==='new-XOUT')}/>,
 <autoroutingphase name="oscillator-cluster-XTAL-OUT" phaseIndex={72} connections={[".R602 > .pin2",".C614 > .pin1",".Y60 > .pin3"]} pcbTracePaths={plan.paths.filter((p:any)=>p.trace_id.startsWith('new-XTAL'))}/>);
};
