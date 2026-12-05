// Public library metadata only; never exports accounts, auth or raw responses.
import {fetchEasyEDAComponent,convertRawEasyEdaToTs} from 'easyeda';
import {writeFileSync} from 'node:fs';import {createHash} from 'node:crypto';
const queries=[];
for(const part of ['C841645','C28642215','C22399950']){
 try{const raw=await fetchEasyEDAComponent(part,{includeModelMetadata:true});const converted=await convertRawEasyEdaToTs({rawEasy:raw});queries.push({part,title:raw.title,converted_source_sha256:createHash('sha256').update(converted).digest('hex'),converted_cad_model_present:/cadModel\s*=/.test(converted),status:/cadModel\s*=/.test(converted)?'MODEL_AVAILABLE_REQUIRES_REAL_LOAD_VERIFICATION':'LIBRARY_QUERY_SUCCEEDED_NO_CONVERTED_MODEL'});}
 catch(e){queries.push({part,status:'QUERY_FAILED',error:String(e)});}
}
const out={checked_date:'2026-12-05',public_source:'https://easyeda.com/api/components/search',scope:'Exact J30 and U62 plus same-package TLV757 comparison; no alternate part installed; no model substituted',queries,hardware_accepted:false};
writeFileSync('evidence/cad-recovery/remaining-model-queries.json',JSON.stringify(out,null,2)+'\n');const j30=queries.find(x=>x.part==='C841645');writeFileSync('evidence/cad-recovery/j30-latest-query.json',JSON.stringify({...j30,missing_model_status_unchanged:!j30.converted_cad_model_present},null,2)+'\n');console.log(JSON.stringify(out));
