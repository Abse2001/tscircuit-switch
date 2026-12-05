// Joint USB candidate: preserve all copper except three explicitly listed escapes.
import React,{Children,cloneElement,isValidElement}from'react';
import{readFileSync}from'node:fs';import{createHash}from'node:crypto';
import Base from'./hub-local-bulk';
const p=JSON.parse(readFileSync('evidence/controller/usb-pair/joint-three-control-trial.json','utf8'));
const raw=readFileSync('dist/hub-local-bulk/circuit.json');
if(createHash('sha256').update(raw).digest('hex')!==p.baseline_sha256||!p.candidate||p.candidate.paths.length!==7)throw new Error('Missing complete hash-pinned joint plan');
const replace:any={
 'local-signals-5':{connection:'.U60 > .pin40',trace:'saved_phase_null_11_4'},
 'local-signals-6':{connection:'.U60 > .pin36',trace:'saved_phase_null_12_6'},
 'mcu-core-power':{connection:'.U60 > .pin50',trace:'saved_phase_null_73_2'},
};
const clean=(r:any[])=>r.map(({start_pcb_port_id,end_pcb_port_id,...q}:any)=>q);
export default()=>{let replaced=0;
 function visit(v:React.ReactNode):React.ReactNode{if(!isValidElement(v))return v;const e=v as React.ReactElement<any>,props={...e.props},job=replace[props.name];
  if(e.type==='autoroutingphase'&&job){let hits=0;props.pcbTracePaths=props.pcbTracePaths.map((q:any)=>{if(q.connection!==job.connection)return q;hits++;return{...q,route:clean(p.candidate.paths.find((x:any)=>x.replaces_trace===job.trace).route)};});if(hits!==1)throw new Error('Unexpected replacement scope '+props.name);replaced++;}
  return cloneElement(e,props,...Children.toArray(props.children).map(visit));}
 const b=visit(Base())as React.ReactElement<any>;if(replaced!==3)throw new Error('Missing replacement phase');
 const usb=p.candidate.paths.filter((x:any)=>!x.replaces_trace);if(usb.length!==4)throw new Error('Incomplete USB cluster');
 return cloneElement(b,{},...Children.toArray(b.props.children),...usb.map((x:any,i:number)=><autoroutingphase name={'joint-'+x.net} phaseIndex={103+i} connections={[x.source,x.destination].map(([ref,pin]:any)=>`.${ref} > .pin${pin}`)} pcbTracePaths={[{connection:`.${x.source[0]} > .pin${x.source[1]}`,route:clean(x.route)}]}/>));};
