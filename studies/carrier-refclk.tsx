// Carrier fixes after the RK3566 module compatibility check, part 1, on top of hub-usb-ports.
// Netlist change: J30 REFCLK pins 55/53 join the module's PCIE_REFCLK_P/N (J2 pins 110/112) and the module's USB OTG
// ID (J2 pin 101, USB_HOST_ID) joins GND (the carrier uses that port as host into the hub). NVME_PEDET stays NC.
// The refclk pair is routed as a 0.15/0.15 mm coupled pair; see the routing plan. New paths ride on the existing last
// phase (127), as in the previous studies.
import React,{Children,cloneElement,isValidElement}from'react';import{readFileSync}from'node:fs';import{createHash}from'node:crypto';import Base from'./hub-usb-ports';import{savedLocalFanout}from'../scripts/saved_local_fanout';
const p=JSON.parse(readFileSync('evidence/routing/carrier-refclk/routing-plan.json','utf8')),g=JSON.parse(readFileSync('evidence/routing/carrier-refclk/ground-plan.json','utf8'));
const raw=readFileSync('dist/hub-usb-ports/circuit.json');
// Joins are appended as new source traces at the end of the board, so every existing source id (which the replayed
// saved copper refers to) is unchanged: removing or moving the old net declarations renumbers them.
export const JOINS:[string,string][]=[['.J30 > .imported_pcb_port_94','net.PCIE_REFCLK_P'],['.J30 > .imported_pcb_port_92','net.PCIE_REFCLK_N'],['.J2 > .imported_pcb_port_844','net.GND']];
const run=async(plan:any,prefix:string,input:any)=>{const s=await savedLocalFanout({...plan,trace_id_prefix:prefix,net_source_trace_ids:input.connections.map((x:any)=>x.source_trace_id)})(input);let out:any[]=[];s.on('complete',(ev:any)=>{out=ev.traces;});s.start();return out;};
let renamed=0;export const netRenames=()=>renamed;
export default()=>{
 if(createHash('sha256').update(raw).digest('hex')!==p.baseline_sha256||p.incomplete)throw Error('Incomplete carrier refclk plan');
 if(g.incomplete)throw Error('Incomplete carrier refclk ground repair');
 const base=Base();let host=0;
 function visit(v:React.ReactNode):React.ReactNode{
  if(!isValidElement(v))return v;const e=v as React.ReactElement<any>,q={...e.props};
  if(e.type==='autoroutingphase'&&q.algorithmFn&&q.name==='aon-local-ground-restoration'&&q.phaseIndex===127){
   host++;const f=q.algorithmFn;q.connections=[...new Set([...q.connections,...p.connections,...g.connections])];
   q.algorithmFn=async(input:any)=>{
    const solver=await f(input);let more=await run(p,'refclk',input);if(more.length!==p.paths.length)throw Error('Missing refclk traces');
    if(g.paths.length){const gr=await run(g,'refclk_ground',input);if(gr.length!==g.paths.length)throw Error('Missing refclk ground');more=[...more,...gr];}
    return{on(event:string,cb:any){solver.on(event,event==='complete'?(ev:any)=>cb({...ev,traces:[...ev.traces,...more]}):cb);},start(){solver.start();},stop(){solver.stop();}};
   };
  }
  return cloneElement(e,q,...Children.toArray(q.children).map(visit));
 }
 const out=visit(base) as React.ReactElement<any>;if(host!==1)throw Error('Expected one host phase');renamed=JOINS.length;
 return cloneElement(out,{},...Children.toArray(out.props.children),...JOINS.map(([a,b],i)=><trace key={'carrier-join-'+i} path={[a,b]}/>));
};
