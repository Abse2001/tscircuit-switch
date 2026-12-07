// Carrier display bridge + LCD bias parts (JLCEDA/EasyEDA official library conversions; raw payloads kept in evidence/jlcpcb).
import {fetchEasyEDAComponent,convertRawEasyEdaToTs} from 'easyeda';
import {readFileSync,writeFileSync,existsSync,mkdirSync} from 'node:fs';
const parts=[['C246085','ICN6211'],['C140349','TPS65150PWPR'],['C8592','BAT54S KL4'],['C132339','0402WGF5603TCE'],['C25798','0402WGF7502TCE'],
 ['C122545','0402WGF7503TCE'],['C25755','0402WGF1503TCE'],['C25796','0402WGF5602TCE'],['C25778','0402WGF3303TCE'],['C25760','0402WGF1803TCE'],
 ['C7419419','FCC0603B334K500CT'],['C16772','CL05B224KO5NNNC'],['C70464','CL05C220JB5NNNC'],['C84703','CL05B222KB5NNNC'],['C14442','CL05B102KB5NNNC']];
mkdirSync('imports/display',{recursive:true});const out=[];
for(const[part,mpn]of parts){
 const path=`evidence/jlcpcb/${part}.raweasy.json`;const raw=existsSync(path)?JSON.parse(readFileSync(path,'utf8')):await fetchEasyEDAComponent(part,{includeModelMetadata:true});
 writeFileSync(path,JSON.stringify(raw,null,2));if(raw.title!==mpn&&!raw.title.startsWith(mpn.split(' ')[0]))throw Error(`identity ${part}: ${raw.title}`);
 let ts=await convertRawEasyEdaToTs({rawEasy:raw});
 // project rule: no via in pad. The TPS65150 land pattern carries ten thermal vias inside its exposed pad; they are
 // dropped here and the pad is grounded by planned vias beside it instead.
 if(part==='C140349'){const n=(ts.match(/<via [^>]*\/>\n?/g)??[]).length;if(n!==10)throw Error('unexpected TPS65150 vias '+n);ts=ts.replace(/<via [^>]*\/>\n?/g,'');}writeFileSync(`imports/display/${part}.tsx`,`// ${part} / ${raw.title}: JLCEDA/EasyEDA official library conversion for the carrier display bridge and LCD bias.\n`+ts);
 out.push({part,title:raw.title,symbol:ts.match(/export const (\w+)/)?.[1],obj:ts.match(/objUrl: "([^"]+)"/)?.[1]??null});console.log(part,raw.title,out.at(-1).symbol);
}
writeFileSync('evidence/display/bridge-bias/imports.json',JSON.stringify(out,null,1)+'\n');
