import {fetchEasyEDAComponent,convertRawEasyEdaToTs} from 'easyeda';
import {readFileSync,writeFileSync,existsSync,mkdirSync} from 'node:fs';
mkdirSync('../reference-cache/jlc-library',{recursive:true});
const part='C78804',path=`../reference-cache/jlc-library/${part}.raweasy.json`;
const raw=existsSync(path)?JSON.parse(readFileSync(path,'utf8')):await fetchEasyEDAComponent(part,{includeModelMetadata:true});
writeFileSync(path,JSON.stringify(raw,null,2));
writeFileSync('imports/SWPA6045S4R7MT.tsx','// Source: JLCEDA/EasyEDA Official Library. Copyright and related rights belong to JLCEDA/EasyEDA.\n// https://lceda.cn/ | https://easyeda.com | https://jlcpcb.com/partdetail/'+part+'\n// Converted component for this board; full raw supplier payload is not redistributed.\n'+await convertRawEasyEdaToTs({rawEasy:raw}));
console.log(JSON.stringify({part,title:raw.title,status:'Candidate USB-fed auxiliary buck; not integrated; qualify complete cold-start power path'}));
