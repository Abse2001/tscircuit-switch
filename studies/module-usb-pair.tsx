// Unqualified engineering candidate: a bounded pull-resistor move and module USB pair.
import React,{Children,cloneElement,isValidElement}from'react';import{readFileSync}from'node:fs';import{createHash}from'node:crypto';import{gunzipSync}from'node:zlib';import Base from'./outer-drill-repair';import{savedLocalFanout}from'../scripts/saved_local_fanout';
const raw=readFileSync('dist/outer-drill-repair/circuit.json'),old=JSON.parse(raw.toString()),p=JSON.parse(readFileSync('evidence/controller/module-usb-pair/paired-geometry-plan.json','utf8'));
const clean=(r:any[])=>r.map(({start_pcb_port_id,end_pcb_port_id,copper_pour_id,is_inside_copper_pour,...q}:any)=>q);
function fixed(traces:any[]){const hs:Record<string,any[]>={complete:[],error:[],progress:[]};return{on(e:string,cb:any){hs[e].push(cb);},start(){for(const cb of hs.complete)cb({type:'complete',traces});},stop(){}};}
const g=JSON.parse(readFileSync('evidence/controller/module-usb-pair/ground-stitch-plan.json','utf8'));
export default()=>{
 if(!g.via||g.paths.length||g.new_via_count!==1||createHash('sha256').update(gunzipSync(readFileSync('evidence/controller/module-usb-pair/'+g.frozen_candidate))).digest('hex')!==g.unrepaired_sha256)throw Error('Incomplete R501 GND stitch plan');
 if(createHash('sha256').update(raw).digest('hex')!==p.baseline_sha256||p.paths.length!==2||p.restored_paths.length!==1||p.copper_failures.length||p.restoration_failures.length)throw Error('Incomplete module USB plan');let moved=0;
 function visit(v:React.ReactNode):React.ReactNode{
  if(!isValidElement(v))return v;const e=v as React.ReactElement<any>,q={...e.props};
  if(p.proposed_component_translations_mm[q.name]){const[dx,dy]=p.proposed_component_translations_mm[q.name];q.pcbX=parseFloat(q.pcbX)+dx;q.pcbY=parseFloat(q.pcbY)+dy;moved++;}
  if(e.type==='autoroutingphase'&&q.pcbTracePaths&&!q.algorithmFn){
   const prefix='saved_phase_null_'+q.phaseIndex+'_';if(p.restored_paths.some((t:any)=>t.replaces_track.startsWith(prefix))){const traces=old.filter((t:any)=>t.type==='pcb_trace'&&t.pcb_trace_id.startsWith(prefix));if(!traces.length)throw Error('Missing phase '+q.name);q.pcbTracePaths=undefined;q.autorouter='fanout';q.algorithmFn=async()=>fixed(traces.map((t:any)=>({...t,route:clean(t.route)})));}
  }
  if(e.type==='autoroutingphase'&&q.algorithmFn){const f=q.algorithmFn;q.algorithmFn=async(input:any)=>{const solver=await f(input);return{on(event:string,cb:any){solver.on(event,event==='complete'?(ev:any)=>cb({...ev,traces:ev.traces.map((t:any)=>{const a=p.restored_paths.find((a:any)=>a.replaces_track===t.pcb_trace_id);return a?{...t,route:clean(a.route)}:t;})}):cb);},start(){solver.start();},stop(){solver.stop();}};};}
  return cloneElement(e,q,...Children.toArray(q.children).map(visit));
 }
 const b=visit(Base())as React.ReactElement<any>;if(moved!==1)throw Error('Expected exactly one pull resistor move');
 return cloneElement(b,{},...Children.toArray(b.props.children),<via name="R501_DC_GND_STITCH" pcbX={g.via.x} pcbY={g.via.y} holeDiameter={.3} outerDiameter={.45} fromLayer="top" toLayer="bottom" connectsTo="net.GND" tented/>,...p.paths.map((path:any,i:number)=>{const connections=[path.source,path.destination].map(([r,k]:any)=>`.${r} > .pin${k}`);const cfg={paths:[{...path,width_mm:p.pair_width_mm}],connections,trace_id_prefix:'module_usb_pair_'+path.net};return <autoroutingphase name={'module-usb-pair-'+path.net} phaseIndex={146+i} autorouter="fanout" connections={connections} algorithmFn={async(input:any)=>savedLocalFanout({...cfg,net_source_trace_ids:input.connections.map((x:any)=>x.source_trace_id)})(input)}/>;}));
};
