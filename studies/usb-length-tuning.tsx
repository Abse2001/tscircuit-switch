// Bounded P-leg tuning only; no barrel, part, model, plane or logic changes.
import React,{Children,cloneElement,isValidElement}from'react';import{readFileSync}from'node:fs';import{createHash}from'node:crypto';import Base from'./module-usb-fields';
const raw=readFileSync('dist/module-usb-fields-initial/circuit.json'),p=JSON.parse(readFileSync('evidence/controller/usb-length-tuning/routing-plan.json','utf8'));
const clean=(r:any[])=>r.map(({start_pcb_port_id,end_pcb_port_id,copper_pour_id,is_inside_copper_pour,...q}:any)=>q);
export default()=>{
 if(createHash('sha256').update(raw).digest('hex')!==p.baseline_sha256||p.paths.length!==2||p.failures.length)throw Error('Incomplete USB length plan');
 function visit(v:React.ReactNode):React.ReactNode{
  if(!isValidElement(v))return v;const e=v as React.ReactElement<any>,q={...e.props};
  if(e.type==='autoroutingphase'&&q.algorithmFn){const f=q.algorithmFn;q.algorithmFn=async(input:any)=>{const solver=await f(input);return{on(event:string,cb:any){solver.on(event,event==='complete'?(ev:any)=>cb({...ev,traces:ev.traces.map((t:any)=>{const a=p.paths.find((a:any)=>a.replaces_track===t.pcb_trace_id);return a?{...t,route:clean(a.route)}:t;})}):cb);},start(){solver.start();},stop(){solver.stop();}};};}
  return cloneElement(e,q,...Children.toArray(q.children).map(visit));
 }
 return visit(Base());
};
