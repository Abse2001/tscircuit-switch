// Carrier MIPI DSI panel, on top of carrier-hdmi (see evidence/display/dsi-panel/README.md). Single-sided assembly:
// every part of the board is on the top layer.
//  - J120: Formike KWH070KQ40-F07 (7" 1024x600 IPS, EK79007AD + EK73215B) 30-pin 0.5 mm tail on an XUNPU
//    FPC-05F-30PH20 (JLC C2856808), fed straight from the module's DSI1 (4 lanes + clock). Replaces the 50-pin RGB
//    connector of the ICN6211 design (the ICN6211 and every other DSI-to-RGB bridge are discontinued at JLCPCB).
//  - U231 TPS65105 from SYS_5V through U232 TPS2051B (EN on CTRL_3V3): AVDD 9.63 V, VGL -6.05 V, VGH 17.8 V, VCOM
//    3.21 V; U233 TPS61165 backlight at 182 mA, PWM from the module (GPIO18, J1.49); panel reset from GPIO24 (J1.45).
//  - J121: capacitive touch glass (GT911) on the module's I2C1 (GPIO2/3, J1.58/56), INT GPIO27 (J1.48), RESET GPIO22, VDD from
//    the module's 3.3 V; 100 nF beside it (I2C1 pull-ups are on the module).
//  - TP971-975: bare SWD probe pads (clock, data, reset, supply, ground) for the STM32 (the RP2040 flashes over USB).
//  - TP641/642, TP651/652: haptic motor solder pads on the DRV2605L outputs; R2325 pulls the hub's VBUS_DET up.
//  - C602 (MCU decoupling) moves from the bottom side to the top, beside the MCU, joined through the planes.
// Parts and nets come from scripts/display_panel_netlist.py via evidence/display/dsi-panel/{netlist,placement}.json.
// DISPLAY_STAGE=parts builds parts + joins only (planning baseline); otherwise the routing plan is applied:
// CTRL_3V3 paths ride in phase 80 (ctrl-3v3-final-escape), SYS_5V paths in phase 124, everything else in phase 127.
import React,{Children,cloneElement,isValidElement}from'react';import{readFileSync}from'node:fs';import{createHash}from'node:crypto';import Base from'./carrier-hdmi';import{savedLocalFanout}from'../scripts/saved_local_fanout';
import{FPC_05F_30PH20}from'../imports/display/C2856808';
import{TPS65105PWPR}from'../imports/display/C181658';
import{TPS2051BDBVR}from'../imports/models/C24593';
import{TPS61165DBVR}from'../imports/backlight/C58756';
import{BAT54S_KL4}from'../imports/display/C8592';
import{SS14}from'../imports/SS14';
import{SWPA6045S4R7MT}from'../imports/SWPA6045S4R7MT';
import{SWPA6045S220MT}from'../imports/backlight/C83454';
import{CL05B104KO5NNNC}from'../imports/models/C1525';
import{CL05B224KO5NNNC}from'../imports/display/C16772';
import{CL21B224KBFNNNE}from'../imports/display/C5378';
import{CL21A226MAQNNNE}from'../imports/display/C45783';
import{CL21A475KAQNNNE}from'../imports/display/C1779';
import{CL10A105KB8NNNC}from'../imports/models/C15849';
import{A_0402B102K500NT}from'../imports/display/C1523';
import{A_0603B222K500NT}from'../imports/display/C1604';
import{CL05C100JB5NNNC}from'../imports/display/C32949';
import{A_0402WGF1003TCE}from'../imports/models/C25741';
import{A_0402WGF2003TCE}from'../imports/display/C25764';
import{A_0402WGF4702TCE}from'../imports/display/C25792';
import{A_0402WGF1502TCE}from'../imports/display/C25756';
import{A_0402WGF4701TCE}from'../imports/display/C25900';
import{A_0402WGF3483TCE}from'../imports/display/C25780';
import{A_0402WGF4993TCE}from'../imports/display/C25793';
import{A_0402WGF2053TCE}from'../imports/display/C26997';
import{FRC0603F1R10TS}from'../imports/display/C2930139';
import{TestPad1}from'../imports/testpad/TP1';import{TestPad07}from'../imports/testpad/TP07';import{TestPad15}from'../imports/testpad/TP15';import{A_0402WGF1002TCE}from'../imports/models/C25744';
const COMP:Record<string,any>={FPC30:FPC_05F_30PH20,TPS65105:TPS65105PWPR,TPS2051B:TPS2051BDBVR,TPS61165:TPS61165DBVR,BAT54S:BAT54S_KL4,SS14,
 L4u7:SWPA6045S4R7MT,L22u:SWPA6045S220MT,C100n:CL05B104KO5NNNC,C220n:CL05B224KO5NNNC,C220n50:CL21B224KBFNNNE,C22u:CL21A226MAQNNNE,
 C4u7:CL21A475KAQNNNE,C1u:CL10A105KB8NNNC,C1n:A_0402B102K500NT,C2n2:A_0603B222K500NT,C10p:CL05C100JB5NNNC,R100k:A_0402WGF1003TCE,
 R200k:A_0402WGF2003TCE,R47k:A_0402WGF4702TCE,R15k:A_0402WGF1502TCE,R4k7:A_0402WGF4701TCE,R348k:A_0402WGF3483TCE,R499k:A_0402WGF4993TCE,
 R205k:A_0402WGF2053TCE,R1R1:FRC0603F1R10TS,TP1:TestPad1,TP07:TestPad07,TP15:TestPad15,R10k:A_0402WGF1002TCE};
