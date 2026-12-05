import {fetchEasyEDAComponent,convertRawEasyEdaToTs} from 'easyeda';
import {readFileSync,writeFileSync,existsSync,mkdirSync} from 'node:fs';
mkdirSync('../reference-cache/jlc-library',{recursive:true});
const part='C384564',path=`../reference-cache/jlc-library/${part}.raweasy.json`;
const raw=existsSync(path)?JSON.parse(readFileSync(path,'utf8')):await fetchEasyEDAComponent(part,{includeModelMetadata:true});
writeFileSync(path,JSON.stringify(raw,null,2));
writeFileSync('imports/DMP4015SPSQ_13.tsx','// Source: JLCEDA/EasyEDA Official Library. Copyright and related rights belong to JLCEDA/EasyEDA.\n// https://lceda.cn/ | https://easyeda.com | https://jlcpcb.com/partdetail/'+part+'\n// Converted component for this board; full raw supplier payload is not redistributed.\n'+await convertRawEasyEdaToTs({rawEasy:raw}));
console.log(JSON.stringify({part,title:raw.title,status:'Candidate import; actual pinout, SOA, gate clamp/inrush, CAD and live JLC supply require validation'}));
