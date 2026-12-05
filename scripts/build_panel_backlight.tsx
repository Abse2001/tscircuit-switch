import {Circuit} from '@tscircuit/core';
import {mkdirSync,writeFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
import {convertCircuitJsonToPcbSvg,convertCircuitJsonToSchematicSvg} from 'circuit-to-svg';
import Board from '../studies/panel-backlight';
const c=new Circuit();c.add(<Board/>);await c.renderUntilSettled();
const j=c.getCircuitJson(),errors=j.filter(x=>x.type.endsWith('_error'));
if(errors.length)throw Error(JSON.stringify(errors));
const d='dist/panel-backlight';mkdirSync(d,{recursive:true});
const raw=JSON.stringify(j,null,2);writeFileSync(d+'/circuit.json',raw);
const clean=(s:string)=>s.split('\n').map(x=>x.trimEnd()).join('\n');
writeFileSync(d+'/pcb.svg',clean(convertCircuitJsonToPcbSvg(j,{width:1100,height:900})));
writeFileSync(d+'/schematic.svg',clean(convertCircuitJsonToSchematicSvg(j,{width:1300,height:900})));
console.log(JSON.stringify({parts:j.filter(x=>x.type==='source_component').length,
 tracks:j.filter(x=>x.type==='pcb_trace').length,vias:j.filter(x=>x.type==='pcb_via').length,
 native_errors:errors.length,sha256:createHash('sha256').update(raw).digest('hex'),
 carrier_applied:false,hardware_accepted:false}));
