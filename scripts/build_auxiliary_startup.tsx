import {Circuit} from '@tscircuit/core';
import {writeFileSync,mkdirSync,readFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
import {convertCircuitJsonToPcbSvg,convertCircuitJsonToSchematicSvg} from 'circuit-to-svg';
import Board from '../studies/auxiliary-startup';
const dir='dist/auxiliary-startup';mkdirSync(dir,{recursive:true});
for(const mode of ['schematic','pcb'] as const){
 const c=new Circuit();if(mode==='schematic')c.pcbDisabled=true;else c.schematicDisabled=true;
 c.add(<Board/>);await c.renderUntilSettled();const j=c.getCircuitJson();
 writeFileSync(`${dir}/${mode}.circuit.json`,JSON.stringify(j,null,2));
 writeFileSync(`${dir}/${mode}.svg`,mode==='pcb'?convertCircuitJsonToPcbSvg(j,{width:1200,height:800}):convertCircuitJsonToSchematicSvg(j,{width:2200,height:900,schematicSheetId:"schematic_sheet_0"}));
 console.log(JSON.stringify({mode,components:j.filter(x=>x.type==='source_component').length,errors:j.filter(x=>x.type.endsWith('_error')).length}));
}
writeFileSync(`${dir}/provenance.json`,JSON.stringify({status:'DEVELOPMENT ONLY; NOT CONNECTED TO CARRIER',source_sha256:createHash('sha256').update(readFileSync('studies/auxiliary-startup.tsx')).digest('hex'),hardware_accepted:false},null,2));
