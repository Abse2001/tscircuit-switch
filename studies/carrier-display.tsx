// Carrier display bridge and LCD bias supply, on top of carrier-hdmi (see evidence/display/bridge-bias/README.md).
//  - U230 ICN6211 (JLC C246085): module DSI1 (4 lanes, J2 pins 175-196) -> 24-bit RGB on J120 (BuyDisplay ER-TFT070-6).
//    VDD1/2/3 on CTRL_3V3 (3.3 V allowed by the Linux chipone,icn6211 binding), EN by RC from CTRL_3V3, TEST and REF_CLK
//    grounded (PLL referenced to the DSI clock), I2C pins pulled up (configured over DSI).
//  - U231 TPS65150 from SYS_5V through U232 TPS2051B (EN on CTRL_3V3): AVDD 9.70 V, VGL -6.07 V, VGH 17.47 V,
//    VCOM 3.42 V (buffer from AVDD divider). Values per the panel datasheet table; VCOM row is contradictory.
//  - Panel straps: MODE high (DE mode), DITHB high (dither off), L/R high, U/D low, RESET by RC; LCD_DVDD joins CTRL_3V3.
// DISPLAY_STAGE=parts builds parts + joins only (planning baseline); otherwise the routing plan is applied:
// CTRL_3V3 paths ride in phase 80 (ctrl-3v3-final-escape), SYS_5V paths in phase 124, everything else in phase 127.
import React,{Children,cloneElement,isValidElement}from'react';import{readFileSync}from'node:fs';import{createHash}from'node:crypto';import Base from'./carrier-hdmi';import{savedLocalFanout}from'../scripts/saved_local_fanout';
import{ICN6211}from'../imports/display/C246085';
import{TPS65150PWPR}from'../imports/display/C140349';
import{TPS2051BDBVR}from'../imports/models/C24593';
import{BAT54S_KL4}from'../imports/display/C8592';
import{SS14}from'../imports/SS14';
import{SWPA6045S4R7MT}from'../imports/SWPA6045S4R7MT';
import{CL05B104KO5NNNC}from'../imports/models/C1525';
import{CL05B103KB5NNNC}from'../imports/models/C15195';
import{CL10A105KB8NNNC}from'../imports/models/C15849';
import{CL21A106KAYNNNE}from'../imports/models/C15850';
import{FCC0603B334K500CT}from'../imports/display/C7419419';
import{CL05B224KO5NNNC}from'../imports/display/C16772';
import{CL05C220JB5NNNC}from'../imports/display/C70464';
import{CL05B222KB5NNNC}from'../imports/display/C84703';
import{CL05B102KB5NNNC}from'../imports/display/C14442';
import{A_0402WGF1002TCE}from'../imports/models/C25744';
import{A_0402WGF1003TCE}from'../imports/models/C25741';
import{A_0402WGF5603TCE}from'../imports/display/C132339';
import{A_0402WGF7502TCE}from'../imports/display/C25798';
import{A_0402WGF7503TCE}from'../imports/display/C122545';
import{A_0402WGF1503TCE}from'../imports/display/C25755';
import{A_0402WGF5602TCE}from'../imports/display/C25796';
import{A_0402WGF3303TCE}from'../imports/display/C25778';
import{A_0402WGF1803TCE}from'../imports/display/C25760';
const PARTS=process.env.DISPLAY_STAGE==='parts';
const p=PARTS?null:JSON.parse(readFileSync(process.env.DISPLAY_PLAN??'evidence/routing/carrier-display/routing-plan.json','utf8'));
export const JOINS:[string,string][]=[['.J120 > .pin7','net.CTRL_3V3']];
const parts=()=>[
 <ICN6211 key="U230" name="U230" layer="bottom" pcbX={19.25} pcbY={-22.5} pcbRotation={270} schX={-30} schY={50} connections={{pin3:"net.CTRL_3V3",pin12:"net.CTRL_3V3",pin24:"net.CTRL_3V3",pin35:"net.GND",pin49:"net.GND",pin8:"net.GND",pin13:"net.GND",pin40:"net.LCD_BRIDGE_VCORE",pin11:"net.LCD_BRIDGE_EN",pin9:"net.LCD_BRIDGE_SCL",pin10:"net.LCD_BRIDGE_SDA",pin25:"net.LCD_DCLK",pin26:"net.LCD_HSYNC",pin27:"net.LCD_VSYNC",pin28:"net.LCD_DE",pin14:"net.DSI1_D0_P",pin15:"net.DSI1_D0_N",pin16:"net.DSI1_D1_P",pin17:"net.DSI1_D1_N",pin18:"net.DSI1_CLK_P",pin19:"net.DSI1_CLK_N",pin20:"net.DSI1_D2_P",pin21:"net.DSI1_D2_N",pin22:"net.DSI1_D3_P",pin23:"net.DSI1_D3_N",pin29:"net.LCD_B0",pin30:"net.LCD_B1",pin31:"net.LCD_B2",pin32:"net.LCD_B3",pin33:"net.LCD_B4",pin34:"net.LCD_B5",pin36:"net.LCD_B6",pin37:"net.LCD_B7",pin38:"net.LCD_G0",pin39:"net.LCD_G1",pin41:"net.LCD_G2",pin42:"net.LCD_G3",pin43:"net.LCD_G4",pin44:"net.LCD_G5",pin45:"net.LCD_G6",pin46:"net.LCD_G7",pin47:"net.LCD_R0",pin48:"net.LCD_R1",pin1:"net.LCD_R2",pin2:"net.LCD_R3",pin4:"net.LCD_R4",pin5:"net.LCD_R5",pin6:"net.LCD_R6",pin7:"net.LCD_R7"}}/>,
 <TPS65150PWPR key="U231" name="U231" layer="bottom" pcbX={31.0} pcbY={-22.0} pcbRotation={0} schX={-27} schY={50} connections={{pin1:"net.LCD_BIAS_FB",pin2:"net.LCD_BIAS_DLY1",pin3:"net.LCD_BIAS_DLY2",pin4:"net.LCD_BIAS_VIN",pin5:"net.LCD_BIAS_SW",pin6:"net.LCD_BIAS_SW",pin7:"net.GND",pin8:"net.GND",pin9:"net.LCD_AVDD",pin10:"net.LCD_VCOM",pin11:"net.LCD_VCOM_SET",pin12:"net.LCD_BIAS_FBP",pin13:"net.LCD_BIAS_VIN",pin14:"net.LCD_BIAS_ADJ",pin15:"net.LCD_VGH",pin16:"net.LCD_VGH_CPI",pin17:"net.LCD_BIAS_DRVP",pin18:"net.LCD_BIAS_DRVN",pin19:"net.GND",pin20:"net.LCD_BIAS_REF",pin21:"net.LCD_BIAS_FBN",pin22:"net.LCD_BIAS_COMP",pin24:"net.LCD_BIAS_FDLY",pin25:"net.GND"}}/>,
 <TPS2051BDBVR key="U232" name="U232" layer="bottom" pcbX={39.0} pcbY={-27.0} pcbRotation={90} schX={-24} schY={50} connections={{pin5:"net.SYS_5V",pin4:"net.CTRL_3V3",pin1:"net.LCD_BIAS_VIN",pin2:"net.GND"}}/>,
 <SWPA6045S4R7MT key="L230" name="L230" layer="bottom" pcbX={31.91} pcbY={-31.15} pcbRotation={90} schX={-21} schY={50} connections={{pin1:"net.LCD_BIAS_VIN",pin2:"net.LCD_BIAS_SW"}}/>,
 <SS14 key="D230" name="D230" layer="bottom" pcbX={26.88} pcbY={-29.05} pcbRotation={90} schX={-18} schY={50} connections={{pin2:"net.LCD_BIAS_SW",pin1:"net.LCD_AVDD"}}/>,
 <BAT54S_KL4 key="D231" name="D231" layer="bottom" pcbX={31.96} pcbY={-16.36} pcbRotation={0} schX={-15} schY={50} connections={{pin1:"net.LCD_VGL",pin3:"net.LCD_VGL_PUMP",pin2:"net.GND"}}/>,
 <BAT54S_KL4 key="D232" name="D232" layer="bottom" pcbX={27.77} pcbY={-14.6} pcbRotation={270} schX={-12} schY={50} connections={{pin1:"net.LCD_AVDD",pin3:"net.LCD_VGH_PUMP",pin2:"net.LCD_VGH_CPI"}}/>,
 <CL05B104KO5NNNC key="C2301" name="C2301" layer="bottom" pcbX={23.39} pcbY={-22.48} pcbRotation={90} schX={-9} schY={50} connections={{pin1:"net.CTRL_3V3",pin2:"net.GND"}}/>,
 <CL05B104KO5NNNC key="C2302" name="C2302" layer="bottom" pcbX={15.13} pcbY={-18.93} pcbRotation={90} schX={-6} schY={50} connections={{pin1:"net.CTRL_3V3",pin2:"net.GND"}}/>,
 <CL05B104KO5NNNC key="C2303" name="C2303" layer="bottom" pcbX={17.55} pcbY={-18.39} pcbRotation={0} schX={-3} schY={50} connections={{pin1:"net.CTRL_3V3",pin2:"net.GND"}}/>,
 <CL21A106KAYNNNE key="C2304" name="C2304" layer="bottom" pcbX={21.19} pcbY={-17.98} pcbRotation={0} schX={-30} schY={53} connections={{pin1:"net.CTRL_3V3",pin2:"net.GND"}}/>,
 <CL10A105KB8NNNC key="C2305" name="C2305" layer="bottom" pcbX={24.18} pcbY={-20.52} pcbRotation={0} schX={-27} schY={53} connections={{pin1:"net.LCD_BRIDGE_VCORE",pin2:"net.GND"}}/>,
 <A_0402WGF1003TCE key="R2301" name="R2301" layer="bottom" pcbX={23.33} pcbY={-29.2} pcbRotation={90} schX={-24} schY={53} connections={{pin1:"net.CTRL_3V3",pin2:"net.LCD_BRIDGE_EN"}}/>,
 <CL10A105KB8NNNC key="C2306" name="C2306" layer="bottom" pcbX={12.29} pcbY={-18.96} pcbRotation={0} schX={-21} schY={53} connections={{pin1:"net.LCD_BRIDGE_EN",pin2:"net.GND"}}/>,
 <A_0402WGF1002TCE key="R2302" name="R2302" layer="bottom" pcbX={23.77} pcbY={-30.84} pcbRotation={0} schX={-18} schY={53} connections={{pin1:"net.CTRL_3V3",pin2:"net.LCD_BRIDGE_SCL"}}/>,
 <A_0402WGF1002TCE key="R2303" name="R2303" layer="bottom" pcbX={16.79} pcbY={-17.22} pcbRotation={0} schX={-15} schY={53} connections={{pin1:"net.CTRL_3V3",pin2:"net.LCD_BRIDGE_SDA"}}/>,
 <CL10A105KB8NNNC key="C2307" name="C2307" layer="bottom" pcbX={-3.73} pcbY={-26.15} pcbRotation={0} schX={-12} schY={53} connections={{pin1:"net.LCD_DVDD",pin2:"net.GND"}}/>,
 <A_0402WGF1002TCE key="R2304" name="R2304" layer="bottom" pcbX={0.52} pcbY={-26.28} pcbRotation={0} schX={-9} schY={53} connections={{pin1:"net.CTRL_3V3",pin2:"net.LCD_MODE"}}/>,
 <A_0402WGF1002TCE key="R2305" name="R2305" layer="bottom" pcbX={17.93} pcbY={-35.3} pcbRotation={0} schX={-6} schY={53} connections={{pin1:"net.CTRL_3V3",pin2:"net.LCD_DITHB"}}/>,
 <A_0402WGF1002TCE key="R2306" name="R2306" layer="bottom" pcbX={13.93} pcbY={-35.3} pcbRotation={0} schX={-3} schY={53} connections={{pin1:"net.CTRL_3V3",pin2:"net.LCD_LR"}}/>,
 <A_0402WGF1002TCE key="R2307" name="R2307" layer="bottom" pcbX={15.61} pcbY={-35.92} pcbRotation={90} schX={-30} schY={56} connections={{pin1:"net.LCD_UD",pin2:"net.GND"}}/>,
 <A_0402WGF1002TCE key="R2308" name="R2308" layer="bottom" pcbX={19.56} pcbY={-35.78} pcbRotation={90} schX={-27} schY={56} connections={{pin1:"net.CTRL_3V3",pin2:"net.LCD_RESET_N"}}/>,
 <CL10A105KB8NNNC key="C2308" name="C2308" layer="bottom" pcbX={16.99} pcbY={-37.52} pcbRotation={90} schX={-24} schY={56} connections={{pin1:"net.LCD_RESET_N",pin2:"net.GND"}}/>,
 <CL05B104KO5NNNC key="C2309" name="C2309" layer="bottom" pcbX={39.51} pcbY={-24.27} pcbRotation={0} schX={-21} schY={56} connections={{pin1:"net.SYS_5V",pin2:"net.GND"}}/>,
 <CL21A106KAYNNNE key="C2310" name="C2310" layer="bottom" pcbX={36.24} pcbY={-25.65} pcbRotation={90} schX={-18} schY={56} connections={{pin1:"net.LCD_BIAS_VIN",pin2:"net.GND"}}/>,
 <CL05B104KO5NNNC key="C2311" name="C2311" layer="bottom" pcbX={29.91} pcbY={-26.44} pcbRotation={0} schX={-15} schY={56} connections={{pin1:"net.LCD_BIAS_VIN",pin2:"net.GND"}}/>,
 <CL21A106KAYNNNE key="C2312" name="C2312" layer="bottom" pcbX={24.78} pcbY={-24.94} pcbRotation={0} schX={-12} schY={56} connections={{pin1:"net.LCD_AVDD",pin2:"net.GND"}}/>,
 <CL21A106KAYNNNE key="C2313" name="C2313" layer="bottom" pcbX={23.13} pcbY={-27.09} pcbRotation={0} schX={-9} schY={56} connections={{pin1:"net.LCD_AVDD",pin2:"net.GND"}}/>,
 <CL05C220JB5NNNC key="C2314" name="C2314" layer="bottom" pcbX={35.9} pcbY={-22.53} pcbRotation={90} schX={-6} schY={56} connections={{pin1:"net.LCD_AVDD",pin2:"net.LCD_BIAS_FB"}}/>,
 <A_0402WGF5603TCE key="R2311" name="R2311" layer="bottom" pcbX={37.06} pcbY={-22.57} pcbRotation={90} schX={-3} schY={56} connections={{pin1:"net.LCD_AVDD",pin2:"net.LCD_BIAS_FB"}}/>,
 <A_0402WGF7502TCE key="R2312" name="R2312" layer="bottom" pcbX={35.94} pcbY={-28.68} pcbRotation={90} schX={-30} schY={59} connections={{pin1:"net.LCD_BIAS_FB",pin2:"net.GND"}}/>,
 <CL10A105KB8NNNC key="C2315" name="C2315" layer="bottom" pcbX={25.39} pcbY={-23.17} pcbRotation={0} schX={-27} schY={59} connections={{pin1:"net.LCD_AVDD",pin2:"net.GND"}}/>,
 <CL05B222KB5NNNC key="C2316" name="C2316" layer="bottom" pcbX={34.76} pcbY={-17.03} pcbRotation={90} schX={-24} schY={59} connections={{pin1:"net.LCD_BIAS_COMP",pin2:"net.GND"}}/>,
 <CL05B103KB5NNNC key="C2317" name="C2317" layer="bottom" pcbX={36.35} pcbY={-20.87} pcbRotation={0} schX={-21} schY={59} connections={{pin1:"net.LCD_BIAS_DLY1",pin2:"net.GND"}}/>,
 <CL05B103KB5NNNC key="C2318" name="C2318" layer="bottom" pcbX={38.21} pcbY={-22.24} pcbRotation={90} schX={-18} schY={59} connections={{pin1:"net.LCD_BIAS_DLY2",pin2:"net.GND"}}/>,
 <CL05C220JB5NNNC key="C2319" name="C2319" layer="bottom" pcbX={27.22} pcbY={-17.54} pcbRotation={0} schX={-15} schY={59} connections={{pin1:"net.LCD_BIAS_ADJ",pin2:"net.GND"}}/>,
 <CL05B104KO5NNNC key="C2320" name="C2320" layer="bottom" pcbX={35.8} pcbY={-19.09} pcbRotation={90} schX={-12} schY={59} connections={{pin1:"net.LCD_BIAS_FDLY",pin2:"net.LCD_BIAS_VIN"}}/>,
 <CL05B224KO5NNNC key="C2321" name="C2321" layer="bottom" pcbX={36.31} pcbY={-17.4} pcbRotation={0} schX={-9} schY={59} connections={{pin1:"net.LCD_BIAS_REF",pin2:"net.GND"}}/>,
 <FCC0603B334K500CT key="C2322" name="C2322" layer="bottom" pcbX={24.7} pcbY={-18.84} pcbRotation={0} schX={-6} schY={59} connections={{pin1:"net.LCD_BIAS_DRVN",pin2:"net.LCD_VGL_PUMP"}}/>,
 <FCC0603B334K500CT key="C2323" name="C2323" layer="bottom" pcbX={33.2} pcbY={-13.86} pcbRotation={0} schX={-3} schY={59} connections={{pin1:"net.LCD_VGL",pin2:"net.GND"}}/>,
 <A_0402WGF7503TCE key="R2313" name="R2313" layer="bottom" pcbX={37.12} pcbY={-19.1} pcbRotation={90} schX={-30} schY={62} connections={{pin1:"net.LCD_VGL",pin2:"net.LCD_BIAS_FBN"}}/>,
 <A_0402WGF1503TCE key="R2314" name="R2314" layer="bottom" pcbX={35.39} pcbY={-15.48} pcbRotation={0} schX={-27} schY={62} connections={{pin1:"net.LCD_BIAS_FBN",pin2:"net.LCD_BIAS_REF"}}/>,
 <FCC0603B334K500CT key="C2324" name="C2324" layer="bottom" pcbX={24.65} pcbY={-16.68} pcbRotation={90} schX={-24} schY={62} connections={{pin1:"net.LCD_BIAS_DRVP",pin2:"net.LCD_VGH_PUMP"}}/>,
 <FCC0603B334K500CT key="C2325" name="C2325" layer="bottom" pcbX={25.11} pcbY={-13.8} pcbRotation={90} schX={-21} schY={62} connections={{pin1:"net.LCD_VGH_CPI",pin2:"net.GND"}}/>,
 <A_0402WGF7503TCE key="R2315" name="R2315" layer="bottom" pcbX={26.19} pcbY={-20.85} pcbRotation={90} schX={-18} schY={62} connections={{pin1:"net.LCD_VGH_CPI",pin2:"net.LCD_BIAS_FBP"}}/>,
 <A_0402WGF5602TCE key="R2316" name="R2316" layer="bottom" pcbX={23.97} pcbY={-32.14} pcbRotation={0} schX={-15} schY={62} connections={{pin1:"net.LCD_BIAS_FBP",pin2:"net.GND"}}/>,
 <FCC0603B334K500CT key="C2326" name="C2326" layer="bottom" pcbX={30.4} pcbY={-12.55} pcbRotation={90} schX={-12} schY={62} connections={{pin1:"net.LCD_VGH",pin2:"net.GND"}}/>,
 <A_0402WGF3303TCE key="R2317" name="R2317" layer="bottom" pcbX={28.01} pcbY={-33.4} pcbRotation={90} schX={-9} schY={62} connections={{pin1:"net.LCD_AVDD",pin2:"net.LCD_VCOM_SET"}}/>,
 <A_0402WGF1803TCE key="R2318" name="R2318" layer="bottom" pcbX={26.58} pcbY={-33.78} pcbRotation={90} schX={-6} schY={62} connections={{pin1:"net.LCD_VCOM_SET",pin2:"net.GND"}}/>,
 <CL05B102KB5NNNC key="C2327" name="C2327" layer="bottom" pcbX={25.42} pcbY={-34.04} pcbRotation={90} schX={-3} schY={62} connections={{pin1:"net.LCD_VCOM_SET",pin2:"net.GND"}}/>,
 <CL10A105KB8NNNC key="C2328" name="C2328" layer="bottom" pcbX={36.63} pcbY={-31.94} pcbRotation={0} schX={-30} schY={65} connections={{pin1:"net.LCD_VCOM",pin2:"net.GND"}}/>,
];
const old=JSON.parse(readFileSync('dist/carrier-hdmi/circuit.json','utf8'));
const clean=(r:any[])=>r.map(({start_pcb_port_id,end_pcb_port_id,copper_pour_id,is_inside_copper_pour,...q}:any)=>q);
function fixed(traces:any[]){const hs:Record<string,any[]>={complete:[],error:[],progress:[]};return{on(e:string,cb:any){hs[e].push(cb);},start(){for(const cb of hs.complete)cb({type:'complete',traces});},stop(){}};}
const PH:Record<number,[string,string]>={80:['ctrl-3v3-final-escape','ctrl'],124:['system-local-5v','sys'],127:['aon-local-ground-restoration','host']};
// HDMI_DDC_SCL/SDA tails and the PD_SDA middle are re-laid around the DSI1 escapes under their own trace ids
const applied:Record<string,number>={};export const replacementsApplied=()=>applied;
const sub=(t:any)=>{const a=p?.replacements?.find((a:any)=>a.replaces_track===t.pcb_trace_id);if(a)applied[a.replaces_track]=(applied[a.replaces_track]??0)+1;return a?{...t,route:a.route}:t;};
const run=async(paths:any[],prefix:string,input:any)=>{const s=await savedLocalFanout({paths,trace_id_prefix:prefix,net_source_trace_ids:input.connections.map((x:any)=>x.source_trace_id)})(input);let out:any[]=[];s.on('complete',(ev:any)=>{out=ev.traces;});s.start();return out;};
export default()=>{
 if(p&&(createHash('sha256').update(readFileSync('dist/carrier-hdmi/circuit.json')).digest('hex')!==p.replay_baseline_sha256||p.incomplete))throw Error('Incomplete carrier display plan');
 const seen:Record<string,number>={};
 function visit(v:React.ReactNode):React.ReactNode{
  if(!isValidElement(v))return v;const e=v as React.ReactElement<any>,q={...e.props};
  const h=PH[q.phaseIndex];
  if(p&&e.type==='autoroutingphase'&&q.algorithmFn&&p.replacements?.some((r:any)=>r.replaces_track.startsWith(`saved_phase_null_${q.phaseIndex}_`))){
   const f0=q.algorithmFn;q.algorithmFn=async(input:any)=>{const solver=await f0(input);return{on(event:string,cb:any){solver.on(event,event==='complete'?(ev:any)=>cb({...ev,traces:ev.traces.map(sub)}):cb);},start(){solver.start();},stop(){solver.stop();}};};
  }
  if(p&&e.type==='autoroutingphase'&&!q.algorithmFn&&q.phaseIndex!==68&&p.replacements?.some((r:any)=>r.replaces_track.startsWith(`saved_phase_null_${q.phaseIndex}_`))){
   const prefix=`saved_phase_null_${q.phaseIndex}_`;const traces=old.filter((t:any)=>t.type==='pcb_trace'&&t.pcb_trace_id.startsWith(prefix)).map((t:any)=>sub({...t,route:clean(t.route)}));
   if(traces.length!==q.pcbTracePaths?.length)throw Error(`Incomplete replay of phase ${q.phaseIndex}`);
   q.pcbTracePaths=undefined;q.autorouter='fanout';q.algorithmFn=async()=>fixed(traces);
  }
  // phase 68 saved the J120 VCOM tie as pcbTracePaths; LCD_VCOM now also reaches the TPS65150 VCOM buffer, so the
  // tie is replayed through algorithmFn (same copper) and the new VCOM paths ride in the same phase
  if(e.type==='autoroutingphase'&&q.phaseIndex===68&&q.name==='relocated-display-vcom'){
   const prior=old.filter((t:any)=>t.type==='pcb_trace'&&t.pcb_trace_id.startsWith('saved_phase_null_68_')).map((t:any)=>({...t,route:clean(t.route)}));
   if(prior.length!==q.pcbTracePaths?.length)throw Error('Incomplete replay of phase 68');seen.vcom=(seen.vcom??0)+1;
   const grp=p?.groups.vcom;if(grp)q.connections=[...new Set([...q.connections,...grp.connections])];
   q.pcbTracePaths=undefined;q.autorouter='fanout';q.algorithmFn=async(input:any)=>{const more=grp?await run(grp.paths,'display_vcom',input):[];if(grp&&more.length!==grp.paths.length)throw Error('Missing display VCOM traces');return fixed([...prior,...more]);};
  }
  if(p&&e.type==='autoroutingphase'&&q.algorithmFn&&h&&q.name===h[0]){
   const grp=p.groups[h[1]];seen[h[1]]=(seen[h[1]]??0)+1;q.connections=[...new Set([...q.connections,...grp.connections])];
   const f=q.algorithmFn;
   q.algorithmFn=async(input:any)=>{
    const solver=await f(input);const more=await run(grp.paths,'display_'+h[1],input);if(more.length!==grp.paths.length)throw Error('Missing display traces '+h[1]);
    return{on(event:string,cb:any){solver.on(event,event==='complete'?(ev:any)=>cb({...ev,traces:[...ev.traces,...more]}):cb);},start(){solver.start();},stop(){solver.stop();}};
   };
  }
  return cloneElement(e,q,...Children.toArray(q.children).map(visit));
 }
 const out=visit(Base()) as React.ReactElement<any>;
 if(seen.vcom!==1||(p&&(seen.ctrl!==1||seen.sys!==1||seen.host!==1)))throw Error('Expected one ctrl, sys and host phase '+JSON.stringify(seen));
 return cloneElement(out,{},...Children.toArray(out.props.children),...parts(),...JOINS.map(([a,b],i)=><trace key={'display-join-'+i} path={[a,b]}/>));
};
