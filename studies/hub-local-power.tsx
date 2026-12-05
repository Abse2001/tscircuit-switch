// Existing-net routing and two local bypass relocations; power operation unqualified.
import React,{Children,cloneElement,isValidElement} from 'react';
import{readFileSync,existsSync}from'node:fs';
import Base from './contact-rails';
import{savedLocalFanout}from'../scripts/saved_local_fanout';
const usb=JSON.parse(readFileSync('evidence/power/usb-port2/paths.json','utf8'));
const sw=JSON.parse(readFileSync('evidence/power/usb-port2/hub-switch-path.json','utf8'));
const placement=JSON.parse(readFileSync('evidence/power/hub-local-power/placement-plan.json','utf8'));
const moves:any=Object.fromEntries(placement.moves.map((m:any)=>[m.name,{pcbX:m.new_xy[0],pcbY:m.new_xy[1],pcbRotation:m.new_rotation}]));
const extraPath='evidence/power/hub-local-power/local-paths.json';
const extra=process.env.HUB_LOCAL_ROUTING_STAGE==='placement'||!existsSync(extraPath)?[]:JSON.parse(readFileSync(extraPath,'utf8')).clusters;
export default()=>{
 let moved=0;
 function visit(v:React.ReactNode):React.ReactNode{
  if(!isValidElement(v))return v;const e=v as React.ReactElement<any>,p={...e.props};
  if(e.type==='capacitor'&&moves[p.name]){Object.assign(p,moves[p.name]);moved++;}
  return cloneElement(e,p,...Children.toArray(p.children).map(visit));
 }
 const b=visit(Base())as React.ReactElement<any>;if(moved!==2)throw new Error('Wrong hub bypass relocation scope');
 return cloneElement(b,{},...Children.toArray(b.props.children),...extra.map((p:any,i:number)=><autoroutingphase name={'hub-local-'+p.net} phaseIndex={93+i} autorouter="fanout" fanoutPourNetMap={p.net==='GND'?{inner1:'GND'}:undefined} connections={p.paths.flatMap((x:any)=>x.destination[0]==='PLANE'?[x.connection]:['.'+x.destination[0]+' > .pin'+x.destination[1],x.connection])} algorithmFn={async(input:any)=>savedLocalFanout({...p,net_source_trace_ids:input.connections.map((x:any)=>x.source_trace_id)})(input)}/>),...[usb,sw].map((p:any,i:number)=><autoroutingphase name={'hub-support-'+i} phaseIndex={91+i} autorouter="fanout" connections={p.paths.flatMap((x:any)=>['.'+x.destination[0]+' > .pin'+x.destination[1],x.connection])} algorithmFn={async(input:any)=>savedLocalFanout({...p,net_source_trace_ids:input.connections.map((x:any)=>x.source_trace_id)})(input)}/>));
};
