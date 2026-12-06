// Explicit eight-track rework and new hub upstream pair; native checks required.
import React,{Children,cloneElement,isValidElement}from'react';import{readFileSync}from'node:fs';import{createHash}from'node:crypto';import Base from'./audio-transition-returns';import{savedLocalFanout}from'../scripts/saved_local_fanout';
const old=JSON.parse(readFileSync('dist/audio-transition-returns/circuit.json','utf8'));
function fixed(traces:any[]){const hs:Record<string,any[]>={complete:[],error:[],progress:[]};return{on(e:string,cb:any){hs[e].push(cb);},start(){for(const cb of hs.complete)cb({type:'complete',traces});},stop(){}};}
const p=JSON.parse(readFileSync('evidence/controller/hub-upstream-pair/reference-aware-plan.json','utf8'));
export default()=>{
 if(p.status!=='UNAPPLIED_GEOMETRY_ONLY_NOT_NATIVE_REFERENCE_OR_SI_ACCEPTANCE'||!p.reference_aware_obstacle_projection||p.paths.length!==2||p.restored_paths.length!==8||createHash('sha256').update(readFileSync('dist/audio-transition-returns/circuit.json')).digest('hex')!==p.baseline_sha256)throw Error('Incomplete checked upstream plan');
 function visit(v:React.ReactNode):React.ReactNode{
  if(!isValidElement(v))return v;const e=v as React.ReactElement<any>,q={...e.props};
  if(e.type==='autoroutingphase'&&q.name==='pd-scl'){
   if(q.algorithmFn||q.phaseIndex!==51||q.pcbTracePaths.length!==2)throw Error('Unexpected PD SCL phase');
   const traces=old.filter((t:any)=>t.type==='pcb_trace'&&t.pcb_trace_id.startsWith('saved_phase_null_51_')).map((t:any)=>{const a=p.restored_paths.find((a:any)=>a.replaces_track===t.pcb_trace_id);return{...t,route:(a?a.route:t.route).map(({start_pcb_port_id,end_pcb_port_id,copper_pour_id,is_inside_copper_pour,...r}:any)=>r)};});
   if(traces.length!==2)throw Error('Incomplete PD SCL replay');q.pcbTracePaths=undefined;q.autorouter='fanout';q.algorithmFn=async()=>fixed(traces);
  }
  if(e.type==='autoroutingphase'&&q.algorithmFn){const f=q.algorithmFn;q.algorithmFn=async(input:any)=>{const solver=await f(input);return{on(event:string,cb:any){solver.on(event,event==='complete'?(ev:any)=>cb({...ev,traces:ev.traces.map((t:any)=>{const a=p.restored_paths.find((a:any)=>a.replaces_track===t.pcb_trace_id);return a?{...t,route:a.route.map(({start_pcb_port_id,end_pcb_port_id,copper_pour_id,is_inside_copper_pour,...r}:any)=>r)}:t;})}):cb);},start(){solver.start();},stop(){solver.stop();}};};}
  return cloneElement(e,q,...Children.toArray(q.children).map(visit));
 }
 const b=visit(Base())as React.ReactElement<any>;
 return cloneElement(b,{},...Children.toArray(b.props.children),...p.paths.map((path:any,i:number)=>{
  const connections=[path.source,path.destination].map(([r,k]:any)=>`.${r} > .pin${k}`);const cfg={paths:[{...path,width_mm:p.pair_width_mm}],connections,trace_id_prefix:'hub_upstream_pair_'+path.net};
  return <autoroutingphase name={'hub-upstream-pair-'+path.net} phaseIndex={144+i} autorouter="fanout" connections={connections} algorithmFn={async(input:any)=>savedLocalFanout({...cfg,net_source_trace_ids:input.connections.map((x:any)=>x.source_trace_id)})(input)}/>;
 }));
};
