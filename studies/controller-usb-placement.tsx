// Experimental three-part placement; staged missing escapes are not an accepted board.
import React,{Children,cloneElement,isValidElement}from'react';
import{readFileSync,existsSync}from'node:fs';import{gunzipSync}from'node:zlib';import{createHash}from'node:crypto';import Base from'./hub-local-bulk';
const place=JSON.parse(readFileSync('evidence/controller/usb-placement/placement.json','utf8'));const raw=readFileSync('dist/hub-local-bulk/circuit.json');if(createHash('sha256').update(raw).digest('hex')!==place.baseline_sha256)throw new Error('Unverified predecessor');const old=JSON.parse(raw.toString());
const p='evidence/controller/usb-placement/paths.json';const stage=process.env.USB_PLACE_STAGE==='placement';const full=!stage&&existsSync(p)?JSON.parse(readFileSync(p,'utf8')):undefined;
if(!stage&&(!full||full.paths.length!==11||full.status!=='PLAN_REQUIRES_NATIVE_ALL_RAIL_CAD_PAIR_AND_RETURN_REVIEW'))throw new Error('Incomplete placement routing; render explicit placement stage only');
if(!stage){const frozen=gunzipSync(readFileSync('evidence/controller/usb-placement/placement-stage.circuit.json.gz'));if(createHash('sha256').update(frozen).digest('hex')!==full.input_sha256)throw new Error('Wrong frozen placement input');const rows=JSON.parse(frozen.toString()),names=new Map(rows.filter((x:any)=>x.type==='source_component').map((x:any)=>[x.source_component_id,x.name]));for(const m of place.parts){const pc=rows.find((x:any)=>x.type==='pcb_component'&&names.get(x.source_component_id)===m.name);if(Math.hypot(pc.center.x-m.xy[0],pc.center.y-m.xy[1])>1e-8||pc.rotation!==m.rotation)throw new Error('Wrong frozen part pose '+m.name);}}
const paths=stage?[]:full.paths;
const jobs:any={'control-buttons-2':{connection:'.U60 > .pin12',trace:'saved_phase_null_4_15'},'controller-signals-7':{connection:'.U60 > .pin51',trace:'saved_phase_null_26_1'},'local-signals-5':{connection:'.U60 > .pin40',trace:'saved_phase_null_11_4'},'local-signals-6':{connection:'.U60 > .pin36',trace:'saved_phase_null_12_6'},'mcu-core-power':{connection:'.U60 > .pin50',trace:'saved_phase_null_73_2'}};
const clean=(r:any[])=>r.map(({start_pcb_port_id,end_pcb_port_id,...q}:any)=>q);
function fixed(items:any[]){const hs:Record<string,any[]>={complete:[],error:[],progress:[]};return{on(e:string,cb:any){hs[e].push(cb);},start(){for(const cb of hs.complete)cb({type:'complete',traces:items});},stop(){}};}
export default()=>{let moved=0,replaced=0;function visit(v:React.ReactNode):React.ReactNode{if(!isValidElement(v))return v;const e=v as React.ReactElement<any>,q={...e.props};const move=place.parts.find((x:any)=>x.name===q.name);if(move&&['resistor','capacitor'].includes(e.type as string)){Object.assign(q,{pcbX:move.xy[0],pcbY:move.xy[1],pcbRotation:move.rotation});moved++;}
 if(e.type==='autoroutingphase'&&jobs[q.name]){const job=jobs[q.name],prefix=`saved_phase_null_${q.phaseIndex}_`;const saved=old.filter((t:any)=>t.type==='pcb_trace'&&t.pcb_trace_id.startsWith(prefix)).flatMap((t:any)=>{const next=paths.find((p:any)=>p.replaces_trace===job.trace);if(t.pcb_trace_id===job.trace&&!next)return[];return[{...t,route:clean(t.pcb_trace_id===job.trace?next.route:t.route)}];});q.pcbTracePaths=undefined;q.autorouter="fanout";q.algorithmFn=async()=>fixed(saved);replaced++;}
 if(e.type==='autoroutingphase'&&q.name==='ctrl-3v3-placement'){
  const saved=old.filter((x:any)=>x.type==='pcb_trace'&&x.pcb_trace_id.startsWith('placed_ctrl_3v3_')&&x.pcb_trace_id!=='placed_ctrl_3v3_0').map((t:any)=>({...t,route:clean(t.route)}));
  const add=paths.find((x:any)=>x.replaces_trace==='placed_ctrl_3v3_0');if(add)saved.push({...old.find((t:any)=>t.type==='pcb_trace'&&t.pcb_trace_id==='placed_ctrl_3v3_0'),route:clean(add.route)});
  q.algorithmFn=async()=>fixed(saved);replaced++;
 }
 if(e.type==='autoroutingphase'&&q.name==='hub-3v3-ground-restoration'){
  const add=paths.find((x:any)=>x.net==='GND'&&!x.replaces_trace);
  if(add){const saved=old.filter((t:any)=>t.type==='pcb_trace'&&/^(hub3v3_ground_|hub_bypass_ground_|hub_bulk_GND_)/.test(t.pcb_trace_id)).map((t:any)=>({...t,route:clean(t.route)}));if(saved.length!==14)throw new Error('Unexpected predecessor ground phase');saved.push({type:'pcb_trace',pcb_trace_id:'usb_bypass_ground',source_trace_id:'source_trace_75',connectsTo:['source_trace_75','source_port_269'],route:clean(add.route)});q.connections=[...q.connections,'.C607 > .pin2'];q.algorithmFn=async()=>fixed(saved);}
 }
 return cloneElement(e,q,...Children.toArray(q.children).map(visit));}
 const b=visit(Base())as React.ReactElement<any>;if(moved!==3||replaced!==6)throw new Error('Unexpected placement scope');
 const extra=paths.filter((x:any)=>!x.replaces_trace&&x.net!=='GND');return cloneElement(b,{},...Children.toArray(b.props.children),...extra.map((x:any,i:number)=><autoroutingphase name={'placed-usb-'+x.net} phaseIndex={103+i} connections={x.connections} pcbTracePaths={[{connection:x.connection,route:clean(x.route)}]}/>));};
