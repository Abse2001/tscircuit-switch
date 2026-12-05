// Bounded local oscillator/reset rework study. Hardware clock operation is unqualified.
import React,{Children,cloneElement,isValidElement} from 'react';
import {readFileSync} from 'node:fs';
import Board from './manufacturer-cad-repair';
const plan=JSON.parse(readFileSync('evidence/controller/oscillator-local-placement-plan.json','utf8'));
export default()=>{
 let moved=0,rerouted=0;
 function visit(v:React.ReactNode):React.ReactNode {
  if(!isValidElement(v))return v;
  const e=v as React.ReactElement<any>,p={...e.props};
  if(p.name==='R602'&&e.type==='resistor'){
   if(p.pcbX!==-2.8||p.pcbY!==-23.2)throw new Error('Unexpected R602 baseline');
   [p.pcbX,p.pcbY]=plan.candidate.center;p.pcbRotation='0deg';moved++;
  }
  if(e.type==='autoroutingphase'&&p.phaseIndex===61){
   p.pcbTracePaths=p.pcbTracePaths.map((t:any)=>{
    if(t.route[0].x!==1.799844||t.route[0].y!==-21.425063)return t;
    rerouted++;return {...t,route:plan.new_reset_route};
   });
  }
  return cloneElement(e,p,...Children.toArray(p.children).map(visit));
 }
 const b=visit(Board()) as React.ReactElement<any>;
 if(moved!==1||rerouted!==1)throw new Error('Unexpected rework scope');
 return cloneElement(b,{},...Children.toArray(b.props.children),
 <autoroutingphase name="oscillator-short-XOUT" phaseIndex={71} connections={[".U60 > .pin21",".R602 > .pin1"]} pcbTracePaths={[{connection:'.U60 > .pin21',route:[{route_type:'wire',x:-.200152,y:-21.425063,width:.1,layer:'top'},{route_type:'wire',x:-.200152,y:plan.candidate.XOUT_pad1[1],width:.1,layer:'top'},{route_type:'wire',x:plan.candidate.XOUT_pad1[0],y:plan.candidate.XOUT_pad1[1],width:.1,layer:'top'}]}]}/>,
 <autoroutingphase name="oscillator-crystal-output" phaseIndex={72} connections={[".R602 > .pin2",".C614 > .pin1",".Y60 > .pin3"]}/>);
};
