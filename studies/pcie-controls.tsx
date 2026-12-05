import React,{Children,cloneElement,isValidElement} from 'react';
import Board from '../index';
// Only reset and CLKREQ are joined. Reference clock electrical architecture
// and high-speed pair routing are deliberately still unfinished.
const rename:Record<string,string>={NVME_PERST_N:'PCIE_PERST_N',NVME_CLKREQ_N:'PCIE_CLKREQ_N'};
export default()=>{
 const base=Board();const children=Children.toArray(base.props.children);
 const additions:Record<string,string[]>={};
 for(const child of children){if(!isValidElement<any>(child)||child.type!=='net')continue;const target=rename[child.props.name];if(target)additions[target]=child.props.connectsTo;}
 const mapped=children.flatMap(child=>{
  if(!isValidElement<any>(child))return [child];
  if(child.type==='net'){
   if(rename[child.props.name])return [];
   if(additions[child.props.name])return [cloneElement(child,{connectsTo:[...child.props.connectsTo,...additions[child.props.name]]})];
  }
  if(child.type==='trace'&&child.props.path)return [cloneElement(child,{path:child.props.path.map((x:string)=>x.startsWith('net.')&&rename[x.slice(4)]?'net.'+rename[x.slice(4)]:x)})];
  return [child];
 });
 return cloneElement(base,{},...mapped,
  <autoroutingphase name="pcie-reset-control" phaseIndex={42} connections={[".J2 > .pin9",".J30 > .pin50"]}/>,
  <autoroutingphase name="pcie-clock-request" phaseIndex={43} connections={[".J2 > .pin2",".J30 > .pin52"]}/>,
 );
};
