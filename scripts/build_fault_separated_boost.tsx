import {Circuit} from '@tscircuit/core';
import {Resvg} from '@resvg/resvg-js';
import {writeFileSync,mkdirSync,readFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
import {convertCircuitJsonToPcbSvg,convertCircuitJsonToSchematicSvg} from 'circuit-to-svg';
import Board from '../studies/fault-separated-boost';
const dir='dist/fault-separated-boost';mkdirSync(dir,{recursive:true});
for(const mode of ['schematic','pcb'] as const){
 const c=new Circuit();if(mode==='schematic')c.pcbDisabled=true;else c.schematicDisabled=true;
 c.add(<Board/>);await c.renderUntilSettled();const j=c.getCircuitJson();
 if(j.filter(x=>x.type==='source_component').length!==23||j.some(x=>x.type.endsWith('_error')))throw new Error('Unexpected boost fixture components or native errors');
 writeFileSync(`${dir}/${mode}.circuit.json`,JSON.stringify(j,null,2));
 const svgRaw=mode==='pcb'?convertCircuitJsonToPcbSvg(j,{width:1200,height:800}):convertCircuitJsonToSchematicSvg(j,{width:3200,height:2200,schematicSheetId:'schematic_sheet_0'});
 const svg=svgRaw.split('\n').map(line=>line.trimEnd()).join('\n');
 writeFileSync(`${dir}/${mode}.svg`,svg);
 writeFileSync(`${dir}/${mode}.png`,new Resvg(svg).render().asPng());
 console.log(JSON.stringify({mode,components:j.filter(x=>x.type==='source_component').length,errors:j.filter(x=>x.type.endsWith('_error')).length}));
}
writeFileSync(`${dir}/provenance.json`,JSON.stringify({status:'DEVELOPMENT ONLY; NOT CONNECTED TO CARRIER',source_sha256:createHash('sha256').update(readFileSync('studies/fault-separated-boost.tsx')).digest('hex'),hardware_accepted:false},null,2));
