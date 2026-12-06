// Public component metadata; raw supplier payload remains outside the repository.
import{fetchEasyEDAComponent,convertRawEasyEdaToTs}from'easyeda';
import{readFileSync,writeFileSync,existsSync,mkdirSync}from'node:fs';import{createHash}from'node:crypto';
const dir='/workspace/task-private/supplier-library',part='C3662799';mkdirSync(dir,{recursive:true});
const file=dir+'/'+part+'.raweasy.json';const raw=existsSync(file)?JSON.parse(readFileSync(file,'utf8')):await fetchEasyEDAComponent(part,{includeModelMetadata:true});
if(raw.title!=='TPS259470ARPWR')throw Error('Wrong exact eFuse identity '+raw.title);
const privateRaw=JSON.stringify(raw,null,2);writeFileSync(file,privateRaw);
const ts='// JLCEDA/EasyEDA Official Library; rights belong to the original providers.\n// https://lceda.cn/ | https://easyeda.com | https://jlcpcb.com/partdetail/'+part+'\n// Isolated candidate only. Pinout, land pattern, protection and thermal checks required.\n'+await convertRawEasyEdaToTs({rawEasy:raw});
writeFileSync('imports/TPS259470ARPWR.tsx',ts);mkdirSync('evidence/usb-pd/input-efuse',{recursive:true});
const receipt={part,mpn:raw.title,public_library:'JLCEDA/EasyEDA Official Library',source_url:'https://jlcpcb.com/partdetail/'+part,private_raw_sha256:createHash('sha256').update(privateRaw).digest('hex'),converted_source_sha256:createHash('sha256').update(ts).digest('hex'),converted_model_reference_present:/cadModel\s*=/.test(ts),raw_payload_public:false,carrier_installed:false,power_and_hardware_accepted:false};
writeFileSync('evidence/usb-pd/input-efuse/import-receipt.json',JSON.stringify(receipt,null,2)+'\n');console.log(JSON.stringify(receipt));
