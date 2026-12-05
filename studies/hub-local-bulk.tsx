// Two 1uF candidates; source/bypass effectiveness and startup remain unqualified.
import React,{Children,cloneElement,isValidElement}from'react';import{readFileSync,existsSync}from'node:fs';import{createHash}from'node:crypto';import Base from'./hub-supply-bypass';
const read=(f:string)=>JSON.parse(readFileSync(f,'utf8'));const place=read('evidence/power/hub-local-bulk/placement-plan.json');
const raw=readFileSync('dist/hub-supply-bypass/circuit.json');if(createHash('sha256').update(raw).digest('hex')!==place.baseline_sha256)throw new Error('Unverified parent copper');const old=JSON.parse(raw.toString());
const names=new Map(old.filter((x:any)=>x.type==='source_component').map((x:any)=>[x.source_component_id,x.name]));const nets=new Map(old.filter((x:any)=>x.type==='source_net').map((x:any)=>[x.source_net_id,x.name]));
const sourceTraces=new Map(old.filter((x:any)=>x.type==='source_trace').map((x:any)=>[x.source_trace_id,x]));const netOf=(t:any)=>nets.get(t.source_trace_id)??nets.get((sourceTraces.get(t.source_trace_id)as any).connected_source_net_ids[0]);
const f='evidence/power/hub-local-bulk/paths.json';const plans=process.env.HUB_BULK_STAGE==='placement'||!existsSync(f)?[]:read(f).clusters;
function localSourceId(label:any[],net:string){const p=old.find((x:any)=>x.type==='source_port'&&names.get(x.source_component_id)===label[0]&&x.pin_number===label[1]);return old.find((x:any)=>x.type==='source_trace'&&x.connected_source_port_ids.includes(p.source_port_id)&&x.connected_source_net_ids.some((n:string)=>nets.get(n)===net)).source_trace_id;}
function fixed(items:any[]){const handlers:Record<string,any[]>={complete:[],progress:[],error:[]};return{on(e:string,cb:any){handlers[e].push(cb);},start(){for(const cb of handlers.complete)cb({type:'complete',traces:items.map(p=>({type:'pcb_trace',pcb_trace_id:p.id,source_trace_id:p.sid,connectsTo:[p.sid,...(sourceTraces.get(p.sid)as any).connected_source_port_ids],route:p.route.flatMap((q:any)=>q.route_type==='via'?[{route_type:'wire',x:q.x,y:q.y,width:p.width,layer:q.from_layer},q,{route_type:'wire',x:q.x,y:q.y,width:p.width,layer:q.to_layer}]:[q])}))});},stop(){}};}
const prior=(t:any)=>({id:t.pcb_trace_id,sid:t.source_trace_id,width:t.route[0].width,route:t.route.map((q:any)=>{const{start_pcb_port_id,end_pcb_port_id,...r}=q;return r;})});
export default()=>{let template:React.ReactElement<any>|undefined,replayed=0;
 function visit(v:React.ReactNode):React.ReactNode{if(!isValidElement(v))return v;const e=v as React.ReactElement<any>,p={...e.props};if(e.type==='capacitor'&&p.name==='C610')template=e;
  if(e.type==='autoroutingphase'&&['hub-3v3-distribution','hub-3v3-ground-restoration'].includes(p.name)){
   replayed++;const net=p.name==='hub-3v3-distribution'?'HUB_3V3':'GND',local=plans.find((x:any)=>x.net===net);
   const saved=old.filter((t:any)=>t.type==='pcb_trace'&&(net==='HUB_3V3'?netOf(t)===net:/^(hub3v3_ground_|hub_bypass_ground_)/.test(t.pcb_trace_id))).map(prior);
   const newer=(local?.paths??[]).map((q:any,i:number)=>({id:'hub_bulk_'+net+'_'+i,sid:localSourceId(net==='HUB_3V3'?['U10',24]:['U10',65],net),width:q.width_mm,route:q.route}));
   p.connections=[...p.connections,...place.parts.map((x:any)=>`.${x.name} > .pin${net==='HUB_3V3'?1:2}`)];p.algorithmFn=async()=>fixed([...saved,...newer]);
  }return cloneElement(e,p,...Children.toArray(p.children).map(visit));}
 const b=visit(Base())as React.ReactElement<any>;if(!template||replayed!==2)throw new Error('Missing audited template/phase');
 const cap=(m:any)=>{const fp=(template as React.ReactElement<any>).props.footprint;return cloneElement(template as React.ReactElement<any>,{key:m.name,name:m.name,pcbX:m.xy[0],pcbY:m.xy[1],pcbRotation:m.rotation,connections:{pin1:'net.HUB_3V3',pin2:'net.GND'},footprint:cloneElement(fp,{},...Children.toArray(fp.props.children).map((x:any)=>isValidElement(x)&&x.type==='silkscreentext'&&(x.props as any).text==='C610'?cloneElement(x as React.ReactElement<any>,{text:m.name}):x),cloneElement(<courtyardrect pcbX={0} pcbY={0} width={2.8} height={1.5} layer="top"/>,{key:"local-courtyard"}))});};
 return cloneElement(b,{},...Children.toArray(b.props.children),...place.parts.map(cap));};
