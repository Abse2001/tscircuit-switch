// Local adjacent GND reference; all existing tracks/vias/parts are immutable.
import React,{Children,cloneElement,isValidElement}from'react';
import{readFileSync}from'node:fs';import{createHash}from'node:crypto';import Base from'./controller-usb-joint';
const read=(p:string)=>JSON.parse(readFileSync(p,'utf8'));const cfg=read('evidence/controller/usb-reference/plan.json'),plan=read('evidence/controller/usb-reference/paths.json');const raw=readFileSync('dist/controller-usb-joint/circuit.json');if(createHash('sha256').update(raw).digest('hex')!==cfg.baseline_sha256||plan.baseline_sha256!==cfg.baseline_sha256||plan.config_sha256!==createHash('sha256').update(readFileSync('evidence/controller/usb-reference/plan.json')).digest('hex')||plan.ground_vias.length!==5||plan.power_paths.length<6)throw new Error('Incomplete reference plan');const old=JSON.parse(raw.toString());
const names=new Map(old.filter((x:any)=>x.type==='source_component').map((x:any)=>[x.source_component_id,x.name]));
function fixed(items:any[]){const hs:Record<string,any[]>={complete:[],error:[],progress:[]};return{on(e:string,cb:any){hs[e].push(cb);},start(){for(const cb of hs.complete)cb({type:'complete',traces:items});},stop(){}};}
const clean=(r:any[])=>r.map(({start_pcb_port_id,end_pcb_port_id,...q}:any)=>q);
export default()=>{let pour:React.ReactElement<any>|undefined,phases=0;function visit(v:React.ReactNode):React.ReactNode{if(!isValidElement(v))return v;const e=v as React.ReactElement<any>,q={...e.props};
 if(e.type==='copperpour'&&q.name==='CTRL_3V3_INNER2_STUDY'){pour=e;return null;}
 if(e.type==='autoroutingphase'&&q.name==='ctrl-3v3-placement'){
  const prior=old.filter((t:any)=>t.type==='pcb_trace'&&t.pcb_trace_id.startsWith('placed_ctrl_3v3_')).map((t:any)=>({...t,route:clean(t.route)}));if(prior.length!==4)throw new Error('Unexpected power phase');const sid=prior.find((t:any)=>t.pcb_trace_id==='placed_ctrl_3v3_0').source_trace_id;
  q.algorithmFn=async()=>fixed([...prior,...plan.power_paths.map((p:any,i:number)=>({type:'pcb_trace',pcb_trace_id:'usb_reference_power_'+i,source_trace_id:p.source_trace_id,connectsTo:old.find((t:any)=>t.type==='pcb_trace'&&t.pcb_trace_id===p.source_parent_trace).connectsTo,route:clean(p.route)}))]);phases++;
 }
 return cloneElement(e,q,...Children.toArray(q.children).map(visit));}
 const b=visit(Base())as React.ReactElement<any>;if(!pour||phases!==1)throw new Error('Missing reference scope');const[x0,y0,x1,y1]=cfg.ground_patch_bounds_mm,[ox0,oy0,ox1,oy1]=cfg.old_power_bounds_mm,g=cfg.power_gap_mm;
 const boxes=[[ox0,oy0,x0-g,oy1],[x1+g,oy0,ox1,oy1],[ox0,oy0,ox1,y0-g],[ox0,y1+g,ox1,oy1]];const outline=([a,c,d,f]:number[])=>[{x:a,y:c},{x:d,y:c},{x:d,y:f},{x:a,y:f}];
 return cloneElement(b,{},...Children.toArray(b.props.children),...boxes.map((r:number[],i:number)=>cloneElement(pour as React.ReactElement<any>,{key:'reference-power-'+i,name:'CTRL_3V3_REF_'+i,outline:outline(r)})),<copperpour name="USB_INNER2_GROUND_REFERENCE" connectsTo="net.GND" layer="inner2" outline={outline([x0,y0,x1,y1])} clearance="0.2mm" boardEdgeMargin="0.3mm" cutoutMargin="0.3mm" useThermalReliefs={false}/>,...plan.ground_vias.map((v:any,i:number)=><via name={"USB_REF_GND_"+i} pcbX={v.actual_via[0]} pcbY={v.actual_via[1]} holeDiameter={0.3} outerDiameter={0.45} fromLayer="top" toLayer="bottom" connectsTo="net.GND" tented/>));};
