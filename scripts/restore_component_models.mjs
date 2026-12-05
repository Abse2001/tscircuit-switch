import {fetchEasyEDAComponent,convertRawEasyEdaToTs} from 'easyeda';
import {readFileSync,writeFileSync,mkdirSync,existsSync} from 'node:fs';
import ts from 'typescript';
const j=JSON.parse(readFileSync('dist/index/circuit.json','utf8'));
const cad=new Map(j.filter(x=>x.type==='cad_component').map(x=>[x.source_component_id,x]));
const exact={U10:'C478081',U15:'C40256',U20:'C485546',U21:'C485546',U50:'C129313',J1:'C424649',J2:'C424649',Y10:'C596897',L15:'C2041716'};
const passives={simple_resistor:{10000:'C25744',100000:'C25741',12000:'C25752'},simple_capacitor:{'1e-7':'C1525','0.0000022':'C23630','0.00001':'C15850','0.000022':'C12891','3.3e-11':'C431659'}};
const targets=j.filter(x=>x.type==='source_component'&&x.name!=='ImportedBoard'&&!['model_obj_url','model_glb_url','model_step_url','model_stl_url'].some(k=>cad.get(x.source_component_id)?.[k])).map(c=>({component:c,part:c.supplier_part_numbers?.jlcpcb?.[0]||exact[c.name]||passives[c.ftype]?.[String(c.resistance??c.capacitance)]}));
mkdirSync('imports/models',{recursive:true});mkdirSync('evidence/jlcpcb',{recursive:true});
let report=existsSync('evidence/model-imports.json')?JSON.parse(readFileSync('evidence/model-imports.json','utf8')):[];
for(const part of [...new Set(targets.map(x=>x.part).filter(Boolean))]){
 if(report.some(x=>x.part===part&&x.model))continue;
 try{
  const p=`evidence/jlcpcb/${part}.raweasy.json`;
  const raw=existsSync(p)?JSON.parse(readFileSync(p,'utf8')):await fetchEasyEDAComponent(part,{includeModelMetadata:true});
  writeFileSync(p,JSON.stringify(raw,null,2));
  const text=await convertRawEasyEdaToTs({rawEasy:raw});writeFileSync(`imports/models/${part}.tsx`,text);
  const ast=ts.createSourceFile('part.tsx',text,ts.ScriptTarget.Latest,true,ts.ScriptKind.TSX);let model;
  function walk(n){if(ts.isJsxAttribute(n)&&n.name.text==='cadModel'&&n.initializer&&ts.isJsxExpression(n.initializer)){const t=n.initializer.expression?.getText(ast);if(t&&t.startsWith('{'))model=Function('return ('+t+')')();}ts.forEachChild(n,walk);}walk(ast);
  report=report.filter(x=>x.part!==part);report.push({part,title:raw.title||raw.dataStr?.head?.c_para?.name||null,model:model||null});console.log(part,model?'MODEL':'NO MODEL');
 }catch(e){report=report.filter(x=>x.part!==part);report.push({part,error:String(e)});console.log(part,String(e));}
 writeFileSync('evidence/model-imports.json',JSON.stringify(report,null,2)+'\n');
}
writeFileSync('evidence/model-targets.json',JSON.stringify(targets.map(x=>({name:x.component.name,part:x.part||null})),null,2)+'\n');
