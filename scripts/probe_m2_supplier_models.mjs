import {fetchEasyEDAComponent,convertRawEasyEdaToTs} from 'easyeda';
import {writeFileSync} from 'node:fs';
for(const [part,name] of [['C841661','APCI0107_P001A'],['C52766481','MLD_NGFF_M_3_2H']]){
 const raw=await fetchEasyEDAComponent(part,{includeModelMetadata:true});
 writeFileSync(`evidence/jlcpcb/${part}.raweasy.json`,JSON.stringify(raw,null,2));
 const source=await convertRawEasyEdaToTs({rawEasy:raw});writeFileSync(`imports/${name}.tsx`,source);
 console.log(JSON.stringify({part,title:raw.title,hasObj:source.includes('objUrl'),hasStep:source.includes('stepUrl'),status:'Not substituted; sourcing, mechanical fit and board validation required'}));
}
