// Two bounded ground windows and two return stitches; all original rails checked later.
import React,{Children,cloneElement,isValidElement}from'react';import{readFileSync}from'node:fs';import{gunzipSync}from'node:zlib';import{createHash}from'node:crypto';import Base from'./hub-upstream-pair';
const p=JSON.parse(readFileSync('evidence/controller/hub-upstream-pair/ground-repair-plan.json','utf8'));
const outline=([a,b,c,d]:number[])=>[{x:a,y:b},{x:c,y:b},{x:c,y:d},{x:a,y:d}];
export default()=>{
 if(p.status!=='GND_WINDOWS_AND_STITCHES_REQUIRE_NATIVE_AND_ALL_OLD_CHECKS'||p.ground_vias.length!==2||createHash('sha256').update(gunzipSync(readFileSync('evidence/controller/hub-upstream-pair/unrepaired-03b56198dcc3.circuit.json.gz'))).digest('hex')!==p.unrepaired_candidate_sha256)throw Error('Incomplete upstream ground plan');let changed=0;
 function visit(v:React.ReactNode):React.ReactNode{
  if(!isValidElement(v))return v;const e=v as React.ReactElement<any>,q={...e.props};
  if(e.type==='copperpour'&&q.layer==='inner2'&&q.connectsTo==='net.CTRL_3V3'){
   if(q.outline.length!==4)throw Error('Expected rectangular supply-pour piece');const xs=q.outline.map((v:any)=>v.x),ys=q.outline.map((v:any)=>v.y);let pieces=[[Math.min(...xs),Math.min(...ys),Math.max(...xs),Math.max(...ys)]],hit=false;
   for(const[x0,y0,x1,y1]of p.patch_bounds_mm){const g=p.CTRL_cutout_gap_mm;pieces=pieces.flatMap(([a,b,c,d]:number[])=>{
    if(a>=x1+g||c<=x0-g||b>=y1+g||d<=y0-g)return[[a,b,c,d]];hit=true;
    return[[a,b,Math.min(c,x0-g),d],[Math.max(a,x1+g),b,c,d],[a,b,c,Math.min(d,y0-g)],[a,Math.max(b,y1+g),c,d]].filter(([a,b,c,d])=>c>a&&d>b);
   });}
   if(hit){changed++;return pieces.map((b:number[],i:number)=>cloneElement(e,{...q,key:q.name+'_HUB_REF_'+i,name:q.name+'_HUB_REF_'+i,outline:outline(b)}));}
  }
  return cloneElement(e,q,...Children.toArray(q.children).map(visit));
 }
 const b=visit(Base())as React.ReactElement<any>;if(!changed)throw Error('No supply pour intersects the upstream windows');
 return cloneElement(b,{},...Children.toArray(b.props.children),...p.patch_bounds_mm.map((q:number[],i:number)=><copperpour name={'HUB_UPSTREAM_REFERENCE_GND_'+i} layer="inner2" connectsTo="net.GND" outline={outline(q)} clearance="0.2mm" boardEdgeMargin="0.3mm" cutoutMargin="0.3mm" useThermalReliefs={false}/>),...p.ground_vias.map((q:any,i:number)=><via name={'HUB_UPSTREAM_GND_RETURN_'+i} pcbX={q.x} pcbY={q.y} holeDiameter={.3} outerDiameter={.45} fromLayer="top" toLayer="bottom" connectsTo="net.GND" tented/>));
};
