// Joint control fanout replaces only two obstructing strap routes.
import React,{Children,cloneElement,isValidElement} from 'react';
import {readFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
import {gunzipSync} from 'node:zlib';
import Base from './usb-remaining-branches';
import {savedLocalFanout} from '../scripts/saved_local_fanout';
const p=JSON.parse(readFileSync('evidence/power/hub-control-escape/complete-paths.json','utf8'));
const g=JSON.parse(readFileSync('evidence/power/hub-control-escape/restoration-paths.json','utf8'));
const feedbackRaw=gunzipSync(readFileSync('evidence/power/hub-control-escape/before-restoration.circuit.json.gz'));
const feedback=JSON.parse(feedbackRaw.toString());
function fixed(items:any[]){const hs:Record<string,any[]>={complete:[],error:[],progress:[]};return{on(e:string,cb:any){hs[e].push(cb);},start(){for(const cb of hs.complete)cb({type:'complete',traces:items});},stop(){}};}
const clean=(r:any[])=>r.map(({start_pcb_port_id,end_pcb_port_id,...q}:any)=>q);
const replaced=new Set(['.U10 > .pin40','.R123 > .pin1','.U10 > .pin45','.R124 > .pin1']);
export default()=>{
 if(createHash('sha256').update(readFileSync('dist/usb-remaining-branches/circuit.json')).digest('hex')!==p.baseline_sha256||p.unrouted_count||p.paths.length!==10)throw new Error('Incomplete hub control fanout');
 const nets=[...new Set<string>(p.paths.map((x:any)=>x.net))];if(nets.length!==6)throw new Error('Unexpected hub control nets');
 if(g.paths.length!==5||g.feedback_input_sha256!=='8c78af7961b57b2ec62ffc9da64edf7acfe3abd417117c3becd5b851b870b847'||createHash('sha256').update(feedbackRaw).digest('hex')!==g.feedback_input_sha256)throw new Error('Incomplete restoration feedback');
 const b=Base();let changed=0,restoredPhase=0;
 const children=Children.toArray(b.props.children).map((child:any)=>{
  if(!isValidElement(child)||child.type!=='autoroutingphase')return child;
  const props=child.props as any;
  if(props.name==='ctrl-3v3-local'){
   const prior=feedback.filter((t:any)=>t.type==='pcb_trace'&&t.pcb_trace_id.startsWith('local_ctrl_3v3_')).map((t:any)=>({...t,route:clean(t.route)}));
   const anchor=prior.find((t:any)=>t.pcb_trace_id==='local_ctrl_3v3_42');if(!anchor)throw new Error('Missing original U69.5 feed');
   const ctrl=g.paths.filter((x:any)=>x.net==='CTRL_3V3');if(ctrl.length!==1||ctrl[0].source[0]!=='U69'||ctrl[0].source[1]!==5)throw new Error('Unexpected restoration source');
   const extras=ctrl.map((x:any,i:number)=>({type:'pcb_trace',pcb_trace_id:'hub_control_ctrl_3v3_bridge_'+i,source_trace_id:anchor.source_trace_id,connectsTo:anchor.connectsTo,route:x.route}));
   restoredPhase++;return cloneElement(child as any,{algorithmFn:async()=>fixed([...prior,...extras])});
  }
  if(props.name!=='hub-straps')return child;changed++;
  return cloneElement(child as any,{connections:props.connections.filter((s:string)=>!replaced.has(s)),pcbTracePaths:props.pcbTracePaths.filter((x:any)=>!replaced.has(x.connection))});
 });
 if(changed!==1||restoredPhase!==1)throw new Error('Expected one original hub strap phase');
 const additions=nets.map((net:string,i:number)=>{
  const paths=p.paths.filter((x:any)=>x.net===net),connections=[...new Set<string>(paths.flatMap((x:any)=>[x.source,x.destination].map(([r,k]:any)=>`.${r} > .pin${k}`)))];
  const plan={...p,net,paths,connections,trace_id_prefix:'hub_control_'+net};
  return <autoroutingphase name={'hub-control-'+net} phaseIndex={117+i} autorouter="fanout" connections={connections} algorithmFn={async(input:any)=>savedLocalFanout({...plan,net_source_trace_ids:input.connections.map((x:any)=>x.source_trace_id)})(input)}/>;
 });
 const ground=g.paths.filter((x:any)=>x.net==='GND'),groundPlan={...g,net:'GND',paths:ground,connections:ground.map((x:any)=>x.connection),trace_id_prefix:'hub_control_ground'};
 return cloneElement(b,{},...children,...additions,<autoroutingphase name="hub-control-ground-restoration" phaseIndex={123} autorouter="fanout" fanoutPourNetMap={{inner1:'GND'}} connections={groundPlan.connections} algorithmFn={async(input:any)=>savedLocalFanout({...groundPlan,net_source_trace_ids:input.connections.map((x:any)=>x.source_trace_id)})(input)}/>);
};
