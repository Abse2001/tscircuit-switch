import assert from 'node:assert/strict';import {readFileSync,writeFileSync} from 'node:fs';import {createHash} from 'node:crypto';import {loadCadComponentMesh} from 'circuit-json-to-gltf';
const sha=b=>createHash('sha256').update(b).digest('hex');const bytes=readFileSync('dist/fault-separated-boost/pcb.circuit.json');const rows=JSON.parse(bytes),receipt=JSON.parse(readFileSync('evidence/power/fault-separated-boost/supplier-geometry.json'));assert.equal(receipt.pcb_input_sha256,sha(bytes));
const assets=new Map(receipt.assets.map(a=>[a.uuid,a]));const names=new Map(rows.filter(x=>x.type==='source_component').map(x=>[x.source_component_id,x.name]));const pcs=new Map(rows.filter(x=>x.type==='pcb_component').map(x=>[x.pcb_component_id,x]));
function resolveStaticAsset(url){const uuid=/[?&]uuid=([a-f0-9]+)/.exec(url)?.[1];const a=assets.get(uuid);assert(a,'Unknown supplier model');const raw=readFileSync(a.path);assert.equal(sha(raw),a.sha256);return 'data:text/plain;base64,'+raw.toString('base64');}
const loaded=[];const missing=[];
for(const c of rows.filter(x=>x.type==='cad_component')){
 const name=names.get(c.source_component_id);if(!c.model_obj_url){missing.push(name);continue;}
 const mesh=await loadCadComponentMesh(c,{resolveStaticAsset,pcbComponent:pcs.get(c.pcb_component_id)});assert(mesh.positions.length&&mesh.indices.length&&mesh.positions.every(Number.isFinite));const bounds={min:[0,1,2].map(k=>Math.min(...mesh.positions.filter((_,i)=>i%3===k))),max:[0,1,2].map(k=>Math.max(...mesh.positions.filter((_,i)=>i%3===k)))};loaded.push({name,vertices:mesh.positions.length/3,triangles:mesh.indices.length/3,placed_bounds_mm:bounds});
}
assert.equal(loaded.length,21);assert.deepEqual(missing,['U194','R1940']);
const out={status:'PASS_ACTUAL_SUPPLIER_GEOMETRY_LOAD_ONLY',input_sha256:sha(bytes),scope:'Isolated23-part boost study; not integrated or routed on carrier',actual_placed_meshes_loaded:21,distinct_supplier_geometry:assets.size,failed_mesh_loads:0,missing_exact_models:missing,models:loaded,carrier_model_count_changed:false,folded_panel_or_enclosure_fit_accepted:false,power_startup_accepted:false,hardware_accepted:false};
writeFileSync('evidence/power/fault-separated-boost/placed-meshes.json',JSON.stringify(out,null,2)+'\n');console.log(JSON.stringify({...out,models:undefined}));
