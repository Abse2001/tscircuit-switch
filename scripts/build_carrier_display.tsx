// DISPLAY_STAGE=parts OUT=dist/carrier-display-parts: the planning baseline (parts and the LCD_DVDD join, no new copper).
import{Circuit}from'@tscircuit/core';import{readFileSync,writeFileSync,mkdirSync}from'node:fs';import{createHash}from'node:crypto';import{convertCircuitJsonToPcbSvg}from'circuit-to-svg';import Board,{replacementsApplied}from'../studies/carrier-display';
const PARTS=process.env.DISPLAY_STAGE==='parts';
const p=PARTS?{groups:{ctrl:{paths:[]},sys:{paths:[]},host:{paths:[]},vcom:{paths:[]}}}:JSON.parse(readFileSync(process.env.DISPLAY_PLAN??'evidence/routing/carrier-display/routing-plan.json','utf8'));
const all=[...p.groups.ctrl.paths,...p.groups.sys.paths,...p.groups.host.paths,...p.groups.vcom.paths];
const newVias=all.reduce((s:number,x:any)=>s+x.route.filter((q:any)=>q.route_type==='via').length,0)+(p.replacements??[]).reduce((s:number,r:any)=>s+r.vias-r.old_vias,0);
const base=JSON.parse(readFileSync('dist/carrier-hdmi/circuit.json','utf8')),baseTracks=base.filter((q:any)=>q.type==='pcb_trace').length,baseVias=base.filter((q:any)=>q.type==='pcb_via').length,baseFindings=base.filter((q:any)=>q.type==='pcb_port_not_connected_error').length;
const c=new Circuit();c.schematicDisabled=true;c.add(<Board/>);await c.renderUntilSettled();const j=c.getCircuitJson(),raw=JSON.stringify(j,null,2),sha=createHash('sha256').update(raw).digest('hex');
// parts stage: CTRL_BTN_HOME_N's saved top run (saved_phase_null_4_2) still crosses the panel supply area; the plan
// re-lays it, so its findings are reported as pending instead of rejecting the planning baseline
const RELAY='saved_phase_null_4_2',relayVias=(j.find((t:any)=>t.type==='pcb_trace'&&t.pcb_trace_id===RELAY) as any)?.route.filter((q:any)=>q.route_type==='via').map((q:any)=>`(${q.x.toFixed(2)}mm, ${q.y.toFixed(2)}mm)`)??[];
const pendingRelay=(t:any)=>PARTS&&(t.pcb_trace_id===RELAY||relayVias.some((v:string)=>String(t.message).includes('Via hole at '+v))||(t.type==='pcb_pad_pad_clearance_error'&&relayVias.some((v:string)=>{const[x,y]=v.slice(1,-3).split('mm, ').map(Number);return Math.hypot(t.center.x-x,t.center.y-y)<.2;})));
const errs=j.filter(t=>t.type.endsWith('_error')&&!['pcb_port_not_connected_error','pcb_autorouting_error'].includes(t.type)),hard=errs.filter(t=>!pendingRelay(t)),pending=errs.filter(pendingRelay);
// traces that leave with the RGB panel or move with C602 (studies/carrier-display.tsx)
const REMOVED=['completed_ctrl_3v3_1','saved_phase_null_68_0','saved_phase_null_6_0','saved_phase_null_6_1','saved_phase_null_6_2'];
const expectTracks=baseTracks-REMOVED.length+all.length,expectVias=baseVias+newVias;
const report={status:'CARRIER_DISPLAY_NATIVE_CANDIDATE_REQUIRES_ALL_INDEPENDENT_CHECKS',stage:PARTS?'parts':'routed',input_sha256:sha,tracks:j.filter(t=>t.type==='pcb_trace').length,vias:j.filter(t=>t.type==='pcb_via').length,expected_tracks:expectTracks,expected_vias:expectVias,new_path_vias:newVias,hard_errors:hard,pending_relay_findings:pending.length,removed_tracks:REMOVED,port_findings:j.filter(t=>t.type==='pcb_port_not_connected_error').length,baseline_port_findings:baseFindings,order_ready:false};
const d=process.env.OUT??'dist/carrier-display';mkdirSync(d,{recursive:true});writeFileSync(d+'/circuit.json',raw);writeFileSync(d+'/native-build.json',JSON.stringify(report,null,2)+'\n');writeFileSync(d+'/pcb.svg',convertCircuitJsonToPcbSvg(j,{width:1800,height:900}).split('\n').map(line=>line.trimEnd()).join('\n')+'\n');console.log(JSON.stringify({...report,hard_errors:hard.length}));
const ap=replacementsApplied();const badRep=(p.replacements??[]).filter((r:any)=>ap[r.replaces_track]!==1);if(badRep.length)throw Error('Replacements not applied exactly once: '+JSON.stringify(ap));
if(hard.length||report.tracks!==expectTracks||report.vias!==expectVias)throw Error('Reject carrier display native candidate: '+JSON.stringify(hard.slice(0,5)));
