import {fetchEasyEDAComponent,convertRawEasyEdaToTs} from 'easyeda';import {readFileSync,writeFileSync,existsSync} from 'node:fs';
// onsemi ESD7104MUTAG: 4-line 0.3 pF flow-through TVS array for HDMI TMDS (UDFN-10 2.5x1.0, JLC C2987068).
const part='C2987068',path=`evidence/jlcpcb/${part}.raweasy.json`;const raw=existsSync(path)?JSON.parse(readFileSync(path,'utf8')):await fetchEasyEDAComponent(part,{includeModelMetadata:true});writeFileSync(path,JSON.stringify(raw,null,2));// Pins 6,7,9,10 are internally unconnected flow-through pads (datasheet): each line runs over pin N and its opposite pad,
// so those pads carry the same net as their line instead of a no-connect flag.
let ts=await convertRawEasyEdaToTs({rawEasy:raw});const nc=/const pinAttributes = \{[^}]*doNotConnect[^]*?\} as const/;if(!nc.test(ts))throw Error('unexpected ESD7104 import');ts=ts.replace(nc,'const pinAttributes = {} as const');writeFileSync('imports/ESD7104MUTAG.tsx',ts);console.log(raw.title,part);
