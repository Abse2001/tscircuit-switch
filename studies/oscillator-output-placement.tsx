// Isolated oscillator-output placement trial; not an accepted oscillator design.
import React,{Children,cloneElement,isValidElement} from 'react';
import Board from './manufacturer-cad-repair';
export default()=>{
 let moved=0;
 function visit(v:React.ReactNode):React.ReactNode {
  if(!isValidElement(v))return v;
  const e=v as React.ReactElement<any>,p={...e.props};
  if(p.name==='R602'&&e.type==='resistor'){
   if(p.pcbX!==-2.8||p.pcbY!==-23.2)throw new Error('Unexpected R602');
   p.pcbX=-.2;moved++;
  }
  return cloneElement(e,p,...Children.toArray(p.children).map(visit));
 }
 const b=visit(Board()) as React.ReactElement<any>;
 if(moved!==1)throw new Error('Expected one resistor');
 return cloneElement(b,{},...Children.toArray(b.props.children),
 <autoroutingphase name="oscillator-output-short-escape" phaseIndex={71} connections={[".U60 > .pin21",".R602 > .pin1"]} pcbTracePaths={[{connection:'.U60 > .pin21',route:[{route_type:'wire',x:-.200152,y:-21.425063,width:.1,layer:'top'},{route_type:'wire',x:-.2,y:-22.767184,width:.1,layer:'top'}]}]}/>,
 <autoroutingphase name="oscillator-crystal-output" phaseIndex={72} connections={[".R602 > .pin2",".C614 > .pin1",".Y60 > .pin3"]}/>);
};
