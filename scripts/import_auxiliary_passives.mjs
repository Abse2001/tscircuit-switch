import {fetchEasyEDAComponent,convertRawEasyEdaToTs} from 'easyeda';
import {readFileSync,writeFileSync,existsSync,mkdirSync} from 'node:fs';
mkdirSync('../reference-cache/jlc-library',{recursive:true});
for (const [part,filename] of [['C2480','SS14'],['C13585','CL31A106KBHNNNE'],['C45783','CL21A226MAQNNNE']]) {
const path=`../reference-cache/jlc-library/${part}.raweasy.json`;
const raw=existsSync(path)?JSON.parse(readFileSync(path,'utf8')):await fetchEasyEDAComponent(part,{includeModelMetadata:true});
writeFileSync(path,JSON.stringify(raw,null,2));
writeFileSync(`imports/${filename}.tsx`,'// Source: JLCEDA/EasyEDA Official Library. Copyright and related rights belong to JLCEDA/EasyEDA.\n// https://lceda.cn/ | https://easyeda.com | https://jlcpcb.com/partdetail/'+part+'\n// Converted component for this board; full raw supplier payload is not redistributed.\n'+await convertRawEasyEdaToTs({rawEasy:raw}));
console.log(JSON.stringify({part,title:raw.title,status:'Candidate USB-fed auxiliary buck; not integrated; qualify complete cold-start power path'}));

}
