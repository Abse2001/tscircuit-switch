// Isolated carrier candidate: TI thermal-pad LDO land; no exact U62 3D model supplied.
import React,{Children,cloneElement,isValidElement} from 'react';
import {readFileSync} from 'node:fs';
import Board from './ctrl-3v3-final-escape';
import {ThermalLdoFootprint,thermalLdoPinAttributes} from '../circuits/controller-thermal-ldo';
import {savedLocalFanout} from '../scripts/saved_local_fanout';
const original=JSON.parse(readFileSync('evidence/controller/ctrl-3v3-local-paths.json','utf8'));
const supply={...original,paths:original.paths.map((p:any)=>p.source[0]==='U62'?{...p,route:p.route.map((q:any,i:number)=>i===0?{...q,x:12.7175,y:-18.95}:q)}:p)};
const ground=JSON.parse(readFileSync('evidence/controller/thermal-ldo/ground-paths.json','utf8'));
const taps=ground.paths;
const thermalAlgorithm=async(input:any)=>{
 if(input.connections.length!==1||!input.buses?.some((b:any)=>b.termination?.type==='plane'&&b.termination.layer==='inner1'))throw new Error('Unexpected thermal source net');
 return savedLocalFanout({paths:taps,trace_id_prefix:'thermal_ldo_ground',net_source_trace_ids:input.connections.map((c:any)=>c.source_trace_id)})(input);
};
export default()=>{
 let replaced=0,feeds=0;
 function visit(v:React.ReactNode):React.ReactNode {
  if(!isValidElement(v))return v;
  const e=v as React.ReactElement<any>,p={...e.props};
  if(e.type==='chip'&&p.name==='U62'){
   p.footprint=<ThermalLdoFootprint/>;p.pinLabels={...p.pinLabels,pin6:['EP']};p.pinAttributes=thermalLdoPinAttributes;p.manufacturerPartNumber='TLV75533PDYDR';p.supplierPartNumbers={jlcpcb:['C28642215']};p.cadModel=undefined;replaced++;
  }
  if(e.type==='autoroutingphase'&&p.name==='ctrl-3v3-local'){p.algorithmFn=savedLocalFanout(supply);feeds++;}
  return cloneElement(e,p,...Children.toArray(p.children).map(visit));
 }
 const b=visit(Board()) as React.ReactElement<any>;
 if(replaced!==1||feeds!==1)throw new Error('Unexpected LDO replacement scope');
 return cloneElement(b,{},...Children.toArray(b.props.children),<trace from=".U62 > .pin6" to="net.GND"/>,<autoroutingphase name="thermal-ldo-ground" phaseIndex={82} autorouter="fanout" fanoutPourNetMap={{inner1:'GND',inner2:'CTRL_3V3'}} connections={['.U62 > .pin6']} algorithmFn={thermalAlgorithm}/>);
};
