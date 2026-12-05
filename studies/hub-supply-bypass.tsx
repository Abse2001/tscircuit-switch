// Move bypasses while replaying every existing path on each affected net.
import React,{Children,cloneElement,isValidElement}from'react';
import{readFileSync,existsSync}from'node:fs';import{createHash}from'node:crypto';
import Base from'./hub-3v3';
const read=(p:string)=>JSON.parse(readFileSync(p,'utf8'));
const place=read('evidence/power/hub-bypass-placement/placement-plan.json');
const moves=new Map(place.moves.map((m:any)=>[m.name,m]));
const path='evidence/power/hub-bypass-placement/paths.json';
const extra=process.env.HUB_BYPASS_STAGE==='placement'||!existsSync(path)?[]:read(path).clusters;
const raw=readFileSync('dist/hub-3v3/circuit.json');
if(createHash('sha256').update(raw).digest('hex')!==place.baseline_sha256)throw new Error('Unverified fixed-copper baseline');
const rows=JSON.parse(raw.toString());
const sourceNet=(name:string)=>{const n=rows.find((x:any)=>x.type==='source_net'&&x.name===name);if(!n)throw new Error('Missing audited net');return n.source_net_id;};
const supply=read('evidence/power/hub-3v3/paths.json');
const ground=read('evidence/power/hub-3v3/ground-paths.json');
// Public algorithmFn result, with audited original source-trace IDs. Later
// phases can replace a net's prior result, so emit old and new copper together.
const sourceNames=new Map(rows.filter((x:any)=>x.type==='source_component').map((x:any)=>[x.source_component_id,x.name]));
const sourcePort=(source:any[])=>rows.find((x:any)=>x.type==='source_port'&&sourceNames.get(x.source_component_id)===source[0]&&x.pin_number===source[1]).source_port_id;
function localItem(p:any,id:string,net:string){const port=sourcePort(p.source),nid=sourceNet(net);const t=rows.find((x:any)=>x.type==='source_trace'&&x.connected_source_port_ids.includes(port)&&x.connected_source_net_ids.includes(nid));if(!t)throw new Error('Unverified local net binding');return{...p,id,sid:t.source_trace_id};}
function priorItem(id:string){const t=rows.find((x:any)=>x.type==='pcb_trace'&&x.pcb_trace_id===id);if(!t)throw new Error('Missing prior copper '+id);return{id,sid:t.source_trace_id,width_mm:t.route[0].width,route:t.route.map((q:any)=>{const{start_pcb_port_id,end_pcb_port_id,...r}=q;return r;})};}
function fixedNetRouter(items:any[]){
 const handlers:Record<string,Array<(x:any)=>void>>={complete:[],error:[],progress:[]};
 const traces=items.map(p=>({type:'pcb_trace',pcb_trace_id:p.id,source_trace_id:p.sid,connectsTo:[p.sid,...rows.find((x:any)=>x.type==='source_trace'&&x.source_trace_id===p.sid).connected_source_port_ids],route:p.route.flatMap((q:any)=>q.route_type==='via'?[{route_type:'wire',x:q.x,y:q.y,width:p.width_mm??.3,layer:q.from_layer},q,{route_type:'wire',x:q.x,y:q.y,width:p.width_mm??.3,layer:q.to_layer}]:[q])}));
 return{on(event:string,cb:(x:any)=>void){handlers[event].push(cb);},start(){for(const cb of handlers.complete)cb({type:'complete',traces});},stop(){}};
}
export default()=>{
 let moved=0,supplyReplay=0,groundReplay=0;
 function visit(v:React.ReactNode):React.ReactNode{
  if(!isValidElement(v))return v;
  const e=v as React.ReactElement<any>,p={...e.props},m:any=moves.get(p.name);
  if(m&&e.type==='capacitor'){Object.assign(p,{pcbX:m.new_xy[0],pcbY:m.new_xy[1],pcbRotation:m.new_rotation});moved++;}
  if(e.type==='autoroutingphase'&&p.name==='hub-3v3-distribution'){
   supplyReplay++;const local=extra.find((x:any)=>x.net==='HUB_3V3');
   const items=[...supply.paths.map((x:any,i:number)=>priorItem('hub_3v3_'+i)),...(local?.paths??[]).map((x:any,i:number)=>localItem(x,'hub_bypass_supply_'+i,'HUB_3V3'))];
   p.algorithmFn=async()=>fixedNetRouter(items);
  }
  if(e.type==='autoroutingphase'&&p.name==='hub-3v3-ground-restoration'){
   groundReplay++;const local=extra.find((x:any)=>x.net==='GND');
   const items=[...ground.paths.map((x:any,i:number)=>priorItem('hub3v3_ground_'+i)),...(local?.paths??[]).map((x:any,i:number)=>localItem(x,'hub_bypass_ground_'+i,'GND'))];
   p.connections=[...ground.connections,...(local?.connections??[])];
   p.algorithmFn=async()=>fixedNetRouter(items);
  }
  return cloneElement(e,p,...Children.toArray(p.children).map(visit));
 }
 const b=visit(Base())as React.ReactElement<any>;
 if(moved!==7||supplyReplay!==1||groundReplay!==1)throw new Error('Unexpected relocation/replay scope');
 return b;
};
