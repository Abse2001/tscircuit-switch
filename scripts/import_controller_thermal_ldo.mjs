import {fetchEasyEDAComponent,convertRawEasyEdaToTs} from 'easyeda';
import {readFileSync,writeFileSync,existsSync,mkdirSync} from 'node:fs';
const dir='/workspace/task-private/supplier-library';mkdirSync(dir,{recursive:true});
const part='C28642215',path=dir+'/'+part+'.raweasy.json';
const raw=existsSync(path)?JSON.parse(readFileSync(path,'utf8')):await fetchEasyEDAComponent(part,{includeModelMetadata:true});
writeFileSync(path,JSON.stringify(raw,null,2));
writeFileSync('imports/TLV75533PDYDR.tsx','// Source: JLCEDA/EasyEDA Official Library. Copyright and related rights belong to JLCEDA/EasyEDA.\n// https://lceda.cn/ | https://easyeda.com | https://jlcpcb.com/partdetail/'+part+'\n// Supplier conversion; thermal land and pinout must be verified against TI DYD0005A.\n'+await convertRawEasyEdaToTs({rawEasy:raw}));
console.log(JSON.stringify({part,title:raw.title,status:'Candidate only; no carrier replacement yet'}));
