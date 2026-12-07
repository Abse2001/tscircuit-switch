// HDMI_STAGE=parts OUT=dist/carrier-hdmi-parts: the planning baseline (parts and joins, no new copper).
// PREGROUND=1 OUT=dist/carrier-hdmi-preground: the frozen pre-stitch candidate.
import{Circuit}from'@tscircuit/core';import{readFileSync,writeFileSync,mkdirSync}from'node:fs';import{createHash}from'node:crypto';import{convertCircuitJsonToPcbSvg}from'circuit-to-svg';import Board,{replacementsApplied}from'../studies/carrier-hdmi';
const PARTS=process.env.HDMI_STAGE==='parts';
const p=PARTS?{paths:[],sys_paths:[],replacements:[]}:JSON.parse(readFileSync(process.env.HDMI_PLAN??'evidence/routing/carrier-hdmi/routing-plan.json','utf8')),g=PARTS?{paths:[]}:JSON.parse(readFileSync('evidence/routing/carrier-hdmi/ground-plan.json','utf8'));
const vias=(paths:any[])=>paths.reduce((s:number,x:any)=>s+x.route.filter((q:any)=>q.route_type==='via').length,0);
const base=JSON.parse(readFileSync('dist/carrier-refclk/circuit.json','utf8')),baseTracks=base.filter((q:any)=>q.type==='pcb_trace').length,baseVias=base.filter((q:any)=>q.type==='pcb_via').length,baseFindings=base.filter((q:any)=>q.type==='pcb_port_not_connected_error').length;
const newVias=vias(p.paths)+vias(p.sys_paths),repVias=new Set(p.replacements.flatMap((r:any)=>r.route.filter((q:any)=>q.route_type==='via').map((q:any)=>`${q.x},${q.y}`))).size,groundVias=vias(g.paths);
const oldRepVias=base.filter((q:any)=>q.type==='pcb_via'&&p.replacements.some((r:any)=>r.replaces_track===q.pcb_trace_id)).length;
const c=new Circuit();c.schematicDisabled=true;c.add(<Board/>);await c.renderUntilSettled();const j=c.getCircuitJson(),raw=JSON.stringify(j,null,2),sha=createHash('sha256').update(raw).digest('hex');
const hard=j.filter(t=>t.type.endsWith('_error')&&!['pcb_port_not_connected_error','pcb_autorouting_error'].includes(t.type));
const expectTracks=baseTracks+p.paths.length+p.sys_paths.length+g.paths.length,expectVias=baseVias+newVias+repVias-oldRepVias+groundVias;
const applied=replacementsApplied();
const report={status:'CARRIER_HDMI_NATIVE_CANDIDATE_REQUIRES_ALL_INDEPENDENT_CHECKS',stage:PARTS?'parts':'routed',input_sha256:sha,tracks:j.filter(t=>t.type==='pcb_trace').length,vias:j.filter(t=>t.type==='pcb_via').length,expected_tracks:expectTracks,expected_vias:expectVias,new_path_vias:newVias,replacement_vias:repVias,removed_replacement_vias:oldRepVias,new_ground_vias:groundVias,replacements_applied:applied,hard_errors:hard,port_findings:j.filter(t=>t.type==='pcb_port_not_connected_error').length,baseline_port_findings:baseFindings,order_ready:false};
const d=process.env.OUT??'dist/carrier-hdmi';mkdirSync(d,{recursive:true});writeFileSync(d+'/circuit.json',raw);writeFileSync(d+'/native-build.json',JSON.stringify(report,null,2)+'\n');writeFileSync(d+'/pcb.svg',convertCircuitJsonToPcbSvg(j,{width:1800,height:900}).split('\n').map(line=>line.trimEnd()).join('\n')+'\n');console.log(JSON.stringify({...report,hard_errors:hard.length}));
if(hard.length||report.tracks!==expectTracks||report.vias!==expectVias||p.replacements.some((r:any)=>applied[r.replaces_track]!==1)||(!PARTS&&process.env.PREGROUND!=='1'&&report.port_findings>=baseFindings))throw Error('Reject carrier HDMI native candidate');
