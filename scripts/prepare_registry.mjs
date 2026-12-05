import { readFileSync, writeFileSync, mkdirSync, copyFileSync } from 'node:fs';
import { createHash } from 'node:crypto';
import assert from 'node:assert/strict';
import {buildSync} from 'esbuild';
import {isValidElement} from 'react';
import Board from '../index.tsx';
const root=new URL('../', import.meta.url);
const hash=b=>createHash('sha256').update(b).digest('hex');
const buildInputs=JSON.parse(readFileSync(new URL('dist/native-build-inputs.json',root),'utf8'));
for(const [path,digest] of Object.entries(buildInputs.source_sha256))assert.equal(hash(readFileSync(new URL(path,root))),digest,`Source changed since native build: ${path}`);
const source=readFileSync(new URL('index.tsx',root),'utf8');
// Bundle local supplier components so dist/index.js is self-contained except packages.
const result=buildSync({entryPoints:[new URL('index.tsx',root).pathname],bundle:true,write:false,format:'esm',platform:'neutral',target:'es2022',packages:'external',jsx:'automatic'});
const outputText=result.outputFiles[0].text;
mkdirSync(new URL('dist/index/',root),{recursive:true});
writeFileSync(new URL('dist/index.js',root),outputText);
const {default:CompiledBoard}=await import(new URL('dist/index.js',root));
// These design components are pure functions (no hooks). Compare their fully
// expanded primitive trees, since bundling creates new function identities.
function expand(value){
 if(Array.isArray(value))return value.map(expand);
 if(isValidElement(value)){
  if(typeof value.type==='function')return expand(value.type(value.props));
  return {type:value.type,props:expand(value.props)};
 }
 if(value && typeof value==='object')return Object.fromEntries(Object.entries(value).map(([k,v])=>[k,expand(v)]));
 return value;
}
assert.deepStrictEqual(expand(CompiledBoard()),expand(Board()),'Bundled component changed the primitive React tree');
const native=readFileSync(new URL('dist/native-roundtrip.circuit.json',root));
assert.equal(hash(native),buildInputs.circuit_json_sha256,'Native output changed since build receipt');
copyFileSync(new URL('dist/native-roundtrip.circuit.json',root),new URL('dist/index/circuit.json',root));
assert.equal(hash(native),hash(readFileSync(new URL('dist/index/circuit.json',root))));
copyFileSync(new URL('dist/reconstructed.svg',root),new URL('dist/index/pcb.svg',root));
const records=JSON.parse(native);
const manifest={project:'tscircuit-switch',status:'prepared locally; not uploaded',cli_reference:'https://github.com/tscircuit/cli/blob/main/lib/shared/circuit-json-build-cache.ts',push_reference:'https://github.com/tscircuit/cli/blob/main/lib/shared/push-snippet.ts',source_sha256:hash(source),compiled_js_sha256:hash(outputText),circuit_json_sha256:hash(native),checks:{compiled_component_equals_source:true,canonical_circuit_json_equals_native_roundtrip:true},remaining_native_errors:records.filter(x=>x.type.endsWith('_error')).length,hardware_accepted:false,notes:['dist/index/circuit.json follows the current CLI output path for index.tsx.','All native diagnostics remain present. This is a partially routed board; remaining connectivity errors are retained.','Native circuit output includes validated default autorouter phases, selected RGB/touch connectors, supplier-imported button pull-ups and independently checked economy through-vias.','Original manufacturer Parasolid CAD is preserved unchanged and tessellated locally; display assembly fit and a complete current schematic remain unqualified.','Use tsci push index.tsx --include-dist and verify create_local succeeds; the stock CLI otherwise falls back to a cloud build.']};
writeFileSync(new URL('dist/registry-preparation.json',root),JSON.stringify(manifest,null,2)+'\n');
console.log(JSON.stringify(manifest));
