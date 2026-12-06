// Batch 1 of the remaining multi-pad nets (USB-C shield, USB-C VBUS sense, speakers) on the short-AON-trunk board.
// New paths ride on the existing last phase (aon-local-ground-restoration, 127): in this pinned pipeline a
// separate new phase drops an unrelated existing pair trace (audio_pair_AUDIO_USB_N_0), as observed.
import React,{Children,cloneElement,isValidElement}from'react';import{readFileSync}from'node:fs';import{createHash}from'node:crypto';import Base from'./aon-short-trunk';import{savedLocalFanout}from'../scripts/saved_local_fanout';
const p=JSON.parse(readFileSync('evidence/routing/remaining-nets-batch1/routing-plan.json','utf8')),g=JSON.parse(readFileSync('evidence/routing/remaining-nets-batch1/ground-plan.json','utf8'));
const clean=(r:any[])=>r.map(({start_pcb_port_id,end_pcb_port_id,copper_pour_id,is_inside_copper_pour,...q}:any)=>q);
const expand=(r:any[],w:number)=>r.flatMap((q:any)=>q.route_type==='via'?[{route_type:'wire',x:q.x,y:q.y,width:w,layer:q.from_layer},q,{route_type:'wire',x:q.x,y:q.y,width:w,layer:q.to_layer}]:[q]);
const allLayers=['top','inner1','inner2','bottom'],isPlated=(q:any)=>(p.plated_points??[]).some(([x,y]:number[])=>Math.hypot(q.x-x,q.y-y)<1e-6);
const run=async(plan:any,prefix:string,input:any)=>{
 // Plated through-hole pads exist on every copper layer; let a path start on any of them.
 const patched={...input,connections:input.connections.map((c:any)=>({...c,pointsToConnect:c.pointsToConnect.map((q:any)=>isPlated(q)?{...q,layers:allLayers}:q)}))};
 const s=await savedLocalFanout({...plan,trace_id_prefix:prefix,net_source_trace_ids:input.connections.map((x:any)=>x.source_trace_id)})(patched);let out:any[]=[];s.on('complete',(ev:any)=>{out=ev.traces;});s.start();return out;
};
let applied=0;export const replacementsApplied=()=>applied;
export default()=>{
 if(createHash('sha256').update(readFileSync('dist/aon-short-trunk/circuit.json')).digest('hex')!==p.baseline_sha256||p.incomplete)throw Error('Incomplete remaining-nets batch 1 plan');
 if(g.incomplete)throw Error('Incomplete batch 1 ground repair');
 let host=0;
 function visit(v:React.ReactNode):React.ReactNode{
  if(!isValidElement(v))return v;const e=v as React.ReactElement<any>,q={...e.props};
  if(e.type==='autoroutingphase'&&q.algorithmFn){
   const f=q.algorithmFn,isHost=q.name==='aon-local-ground-restoration'&&q.phaseIndex===127;
   if(isHost){host++;q.connections=[...new Set([...q.connections,...p.connections,...g.connections])];}
   q.algorithmFn=async(input:any)=>{
    const solver=await f(input);let more:any[]=[];
    if(isHost){more=await run(p,'batch1',input);if(more.length!==p.paths.length)throw Error('Missing batch 1 traces');if(g.paths.length){const gr=await run(g,'batch1_ground',input);if(gr.length!==g.paths.length)throw Error('Missing batch 1 ground');more=[...more,...gr];}}
    return{on(event:string,cb:any){solver.on(event,event==='complete'?(ev:any)=>cb({...ev,traces:[...ev.traces.map((t:any)=>{const a=p.replacements.find((a:any)=>a.replaces_track===t.pcb_trace_id);if(a)applied++;return a?{...t,route:expand(clean(a.route),a.width_mm)}:t;}),...more]}):cb);},start(){solver.start();},stop(){solver.stop();}};
   };
  }
  return cloneElement(e,q,...Children.toArray(q.children).map(visit));
 }
 const out=visit(Base());if(host!==1)throw Error('Expected one host phase');return out;
};
