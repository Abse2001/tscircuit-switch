import React,{Children,cloneElement,isValidElement}from'react';import{readFileSync}from'node:fs';import{createHash}from'node:crypto';import Base from'./usb-length-tuning';import{savedLocalFanout}from'../scripts/saved_local_fanout';
const p=JSON.parse(readFileSync('evidence/power/aon-global-trunk/routing-plan.json','utf8')),g=JSON.parse(readFileSync('evidence/power/aon-global-trunk/ground-plan.json','utf8'));
export default()=>{
 if(createHash('sha256').update(readFileSync('dist/usb-length-tuning/circuit.json')).digest('hex')!==p.baseline_sha256||p.paths.length!==1||p.unrouted)throw Error('Incomplete AON global trunk');
 if(g.incomplete||g.paths.length!==3||g.feedback_input_sha256!=='bd0254457d67146ba86af8d7410ffed18553963a3c142635855b40f18ccc99e7')throw Error('Incomplete ground repair');
 let replaced=0;
 function visit(v:React.ReactNode):React.ReactNode{
  if(!isValidElement(v))return v;const e=v as React.ReactElement<any>,q={...e.props};
  if(e.type==='autoroutingphase'&&((q.name==='aon-local-3v3'&&q.phaseIndex===126)||(q.name==='aon-local-ground-restoration'&&q.phaseIndex===127))&&q.algorithmFn){
   replaced++;const f=q.algorithmFn,isGround=q.phaseIndex===127,addition=isGround?g:p;
   if(isGround)q.connections=[...new Set([...q.connections,...g.connections])];
   q.algorithmFn=async(input:any)=>{
    const solver=await f(input),extra=await savedLocalFanout({...addition,net:isGround?'GND':'AON_3V3',trace_id_prefix:isGround?'aon_global_ground':'aon_global_trunk',net_source_trace_ids:input.connections.map((x:any)=>x.source_trace_id)})(input);let more:any[]=[];
    extra.on('complete',(ev:any)=>{more=ev.traces;});extra.start();if(more.length!==(isGround?3:1))throw Error('Missing AON trunk trace');
    return{on(event:string,cb:any){solver.on(event,event==='complete'?(ev:any)=>cb({...ev,traces:[...ev.traces,...more]}):cb);},start(){solver.start();},stop(){solver.stop();}};
   };
  }
  return cloneElement(e,q,...Children.toArray(q.children).map(visit));
 }
 const out=visit(Base());if(replaced!==2)throw Error('Expected one existing AON phase');return out;
};
