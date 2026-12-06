import React,{Children,cloneElement,isValidElement}from'react';import{readFileSync}from'node:fs';import{createHash}from'node:crypto';import Base from'./usb-length-tuning';import{savedLocalFanout}from'../scripts/saved_local_fanout';
// Short AON trunk (R934.1 -> R1900.1, ~83 mm, 6 vias) replacing the 303 mm perimeter trunk of aon-global-trunk.
const p=JSON.parse(readFileSync('evidence/power/aon-short-trunk/routing-plan.json','utf8')),g=JSON.parse(readFileSync('evidence/power/aon-short-trunk/ground-plan.json','utf8'));
export default()=>{
 if(createHash('sha256').update(readFileSync('dist/usb-length-tuning/circuit.json')).digest('hex')!==p.baseline_sha256||p.paths.length!==1||p.unrouted)throw Error('Incomplete AON short trunk');
 if(g.incomplete)throw Error('Incomplete ground repair');
 let replaced=0;
 function visit(v:React.ReactNode):React.ReactNode{
  if(!isValidElement(v))return v;const e=v as React.ReactElement<any>,q={...e.props};
  const isPower=q.name==='aon-local-3v3'&&q.phaseIndex===126,isGround=q.name==='aon-local-ground-restoration'&&q.phaseIndex===127;
  if(e.type==='autoroutingphase'&&(isPower||isGround)&&q.algorithmFn){
   replaced++;
   const addition=isGround?g:p;
   if(addition.paths.length){
    const f=q.algorithmFn;
    if(isGround)q.connections=[...new Set([...q.connections,...g.connections])];
    q.algorithmFn=async(input:any)=>{
     const solver=await f(input),extra=await savedLocalFanout({...addition,net:isGround?'GND':'AON_3V3',trace_id_prefix:isGround?'aon_short_ground':'aon_short_trunk',net_source_trace_ids:input.connections.map((x:any)=>x.source_trace_id)})(input);let more:any[]=[];
     extra.on('complete',(ev:any)=>{more=ev.traces;});extra.start();if(more.length!==addition.paths.length)throw Error('Missing AON short trunk trace');
     return{on(event:string,cb:any){solver.on(event,event==='complete'?(ev:any)=>cb({...ev,traces:[...ev.traces,...more]}):cb);},start(){solver.start();},stop(){solver.stop();}};
    };
   }
  }
  return cloneElement(e,q,...Children.toArray(q.children).map(visit));
 }
 const out=visit(Base());if(replaced!==2)throw Error('Expected existing AON phases');return out;
};
