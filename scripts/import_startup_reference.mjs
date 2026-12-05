import {fetchEasyEDAComponent,convertRawEasyEdaToTs} from 'easyeda';
import {readFileSync,writeFileSync,existsSync,mkdirSync} from 'node:fs';
mkdirSync('../reference-cache/jlc-library',{recursive:true});
const part='C56765',path=`../reference-cache/jlc-library/${part}.raweasy.json`;
const raw=existsSync(path)?JSON.parse(readFileSync(path,'utf8')):await fetchEasyEDAComponent(part,{includeModelMetadata:true});
writeFileSync(path,JSON.stringify(raw,null,2));
writeFileSync('imports/TLV431AIDBZR.tsx','// Source: JLCEDA/EasyEDA Official Library. Copyright and related rights belong to JLCEDA/EasyEDA.\n// https://lceda.cn/ | https://easyeda.com | https://jlcpcb.com/partdetail/'+part+'\n// Converted component for this board; full raw supplier payload is not redistributed.\n'+await convertRawEasyEdaToTs({rawEasy:raw}));
console.log(JSON.stringify({part,title:raw.title,status:'Candidate startup current-limit reference; validate low-current error, input loading, startup and feedback stability'}));
