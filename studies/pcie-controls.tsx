import React,{Children,cloneElement,isValidElement} from 'react';
import Board from './baselines/1.0.10/index';
// Only reset and CLKREQ are joined. Reference clock electrical architecture
// and high-speed pair routing are deliberately still unfinished.
const rename:Record<string,string>={NVME_PERST_N:'PCIE_PERST_N',NVME_CLKREQ_N:'PCIE_CLKREQ_N'};
export default()=>{
 const base=Board();const children=Children.toArray(base.props.children);
 const additions:Record<string,string[]>={};
 for(const child of children){if(!isValidElement(child))continue;const element=child as React.ReactElement<any>;if(element.type!=='net')continue;const target=rename[element.props.name];if(target)additions[target]=element.props.connectsTo;}
 const mapped=children.flatMap<React.ReactNode>(child=>{
  if(!isValidElement(child))return [child];
  const element=child as React.ReactElement<any>;
  if(element.type==='net'){
   if(rename[element.props.name])return [];
   if(additions[element.props.name])return [cloneElement(element,{connectsTo:[...element.props.connectsTo,...additions[element.props.name]]})];
  }
  if(element.type==='trace'&&element.props.path)return [cloneElement(element,{path:element.props.path.map((x:string)=>x.startsWith('net.')&&rename[x.slice(4)]?'net.'+rename[x.slice(4)]:x)})];
  return [child];
 });
 return cloneElement(base,{},...mapped,
  <autoroutingphase name="pcie-reset-control" phaseIndex={42} connections={[".J2 > .pin9",".J30 > .pin50"]}/>,
  <autoroutingphase name="pcie-clock-request" phaseIndex={43} connections={[".J2 > .pin2",".J30 > .pin52"]}/>,
 );
};