const PARTS=process.env.DISPLAY_STAGE==='parts';
const p=PARTS?null:JSON.parse(readFileSync(process.env.DISPLAY_PLAN??'evidence/routing/carrier-display/routing-plan.json','utf8'));
const NL=JSON.parse(readFileSync('evidence/display/dsi-panel/netlist.json','utf8'));
const PL=JSON.parse(readFileSync('evidence/display/dsi-panel/placement.json','utf8'));
export const JOINS:[string,string][]=NL.joins;
const parts=()=>Object.entries(NL.parts).map(([name,v]:[string,any],i)=>{
 const C=COMP[v.key],q=PL.placement[name];if(!C||!q)throw Error('missing part '+name);
 const connections=Object.fromEntries(Object.entries(v.nets).map(([pin,n])=>['pin'+pin,'net.'+n]));
 return <C key={name} name={name} layer="top" pcbX={q.x} pcbY={q.y} pcbRotation={q.rot} schX={-30+3*(i%11)} schY={50+3*Math.floor(i/11)} connections={connections}/>;
});
const old=JSON.parse(readFileSync('dist/carrier-hdmi/circuit.json','utf8'));
const clean=(r:any[])=>r.map(({start_pcb_port_id,end_pcb_port_id,copper_pour_id,is_inside_copper_pour,...q}:any)=>q);
function fixed(traces:any[]){const hs:Record<string,any[]>={complete:[],error:[],progress:[]};return{on(e:string,cb:any){hs[e].push(cb);},start(){for(const cb of hs.complete)cb({type:'complete',traces});},stop(){}};}
const PH:Record<number,[string,string]>={80:['ctrl-3v3-final-escape','ctrl'],124:['system-local-5v','sys'],127:['aon-local-ground-restoration','host'],
 59:['reconstructed-aon-fault-n','fault'],100:['hub-3v3-distribution','hub'],107:['module-3v3-distribution','mod'],126:['aon-local-3v3','aon']};   // new pads join the phase that owns their net
