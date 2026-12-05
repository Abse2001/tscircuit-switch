import React, {Children,cloneElement,isValidElement} from 'react';
import Board from '../index';
import {SdPower} from '../circuits/sd-power';
export default () => {
 const base=Board();
 if(Children.toArray(base.props.children).some(c=>isValidElement(c)&&c.type===SdPower))return base;
 const children=Children.toArray(base.props.children).map(child=>{
  if(!isValidElement(child))return child;
  const element=child as React.ReactElement<{name?:string,pinAttributes?:Record<string,any>}>;
  if(element.props.name!=='J1')return child;
  const pinAttributes={...element.props.pinAttributes};
  for(const n of [57,61,62,63,67,69,75]){
   const p={...pinAttributes['pin'+n]};delete p.doNotConnect;
   pinAttributes['pin'+n]=p;
  }
  return cloneElement(element,{pinAttributes});
 });
 return cloneElement(base,{},...children,<SdPower/>);
};
