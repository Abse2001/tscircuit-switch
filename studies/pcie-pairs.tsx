// PCIe x1 RX/TX pairs J2 -> J30 on top of remaining-nets batch 1.
// Netlist change: P/N swapped within each lane at J30 (pins 41<->43, 47<->49; PCIe lane polarity
// inversion is mandatory in every receiver). Two existing slow-signal traces are re-laid under their
// own trace ids (CTRL_BTN_DPAD_LEFT_N, CTRL_BTN_LEFT_STICK_CLICK_N); see the routing plan.
// New paths ride on the existing last phase (127), as in batch 1.
import React,{Children,cloneElement,isValidElement}from'react';import{readFileSync}from'node:fs';import{createHash}from'node:crypto';import Base from'./remaining-nets-batch1';import{savedLocalFanout}from'../scripts/saved_local_fanout';
const p=JSON.parse(readFileSync('evidence/routing/pcie-pairs/routing-plan.json','utf8')),g=JSON.parse(readFileSync('evidence/routing/pcie-pairs/ground-plan.json','utf8'));
const clean=(r:any[])=>r.map(({start_pcb_port_id,end_pcb_port_id,copper_pour_id,is_inside_copper_pour,...q}:any)=>q);
const expand=(r:any[],w:number)=>r.flatMap((q:any)=>q.route_type==='via'?[{route_type:'wire',x:q.x,y:q.y,width:w,layer:q.from_layer},q,{route_type:'wire',x:q.x,y:q.y,width:w,layer:q.to_layer}]:[q]);
const raw=readFileSync('dist/remaining-nets-batch1/circuit.json'),old=JSON.parse(raw.toString());
function fixed(traces:any[]){const hs:Record<string,any[]>={complete:[],error:[],progress:[]};return{on(e:string,cb:any){hs[e].push(cb);},start(){for(const cb of hs.complete)cb({type:'complete',traces});},stop(){}};}
const run=async(plan:any,prefix:string,input:any)=>{const s=await savedLocalFanout({...plan,trace_id_prefix:prefix,net_source_trace_ids:input.connections.map((x:any)=>x.source_trace_id)})(input);let out:any[]=[];s.on('complete',(ev:any)=>{out=ev.traces;});s.start();return out;};
const applied:Record<string,number>={};export const replacementsApplied=()=>applied;let swaps=0;export const portSwaps=()=>swaps;
const swap=(x:string)=>{const y=p.j30_port_swap[x];if(y){swaps++;return y;}return x;};
export default()=>{
 if(createHash('sha256').update(raw).digest('hex')!==p.baseline_sha256||p.incomplete)throw Error('Incomplete PCIe pair plan');
 if(g.incomplete)throw Error('Incomplete PCIe ground repair');
 let host=0;
 function visit(v:React.ReactNode):React.ReactNode{
  if(!isValidElement(v))return v;const e=v as React.ReactElement<any>,q={...e.props};
  if(e.type==='net'&&Array.isArray(q.connectsTo))q.connectsTo=q.connectsTo.map(swap);
  if(e.type==='trace'&&Array.isArray(q.path))q.path=q.path.map(swap);
  // Manual (pcbTracePaths) phases become saved_phase_null_<phaseIndex>_<i>: replay them from the baseline with
  // the replacement routes substituted, exactly as earlier studies do.
  const prefix=`saved_phase_null_${q.phaseIndex}_`;
  if(e.type==='autoroutingphase'&&!q.algorithmFn&&p.replacements.some((r:any)=>r.replaces_track.startsWith(prefix))){
   const traces=old.filter((t:any)=>t.type==='pcb_trace'&&t.pcb_trace_id.startsWith(prefix)).map((t:any)=>{const a=p.replacements.find((a:any)=>a.replaces_track===t.pcb_trace_id);if(a)applied[a.replaces_track]=(applied[a.replaces_track]??0)+1;return{...t,route:a?expand(clean(a.route),a.width_mm):clean(t.route)};});
   if(traces.length!==q.pcbTracePaths?.length)throw Error(`Incomplete replay of phase ${q.phaseIndex}`);
   q.pcbTracePaths=undefined;q.autorouter='fanout';q.algorithmFn=async()=>fixed(traces);
  }
  else if(e.type==='autoroutingphase'&&q.algorithmFn){
   const f=q.algorithmFn,isHost=q.name==='aon-local-ground-restoration'&&q.phaseIndex===127;
   if(isHost){host++;q.connections=[...new Set([...q.connections,...p.connections,...g.connections])];}
   q.algorithmFn=async(input:any)=>{
    const solver=await f(input);let more:any[]=[];
    if(isHost){more=await run(p,'pcie',input);if(more.length!==p.paths.length)throw Error('Missing PCIe traces');if(g.paths.length){const gr=await run(g,'pcie_ground',input);if(gr.length!==g.paths.length)throw Error('Missing PCIe ground');more=[...more,...gr];}}
    return{on(event:string,cb:any){solver.on(event,event==='complete'?(ev:any)=>cb({...ev,traces:[...ev.traces.map((t:any)=>{const a=p.replacements.find((a:any)=>a.replaces_track===t.pcb_trace_id);if(a)applied[a.replaces_track]=(applied[a.replaces_track]??0)+1;return a?{...t,route:expand(clean(a.route),a.width_mm)}:t;}),...more]}):cb);},start(){solver.start();},stop(){solver.stop();}};
   };
  }
  return cloneElement(e,q,...Children.toArray(q.children).map(visit));
 }
 const out=visit(Base());if(host!==1)throw Error('Expected one host phase');if(swaps!==8)throw Error(`Expected 8 J30 selector swaps (4 net, 4 trace), got ${swaps}`);return out;
};
