import {Circuit} from '@tscircuit/core';
import {mkdirSync,writeFileSync,readFileSync} from 'node:fs';
import {convertCircuitJsonToPcbSvg} from 'circuit-to-svg';
import Board from '../studies/contact-rails';
const c=new Circuit();c.schematicDisabled=true;c.add(<Board/>);await c.renderUntilSettled();const rows=c.getCircuitJson();
const plan=JSON.parse(readFileSync('evidence/power/contact-rails/paths.json','utf8'));const expected=359+plan.clusters.filter((x:any)=>!x.pending.length).reduce((s:number,x:any)=>s+x.paths.length,0);
if(rows.filter(x=>x.type==='pcb_trace').length!==expected)throw new Error('Unexpected contact rail route count');
const out='dist/contact-rails';mkdirSync(out,{recursive:true});writeFileSync(out+'/circuit.json',JSON.stringify(rows,null,2));writeFileSync(out+'/pcb.svg',convertCircuitJsonToPcbSvg(rows,{width:1800,height:900}));console.log(JSON.stringify({tracks:expected,vias:rows.filter(x=>x.type==='pcb_via').length,errors:rows.filter(x=>x.type.endsWith('_error')).length}));
