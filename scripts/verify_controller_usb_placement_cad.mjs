import {readFileSync,writeFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
import assert from 'node:assert/strict';
import {loadCadComponentMesh,convertCircuitJsonTo3D,convertSceneToGLTF} from 'circuit-json-to-gltf';
const dir=process.argv[2]??'dist/controller-usb-placement';
const read=p=>JSON.parse(readFileSync(p,'utf8')),sha=b=>createHash('sha256').update(b).digest('hex');
const sourceBytes=readFileSync(dir+'/circuit.json');
const rows=JSON.parse(sourceBytes),old=read('dist/hub-local-bulk/circuit.json');
const assets=[...read('evidence/cad-recovery/supplier-load-verification.json').assets,read('evidence/cad-recovery/additional-model.json')],hashes=new Map(assets.map(x=>[x.supplier_url.split('/').at(-1),x.sha256]));
function resolveStaticAsset(url){let data;
 if(url.endsWith('/SRN3015-bourns.obj')){data=readFileSync('mechanical/SRN3015-bourns.obj');assert.equal(sha(data),read('evidence/cad-recovery/bourns-inductor-model.json').mesh_sha256);}
 else{const u=/[?&]uuid=([a-f0-9]+)/.exec(url)?.[1];assert(u);data=readFileSync('mechanical/supplier-models/'+u+'.obj');assert.equal(sha(data),hashes.get(u));}
 return 'data:text/plain;base64,'+data.toString('base64');
}

const identity=j=>new Map(j.filter(x=>x.type==='source_component').map(x=>[x.source_component_id,x.name]));
const names=identity(rows),oldnames=identity(old),pcs=new Map(rows.filter(x=>x.type==='pcb_component').map(x=>[x.pcb_component_id,x]));
const moves=new Map(read('evidence/controller/usb-placement/placement.json').parts.map(m=>{const pc=old.find(x=>x.type==='pcb_component'&&oldnames.get(x.source_component_id)===m.name);return[m.name,{name:m.name,old_xy:[pc.center.x,pc.center.y],new_xy:m.xy,old_rotation:pc.rotation,new_rotation:m.rotation}];}));
for(const c of old.filter(x=>x.type==='cad_component'&&!moves.has(oldnames.get(x.source_component_id))))assert.deepEqual(rows.find(x=>x.type==='cad_component'&&x.cad_component_id===c.cad_component_id),c,'Changed unmoved CAD');
const oldpcs=new Map(old.filter(x=>x.type==='pcb_component').map(x=>[x.pcb_component_id,x]));
const moved=[],loaded=[],missing=[],bounds=[];
for(const c of rows.filter(x=>x.type==='cad_component')){
 const name=names.get(c.source_component_id);if(name==='ImportedBoard')continue;
 if(!c.model_obj_url){missing.push(name);continue;}
 const mesh=await loadCadComponentMesh(c,{resolveStaticAsset,pcbComponent:pcs.get(c.pcb_component_id)});assert(mesh.positions.length&&mesh.indices.length&&mesh.positions.every(Number.isFinite));loaded.push(name);const lo=[Infinity,Infinity,Infinity],hi=[-Infinity,-Infinity,-Infinity];for(let i=0;i<mesh.positions.length;i++){const k=i%3;lo[k]=Math.min(lo[k],mesh.positions[i]);hi[k]=Math.max(hi[k],mesh.positions[i]);}bounds.push({name,lo,hi});
 const before=old.find(x=>x.type==='cad_component'&&oldnames.get(x.source_component_id)===name);
 if(moves.has(name)){
  const m=moves.get(name);const expected={...before,position:{...before.position,x:m.new_xy[0],y:m.new_xy[1]},rotation:{...before.rotation,z:before.rotation.z+m.new_rotation-m.old_rotation}};
  assert.deepEqual(c,expected,'Unexpected moved CAD pose '+name);
  const prior=await loadCadComponentMesh(before,{resolveStaticAsset,pcbComponent:oldpcs.get(before.pcb_component_id)});assert.equal(mesh.positions.length,prior.positions.length);assert.deepEqual(mesh.indices,prior.indices);
  const angle=(m.new_rotation-m.old_rotation)*Math.PI/180,co=Math.cos(angle),si=Math.sin(angle);
  for(let i=0;i<mesh.positions.length;i+=3){const dx=prior.positions[i]-m.old_xy[0],dy=prior.positions[i+1]-m.old_xy[1];assert(Math.abs(mesh.positions[i]-(m.new_xy[0]+co*dx-si*dy))<2e-5);assert(Math.abs(mesh.positions[i+1]-(m.new_xy[1]+si*dx+co*dy))<2e-5);assert(Math.abs(mesh.positions[i+2]-prior.positions[i+2])<2e-5);}
  moved.push({name,vertices:mesh.positions.length/3,triangles:mesh.indices.length/3,all_vertices_match_expected_rigid_transform:true,maximum_allowed_vertex_error_mm:2e-5});
 }else assert.deepEqual(c,before,'Unexpected CAD metadata change '+name);
}
assert.equal(loaded.length,295);assert.equal(moved.length,3);assert.deepEqual(new Set(missing),new Set(['U62','J30']));
const moved_bounds=bounds.filter(b=>moves.has(b.name)),overlaps=[];for(const b of moved_bounds)for(const o of bounds)if(b.name!==o.name&&b.lo.every((v,k)=>Math.min(b.hi[k],o.hi[k])-Math.max(v,o.lo[k])>.02))overlaps.push([b.name,o.name]);assert.equal(overlaps.length,0,'Moved capacitor actual-model AABB overlap');
const report={moved_actual_mesh_AABB_overlaps_above_20um:overlaps,actual_mesh_AABB_check_is_conservative_not_full_assembly_fit:true,status:'PASS',input_sha256:sha(sourceBytes),actual_placed_meshes_loaded:loaded.length,failed_mesh_loads:0,missing_exact_models:missing,moved_meshes:moved,other_existing_cad_records_unchanged:true,all_other_CAD_records_exact:true,bottom_component_cavity_fit_accepted:false,power_operation_accepted:false,folded_display_cable_fit_accepted:false,hardware_accepted:false};writeFileSync(dir+'/cad-verification.json',JSON.stringify(report,null,2)+'\n');console.log(JSON.stringify(report));
