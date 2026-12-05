// Public supplier conversion; full library payload remains in the private task cache.
import {fetchEasyEDAComponent,convertRawEasyEdaToTs}from'easyeda';
import{writeFileSync,readFileSync,existsSync,mkdirSync}from'node:fs';import{createHash}from'node:crypto';
const part='C861489',cache='/workspace/task-private/supplier-library/'+part+'.raweasy.json';mkdirSync('/workspace/task-private/supplier-library',{recursive:true});
const raw=existsSync(cache)?JSON.parse(readFileSync(cache)):await fetchEasyEDAComponent(part,{includeModelMetadata:true});writeFileSync(cache,JSON.stringify(raw));
const converted=await convertRawEasyEdaToTs({rawEasy:raw});if(!converted.includes('RT0603BRD075K76L'))throw new Error('Supplier identity mismatch');
const path='imports/RT0603BRD075K76L.tsx',source='// Public JLCEDA/EasyEDA Official Library. Rights remain with the respective owners.\n// https://easyeda.com/ | https://lceda.cn/ | https://jlcpcb.com/partdetail/'+part+'\n'+converted;
writeFileSync(path,source.split('\n').map(x=>x.trimEnd()).join('\n'));
const receipt={part,manufacturer_part_number:'RT0603BRD075K76L',title:raw.title,path,sha256:createHash('sha256').update(readFileSync(path)).digest('hex'),cad_reference_present:converted.includes('cadModel='),catalog_resistance_ohms:5760,catalog_tolerance_fraction:.001,catalog_TCR_per_C:.000025,ratings_temperature_aging_stock_and_assembly_not_qualified:true,hardware_accepted:false};
writeFileSync('evidence/power/fault-separated-boost/supplier-import.json',JSON.stringify(receipt,null,2)+'\n');console.log(JSON.stringify(receipt));
