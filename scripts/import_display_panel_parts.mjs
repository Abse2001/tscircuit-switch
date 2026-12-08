// Carrier DSI panel parts (Formike KWH070KQ40-F07): connector, TPS65105 bias supply, passives.
// JLCEDA/EasyEDA official library conversions; raw payloads kept in evidence/jlcpcb.
import {fetchEasyEDAComponent,convertRawEasyEdaToTs} from 'easyeda';
import {readFileSync,writeFileSync,existsSync,mkdirSync} from 'node:fs';
const parts=[['C2856808','FPC-05F-30PH20'],['C181658','TPS65105PWPR'],['C5378','CL21B224KBFNNNE'],['C45783','CL21A226MAQNNNE'],
 ['C1523','0402B102K500NT'],['C1604','0603B222K500NT'],['C1779','CL21A475KAQNNNE'],['C32949','CL05C100JB5NNNC'],['C25780','0402WGF3483TCE'],
 ['C25792','0402WGF4702TCE'],['C25793','0402WGF4993TCE'],['C26997','0402WGF2053TCE'],['C25756','0402WGF1502TCE'],['C25764','0402WGF2003TCE'],
 ['C25900','0402WGF4701TCE'],['C2930139','FRC0603F1R10TS']];
mkdirSync('imports/display',{recursive:true});const out=[];
for(const[part,mpn]of parts){
 const path=`evidence/jlcpcb/${part}.raweasy.json`;const raw=existsSync(path)?JSON.parse(readFileSync(path,'utf8')):await fetchEasyEDAComponent(part,{includeModelMetadata:true});
 writeFileSync(path,JSON.stringify(raw,null,2));if(!raw.title.replace(/[-_ ]/g,'').startsWith(mpn.replace(/[-_ ]/g,'').slice(0,8)))throw Error(`identity ${part}: ${raw.title}`);
 let ts=await convertRawEasyEdaToTs({rawEasy:raw});
 // project rule: no via in pad; the HTSSOP exposed pad is grounded through its PGND pins and planned vias beside it
 const n=(ts.match(/<via [^>]*\/>\n?/g)??[]).length;if(n){console.log(part,'dropping',n,'land-pattern vias');ts=ts.replace(/<via [^>]*\/>\n?/g,'');}
 writeFileSync(`imports/display/${part}.tsx`,`// ${part} / ${raw.title}: JLCEDA/EasyEDA official library conversion for the carrier DSI panel supply.\n`+ts);
 out.push({part,title:raw.title,symbol:ts.match(/export const (\w+)/)?.[1],obj:ts.match(/objUrl: "([^"]+)"/)?.[1]??null});console.log(part,raw.title,out.at(-1).symbol);
}
mkdirSync('evidence/display/dsi-panel',{recursive:true});
writeFileSync('evidence/display/dsi-panel/imports.json',JSON.stringify(out,null,1)+'\n');
