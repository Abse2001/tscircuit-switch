import assert from 'node:assert/strict';
import {readFileSync,writeFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
import {loadCadComponentMesh} from 'circuit-json-to-gltf';
const sha=b=>createHash('sha256').update(b).digest('hex');
const raw=readFileSync('dist/panel-backlight/circuit.json'),j=JSON.parse(raw);
const receipt=JSON.parse(readFileSync('evidence/display/backlight-driver/supplier-geometry.json'));
assert.equal(receipt.pcb_input_sha256,sha(raw));
const assets=new Map(receipt.assets.map(a=>[a.uuid,a]));
const names=new Map(j.filter(x=>x.type==='source_component').map(x=>[x.source_component_id,x.name]));
const pcs=new Map(j.filter(x=>x.type==='pcb_component').map(x=>[x.pcb_component_id,x]));
function resolveStaticAsset(url){
 const uuid=/[?&]uuid=([a-f0-9]+)/.exec(url)?.[1],a=assets.get(uuid);assert(a);
 const b=readFileSync(a.path);assert.equal(sha(b),a.sha256);
 return 'data:text/plain;base64,'+b.toString('base64');
}
const loaded=[];
for(const c of j.filter(x=>x.type==='cad_component')){
 assert(c.model_obj_url,'Missing exact supplier reference');
 const m=await loadCadComponentMesh(c,{resolveStaticAsset,pcbComponent:pcs.get(c.pcb_component_id)});
 assert(m.positions.length&&m.indices.length&&m.positions.every(Number.isFinite));
 assert(m.positions.length%3===0&&m.indices.length%3===0);
 assert(m.indices.every(i=>Number.isInteger(i)&&i>=0&&i<m.positions.length/3));
 loaded.push({name:names.get(c.source_component_id),vertices:m.positions.length/3,triangles:m.indices.length/3});
}
assert.equal(loaded.length,8);
const out={status:'PASS_ACTUAL_PLACED_MESH_LOAD_ONLY',input_sha256:sha(raw),
 actual_placed_meshes_loaded:loaded.length,failed_mesh_loads:0,distinct_supplier_models:assets.size,
 models:loaded,carrier_mesh_count_changed:false,mechanical_or_hardware_accepted:false};
writeFileSync('evidence/display/backlight-driver/placed-meshes.json',JSON.stringify(out,null,2)+'\n');
console.log(JSON.stringify(out));
