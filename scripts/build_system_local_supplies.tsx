import {Circuit} from '@tscircuit/core';
import {mkdirSync,writeFileSync} from 'node:fs';
import {gzipSync} from 'node:zlib';
import {createHash} from 'node:crypto';
import {convertCircuitJsonToPcbSvg} from 'circuit-to-svg';
import Board from '../studies/system-local-supplies';
const c=new Circuit();c.schematicDisabled=true;c.add(<Board/>);await c.renderUntilSettled();
const j=c.getCircuitJson(),raw=JSON.stringify(j,null,2),sha=createHash('sha256').update(raw).digest('hex');
const hard=j.filter(x=>x.type.endsWith('_error')&&!['pcb_port_not_connected_error','pcb_autorouting_error'].includes(x.type));
const tracks=j.filter(x=>x.type==='pcb_trace').length,vias=j.filter(x=>x.type==='pcb_via').length;
const report={input_sha256:sha,tracks,vias,hard_errors:hard,port_findings:j.filter(x=>x.type==='pcb_port_not_connected_error').length,hardware_accepted:false};
if(hard.length||tracks!==516||vias!==530){
 const d='evidence/power/system-local-supplies';mkdirSync(d,{recursive:true});
 writeFileSync(d+'/rejected-'+sha.slice(0,12)+'.circuit.json.gz',gzipSync(raw));
 writeFileSync(d+'/rejected-'+sha.slice(0,12)+'.json',JSON.stringify(report,null,2));
 throw Error('Rejected native supply candidate '+JSON.stringify(report));
}
const d='dist/system-local-supplies';mkdirSync(d,{recursive:true});
writeFileSync(d+'/circuit.json',raw);
writeFileSync(d+'/pcb.svg',convertCircuitJsonToPcbSvg(j,{width:1800,height:900}));
writeFileSync(d+'/native-build.json',JSON.stringify(report,null,2)+'\n');
console.log(JSON.stringify(report));
