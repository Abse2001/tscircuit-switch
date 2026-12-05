// Public attributed component conversions; supplier raw payload remains private.
import {fetchEasyEDAComponent,convertRawEasyEdaToTs} from 'easyeda';
import {readFileSync,writeFileSync,mkdirSync,existsSync} from 'node:fs';
import {createHash} from 'node:crypto';
const cache='/workspace/task-private/supplier-library';mkdirSync(cache,{recursive:true});
const parts=[['C58756','TPS61165DBVR'],['C83454','SWPA6045S220MT'],
 ['C245932','RC0603FR-071R5L'],['C344195','TCC0603X7R224K500CT'],
 ['C77096','GRM31CR71H475KA12L'],['C263359','SS16-PEC']];
const receipts=await Promise.all(parts.map(async([part,mpn])=>{
 const file=cache+'/'+part+'.raweasy.json';
 const raw=existsSync(file)?JSON.parse(readFileSync(file,'utf8')):await fetchEasyEDAComponent(part,{includeModelMetadata:true});
 writeFileSync(file,JSON.stringify(raw));
 if(raw.title!==mpn)throw Error('Wrong supplier identity '+part+': '+raw.title);
 const source=await convertRawEasyEdaToTs({rawEasy:raw});
 const path='imports/backlight/'+part+'.tsx';mkdirSync('imports/backlight',{recursive:true});
 writeFileSync(path,('// Public JLCEDA/EasyEDA Official Library; rights remain with respective owners.\n// '+part+' / '+mpn+'; isolated backlight study only.\n'+source).split(/\r?\n/).map(x=>x.trimEnd()).join('\n'));
 return {part,mpn,path,sha256:createHash('sha256').update(readFileSync(path)).digest('hex'),
  exported_symbol:source.match(/export const (\w+)/)?.[1],cad_reference_present:source.includes('cadModel='),carrier_applied:false};
}));
writeFileSync('evidence/display/backlight-driver/supplier-imports.json',JSON.stringify(receipts,null,2)+'\n');
console.log(JSON.stringify(receipts,null,2));
