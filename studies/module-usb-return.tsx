// Bounded control rework, inner2 GND window, and four return connections.
import React,{Children,cloneElement,isValidElement}from'react';import{readFileSync}from'node:fs';import{createHash}from'node:crypto';import Base from'./module-usb-pair';
const raw=readFileSync('dist/module-usb-pair-initial/circuit.json'),old=JSON.parse(raw.toString()),p=JSON.parse(readFileSync('evidence/controller/module-usb-return/control-plan.json','utf8')),g=JSON.parse(readFileSync('evidence/controller/module-usb-return/ground-plan.json','utf8'));
const clean=(r:any[])=>r.map(({start_pcb_port_id,end_pcb_port_id,copper_pour_id,is_inside_copper_pour,...q}:any)=>q),outline=([a,b,c,d]:number[])=>[{x:a,y:b},{x:c,y:b},{x:c,y:d},{x:a,y:d}];
function fixed(traces:any[]){const hs:Record<string,any[]>={complete:[],error:[],progress:[]};return{on(e:string,cb:any){hs[e].push(cb);},start(){for(const cb of hs.complete)cb({type:'complete',traces});},stop(){}};}
export default()=>{
 if(createHash('sha256').update(raw).digest('hex')!==p.baseline_sha256||p.baseline_sha256!==g.baseline_sha256||p.paths.length!==3||p.failures.length||g.ground_vias.length!==4)throw Error('Incomplete module return plan');let changed=0;
 function visit(v:React.ReactNode):React.ReactNode{
  if(!isValidElement(v))return v;const e=v as React.ReactElement<any>,q={...e.props};
  if(e.type==='copperpour'&&q.layer==='inner2'&&q.connectsTo==='net.CTRL_3V3'){
   if(q.outline.length!==4)throw Error('Expected rectangular supply-pour piece');const xs=q.outline.map((t:any)=>t.x),ys=q.outline.map((t:any)=>t.y);const a=Math.min(...xs),b=Math.min(...ys),c=Math.max(...xs),d=Math.max(...ys),[x0,y0,x1,y1]=g.window_inner2_mm,m=g.CTRL_cutout_gap_mm;
   if(a<x1+m&&c>x0-m&&b<y1+m&&d>y0-m){changed++;return[[a,b,Math.min(c,x0-m),d],[Math.max(a,x1+m),b,c,d],[a,b,c,Math.min(d,y0-m)],[a,Math.max(b,y1+m),c,d]].filter(([a,b,c,d])=>c>a&&d>b).map((bounds:number[],i:number)=>cloneElement(e,{...q,key:q.name+'_MODULE_RETURN_'+i,name:q.name+'_MODULE_RETURN_'+i,outline:outline(bounds)}));}
  }
  if(e.type==='autoroutingphase'&&q.pcbTracePaths&&!q.algorithmFn){const prefix='saved_phase_null_'+q.phaseIndex+'_';if(p.paths.some((a:any)=>a.replaces_track.startsWith(prefix))){const traces=old.filter((t:any)=>t.type==='pcb_trace'&&t.pcb_trace_id.startsWith(prefix));if(!traces.length)throw Error('Missing phase '+q.name);q.pcbTracePaths=undefined;q.autorouter='fanout';q.algorithmFn=async()=>fixed(traces.map((t:any)=>({...t,route:clean(t.route)})));}}
  if(e.type==='autoroutingphase'&&q.algorithmFn){const f=q.algorithmFn;q.algorithmFn=async(input:any)=>{const solver=await f(input);return{on(event:string,cb:any){solver.on(event,event==='complete'?(ev:any)=>cb({...ev,traces:ev.traces.map((t:any)=>{const a=p.paths.find((a:any)=>a.replaces_track===t.pcb_trace_id);return a?{...t,route:clean(a.route)}:t;})}):cb);},start(){solver.start();},stop(){solver.stop();}};};}
  return cloneElement(e,q,...Children.toArray(q.children).map(visit));
 }
 const b=visit(Base())as React.ReactElement<any>;if(!changed)throw Error('No CTRL pour pieces intersect the return window');return cloneElement(b,{},...Children.toArray(b.props.children),<copperpour name="MODULE_USB_RETURN_GND" layer="inner2" connectsTo="net.GND" outline={outline(g.window_inner2_mm)} clearance="0.2mm" boardEdgeMargin="0.3mm" cutoutMargin="0.3mm" useThermalReliefs={false}/>,...g.ground_vias.map((q:any,i:number)=><via name={'MODULE_USB_RETURN_'+i} pcbX={q.x} pcbY={q.y} holeDiameter={.3} outerDiameter={.45} fromLayer="top" toLayer="bottom" connectsTo="net.GND" tented/>));
};
