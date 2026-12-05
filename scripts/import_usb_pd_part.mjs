import {fetchEasyEDAComponent,convertRawEasyEdaToTs} from 'easyeda';
import {readFileSync,writeFileSync,existsSync} from 'node:fs';
const part='C2678061',path=`evidence/jlcpcb/${part}.raweasy.json`;
const raw=existsSync(path)?JSON.parse(readFileSync(path,'utf8')):await fetchEasyEDAComponent(part,{includeModelMetadata:true});
writeFileSync(path,JSON.stringify(raw,null,2));
writeFileSync('imports/STUSB4500QTR.tsx',await convertRawEasyEdaToTs({rawEasy:raw}));
console.log(JSON.stringify({part,title:raw.title,status:'Supplier import only; pins, circuitry, model and placement require review before connection'}));
