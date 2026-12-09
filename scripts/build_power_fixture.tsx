// Footprint fixture for the battery-system placer: every catalogue part once, 25 mm apart; writes pad and courtyard
// geometry relative to the part origin (evidence/power/battery-system/footprints.json).
import{Circuit}from'@tscircuit/core';import{readFileSync,writeFileSync}from'node:fs';
const NL=JSON.parse(readFileSync('evidence/power/battery-system/netlist.json','utf8'));
const keys=Object.keys(NL.lib);const mods:Record<string,any>={};
for(const k of keys)mods[k]=(await import(NL.lib[k].import.replace('../','../')))[NL.lib[k].symbol];
const c=new Circuit();c.schematicDisabled=true;
c.add(<board width={25*keys.length+20} height={40} routingDisabled>{keys.map((k,i)=>{const C=mods[k];return <C key={k} name={'X'+i} pcbX={25*i-12.5*keys.length+12.5} pcbY={0}/>;})}</board>);
await c.renderUntilSettled();const j:any[]=c.getCircuitJson() as any;
const out:Record<string,any>={};
keys.forEach((k,i)=>{const sc=j.find(x=>x.type==='source_component'&&x.name==='X'+i),pc=j.find(x=>x.type==='pcb_component'&&x.source_component_id===sc.source_component_id);
 const ox=25*i-12.5*keys.length+12.5;const sp=Object.fromEntries(j.filter(x=>x.type==='source_port'&&x.source_component_id===sc.source_component_id).map(x=>[x.source_port_id,x.pin_number]));
 const pp=Object.fromEntries(j.filter(x=>x.type==='pcb_port'&&x.pcb_component_id===pc.pcb_component_id).map(x=>[x.pcb_port_id,sp[x.source_port_id]]));
 const pads=j.filter(x=>(x.type==='pcb_smtpad'||x.type==='pcb_plated_hole'||x.type==='pcb_hole')&&(x.pcb_component_id===pc.pcb_component_id)).map(x=>{
  const pin=pp[x.pcb_port_id]??null;
  if(x.shape==='polygon')return{pin,shape:'polygon',points:x.points.map((q:any)=>[+(q.x-ox).toFixed(5),+q.y.toFixed(5)])};
  return{pin,type:x.type,shape:x.shape??x.hole_shape,x:+(x.x-ox).toFixed(5),y:+x.y.toFixed(5),w:x.width??x.outer_diameter??x.hole_diameter??2*x.radius,h:x.height??x.outer_diameter??x.hole_diameter??2*x.radius};});
 const cy=j.filter(x=>x.type.startsWith('pcb_courtyard')&&x.pcb_component_id===pc.pcb_component_id).map(x=>x.outline?x.outline.map((q:any)=>[+(q.x-ox).toFixed(4),+q.y.toFixed(4)]):[[x.center.x-ox-x.width/2,x.center.y-x.height/2],[x.center.x-ox+x.width/2,x.center.y+x.height/2]]);
 out[k]={pads,courtyard:cy,size:[pc.width,pc.height]};});
writeFileSync('evidence/power/battery-system/footprints.json',JSON.stringify(out)+'\n');console.log(Object.entries(out).map(([k,v]:any)=>k+':'+v.pads.length+':'+v.size.map((q:number)=>q.toFixed(1)).join('x')).join(' '));
