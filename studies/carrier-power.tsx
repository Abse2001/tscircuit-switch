// Carrier battery system, on top of carrier-display (see evidence/power/battery-system/README.md). Top-side parts in
// the free strip south-west of the module, beside the board's cable notch:
//  - J98 JST PH 2.0 mm 2-pin battery connector (+ SP301/SP302 solder pads), Q300 reverse-polarity N-FET in the battery return
//  - U300 BQ25798 buck-boost charger / power path from USB-C VBUS (5-20 V), 1S, with L300
//  - U301 TPS61288 5.2 V boost with L301, U302 TPS22965 load switch onto SYS_5V (the module's 5 V pins J1.77-87
//    are fed by a second switch U305); both and the boost are enabled by PACK_BUS_EN (power MCU U97.25, pulled up)
//  - U303 TLV75533 always-on 3.3 V (AON_3V3), U304 MAX17048 fuel gauge; charger and gauge on the module's I2C1
// J98 (was a 3.96 mm VH header without a circuit) becomes that PH connector: pin 1 is the battery + node, pin 2 the
// battery - node (to GND through Q300). Parts and nets come from scripts/power_netlist.py
// via evidence/power/battery-system/{netlist,placement}.json; POWER_STAGE=parts builds parts only (planning
// baseline), otherwise the routing plan's paths join the phases that own their nets: SYS_5V -> system-local-5v (124),
// MODULE_5V -> contacts-MODULE_5V (87),
// AON_3V3 -> aon-local-3v3 (126), everything else -> aon-local-ground-restoration (127).
import React,{Children,cloneElement,isValidElement}from'react';import{readFileSync}from'node:fs';import Base from'./carrier-display';import{savedLocalFanout}from'../scripts/saved_local_fanout';
const NL=JSON.parse(readFileSync('evidence/power/battery-system/netlist.json','utf8'));
const PL=JSON.parse(readFileSync('evidence/power/battery-system/placement.json','utf8'));
const PARTS=process.env.POWER_STAGE==='parts';
const p=PARTS?null:JSON.parse(readFileSync(process.env.POWER_PLAN??'evidence/power/battery-system/routing-plan.json','utf8'));
const COMP:Record<string,any>={};
for(const[k,v]of Object.entries(NL.lib) as any)COMP[k]=(await import(v.import))[v.symbol];
const PH:Record<string,string>={'system-local-5v':'sys','aon-local-3v3':'aon','aon-local-ground-restoration':'host','contacts-MODULE_5V':'m5'};
const parts=()=>Object.entries(NL.parts as Record<string,any>).map(([name,v]:[string,any],i)=>{
 const C=COMP[v.key],q=PL.placement[name];if(!C||!q)throw Error('missing part '+name);
 const connections=Object.fromEntries(Object.entries(v.nets).map(([pin,n])=>['pin'+pin,'net.'+n]));
 return <C key={name} name={name} layer="top" pcbX={q.x} pcbY={q.y} pcbRotation={q.rot} schX={-30+3*(i%11)} schY={80+3*Math.floor(i/11)} connections={connections}/>;
});
const run=async(paths:any[],prefix:string,input:any)=>{const s=await savedLocalFanout({paths,trace_id_prefix:prefix,net_source_trace_ids:input.connections.map((x:any)=>x.source_trace_id)})(input);let out:any[]=[];s.on('complete',(ev:any)=>{out=ev.traces;});s.start();return out;};
export default()=>{
 if(p&&p.incomplete)throw Error('Incomplete carrier power plan');
 const seen:Record<string,number>={};
 function visit(v:React.ReactNode):React.ReactNode{
  if(!isValidElement(v))return v;const e=v as React.ReactElement<any>,q={...e.props};
  // J98 becomes the JST PH connector: new footprint, part number and place under the same name and port aliases
  if(e.type==='chip'&&NL.swap[q.name]){
   seen.swap=(seen.swap??0)+1;const sw=NL.swap[q.name],el=COMP[sw.key]({name:q.name}) as React.ReactElement<any>,pl=PL.placement[q.name];
   const labels=Object.fromEntries(Object.entries(el.props.pinLabels).map(([pin,l]:[string,any])=>[pin,[...new Set([...l,...(q.pinLabels?.[pin]??[])])]]));
   return cloneElement(el,{layer:'top',pcbX:pl.x,pcbY:pl.y,pcbRotation:pl.rot,pinLabels:labels,schX:q.schX,schY:q.schY});
  }
  // J98 pin 2 moves onto GND: its trace is re-pointed and the old net keeps its place in the net order without pins
  if(e.type==='trace'&&NL.repoint[q.path?.[0]]){seen.repoint=(seen.repoint??0)+1;q.path=[q.path[0],'net.'+NL.repoint[q.path[0]]];}
  if(e.type==='net'&&q.connectsTo?.some((c:string)=>NL.repoint[c])){seen.rnet=(seen.rnet??0)+1;q.connectsTo=q.connectsTo.filter((c:string)=>!NL.repoint[c]);}
  const h=PH[q.name];
  if(e.type==='autoroutingphase'&&q.algorithmFn&&h){
   const grp=p?.groups[h];seen[h]=(seen[h]??0)+1;if(grp?.connections.length){q.connections=[...new Set([...q.connections,...grp.connections])];
    const f=q.algorithmFn;
    q.algorithmFn=async(input:any)=>{
     const solver=await f(input);const more=await run(grp.paths,'power_'+h,input);if(more.length!==grp.paths.length)throw Error('Missing power traces '+h);
     return{on(event:string,cb:any){solver.on(event,event==='complete'?(ev:any)=>cb({...ev,traces:[...ev.traces,...more]}):cb);},start(){solver.start();},stop(){solver.stop();}};
    };}
  }
  return cloneElement(e,q,...Children.toArray(q.children).map(visit));
 }
 const out=visit(Base()) as React.ReactElement<any>;
 const nr=Object.keys(NL.repoint).length;if(seen.swap!==Object.keys(NL.swap).length||(seen.repoint??0)!==nr||(seen.rnet??0)!==nr||seen.m5!==1||seen.sys!==1||seen.aon!==1||seen.host!==1)throw Error('Unexpected carrier power scope '+JSON.stringify(seen));
 return cloneElement(out,{},...Children.toArray(out.props.children),...parts());
};
