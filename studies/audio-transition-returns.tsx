// Additive return stitches only. No signal, part, existing hole or pour moves.
import React,{Children,cloneElement}from'react';import{readFileSync}from'node:fs';import{createHash}from'node:crypto';import Base from'./audio-reference-margin';
const p=JSON.parse(readFileSync('evidence/controller/audio-transition-returns/plan.json','utf8'));
export default()=>{
 if(p.status!=='ADDITIVE_RETURN_PLAN_REQUIRES_NATIVE_GROUND_AND_REFERENCE_CHECKS'||p.ground_vias.length!==4||createHash('sha256').update(readFileSync('dist/audio-reference-margin/circuit.json')).digest('hex')!==p.baseline_sha256)throw Error('Wrong return stitch input');
 const b=Base()as React.ReactElement<any>;
 return cloneElement(b,{},...Children.toArray(b.props.children),...p.ground_vias.map((q:any,i:number)=><via name={'UPSTREAM_NEAR_RETURN_'+i} pcbX={q.x} pcbY={q.y} holeDiameter={.3} outerDiameter={.45} fromLayer="top" toLayer="bottom" connectsTo="net.GND" tented/>));
};
