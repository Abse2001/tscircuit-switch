import {readFileSync,writeFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
import assert from 'node:assert/strict';
import {loadCadComponentMesh,convertCircuitJsonTo3D,convertSceneToGLTF} from 'circuit-json-to-gltf';
const dir='dist/ctrl-3v3-final-escape';
const read=p=>JSON.parse(readFileSync(p,'utf8')),sha=b=>createHash('sha256').update(b).digest('hex');
const sourceBytes=readFileSync(dir+'/circuit.json');
const rows=JSON.parse(sourceBytes),old=read('dist/ctrl-3v3-repair/circuit.json');
const assets=[...read('evidence/cad-recovery/supplier-load-verification.json').assets,read('evidence/cad-recovery/additional-model.json')],hashes=new Map(assets.map(x=>[x.supplier_url.split('/').at(-1),x.sha256]));
function resolveStaticAsset(url){let data;
 if(url.endsWith('/SRN3015-bourns.obj')){data=readFileSync('mechanical/SRN3015-bourns.obj');assert.equal(sha(data),read('evidence/cad-recovery/bourns-inductor-model.json').mesh_sha256);}
 else{const u=/[?&]uuid=([a-f0-9]+)/.exec(url)?.[1];assert(u);data=readFileSync('mechanical/supplier-models/'+u+'.obj');assert.equal(sha(data),hashes.get(u));}
 return 'data:text/plain;base64,'+data.toString('base64');
}

const identity=j=>new Map(j.filter(x=>x.type==='source_component').map(x=>[x.source_component_id,x.name]));
const names=identity(rows),oldnames=identity(old),pcs=new Map(rows.filter(x=>x.type==='pcb_component').map(x=>[x.pcb_component_id,x]));
const moved=[],loaded=[],missing=[];
for(const c of rows.filter(x=>x.type==='cad_component')){
 const name=names.get(c.source_component_id);if(name==='ImportedBoard')continue;
 if(!c.model_obj_url){missing.push(name);continue;}
 const mesh=await loadCadComponentMesh(c,{resolveStaticAsset,pcbComponent:pcs.get(c.pcb_component_id)});assert(mesh.positions.length&&mesh.indices.length&&mesh.positions.every(Number.isFinite));loaded.push(name);
 const before=old.find(x=>x.type==='cad_component'&&oldnames.get(x.source_component_id)===name);
 if(name==='C602'){
  const pc=old.find(x=>x.type==='pcb_component'&&x.pcb_component_id===before.pcb_component_id),m=await loadCadComponentMesh(before,{resolveStaticAsset,pcbComponent:pc});assert.deepEqual(mesh.indices,m.indices);assert.equal(mesh.positions.length,m.positions.length);
  const modes=name==='U60'?['translate_y']:['flip_x_z','flip_y_z'];const errors=modes.map(mode=>{let error=0;for(let i=0;i<m.positions.length;i+=3){const [x,y,z]=m.positions.slice(i,i+3);const e=mode==='translate_y'?[x,y+.25,z]:mode==='flip_x_z'?[2*pc.center.x-x,y,-z]:[x,2*pc.center.y-y,-z];for(let k=0;k<3;k++)error=Math.max(error,Math.abs(mesh.positions[i+k]-e[k]));}return {mode,error};});errors.sort((a,b)=>a.error-b.error);assert(errors[0].error<1e-5,JSON.stringify({name,errors}));const zs=mesh.positions.filter((_,i)=>i%3===2);if(name==='C602')assert(Math.max(...zs)<=-.8+1e-5,'Bottom component still above board');moved.push({name,vertices:mesh.positions.length/3,transform:errors[0].mode,max_rigid_transform_error_mm:errors[0].error,z_range_mm:[Math.min(...zs),Math.max(...zs)]});
 }else assert.deepEqual(c,before,'Unexpected CAD metadata change '+name);
}
assert.equal(loaded.length,293);assert.deepEqual(missing,['J30']);assert.equal(moved.length,1);
const report={status:'PASS',input_sha256:sha(sourceBytes),actual_placed_meshes_loaded:loaded.length,failed_mesh_loads:0,missing_exact_models:missing,moved_meshes:moved,other_cad_records_unchanged:true,bottom_component_cavity_fit_accepted:false,power_operation_accepted:false,folded_display_cable_fit_accepted:false,hardware_accepted:false};writeFileSync(dir+'/cad-verification.json',JSON.stringify(report,null,2)+'\n');console.log(JSON.stringify(report));
