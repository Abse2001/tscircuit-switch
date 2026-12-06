// Anonymous supplier import; raw supplier payload remains outside this repository.
import{fetchEasyEDAComponent,convertRawEasyEdaToTs}from'easyeda';
import{writeFileSync,mkdirSync}from'node:fs';import{createHash}from'node:crypto';
const part='C183104',raw=await fetchEasyEDAComponent(part,{includeModelMetadata:true}),text=JSON.stringify(raw);
mkdirSync('/workspace/task-private/charger-series-reference',{recursive:true});writeFileSync('/workspace/task-private/charger-series-reference/C183104.raweasy.json',text);
if(!raw.title.includes('REF3312AIDBZR'))throw Error('Wrong supplier component');
const ts=await convertRawEasyEdaToTs({rawEasy:raw});writeFileSync('imports/REF3312AIDBZR.tsx','// Source: JLCEDA/EasyEDA Official Library. Copyright and related rights belong to JLCEDA/EasyEDA.\n// https://lceda.cn/ | https://easyeda.com | https://jlcpcb.com/partdetail/C183104\n// Converted component for isolated charger study; raw supplier payload is not redistributed.\n'+ts);
writeFileSync('evidence/power/charger-series-reference/supplier-import.json',JSON.stringify({part,title:raw.title,raw_response_sha256:createHash('sha256').update(text).digest('hex'),converted_sha256:createHash('sha256').update(ts).digest('hex'),supplier_url:'https://jlcpcb.com/partdetail/TexasInstruments-REF3312AIDBZR/C183104',carrier_installed:false,hardware_accepted:false},null,2)+'\n');console.log(JSON.stringify({part,title:raw.title}));
