import {Circuit} from '@tscircuit/core';
import {writeFileSync,mkdirSync} from 'node:fs';
import {convertCircuitJsonToPcbSvg} from 'circuit-to-svg';
import Board from '../studies/control-relocated-ground-repair';
const out='dist/control-relocated-ground-repair';mkdirSync(out,{recursive:true});const c=new Circuit();c.schematicDisabled=true;
c.on('autorouting:error',(e:any)=>console.log('Routing error',e.error?.message));
c.add(<Board/>);await c.renderUntilSettled();const j=c.getCircuitJson();
writeFileSync(out+'/circuit.json',JSON.stringify(j,null,2));writeFileSync(out+'/pcb.svg',convertCircuitJsonToPcbSvg(j,{width:1800,height:900}));
console.log(JSON.stringify({traces:j.filter(x=>x.type==='pcb_trace').length,vias:j.filter(x=>x.type==='pcb_via').length,pours:j.filter(x=>x.type==='pcb_copper_pour').length,errors:j.filter(x=>x.type.endsWith('_error')).length}));
