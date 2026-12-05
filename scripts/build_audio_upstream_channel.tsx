import{Circuit}from'@tscircuit/core';import{mkdirSync,writeFileSync}from'node:fs';import{createHash}from'node:crypto';import{gzipSync}from'node:zlib';import{convertCircuitJsonToPcbSvg}from'circuit-to-svg';
import Board from'../studies/audio-upstream-channel';
const c=new Circuit();c.schematicDisabled=true;c.add(<Board/>);await c.renderUntilSettled();
const j=c.getCircuitJson(),raw=JSON.stringify(j,null,2),sha=createHash('sha256').update(raw).digest('hex');
const hard=j.filter(x=>x.type.endsWith('_error')&&!['pcb_port_not_connected_error','pcb_autorouting_error'].includes(x.type));
const tracks=j.filter(x=>x.type==='pcb_trace').length,vias=j.filter(x=>x.type==='pcb_via').length;
const report={input_sha256:sha,tracks,vias,hard_errors:hard,port_findings:j.filter(x=>x.type==='pcb_port_not_connected_error').length,reference_impedance_complete_port3_and_hardware_accepted:false};
const withPullup=process.env.CHANNEL_PULLUP==='1';
if(hard.length||tracks!==(withPullup?544:543)||vias!==555){const d='evidence/controller/audio-upstream-channel';mkdirSync(d,{recursive:true});writeFileSync(d+'/rejected-'+sha.slice(0,12)+'.circuit.json.gz',gzipSync(raw));writeFileSync(d+'/rejected-'+sha.slice(0,12)+'.json',JSON.stringify(report,null,2)+'\n');throw Error('Reject native channel '+JSON.stringify(report));}
const d=withPullup?'dist/audio-upstream-pullup':'dist/audio-upstream-channel';mkdirSync(d,{recursive:true});writeFileSync(d+'/circuit.json',raw);writeFileSync(d+'/pcb.svg',convertCircuitJsonToPcbSvg(j,{width:1800,height:900}));writeFileSync(d+'/native-build.json',JSON.stringify(report,null,2)+'\n');console.log(JSON.stringify(report));
