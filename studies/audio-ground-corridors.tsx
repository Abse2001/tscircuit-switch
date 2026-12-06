// Bounded GND corridors and return stitches; actual native reference checks required.
import React,{Children,cloneElement,isValidElement}from'react';import{readFileSync}from'node:fs';import{createHash}from'node:crypto';import Base from'./audio-reference-crossings';
const p=JSON.parse(readFileSync('evidence/controller/audio-ground-corridors/'+((process.env.GROUND_STAGE==='four'?'four-':'')+(process.env.GROUND_REPAIR==='1'?'repaired-plan.json':'plan.json')),'utf8'));
const baselineDir=p.baseline_native_directory??'dist/audio-reference-crossings-four';
const outline=([a,b,c,d]:number[])=>[{x:a,y:b},{x:c,y:b},{x:c,y:d},{x:a,y:d}];
export default()=>{
 if(p.status!=='GND_CORRIDOR_PLAN_REQUIRES_NATIVE_CTRL_GND_AND_REFERENCE_PROOF'||p.ground_vias.length!==5||p.power_paths.length<1||createHash('sha256').update(readFileSync(baselineDir+'/circuit.json')).digest('hex')!==p.baseline_sha256)throw Error('Incomplete verified ground-corridor input');
 if(baselineDir.endsWith('-four')&&process.env.REF_CROSSING_STAGE!=='4')throw Error('Select frozen four-crossing predecessor');
 let pours=0,feeds=0;
 function visit(v:React.ReactNode):React.ReactNode{
  if(!isValidElement(v))return v;const e=v as React.ReactElement<any>,q={...e.props};
  if(e.type==='copperpour'&&q.layer==='inner2'&&q.connectsTo==='net.CTRL_3V3'){
   if(q.outline.length!==4)throw Error('Expected rectangular control pour');const xs=q.outline.map((p:any)=>p.x),ys=q.outline.map((p:any)=>p.y);let pieces=[[Math.min(...xs),Math.min(...ys),Math.max(...xs),Math.max(...ys)]];let changed=false;
   for(const[x0,y0,x1,y1]of p.patch_bounds_mm){const g=p.CTRL_cutout_gap_mm;pieces=pieces.flatMap(([a,b,c,d])=>{
    if(a>=x1+g||c<=x0-g||b>=y1+g||d<=y0-g)return[[a,b,c,d]];changed=true;
    // Overlap strips so native outline margins cannot create artificial slits.
    return[[a,b,Math.min(c,x0-g),d],[Math.max(a,x1+g),b,c,d],[a,b,c,Math.min(d,y0-g)],[a,Math.max(b,y1+g),c,d]].filter(([a,b,c,d])=>c>a&&d>b);
   });}
   if(changed){pours++;return pieces.map((b:number[],i:number)=>cloneElement(e,{...q,key:q.name+'_UP_REF_'+i,name:q.name+'_UP_REF_'+i,outline:outline(b)}));}
  }
  if(e.type==='autoroutingphase'&&q.algorithmFn){
   const f=q.algorithmFn;feeds++;
   q.algorithmFn=async(input:any)=>{const solver=await f(input);return{on(event:string,cb:any){solver.on(event,event==='complete'?(ev:any)=>{
    const additions=p.power_paths.flatMap((a:any,i:number)=>{
     if(!ev.traces.some((t:any)=>t.pcb_trace_id===a.source_parent_track))return[];
     const route=a.route.flatMap((v:any)=>v.route_type==='via'?[{route_type:'wire',x:v.x,y:v.y,layer:v.from_layer,width:a.width_mm},v,{route_type:'wire',x:v.x,y:v.y,layer:v.to_layer,width:a.width_mm}]:[v]);
     return[{type:'pcb_trace',pcb_trace_id:'upstream_ref_CTRL_feed_'+i,source_trace_id:a.source_trace_id,connectsTo:a.connectsTo,route}];
    });
    cb(additions.length?{...ev,traces:[...ev.traces,...additions]}:ev);
   }:cb);},start(){solver.start();},stop(){solver.stop();}};};
  }

  return cloneElement(e,q,...Children.toArray(q.children).map(visit));
 }
 const b=visit(Base())as React.ReactElement<any>;if(pours!==5||feeds<1)throw Error('Unexpected pour/feed scope '+pours+'/'+feeds);
 return cloneElement(b,{},...Children.toArray(b.props.children),
  ...p.patch_bounds_mm.map((q:number[],i:number)=><copperpour name={'UPSTREAM_USB_GND_'+i} layer="inner2" connectsTo="net.GND" outline={outline(q)} clearance="0.2mm" boardEdgeMargin="0.3mm" cutoutMargin="0.3mm" useThermalReliefs={false}/>),
  ...p.ground_vias.map((q:any,i:number)=><via name={'UPSTREAM_GND_REF_'+i} pcbX={q.x} pcbY={q.y} holeDiameter={.3} outerDiameter={.45} fromLayer="top" toLayer="bottom" connectsTo="net.GND" tented/>));
};