// C602's old bottom-side supply stub leaves phase 80 (its pad moves to the top; the plan joins it again through the
// planes)
// U60.22's via keeps the outer-drill repair's position (y -22.1275: 0.2 mm drill-to-track off CTRL_BTN_CAPTURE_N), which
// the plain phase-80 replay would undo
const ODR=JSON.parse(readFileSync('evidence/routing/outer-drill-repair/plan.json','utf8')).paths.find((a:any)=>a.replaces_track==='completed_ctrl_3v3_0');
const CPLAN0=JSON.parse(readFileSync('evidence/controller/ctrl-3v3-final-escape.json','utf8'));
const CPLAN={...CPLAN0,paths:CPLAN0.paths.map((x:any)=>x.connection==='.U60 > .pin22'?{...x,route:ODR.route.filter((q:any,i:number,r:any[])=>!(i>0&&q.route_type==='wire'&&r[i-1].route_type==='wire'&&q.x===r[i-1].x&&q.y===r[i-1].y&&q.layer===r[i-1].layer))}:x)};
const C602_OLD='.C602 > .pin1';
// saved traces re-laid by the plan (relays round the panel parts and the DSI pairs; NVME_REFCLK's layer change, replayed
// in phase 127) keep their trace ids
const applied:Record<string,number>={};export const replacementsApplied=()=>applied;
const sub=(t:any)=>{const a=p?.replacements?.find((a:any)=>a.replaces_track===t.pcb_trace_id);if(a)applied[a.replaces_track]=(applied[a.replaces_track]??0)+1;return a?{...t,route:a.route}:t;};
const run=async(paths:any[],prefix:string,input:any)=>{const s=await savedLocalFanout({paths,trace_id_prefix:prefix,net_source_trace_ids:input.connections.map((x:any)=>x.source_trace_id)})(input);let out:any[]=[];s.on('complete',(ev:any)=>{out=ev.traces;});s.start();return out;};
// ... and J121's old CTP_VDD pin tie (pins 7-8 join MODULE_3V3: the plan ties them)
const FIXED=[59];
// DRV2605L pin 6 (VDD/NC) floats, as TI allows ("tied to VDD or left floating"): the pin 6-10 supply bridge under each
// driver goes, which frees GND pin 8's way down (a via in the body) and OUT- pin 9's way out
const PIN6=['.U64 > .imported_pcb_port_1111','.U65 > .imported_pcb_port_1121'],PIN10=['.U64 > .imported_pcb_port_1115','.U65 > .imported_pcb_port_1125'],PIN6C=['.U64 > .pin6','.U65 > .pin6'];
const HPLAN=JSON.parse(readFileSync('evidence/controller/haptic-supply/paths.json','utf8'));
const isOldJ120=(c:string)=>c.startsWith('.J120 >')||c==='.J121 > .pin7'||c==='.J121 > .pin8';
export default()=>{
 if(p&&(createHash('sha256').update(readFileSync('dist/carrier-hdmi/circuit.json')).digest('hex')!==p.replay_baseline_sha256||p.incomplete))throw Error('Incomplete carrier display plan');
 const seen:Record<string,number>={};
 function visit(v:React.ReactNode):React.ReactNode{
  if(!isValidElement(v))return v;const e=v as React.ReactElement<any>,q={...e.props};
  // the 50-pin RGB connector, its local ties and the VCOM tie phase leave with the RGB panel
  if(e.type==='chip'&&q.name==='J120'){seen.j120=(seen.j120??0)+1;return null;}
  if(e.type==='autoroutingphase'&&q.phaseIndex===68&&q.name==='relocated-display-vcom'){seen.vcom=(seen.vcom??0)+1;return null;}
  if(e.type==='autoroutingphase'&&q.name==='display-connector-local-ties'){
   seen.ties=(seen.ties??0)+1;q.connections=q.connections.filter((c:string)=>!isOldJ120(c));q.pcbTracePaths=q.pcbTracePaths.filter((t:any)=>!isOldJ120(t.connection));
   if(!q.connections.length&&!q.pcbTracePaths.length)return null;   // nothing of the phase is left
  }
  // (each pin 6 record is re-pointed at its chip's pin 10, already on HAPTIC_3V3, so the source records keep their numbering)
  const to10=(c:string)=>PIN6.includes(c)?PIN10[PIN6.indexOf(c)]:c;
  if(e.type==='net'&&q.connectsTo?.some((c:string)=>PIN6.includes(c))){seen.pin6net=(seen.pin6net??0)+1;q.connectsTo=q.connectsTo.map(to10);}
  if(e.type==='trace'&&q.path?.some((c:string)=>PIN6.includes(c))){seen.pin6trace=(seen.pin6trace??0)+1;q.path=q.path.map(to10);}
  if(e.type==='autoroutingphase'&&q.name==='haptic-supply'){
   seen.hsupply=(seen.hsupply??0)+1;q.connections=q.connections.filter((c:string)=>!PIN6C.includes(c));
   q.algorithmFn=async(input:any)=>savedLocalFanout({...HPLAN,skip:PIN6C,net_source_trace_ids:input.connections.map((x:any)=>x.source_trace_id)})(input);
  }
  // touch glass J121: its I2C, reset, interrupt and supply pins move onto the module's nets (display_panel_netlist REMAP)
  if(e.type==='chip'&&NL.remap?.[q.name]){seen.remap=(seen.remap??0)+1;q.connections={...q.connections,...Object.fromEntries(Object.entries(NL.remap[q.name]).map(([pin,n])=>['pin'+pin,'net.'+n]))};}
  if(e.type==='capacitor'&&q.name==='C602'){seen.c602=(seen.c602??0)+1;q.layer='top';q.pcbX=PL.c602.x;q.pcbY=PL.c602.y;q.pcbRotation=`${PL.c602.rot}deg`;}
  if(e.type==='autoroutingphase'&&q.phaseIndex===80&&q.name==='ctrl-3v3-final-escape'){
   seen.c602path=CPLAN.paths.filter((x:any)=>x.connection===C602_OLD).length;
   q.connections=q.connections.filter((c:string)=>c!==C602_OLD);q.algorithmFn=savedLocalFanout({...CPLAN,paths:CPLAN.paths.filter((x:any)=>x.connection!==C602_OLD)});
  }
  const h=PH[q.phaseIndex];
  if(p&&e.type==='autoroutingphase'&&q.algorithmFn&&p.replacements?.some((r:any)=>r.replaces_track.startsWith(`saved_phase_null_${q.phaseIndex}_`)||r.phase===q.phaseIndex)){
   const f0=q.algorithmFn;q.algorithmFn=async(input:any)=>{const solver=await f0(input);return{on(event:string,cb:any){solver.on(event,event==='complete'?(ev:any)=>cb({...ev,traces:ev.traces.map(sub)}):cb);},start(){solver.start();},stop(){solver.stop();}};};
  }
  // saved phases whose nets gain an SWD pad (AON_FAULT_N: 59) replay as fixed fanout traces: a saved
  // phase must join every port of its nets, and the pads are joined later, in phase 127
  if(e.type==='autoroutingphase'&&!q.algorithmFn&&(FIXED.includes(q.phaseIndex)||p?.replacements?.some((r:any)=>r.replaces_track.startsWith(`saved_phase_null_${q.phaseIndex}_`)))){
   seen.fixed=(seen.fixed??0)+(FIXED.includes(q.phaseIndex)?1:0);
   const prefix=`saved_phase_null_${q.phaseIndex}_`;const traces=old.filter((t:any)=>t.type==='pcb_trace'&&t.pcb_trace_id.startsWith(prefix)).map((t:any)=>sub({...t,route:clean(t.route)}));
   if(traces.length!==q.pcbTracePaths?.length)throw Error(`Incomplete replay of phase ${q.phaseIndex}`);
   q.pcbTracePaths=undefined;q.autorouter='fanout';q.algorithmFn=async()=>fixed(traces);
  }
  if(e.type==='autoroutingphase'&&q.algorithmFn&&h&&q.name===h[0]){
   const grp=p?.groups[h[1]];seen[h[1]]=(seen[h[1]]??0)+1;if(grp)q.connections=[...new Set([...q.connections,...grp.connections])];
   const f=q.algorithmFn;
   q.algorithmFn=async(input:any)=>{
    const solver=await f(input);const more=grp?await run(grp.paths,'display_'+h[1],input):[];if(grp&&more.length!==grp.paths.length)throw Error('Missing display traces '+h[1]);
    return{on(event:string,cb:any){solver.on(event,event==='complete'?(ev:any)=>cb({...ev,traces:[...ev.traces,...more]}):cb);},start(){solver.start();},stop(){solver.stop();}};
   };
  }
  return cloneElement(e,q,...Children.toArray(q.children).map(visit));
 }
 const out=visit(Base()) as React.ReactElement<any>;
 if(seen.j120!==1||seen.vcom!==1||seen.ties!==1||seen.c602!==1||seen.c602path!==1||seen.ctrl!==1||seen.sys!==1||seen.host!==1||seen.fixed!==FIXED.length||seen.remap!==Object.keys(NL.remap??{}).length||seen.hsupply!==1||!seen.pin6net||!seen.pin6trace)throw Error('Unexpected carrier display scope '+JSON.stringify(seen));
 return cloneElement(out,{},...Children.toArray(out.props.children),...parts(),...JOINS.map(([a,b],i)=><trace key={'display-join-'+i} path={[a,b]}/>));
};
