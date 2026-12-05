// Engineering candidate: complete paired geometry; native/reference checks required.
import React,{Children,cloneElement,isValidElement}from'react';
import{readFileSync}from'node:fs';import{createHash}from'node:crypto';
import Base from'./audio-usb-pair';import{savedLocalFanout}from'../scripts/saved_local_fanout';
const withPullup=process.env.CHANNEL_PULLUP==='1';
const p=JSON.parse(readFileSync('evidence/controller/audio-upstream-channel/'+(withPullup?'channel-with-pullup-plan.json':'channel-plan.json'),'utf8'));
const raw=readFileSync('dist/audio-usb-pair/circuit.json');
if(createHash('sha256').update(raw).digest('hex')!==p.baseline_sha256)throw Error('Wrong saved native baseline');
const old=JSON.parse(raw.toString()),plan=p.candidate;
const groups:any={'hub-straps':'saved_phase_null_0_','local-signals-10':'saved_phase_null_16_','hub-3v3-distribution':'hub_3v3_'};
const clean=(r:any[])=>r.map(({start_pcb_port_id,end_pcb_port_id,...q}:any)=>q);
function fixed(traces:any[]){const hs:Record<string,any[]>={complete:[],error:[],progress:[]};return{on(e:string,cb:any){hs[e].push(cb);},start(){for(const cb of hs.complete)cb({type:'complete',traces});},stop(){}};}
export default()=>{
 if(p.status!=='JOINT_GEOMETRY_REQUIRES_NATIVE_AND_REFERENCE'||plan.pair_paths.length!==2||plan.restored_paths.length!==4)throw Error('Incomplete joint pair/control/supply plan');
 if(withPullup&&(plan.branch_paths.length!==1||createHash('sha256').update(readFileSync('evidence/controller/audio-upstream-channel/channel-plan.json')).digest('hex')!==p.parent_pair_plan_sha256))throw Error('Missing or stale D+ pullup branch');
 let phases=0,replaced=0;
 function visit(v:React.ReactNode):React.ReactNode{
  if(!isValidElement(v))return v;const e=v as React.ReactElement<any>,q={...e.props};
  if(e.type==='autoroutingphase'&&groups[q.name]){
   const traces=old.filter((t:any)=>t.type==='pcb_trace'&&(q.name==='hub-3v3-distribution'?/^(hub_3v3_|hub_bypass_supply_|hub_bulk_HUB_3V3_)/.test(t.pcb_trace_id):t.pcb_trace_id.startsWith(groups[q.name]))).map((t:any)=>{
    const r=plan.restored_paths.find((r:any)=>r.replaces_track===t.pcb_trace_id);if(r)replaced++;
    return{...t,route:clean(r?r.route:t.route)};
   });
   if(!traces.length||(q.name==='hub-3v3-distribution'&&traces.length!==37))throw Error('Incomplete phase '+q.name);phases++;q.pcbTracePaths=undefined;q.autorouter='fanout';q.algorithmFn=async()=>fixed(traces);
  }
  return cloneElement(e,q,...Children.toArray(q.children).map(visit));
 }
 const b=visit(Base())as React.ReactElement<any>;if(phases!==3||replaced!==4)throw Error('Unexpected old-track scope');
 const extra=plan.pair_paths.map((path:any,i:number)=>{
  if(path.route.some((q:any)=>q.route_type==='via'&&(q.via_diameter!==.45||q.via_hole_diameter!==.3)))throw Error('Virtual field must never become native copper');
  const paths=[{...path,width_mm:plan.pair_width_mm},...(withPullup?plan.branch_paths.filter((q:any)=>q.net===path.net):[])];
  const connections=[...new Set<string>(paths.flatMap((q:any)=>[q.source,q.destination].map(([r,k]:any)=>`.${r} > .pin${k}`)))];
  const cfg={paths,connections,trace_id_prefix:'upstream_pair_'+path.net};
  return <autoroutingphase name={'upstream-pair-'+path.net} phaseIndex={130+i} autorouter="fanout" connections={connections}
   algorithmFn={async(input:any)=>savedLocalFanout({...cfg,net_source_trace_ids:input.connections.map((x:any)=>x.source_trace_id)})(input)}/>;
 });
 return cloneElement(b,{},...Children.toArray(b.props.children),...extra);
};
