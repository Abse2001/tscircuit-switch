// Battery-system parts from the JLCEDA/EasyEDA official library (footprints and pin names as supplied).
import {fetchEasyEDAComponent,convertRawEasyEdaToTs} from 'easyeda';
import {readFileSync,writeFileSync,existsSync,mkdirSync} from 'node:fs';
mkdirSync('../reference-cache/jlc-library',{recursive:true});mkdirSync('imports/power',{recursive:true});
for(const part of process.argv.slice(2)){
 try{
  const path=`../reference-cache/jlc-library/${part}.raweasy.json`;
  const raw=existsSync(path)?JSON.parse(readFileSync(path,'utf8')):await fetchEasyEDAComponent(part,{includeModelMetadata:true});
  writeFileSync(path,JSON.stringify(raw,null,2));
  writeFileSync(`imports/power/${part}.tsx`,'// Source: JLCEDA/EasyEDA Official Library. Copyright and related rights belong to JLCEDA/EasyEDA.\n// https://jlcpcb.com/partdetail/'+part+'\n'+await convertRawEasyEdaToTs({rawEasy:raw}));
  console.log(part,raw.title,'|',raw.dataStr?.head?.c_para?.package);
 }catch(e){console.log(part,'ERR',String(e).slice(0,120));}
}
