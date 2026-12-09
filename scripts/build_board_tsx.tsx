// Builds the generated tscircuit project (board/index.tsx, see scripts/export_board_tsx.py) to dist/board/: circuit
// JSON, PCB SVG and one schematic SVG per sheet, and a summary of every error and warning type.
import{Circuit}from'@tscircuit/core';import{writeFileSync,mkdirSync}from'node:fs';import{createHash}from'node:crypto';
import{convertCircuitJsonToPcbSvg,convertCircuitJsonToSchematicSvg}from'circuit-to-svg';import Board from'../board/index';
const t0=Date.now();const c=new Circuit();if(process.env.NO_SCH==='1')c.schematicDisabled=true;if(process.env.NO_PCB==='1')(c as any).pcbDisabled=true;   // NO_PCB: schematic iterations only
c.add(<Board/>);await c.renderUntilSettled();
const j=c.getCircuitJson() as any[],raw=JSON.stringify(j,null,2),d=process.env.OUT??'dist/board';mkdirSync(d+'/schematic',{recursive:true});
writeFileSync(d+'/circuit.json',raw);writeFileSync(d+'/pcb.svg',convertCircuitJsonToPcbSvg(j as any,{width:1800,height:900}));
for(const s of j.filter(x=>x.type==='schematic_sheet'))try{writeFileSync(`${d}/schematic/${s.name}.svg`,convertCircuitJsonToSchematicSvg(j as any,{schematicSheetId:s.schematic_sheet_id} as any));}catch(e){console.log('sheet svg',s.name,String(e).slice(0,200));}
const count:Record<string,number>={};for(const x of j)if(/_error$|_warning$/.test(x.type))count[x.type]=(count[x.type]??0)+1;
const summary={sha256:createHash('sha256').update(raw).digest('hex'),seconds:Math.round((Date.now()-t0)/1000),counts:Object.fromEntries(['source_component','pcb_trace','pcb_via','pcb_copper_pour','schematic_component','schematic_trace','schematic_net_label','schematic_sheet'].map(k=>[k,j.filter(x=>x.type===k).length])),findings:count};
writeFileSync(d+'/build.json',JSON.stringify(summary,null,1)+'\n');console.log(JSON.stringify(summary));
