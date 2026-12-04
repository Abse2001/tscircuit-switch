import {fetchEasyEDAComponent, convertRawEasyEdaToTs} from 'easyeda';
import {writeFileSync,existsSync,readFileSync} from 'node:fs';
for (const [part,mpn] of [['C2876593','BQ25798RQMR'],['C7498841','TPS61288LRQQR']]) {
 const path=`evidence/jlcpcb/${part}.raweasy.json`;
 const raw=existsSync(path)?JSON.parse(readFileSync(path,'utf8')):await fetchEasyEDAComponent(part,{includeModelMetadata:true});
 writeFileSync(path,JSON.stringify(raw,null,2));
 const pinAttributes=Object.fromEntries(Array.from({length:part==='C2876593'?29:11},(_,i)=>['pin'+(i+1),{}]));
 if(part==='C2876593'){pinAttributes.pin2={requiresPower:true};pinAttributes.pin3={requiresPower:true};pinAttributes.pin27={requiresGround:true};}
 else {pinAttributes.pin3={requiresGround:true};pinAttributes.pin7={requiresPower:true};pinAttributes.pin10={requiresGround:true};} // VCC pin11 is an OUTPUT, not an external supply input.
 const source=await convertRawEasyEdaToTs({rawEasy:raw,pinAttributes});
 writeFileSync(`imports/${mpn}.tsx`,source);
 console.log(`Imported ${mpn} from ${part}`);
}
