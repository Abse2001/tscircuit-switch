import {fetchEasyEDAComponent, convertRawEasyEdaToTs} from 'easyeda';
import {writeFileSync,existsSync,readFileSync} from 'node:fs';
for (const [part,mpn,n] of [['C19273957','HC_FPC_0_5_50P_CSH20',50],['C49166976','HC_FPC_0_5_10P_FHH10',10]]) {
 const path=`evidence/jlcpcb/${part}.raweasy.json`;
 const raw=existsSync(path)?JSON.parse(readFileSync(path,'utf8')):await fetchEasyEDAComponent(part,{includeModelMetadata:true});
 writeFileSync(path,JSON.stringify(raw,null,2));
 const pinAttributes=Object.fromEntries(Array.from({length:n},(_,i)=>['pin'+(i+1),{}]));
 writeFileSync(`imports/${mpn}.tsx`,await convertRawEasyEdaToTs({rawEasy:raw,pinAttributes}));
 console.log(`Imported ${mpn} from ${part}`);
}
