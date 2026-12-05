import React,{Children,cloneElement,isValidElement} from 'react';
import Board from './control-relocated-ground-repair';
export default()=>{
 let count=0;
 function visit(v:React.ReactNode):React.ReactNode {
  if(!isValidElement(v))return v;
  const e=v as React.ReactElement<any>,p={...e.props};
  if(e.type==='inductor'&&p.name==='L15'){
   if(p.manufacturerPartNumber!=='SRN3015-2R2M')throw new Error('Unexpected inductor');
   p.cadModel={objUrl:'https://raw.githubusercontent.com/Abse2001/tscircuit-switch/main/mechanical/SRN3015-bourns.obj',stepUrl:'https://bourns.com/engineering/SRN3015/srn3015.stp'};count++;
  }
  return cloneElement(e,p,...Children.toArray(p.children).map(visit));
 }
 const result=visit(Board());if(count!==1)throw new Error('Expected one L15');return result;
};
