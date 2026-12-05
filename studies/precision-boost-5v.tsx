// Isolated alternative; no carrier integration or hardware acceptance.
import React,{Children,cloneElement,isValidElement} from 'react';
import Base from './boost-5v';
import {RT0603BRD0768KL as R68Base} from '../imports/RT0603BRD0768KL';
import {RT0603BRD075K23L as R5k23} from '../imports/RT0603BRD075K23L';
import {RT0603BRB0710KL as R10LowTcr} from '../imports/RT0603BRB0710KL';
// C860482 catalog identity is verified, but its library conversion is unavailable.
// Reuse the same RT0603-family land pattern pending manufacturer land review.
// Deliberately remove the other part's CAD; no exact 68k BRB model is claimed.
const R68LowTcr=(p:any)=><R68Base {...p} manufacturerPartNumber="RT0603BRB0768KL" supplierPartNumbers={{jlcpcb:['C860482']}} cadModel={undefined}/>;
function replace(node:React.ReactNode):React.ReactNode{
 if(!isValidElement(node))return node;const e=node as React.ReactElement<any>;
 const component=e.props.name==='R1940'?R68LowTcr:e.props.name==='R1941'?R5k23:e.props.name==='R1942'?R10LowTcr:undefined;
 if(component)return React.createElement(component,e.props);
 return cloneElement(e,{},...Children.toArray(e.props.children).map(replace));
}
export default()=>replace(Base());
