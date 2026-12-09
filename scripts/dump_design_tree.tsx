// Records the routed design (studies/carrier-power.tsx; DESIGN=<study> for another layer) as plain data for the TSX export (scripts/export_board_tsx.py):
// the resolved tscircuit element tree in order (board, parts, nets, traces, routing phases, pours, vias), and for every
// routing phase that routes through an algorithmFn (the custom planners), the traces that function handed to tscircuit
// in this build. The build is a normal tscircuit render: its circuit JSON must be the checked build's, byte for byte,
// which proves the recorder changes nothing.
//   GROUND_REPAIR=1 CHANNEL_PULLUP=1 npx tsx scripts/dump_design_tree.tsx   ->  dist/carrier-power/design-tree.json
import React,{isValidElement,Children,cloneElement}from'react';import{Circuit}from'@tscircuit/core';import{readFileSync,writeFileSync}from'node:fs';import{createHash}from'node:crypto';
const DESIGN=process.env.DESIGN??'carrier-power';const Design=(await import(`../studies/${DESIGN}`)).default;
const recorded:any[]=[];
// functions the tree may carry: a phase's algorithmFn (recorded), nothing else
function wrap(v:any):any{
 if(!isValidElement(v))return v;const e=v as any;
 if(typeof e.type==='function')return wrap(e.type(e.props));
 const kids=Children.toArray(e.props.children).map(wrap);
 if(e.type==='autoroutingphase'&&e.props.algorithmFn){
  const f=e.props.algorithmFn,slot={name:e.props.name,phaseIndex:e.props.phaseIndex,traces:null as any};recorded.push(slot);
  const algorithmFn=async(input:any)=>{const s=await f(input);return{on(ev:string,cb:any){s.on(ev,ev==='complete'?(x:any)=>{if(slot.traces)throw Error('phase ran twice: '+slot.name);slot.traces=structuredClone(x.traces);cb(x);}:cb);},start(){s.start();},stop(){s.stop();}};};
  return cloneElement(e,{algorithmFn,'data-record':recorded.length-1} as any,...kids);
 }
 return cloneElement(e,{},...kids);
}
const tree=wrap(Design());
const c=new Circuit();c.schematicDisabled=true;c.add(tree);await c.renderUntilSettled();
const raw=JSON.stringify(c.getCircuitJson(),null,2),sha=createHash('sha256').update(raw).digest('hex');
const want=createHash('sha256').update(readFileSync(`dist/${DESIGN}/circuit.json`)).digest('hex');
if(sha!==want)throw Error(`recorded build ${sha} is not the checked build ${want}`);
const missing=recorded.filter(r=>!r.traces).map(r=>r.name);if(missing.length)throw Error('phases that never completed: '+missing.join(', '));
// encode: {t,p,c}; an element inside a prop is {$el:node}; a recorded algorithmFn is {$replay:index}
function enc(v:any):any{
 if(isValidElement(v)&&typeof(v as any).type==='function')return enc((v as any).type((v as any).props));   // a component inside a prop (footprints)
 if(isValidElement(v)){const e=v as any;const{children,...props}=e.props;const p:any={};
  for(const[k,x]of Object.entries(props)){if(k==='data-record')continue;if(k==='algorithmFn'){p[k]={$replay:(props as any)['data-record']};continue;}p[k]=val(x,`${String(e.type)}.${k}`);}
  if(typeof e.type!=='string'&&e.type!==React.Fragment)throw Error('unresolved component');
  return{t:e.type===React.Fragment?'fragment':e.type,p,c:Children.toArray(children).map(enc)};}
 if(typeof v==='string'||typeof v==='number')return{t:'#text',p:{value:v},c:[]};
 throw Error('unexpected child '+typeof v);
}
function val(x:any,where:string):any{
 if(isValidElement(x))return{$el:enc(x)};
 if(typeof x==='function')throw Error('function prop '+where);
 if(Array.isArray(x))return x.map(q=>val(q,where));
 if(x&&typeof x==='object')return Object.fromEntries(Object.entries(x).map(([k,q])=>[k,val(q,where)]));
 return x;
}
const out={circuit_sha256:sha,tree:enc(tree),replays:recorded};
writeFileSync(process.argv[2]??`dist/${DESIGN}/design-tree.json`,JSON.stringify(out)+'\n');
console.log(JSON.stringify({circuit_sha256:sha,phases_recorded:recorded.length,recorded_traces:recorded.reduce((n,r)=>n+r.traces.length,0)}));
