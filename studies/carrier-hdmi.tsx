// Carrier fixes after the RK3566 module compatibility check, part 2 (HDMI), on top of carrier-refclk.
// The module now carries the HDMI PHY, DDC level shifting and the HPD resistor, so the carrier only routes the TMDS
// lanes to J80 and adds port protection:
//  - netlist: J80's TMDS and CEC pins join the module's HDMI_D*/HDMI_CLK*/HDMI_CEC nets (source traces appended at the
//    end of the board, so no existing source id moves);
//  - U220/U221 ESD7104MUTAG (0.3 pF 4-line flow-through TVS) directly behind J80, two lanes each;
//  - U222 TPS2051BDBVR current-limited switch (0.5 A) from SYS_5V to J80 pin 18 (HDMI +5V, >=55 mA), EN tied to IN as
//    U110, fault output unused; C2220 100 nF at its input.
// HDMI_STAGE=parts builds the parts and joins only (the planning baseline); otherwise the routing plan is applied: TMDS
// pairs, J80/ESD ground vias, the 5 V feed, CEC, and the DDC/HPD traces re-laid under their own trace ids.
import React,{Children,cloneElement,isValidElement}from'react';import{readFileSync}from'node:fs';import{createHash}from'node:crypto';import Base from'./carrier-refclk';import{savedLocalFanout}from'../scripts/saved_local_fanout';
import{ESD7104MUTAG}from'../imports/ESD7104MUTAG';import{TPS2051BDBVR}from'../imports/models/C24593';import{CL05B104KO5NNNC as C100n}from'../imports/models/C1525';
const PARTS=process.env.HDMI_STAGE==='parts';
const p=PARTS?null:JSON.parse(readFileSync(process.env.HDMI_PLAN??'evidence/routing/carrier-hdmi/routing-plan.json','utf8')),g=PARTS?null:JSON.parse(readFileSync('evidence/routing/carrier-hdmi/ground-plan.json','utf8'));
const old=JSON.parse(readFileSync('dist/carrier-refclk/circuit.json','utf8'));
export const JOINS:[string,string][]=[[1,'HDMI_D2_P'],[3,'HDMI_D2_N'],[4,'HDMI_D1_P'],[6,'HDMI_D1_N'],[7,'HDMI_D0_P'],[9,'HDMI_D0_N'],[10,'HDMI_CLK_P'],[12,'HDMI_CLK_N'],[13,'HDMI_CEC']].map(([n,net])=>[`.J80 > .imported_pcb_port_${n}`,`net.${net}`]);
const esd=(D_P:string,D_N:string,E_P:string,E_N:string)=>({pin1:`net.${D_P}`,pin10:`net.${D_P}`,pin2:`net.${D_N}`,pin9:`net.${D_N}`,pin4:`net.${E_P}`,pin7:`net.${E_P}`,pin5:`net.${E_N}`,pin6:`net.${E_N}`,pin3:'net.GND',pin8:'net.GND'});
export const PLACEMENT={U220:[-13.25,32.8,0],U221:[-10.25,32.8,0],U222:[11,34,180],C2220:[14.6,34.95,0]};
const parts=()=>[
 <ESD7104MUTAG key="U220" name="U220" pcbX={PLACEMENT.U220[0]} pcbY={PLACEMENT.U220[1]} pcbRotation={PLACEMENT.U220[2]} schX={-20} schY={40} connections={esd('HDMI_D2_P','HDMI_D2_N','HDMI_D1_P','HDMI_D1_N')}/>,
 <ESD7104MUTAG key="U221" name="U221" pcbX={PLACEMENT.U221[0]} pcbY={PLACEMENT.U221[1]} pcbRotation={PLACEMENT.U221[2]} schX={-17} schY={40} connections={esd('HDMI_D0_P','HDMI_D0_N','HDMI_CLK_P','HDMI_CLK_N')}/>,
 <TPS2051BDBVR key="U222" name="U222" pcbX={PLACEMENT.U222[0]} pcbY={PLACEMENT.U222[1]} pcbRotation={PLACEMENT.U222[2]} schX={-14} schY={40} connections={{pin5:'net.SYS_5V',pin4:'net.SYS_5V',pin1:'net.HDMI_PORT_5V',pin2:'net.GND'}}/>,
 <C100n key="C2220" name="C2220" pcbX={PLACEMENT.C2220[0]} pcbY={PLACEMENT.C2220[1]} pcbRotation={PLACEMENT.C2220[2]} schX={-12} schY={40} connections={{pin1:'net.SYS_5V',pin2:'net.GND'}}/>,
];
const clean=(r:any[])=>r.map(({start_pcb_port_id,end_pcb_port_id,copper_pour_id,is_inside_copper_pour,...q}:any)=>q);
const expand=(r:any[],w:number)=>r.flatMap((q:any)=>q.route_type==='via'?[{route_type:'wire',x:q.x,y:q.y,width:w,layer:q.from_layer},q,{route_type:'wire',x:q.x,y:q.y,width:w,layer:q.to_layer}]:[q]);
function fixed(traces:any[]){const hs:Record<string,any[]>={complete:[],error:[],progress:[]};return{on(e:string,cb:any){hs[e].push(cb);},start(){for(const cb of hs.complete)cb({type:'complete',traces});},stop(){}};}
const run=async(plan:any,prefix:string,input:any)=>{const s=await savedLocalFanout({...plan,trace_id_prefix:prefix,net_source_trace_ids:input.connections.map((x:any)=>x.source_trace_id)})(input);let out:any[]=[];s.on('complete',(ev:any)=>{out=ev.traces;});s.start();return out;};
const applied:Record<string,number>={};export const replacementsApplied=()=>applied;
const sub=(t:any)=>{const a=p?.replacements.find((a:any)=>a.replaces_track===t.pcb_trace_id);if(a)applied[a.replaces_track]=(applied[a.replaces_track]??0)+1;return a?{...t,route:expand(clean(a.route),a.width_mm)}:t;};
export default()=>{
 if(p&&(createHash('sha256').update(readFileSync('dist/carrier-refclk/circuit.json')).digest('hex')!==p.replay_baseline_sha256||p.incomplete))throw Error('Incomplete carrier HDMI plan');
 if(g&&g.incomplete)throw Error('Incomplete carrier HDMI ground repair');
 let host=0,sys=0;
 function visit(v:React.ReactNode):React.ReactNode{
  if(!isValidElement(v))return v;const e=v as React.ReactElement<any>,q={...e.props};
  const prefix=`saved_phase_null_${q.phaseIndex}_`;
  if(p&&e.type==='autoroutingphase'&&!q.algorithmFn&&p.replacements.some((r:any)=>r.replaces_track.startsWith(prefix))){
   const traces=old.filter((t:any)=>t.type==='pcb_trace'&&t.pcb_trace_id.startsWith(prefix)).map((t:any)=>{const s=sub(t);return s===t?{...t,route:clean(t.route)}:s;});
   if(traces.length!==q.pcbTracePaths?.length)throw Error(`Incomplete replay of phase ${q.phaseIndex}`);
   q.pcbTracePaths=undefined;q.autorouter='fanout';q.algorithmFn=async()=>fixed(traces);
  }
  else if(p&&e.type==='autoroutingphase'&&q.algorithmFn){
   const f=q.algorithmFn,isHost=q.name==='aon-local-ground-restoration'&&q.phaseIndex===127,isSys=q.name==='system-local-5v'&&q.phaseIndex===124;
   if(isHost){host++;q.connections=[...new Set([...q.connections,...p.connections,...g.connections])];}
   // SYS_5V feed of U222/C2220 rides in the replayed SYS_5V phase: core drops a net from every earlier phase plan once a
   // later phase selects one of its ports
   if(isSys){sys++;q.connections=[...new Set([...q.connections,...p.sys_connections])];}
   q.algorithmFn=async(input:any)=>{
    const solver=await f(input);let more:any[]=[];
    if(isSys){more=await run({...p,paths:p.sys_paths},'hdmi_sys',input);if(more.length!==p.sys_paths.length)throw Error('Missing HDMI SYS_5V traces');}
    if(isHost){more=await run(p,'hdmi',input);if(more.length!==p.paths.length)throw Error('Missing HDMI traces');if(g.paths.length){const gr=await run(g,'hdmi_ground',input);if(gr.length!==g.paths.length)throw Error('Missing HDMI ground');more=[...more,...gr];}}
    return{on(event:string,cb:any){solver.on(event,event==='complete'?(ev:any)=>cb({...ev,traces:[...ev.traces.map(sub),...more]}):cb);},start(){solver.start();},stop(){solver.stop();}};
   };
  }
  return cloneElement(e,q,...Children.toArray(q.children).map(visit));
 }
 const out=visit(Base()) as React.ReactElement<any>;if(p&&(host!==1||sys!==1))throw Error('Expected one host and one SYS_5V phase');
 return cloneElement(out,{},...Children.toArray(out.props.children),...parts(),...JOINS.map(([a,b],i)=><trace key={'hdmi-join-'+i} path={[a,b]}/>));
};
