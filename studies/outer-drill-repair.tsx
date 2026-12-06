// Explicit via-coordinate transforms and two bounded neighbouring-wire repairs.
import React,{Children,cloneElement,isValidElement}from'react';import{readFileSync}from'node:fs';import{createHash}from'node:crypto';import Base from'./hub-upstream-ground';
const raw=readFileSync('dist/hub-upstream-pair/circuit.json'),old=JSON.parse(raw.toString()),p=JSON.parse(readFileSync('evidence/routing/outer-drill-repair/plan.json','utf8'));
const clean=(r:any[])=>r.map(({start_pcb_port_id,end_pcb_port_id,copper_pour_id,is_inside_copper_pour,...q}:any)=>q);
function fixed(traces:any[]){const hs:Record<string,any[]>={complete:[],error:[],progress:[]};return{on(e:string,cb:any){hs[e].push(cb);},start(){for(const cb of hs.complete)cb({type:'complete',traces});},stop(){}};}
export default()=>{
 if(createHash('sha256').update(raw).digest('hex')!==p.baseline_sha256||p.status!=='ALL_FINDINGS_PLANNED_REQUIRES_NATIVE_FULL_NET_AND_REFERENCE_CHECKS'||p.moves.length!==32||p.stationary_via_wire_reliefs.length!==2||p.paths.length!==34)throw Error('Incomplete drill repair plan');let manual=0;
 function visit(v:React.ReactNode):React.ReactNode{
  if(!isValidElement(v))return v;const e=v as React.ReactElement<any>,q={...e.props};
  if(e.type==='via'){
   const x=parseFloat(q.pcbX),y=parseFloat(q.pcbY);const m=p.moves.find((m:any)=>m.unbound_manual_via&&Math.hypot(m.from_xy_mm[0]-x,m.from_xy_mm[1]-y)<1e-7);
   if(m){q.pcbX=m.to_xy_mm[0];q.pcbY=m.to_xy_mm[1];manual++;}
  }
  if(e.type==='autoroutingphase'&&q.pcbTracePaths&&!q.algorithmFn){
   const prefix='saved_phase_null_'+q.phaseIndex+'_';const selected=p.paths.filter((a:any)=>a.replaces_track.startsWith(prefix));
   if(selected.length){const traces=old.filter((t:any)=>t.type==='pcb_trace'&&t.pcb_trace_id.startsWith(prefix));if(!traces.length)throw Error('Missing complete manual phase '+q.name);q.pcbTracePaths=undefined;q.autorouter='fanout';q.algorithmFn=async()=>fixed(traces.map((t:any)=>({...t,route:clean(t.route)})));}
  }
  if(e.type==='autoroutingphase'&&q.algorithmFn){const f=q.algorithmFn;q.algorithmFn=async(input:any)=>{const solver=await f(input);return{on(event:string,cb:any){solver.on(event,event==='complete'?(ev:any)=>cb({...ev,traces:ev.traces.map((t:any)=>{const a=p.paths.find((a:any)=>a.replaces_track===t.pcb_trace_id);return a?{...t,route:clean(a.route)}:t;})}):cb);},start(){solver.start();},stop(){solver.stop();}};};}
  return cloneElement(e,q,...Children.toArray(q.children).map(visit));
 }
 const b=visit(Base());if(manual!==1)throw Error('Expected one manual GND via displacement, got '+manual);return b;
};
