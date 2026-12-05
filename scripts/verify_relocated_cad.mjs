import {readFileSync,writeFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
import assert from 'node:assert/strict';
import {loadCadComponentMesh,convertCircuitJsonTo3D,convertSceneToGLTF} from 'circuit-json-to-gltf';
const dir='dist/manufacturer-cad-repair';
const read=p=>JSON.parse(readFileSync(p,'utf8'));
const rows=read(dir+'/circuit.json'), old=read('dist/index/circuit.json'), copper=read('dist/control-relocated-ground-repair/circuit.json');
const source=rows.find(x=>x.type==='source_component'&&x.name==='L15').source_component_id;
assert.deepEqual(rows.filter(x=>!(x.type==='cad_component'&&x.source_component_id===source)),copper.filter(x=>!(x.type==='cad_component'&&x.source_component_id===source)));
const audits=[...read('evidence/cad-recovery/supplier-load-verification.json').assets,read('evidence/cad-recovery/additional-model.json')];
const hashes=new Map(audits.map(x=>[x.supplier_url.split('/').at(-1),x.sha256]));
const sha=data=>createHash('sha256').update(data).digest('hex');
const modelAudit=read('evidence/cad-recovery/bourns-inductor-model.json');
function resolveStaticAsset(url){
 let data;
 if(url.endsWith('/SRN3015-bourns.obj')){data=readFileSync('mechanical/SRN3015-bourns.obj');assert.equal(sha(data),modelAudit.mesh_sha256);}
 else {const uuid=/[?&]uuid=([a-f0-9]+)/.exec(url)?.[1];assert(uuid,'Unverified mesh');data=readFileSync('/workspace/task-private/supplier-models/'+uuid+'.obj');assert.equal(sha(data),hashes.get(uuid));}
 return 'data:text/plain;base64,'+data.toString('base64');
}
async function mesh(j,name){const sc=j.find(x=>x.type==='source_component'&&x.name===name),cad=j.find(x=>x.type==='cad_component'&&x.source_component_id===sc.source_component_id),pc=j.find(x=>x.type==='pcb_component'&&x.source_component_id===sc.source_component_id);const m=await loadCadComponentMesh(cad,{resolveStaticAsset,pcbComponent:pc});assert(m.positions.length&&m.indices.length);assert(m.positions.every(Number.isFinite));return m;}
function bounds(m){return {min:[0,1,2].map(k=>Math.min(...m.positions.filter((_,i)=>i%3===k))),max:[0,1,2].map(k=>Math.max(...m.positions.filter((_,i)=>i%3===k)))};}
const before=await mesh(old,'J120'),after=await mesh(rows,'J120');assert.deepEqual(before.indices,after.indices);assert.equal(before.positions.length,after.positions.length);
for(let i=0;i<before.positions.length;i++)assert(Math.abs(after.positions[i]-before.positions[i]-[8.5,-8.6,0][i%3])<1e-5);
const touchOld=await mesh(old,'J121'),touchNew=await mesh(rows,'J121');assert.deepEqual(touchOld.positions,touchNew.positions);assert.deepEqual(touchOld.indices,touchNew.indices);
const l15=await mesh(rows,'L15'),b=bounds(l15);
for(let k=0;k<3;k++){assert(Math.abs(b.min[k]-[22,29.75,.8][k])<1e-5);assert(Math.abs(b.max[k]-[25,32.75,2.3][k])<1e-5);}
const placedNames=rows.filter(x=>x.type==='source_component'&&x.name!=='ImportedBoard'&&rows.some(c=>c.type==='cad_component'&&c.source_component_id===x.source_component_id&&c.model_obj_url)).map(x=>x.name);
for(const name of placedNames)await mesh(rows,name);
assert.equal(placedNames.length,293);
const report={status:'PASS',input_sha256:sha(readFileSync(dir+'/circuit.json')),cad_only_no_copper_change:true,actual_placed_meshes_loaded:placedNames.length,failed_mesh_loads:0,actual_j120_mesh_translation_mm:[8.5,-8.6,0],touch_mesh_unchanged:true,l15:{manufacturer_step:modelAudit.source_url,mesh_sha256:modelAudit.mesh_sha256,vertices:l15.positions.length/3,triangles:l15.indices.length/3,placed_bounds_mm:b},missing_exact_models:['J30/C841645'],folded_ribbon_fit_accepted:false,hardware_accepted:false};
writeFileSync(dir+'/cad-placement-verification.json',JSON.stringify(report,null,2)+'\n');console.log(JSON.stringify(report));

if(process.argv.includes('--glb')){
 const scene=await convertCircuitJsonTo3D(rows.filter(x=>x.type!=='cad_component'||x.model_obj_url),{resolveStaticAsset,renderBoardTextures:false,drawFauxBoard:false});
 const glb=await convertSceneToGLTF(scene,{binary:true,embedImages:true,forceIndices:true});assert(glb instanceof ArrayBuffer);
 const bytes=Buffer.from(glb);assert.equal(bytes.toString('ascii',0,4),'glTF');writeFileSync('/workspace/task-private/carrier-relocated-cad-review.glb',bytes);console.log(JSON.stringify({private_glb_bytes:bytes.length}));
}
