// Export the actual supplier flat-tail panel geometry, without a fake PCB or
// an invented folded installation. This review artifact stays private.
import {readFileSync, writeFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
import {loadCadComponentMesh, convertCircuitJsonTo3D, convertSceneToGLTF} from 'circuit-json-to-gltf';

const meshBytes = readFileSync('mechanical/ER-TFT070-6-supplier.obj');
const provenance = JSON.parse(readFileSync('mechanical/display-mesh-import.json', 'utf8'));
if (createHash('sha256').update(meshBytes).digest('hex') !== provenance.mesh_sha256) throw new Error('Supplier panel mesh changed');
const resolveStaticAsset = () => 'data:text/plain;base64,' + meshBytes.toString('base64');
const rows = JSON.parse(readFileSync('dist/supplier-display-review/circuit.json', 'utf8'));
const cad = rows.find(x => x.type === 'cad_component');
const mesh = await loadCadComponentMesh(cad, {resolveStaticAsset});
if (!mesh.indices.length || mesh.positions.some(x => !Number.isFinite(x))) throw new Error('Invalid actual panel mesh');
const scene = await convertCircuitJsonTo3D(rows.filter(x => x.type !== 'pcb_board'), {
  resolveStaticAsset, renderBoardTextures: false, drawFauxBoard: false,
});
const result = await convertSceneToGLTF(scene, {binary: true, embedImages: true, forceIndices: true});
if (!(result instanceof ArrayBuffer)) throw new Error('Expected binary GLB');
const bytes = Buffer.from(result);
writeFileSync('/workspace/task-private/supplier-panel-flat-review.glb', bytes);
writeFileSync('evidence/cad-recovery/panel-export-verification.json', JSON.stringify({
  source_mesh_sha256: provenance.mesh_sha256, glb_sha256: createHash('sha256').update(bytes).digest('hex'),
  glb_bytes: bytes.length, vertices: mesh.positions.length / 3, triangles: mesh.indices.length / 3,
  source: 'ER-TFT070-6 manufacturer Parasolid, previously converted with explicit assembly transforms',
  flat_tail_pose: true, fake_board_included: false, folded_fit_accepted: false,
  capacitive_touch_assembly_thickness_qualified: false,
}, null, 2) + '\n');
console.log(JSON.stringify({vertices: mesh.positions.length / 3, triangles: mesh.indices.length / 3, glb_bytes: bytes.length}));
