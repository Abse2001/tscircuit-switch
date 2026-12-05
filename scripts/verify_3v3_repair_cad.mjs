import {readFileSync,writeFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
import assert from 'node:assert/strict';
import {loadCadComponentMesh,convertCircuitJsonTo3D,convertSceneToGLTF} from 'circuit-json-to-gltf';
const dir='dist/ctrl-3v3-repair';
const read=p=>JSON.parse(readFileSync(p,'utf8')),sha=b=>createHash('sha256').update(b).digest('hex');
const rows=read(dir+'/circuit.json'),old=read('dist/ctrl-3v3-local/circuit.json'),plan=read('evidence/controller/ctrl-3v3-placement-paths.json');
const assets=[...read('evidence/cad-recovery/supplier-load-verification.json').assets,read('evidence/cad-recovery/additional-model.json')],hashes=new Map(assets.map(x=>[x.supplier_url.split('/').at(-1),x.sha256]));
function resolveStaticAsset(url){let data;
 if(url.endsWith('/SRN3015-bourns.obj')){data=readFileSync('mechanical/SRN3015-bourns.obj');assert.equal(sha(data),read('evidence/cad-recovery/bourns-inductor-model.json').mesh_sha256);}
 else{const u=/[?&]uuid=([a-f0-9]+)/.exec(url)?.[1];assert(u);data=readFileSync('/workspace/task-private/supplier-models/'+u+'.obj');assert.equal(sha(data),hashes.get(u));}
 return 'data:text/plain;base64,'+data.toString('base64');
}
const identity=j=>new Map(j.filter(x=>x.type==='source_component').map(x=>[x.source_component_id,x.name]));
const names=identity(rows),oldnames=identity(old),pcs=new Map(rows.filter(x=>x.type==='pcb_component').map(x=>[x.pcb_component_id,x]));
const moved=[],loaded=[],missing=[];
for(const c of rows.filter(x=>x.type==='cad_component')){
 const name=names.get(c.source_component_id);if(name==='ImportedBoard')continue;
 if(!c.model_obj_url){missing.push(name);continue;}
 const mesh=await loadCadComponentMesh(c,{resolveStaticAsset,pcbComponent:pcs.get(c.pcb_component_id)});assert(mesh.positions.length&&mesh.indices.length&&mesh.positions.every(Number.isFinite));loaded.push(name);
 const before=old.find(x=>x.type==='cad_component'&&oldnames.get(x.source_component_id)===name),change=plan.component_changes[name];
 if(change){
  const pc=old.find(x=>x.type==='pcb_component'&&x.pcb_component_id===before.pcb_component_id),m=await loadCadComponentMesh(before,{resolveStaticAsset,pcbComponent:pc}),theta=((change.rotation??pc.rotation)-pc.rotation)*Math.PI/180,ct=Math.cos(theta),st=Math.sin(theta);
  assert.deepEqual(mesh.indices,m.indices);assert.equal(mesh.positions.length,m.positions.length);let max=0;
  for(let i=0;i<m.positions.length;i+=3){const x=m.positions[i]-pc.center.x,y=m.positions[i+1]-pc.center.y,expected=[change.center[0]+ct*x-st*y,change.center[1]+st*x+ct*y,m.positions[i+2]];for(let k=0;k<3;k++)max=Math.max(max,Math.abs(mesh.positions[i+k]-expected[k]));}
  assert(max<1e-5);moved.push({name,vertices:mesh.positions.length/3,rotation_degrees:(change.rotation??pc.rotation)-pc.rotation,max_rigid_transform_error_mm:max});
 }else assert.deepEqual(c,before,'Unexpected CAD metadata change '+name);
}
assert.equal(loaded.length,293);assert.deepEqual(missing,['J30']);assert.equal(moved.length,2);
const report={status:'PASS',input_sha256:sha(readFileSync(dir+'/circuit.json')),actual_placed_meshes_loaded:loaded.length,failed_mesh_loads:0,missing_exact_models:missing,moved_meshes:moved,other_cad_records_unchanged:true,power_operation_accepted:false,folded_display_cable_fit_accepted:false,hardware_accepted:false};
writeFileSync(dir+'/cad-verification.json',JSON.stringify(report,null,2)+'\n');console.log(JSON.stringify(report));
if(process.argv.includes('--glb')){const scene=await convertCircuitJsonTo3D(rows.filter(x=>x.type!=='cad_component'||x.model_obj_url),{resolveStaticAsset,renderBoardTextures:false,drawFauxBoard:false}),glb=await convertSceneToGLTF(scene,{binary:true,embedImages:true,forceIndices:true});assert(glb instanceof ArrayBuffer);const bytes=Buffer.from(glb);assert.equal(bytes.toString('ascii',0,4),'glTF');writeFileSync('/workspace/task-private/carrier-3v3-repair-review.glb',bytes);console.log(JSON.stringify({private_glb_bytes:bytes.length}));}
