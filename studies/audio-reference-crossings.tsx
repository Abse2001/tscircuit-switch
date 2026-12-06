// Move only three inner-layer sections; preserve checked signal copper/fanouts.
import React,{Children,cloneElement,isValidElement}from'react';import{readFileSync}from'node:fs';import{createHash}from'node:crypto';import Base from'./audio-upstream-channel';
const raw=readFileSync('dist/audio-upstream-pullup/circuit.json'),old=JSON.parse(raw.toString());
const path=process.env.REF_CROSSING_STAGE==='3'?'three-crossing-paths.json':process.env.REF_CROSSING_STAGE==='4'?'four-crossing-paths.json':'paths.json';
const p=JSON.parse(readFileSync('evidence/controller/audio-reference-crossings/'+path,'utf8'));
const clean=(r:any[])=>r.map(({start_pcb_port_id,end_pcb_port_id,...q}:any)=>q);
function fixed(traces:any[]){const hs:Record<string,any[]>={complete:[],error:[],progress:[]};return{on(e:string,cb:any){hs[e].push(cb);},start(){for(const cb of hs.complete)cb({type:'complete',traces});},stop(){}};}
export default()=>{
 if(process.env.CHANNEL_PULLUP!=='1'||createHash('sha256').update(raw).digest('hex')!==p.baseline_sha256||p.paths.length!==Object.keys(p.removed_tracks).length||!['CROSSINGS_REQUIRE_NATIVE_REFERENCE_AND_ALL_OLD_NET_CHECKS','THREE_CROSSINGS_REQUIRE_NATIVE_REFERENCE_AND_ALL_OLD_NET_CHECKS'].includes(p.status))throw Error('Incomplete reference-crossing stage or missing CHANNEL_PULLUP=1');
 let n=0;const changed=new Set<string>();
 function visit(v:React.ReactNode):React.ReactNode{
  if(!isValidElement(v))return v;const e=v as React.ReactElement<any>,q={...e.props};
  if(e.type==='autoroutingphase'&&q.name==='hub-straps'){
   const f=q.algorithmFn;if(!f)throw Error('Expected complete prior strap router');n++;
   q.algorithmFn=async(input:any)=>{const s=await f(input);return{on(event:string,cb:any){s.on(event,event==='complete'?(ev:any)=>{
    let hits=0;const traces=ev.traces.map((t:any)=>{const r=p.paths.find((r:any)=>r.replaces_track===t.pcb_trace_id);if(!r)return t;hits++;changed.add(r.replaces_track);return{...t,route:clean(r.route)};});if(hits!==1)throw Error('Incomplete strap replacement');cb({...ev,traces});}:cb);},start(){s.start();},stop(){s.stop();}};};
  }
  const phase=q.name==='local-signals-6'?12:q.name==='local-signals-7'?13:undefined;
  if(e.type==='autoroutingphase'&&phase!==undefined){
   if(q.algorithmFn||q.pcbTracePaths.length!==(phase===12?9:8))throw Error('Unexpected complete manual phase');
   const traces=old.filter((t:any)=>t.type==='pcb_trace'&&t.pcb_trace_id.startsWith(`saved_phase_null_${phase}_`)).map((t:any)=>{const r=p.paths.find((r:any)=>r.replaces_track===t.pcb_trace_id);if(r)changed.add(r.replaces_track);return{...t,route:clean(r?r.route:t.route)};});
   if(traces.length!==q.pcbTracePaths.length)throw Error('Incomplete phase replay');q.pcbTracePaths=undefined;q.autorouter='fanout';q.algorithmFn=async()=>fixed(traces);n++;
  }
  return cloneElement(e,q,...Children.toArray(q.children).map(visit));
 }
 const b=visit(Base());if(n!==3||changed.size!==p.paths.length-1)throw Error('Unexpected construction scope');return b;
};
