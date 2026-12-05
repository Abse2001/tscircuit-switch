// Isolated evaluation of the installed native fanout preset. Never a promoted board.
import React,{Children,cloneElement,isValidElement} from 'react';
import Base from './usb-remaining-branches';
const replaced=new Set(['.U10 > .pin40','.R123 > .pin1','.U10 > .pin45','.R124 > .pin1']);
export default()=>{
 const b=Base();const children=Children.toArray(b.props.children).map((child:any)=>{
  if(!isValidElement(child)||child.type!=='autoroutingphase'||(child.props as any).name!=='hub-straps')return child;
  const p=child.props as any;
  return cloneElement(child as any,{connections:p.connections.filter((s:string)=>!replaced.has(s)),pcbTracePaths:p.pcbTracePaths.filter((x:any)=>!replaced.has(x.connection))});
 });
 const controls=[['U10',36],['U10',37],['U10',38],['U10',39],['R205',1],['R206',1],['R215',1],['R216',1],['U21',4],['U21',7],['U21',12],['U21',13],['U10',40],['R123',1],['U10',45],['R124',1]].map(([r,p])=>`.${r} > .pin${p}`);
 return cloneElement(b,{},...children,<autoroutingphase name="hub-native-fanout-evaluation" phaseIndex={117} autorouter="fanout" connections={controls} fanoutBoundaryPadding={4} fanoutRoutingLayers={['bottom','inner1','inner2']}/>);
};
