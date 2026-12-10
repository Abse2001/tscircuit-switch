// POWER_STAGE=parts OUT=dist/carrier-power-parts: the planning baseline (battery-system parts, no new copper).
import{Circuit}from'@tscircuit/core';import{readFileSync,writeFileSync,mkdirSync}from'node:fs';import{createHash}from'node:crypto';import{convertCircuitJsonToPcbSvg}from'circuit-to-svg';import Board from'../studies/carrier-power';
const PARTS=process.env.POWER_STAGE==='parts';
const p=PARTS?{groups:{}}:JSON.parse(readFileSync(process.env.POWER_PLAN??'evidence/power/battery-system/routing-plan.json','utf8'));
const all=Object.values(p.groups).flatMap((g:any)=>g.paths);
// twins share some via positions with the path they double; core keeps one via per position
const newVias=new Set(all.flatMap((x:any)=>x.route.filter((q:any)=>q.route_type==='via').map((q:any)=>`${q.x.toFixed(4)},${q.y.toFixed(4)}`))).size;
const base=JSON.parse(readFileSync('dist/carrier-display/circuit.json','utf8')),baseTracks=base.filter((q:any)=>q.type==='pcb_trace').length,baseVias=base.filter((q:any)=>q.type==='pcb_via').length,baseFindings=base.filter((q:any)=>q.type==='pcb_port_not_connected_error').length;
const c=new Circuit();c.schematicDisabled=true;c.add(<Board/>);await c.renderUntilSettled();const j=c.getCircuitJson(),raw=JSON.stringify(j,null,2),sha=createHash('sha256').update(raw).digest('hex');
const errs=j.filter(t=>t.type.endsWith('_error')&&!['pcb_port_not_connected_error','pcb_autorouting_error'].includes(t.type));
const REMOVED=0;
const expectTracks=baseTracks-REMOVED+all.length,expectVias=baseVias+newVias;
const report={status:'CARRIER_POWER_NATIVE_CANDIDATE_REQUIRES_ALL_INDEPENDENT_CHECKS',stage:PARTS?'parts':'routed',input_sha256:sha,tracks:j.filter(t=>t.type==='pcb_trace').length,vias:j.filter(t=>t.type==='pcb_via').length,expected_tracks:expectTracks,expected_vias:expectVias,new_path_vias:newVias,hard_errors:errs,port_findings:j.filter(t=>t.type==='pcb_port_not_connected_error').length,baseline_port_findings:baseFindings,order_ready:false};
const d=process.env.OUT??'dist/carrier-power';mkdirSync(d,{recursive:true});writeFileSync(d+'/circuit.json',raw);writeFileSync(d+'/native-build.json',JSON.stringify(report,null,2)+'\n');writeFileSync(d+'/pcb.svg',convertCircuitJsonToPcbSvg(j,{width:1800,height:900}).split('\n').map(line=>line.trimEnd()).join('\n')+'\n');console.log(JSON.stringify({...report,hard_errors:errs.length}));
if(errs.length)console.log(JSON.stringify(errs.slice(0,12).map((e:any)=>[e.type,e.message])));
if(!PARTS&&(errs.length||report.tracks!==expectTracks||report.vias!==expectVias))throw Error('Reject carrier power native candidate');
