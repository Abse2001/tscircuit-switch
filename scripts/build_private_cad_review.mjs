// Load every real component mesh and bake its actual placement into a private
// offline GLB. Supplier meshes are read from the verified private cache only.
// No vendor mesh files or GLB are added to the publication manifest.
import {readFileSync, writeFileSync, mkdirSync} from 'node:fs';
import {createHash} from 'node:crypto';
import {loadCadComponentMesh, convertCircuitJsonTo3D, convertSceneToGLTF} from 'circuit-json-to-gltf';

const input = process.argv[2] ?? 'dist/index/circuit.json';
const rows = JSON.parse(readFileSync(input, 'utf8'));
const components = new Map(rows.filter(x => x.type === 'source_component').map(x => [x.source_component_id, x.name]));
const pcbComponents = new Map(rows.filter(x => x.type === 'pcb_component').map(x => [x.pcb_component_id, x]));
const audit = JSON.parse(readFileSync('evidence/cad-recovery/supplier-load-verification.json', 'utf8'));
const extra = JSON.parse(readFileSync('evidence/cad-recovery/additional-model.json', 'utf8'));
const hashes = new Map([...audit.assets, extra].map(x => [x.supplier_url.split('/').at(-1), x.sha256]));
const dataUrls = new Map();
function resolveStaticAsset(url) {
  const uuid = /[?&]uuid=([a-f0-9]+)/.exec(url)?.[1];
  if (!uuid) throw new Error('Unverified CAD URL: ' + url);
  if (!dataUrls.has(uuid)) {
    const data = readFileSync('/workspace/task-private/supplier-models/' + uuid + '.obj');
    if (createHash('sha256').update(data).digest('hex') !== hashes.get(uuid)) throw new Error('Private model cache changed: ' + uuid);
    dataUrls.set(uuid, 'data:text/plain;base64,' + data.toString('base64'));
  }
  return dataUrls.get(uuid);
}
const loaded = [], missing = [], failed = [];
for (const cad of rows.filter(x => x.type === 'cad_component')) {
  const name = components.get(cad.source_component_id);
  if (name === 'ImportedBoard') continue;
  if (!cad.model_obj_url) { missing.push(name); continue; }
  try {
    const mesh = await loadCadComponentMesh(cad, {resolveStaticAsset, pcbComponent: pcbComponents.get(cad.pcb_component_id)});
    if (!mesh.positions.length || !mesh.indices.length || mesh.positions.some(x => !Number.isFinite(x))) throw new Error('Empty or nonfinite transformed mesh');
    loaded.push({name, vertices: mesh.positions.length / 3, triangles: mesh.indices.length / 3});
  } catch (error) { failed.push({name, error: String(error)}); }
}
mkdirSync('evidence/cad-recovery', {recursive: true});
const report = {input_sha256: createHash('sha256').update(readFileSync(input)).digest('hex'),
  actual_transformed_meshes_loaded: loaded.length, missing_exact_models: missing, failed,
  method: 'Pinned exporter loadCadComponentMesh; actual CAD placement/origin/scale/layer rules; verified cache bytes',
  placeholders_counted_as_models: false, mechanical_fit_accepted: false, loaded};
writeFileSync('evidence/cad-recovery/placed-mesh-verification.json', JSON.stringify(report, null, 2) + '\n');
if (failed.length) throw new Error('CAD loading failed for ' + failed.length + ' components');
// Omit unmodelled parts from this review; their absence is listed in the report.
const filtered = rows.filter(x => x.type !== 'cad_component' || x.model_obj_url);
const scene = await convertCircuitJsonTo3D(filtered, {resolveStaticAsset, renderBoardTextures: false, drawFauxBoard: false});
const glb = await convertSceneToGLTF(scene, {binary: true, embedImages: true, forceIndices: true});
if (!(glb instanceof ArrayBuffer)) throw new Error('Expected binary GLB');
const bytes = Buffer.from(glb);
if (bytes.toString('ascii', 0, 4) !== 'glTF') throw new Error('Invalid GLB header');
writeFileSync('/workspace/task-private/carrier-cad-review.glb', bytes);
console.log(JSON.stringify({loaded: loaded.length, missing, failed: failed.length, private_glb_bytes: bytes.length}));
