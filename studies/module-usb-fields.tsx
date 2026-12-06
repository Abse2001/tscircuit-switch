// Coupled top corridor, connector fanout, and two explicit barrel relocations.
import React,{Children,cloneElement,isValidElement}from'react';import{readFileSync}from'node:fs';import{createHash}from'node:crypto';import Base from'./module-usb-return';
const raw=readFileSync('dist/module-usb-return-initial/circuit.json'),old=JSON.parse(raw.toString()),p=JSON.parse(readFileSync('evidence/controller/module-usb-fields/field-plan.json','utf8'));
const clean=(r:any[])=>r.map(({start_pcb_port_id,end_pcb_port_id,copper_pour_id,is_inside_copper_pour,...q}:any)=>q);
function fixed(traces:any[]){const hs:Record<string,any[]>={complete:[],error:[],progress:[]};return{on(e:string,cb:any){hs[e].push(cb);},start(){for(const cb of hs.complete)cb({type:'complete',traces});},stop(){}};}
export default()=>{
 if(createHash('sha256').update(raw).digest('hex')!==p.baseline_sha256||p.paths.length!==4||p.failures.length||p.via_moves.length!==2||p.new_vias_added!==0)throw Error('Incomplete module field refinement');
 function visit(v:React.ReactNode):React.ReactNode{
  if(!isValidElement(v))return v;const e=v as React.ReactElement<any>,q={...e.props};
  if(e.type==='autoroutingphase'&&q.pcbTracePaths&&!q.algorithmFn){const prefix='saved_phase_null_'+q.phaseIndex+'_';if(p.paths.some((a:any)=>a.replaces_track.startsWith(prefix))){const traces=old.filter((t:any)=>t.type==='pcb_trace'&&t.pcb_trace_id.startsWith(prefix));if(!traces.length)throw Error('Missing phase '+q.name);q.pcbTracePaths=undefined;q.autorouter='fanout';q.algorithmFn=async()=>fixed(traces.map((t:any)=>({...t,route:clean(t.route)})));}}
  if(e.type==='autoroutingphase'&&q.algorithmFn){const f=q.algorithmFn;q.algorithmFn=async(input:any)=>{const solver=await f(input);return{on(event:string,cb:any){solver.on(event,event==='complete'?(ev:any)=>cb({...ev,traces:ev.traces.map((t:any)=>{const a=p.paths.find((a:any)=>a.replaces_track===t.pcb_trace_id);return a?{...t,route:clean(a.route)}:t;})}):cb);},start(){solver.start();},stop(){solver.stop();}};};}
  return cloneElement(e,q,...Children.toArray(q.children).map(visit));
 }
 return visit(Base());
};
