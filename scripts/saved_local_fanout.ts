// Adapter for a checked local geometric planner through core's public algorithmFn API.
// Duplicate logical source records are retained; one geometric path per physical pad.
export function savedLocalFanout(plan:any) {
 return async (input:any)=>{
  const handlers:Record<string,Array<(event:any)=>void>>={complete:[],error:[],progress:[]};
  const traces=plan.paths.map((p:any,i:number)=>{
   if(plan.skip?.includes(p.connection))return null;   // dropped from the design: no trace, later ids unchanged
   const matches=input.connections.filter((c:any)=>c.pointsToConnect.some((q:any)=>Math.hypot(q.x-p.route[0].x,q.y-p.route[0].y)<1e-6 && (q.layer===p.route[0].layer||q.layers?.includes(p.route[0].layer))));
   if(!matches.length)throw new Error(`No SRJ connection for ${p.connection}`);
   const allowed=new Set(plan.net_source_trace_ids);
   if(matches.some((c:any)=>!allowed.has(c.source_trace_id)))throw new Error(`Conflicting nets at ${p.connection}`);
   const c=matches[0];
   // a via gets a zero-length wire on each of its layers, width_mm wide; with via_stub:'adjacent' (paths that change
   // width) as wide as the wire it meets there, so every segment keeps one width
   const wAt=(i:number)=>{const n=p.route[i];return p.via_stub==='adjacent'&&n?.route_type==='wire'?n.width:p.width_mm;};
   const route=p.route.flatMap((q:any,i:number)=>q.route_type==='via'?[{route_type:'wire',x:q.x,y:q.y,width:wAt(i-1),layer:q.from_layer},q,{route_type:'wire',x:q.x,y:q.y,width:wAt(i+1),layer:q.to_layer}]:[q]);
   return {type:'pcb_trace',pcb_trace_id:`${plan.trace_id_prefix??'local_ctrl_3v3'}_${i}`,connection_name:c.name,source_trace_id:c.source_trace_id,connectsTo:[c.source_trace_id,...c.pointsToConnect.map((q:any)=>q.pointId)].filter(Boolean),route};
  }).filter(Boolean);
  return {on(event:string,cb:(event:any)=>void){handlers[event].push(cb);},start(){for(const cb of handlers.complete)cb({type:'complete',traces});},stop(){}};
 };
}
