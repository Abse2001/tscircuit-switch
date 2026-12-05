import React,{Children,cloneElement,isValidElement}from'react';
import{readFileSync}from'node:fs';
import{createHash}from'node:crypto';
import Base from'./aon-local-supplies';
import{savedLocalFanout}from'../scripts/saved_local_fanout';
const cfg=JSON.parse(readFileSync('evidence/controller/audio-usb/pair-plan.json','utf8'));
const p=cfg.candidate;
export default()=>{
 if(createHash('sha256').update(readFileSync('dist/aon-local-supplies/circuit.json')).digest('hex')!==cfg.baseline_sha256||!p||p.paths.length!==2||p.ground_vias.length!==2)throw Error('Incomplete audio pair plan');
 const[x0,y0,x1,y1]=p.proposed_GND_patch_bounds_mm,gap=p.CTRL_pour_cutout_gap_mm;
 const outline=([a,b,c,d]:number[])=>[{x:a,y:b},{x:c,y:b},{x:c,y:d},{x:a,y:d}];let split=0;
 function visit(v:React.ReactNode):React.ReactNode{
  if(!isValidElement(v))return v;const e=v as React.ReactElement<any>,q={...e.props};
  if(e.type==='copperpour'&&q.layer==='inner2'&&q.connectsTo==='net.CTRL_3V3'){
   const xs=q.outline.map((v:any)=>v.x),ys=q.outline.map((v:any)=>v.y);
   const a=Math.min(...xs),b=Math.min(...ys),c=Math.max(...xs),d=Math.max(...ys);
   if(a<x1+gap&&c>x0-gap&&b<y1+gap&&d>y0-gap){
    if(q.outline.length!==4)throw Error('Expected rectangular CTRL pour');split++;
    // Overlapping strips preserve continuous power copper outside the cutout,
    // including the native pour's margin along each source-outline boundary.
    const boxes=[[a,b,Math.min(c,x0-gap),d],[Math.max(a,x1+gap),b,c,d],
      [a,b,c,Math.min(d,y0-gap)],[a,Math.max(b,y1+gap),c,d]].filter(([a,b,c,d])=>c>a&&d>b);
    return boxes.map((r:number[],i:number)=>cloneElement(e,{...q,key:q.name+'-audio-'+i,name:q.name+'_AUDIO_'+i,outline:outline(r)}));
   }
  }
  return cloneElement(e,q,...Children.toArray(q.children).map(visit));
 }
 const b=visit(Base())as React.ReactElement<any>;if(split!==2)throw Error('Expected two overlapping CTRL pours at audio pair');
 const phases=p.paths.map((path:any,i:number)=>{
  const connections=[path.source,path.destination].map(([r,k]:any)=>`.${r} > .pin${k}`);
  const plan={net:path.net,paths:[path],connections,trace_id_prefix:'audio_pair_'+path.net};
  return <autoroutingphase name={'audio-pair-'+path.net} phaseIndex={128+i} autorouter="fanout" connections={connections}
   algorithmFn={async(input:any)=>savedLocalFanout({...plan,net_source_trace_ids:input.connections.map((x:any)=>x.source_trace_id)})(input)}/>;
 });
 return cloneElement(b,{},...Children.toArray(b.props.children),
  <copperpour name="AUDIO_USB_INNER2_GND_REFERENCE" connectsTo="net.GND" layer="inner2"
   outline={outline([x0,y0,x1,y1])} clearance="0.2mm" boardEdgeMargin="0.3mm" cutoutMargin="0.3mm" useThermalReliefs={false}/>,
  ...p.ground_vias.map((v:any,i:number)=><via name={'AUDIO_USB_REF_'+i} pcbX={v.x} pcbY={v.y}
   holeDiameter={.3} outerDiameter={.45} fromLayer="top" toLayer="bottom" connectsTo="net.GND" tented/>),...phases);
};
