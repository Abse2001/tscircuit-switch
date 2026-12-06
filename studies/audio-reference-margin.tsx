// Six explicit barrel relocations; complete prior phase output is preserved.
import React,{Children,cloneElement,isValidElement}from'react';
import{readFileSync}from'node:fs';import{createHash}from'node:crypto';
import Base from'./audio-ground-corridors';
const p=JSON.parse(readFileSync('evidence/controller/audio-reference-margin/barrel-relocation-plan.json','utf8'));
export default()=>{
 if(process.env.GROUND_REPAIR!=='1'||process.env.CHANNEL_PULLUP!=='1'||p.status!=='PLAN_REQUIRES_NATIVE_AND_ALL_OLD_NET_REFERENCE_CHECKS'||p.paths.length!==6||createHash('sha256').update(readFileSync('dist/audio-ground-corridors-six-repaired/circuit.json')).digest('hex')!==p.baseline_sha256)throw Error('Incomplete barrel relocation input');
 let n=0;
 function visit(v:React.ReactNode):React.ReactNode{
  if(!isValidElement(v))return v;const e=v as React.ReactElement<any>,q={...e.props};
  if(e.type==='autoroutingphase'&&q.algorithmFn){n++;const f=q.algorithmFn;
   q.algorithmFn=async(input:any)=>{const s=await f(input);return{on(event:string,cb:any){s.on(event,event==='complete'?(ev:any)=>cb({...ev,traces:ev.traces.map((t:any)=>{const a=p.paths.find((a:any)=>a.replaces_track===t.pcb_trace_id);return a?{...t,route:a.route.map(({start_pcb_port_id,end_pcb_port_id,copper_pour_id,is_inside_copper_pour,...r}:any)=>r)}:t;})}):cb);},start(){s.start();},stop(){s.stop();}};};
  }
  return cloneElement(e,q,...Children.toArray(q.children).map(visit));
 }
 const b=visit(Base());if(!n)throw Error('No complete prior phase replay');return b;
};
