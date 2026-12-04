import {readFileSync,writeFileSync} from 'node:fs';
import {convertCircuitJsonToTscircuit} from 'circuit-json-to-tscircuit';
import ts from 'typescript';
const j=JSON.parse(readFileSync('dist/reconstructed.circuit.json','utf8'));
const components=new Map(j.filter(x=>x.type==='source_component').map(x=>[x.name,x]));
const raw=convertCircuitJsonToTscircuit(j,{componentName:'HandheldCarrierReconstructed'});
const source=ts.createSourceFile('index.tsx',raw,ts.ScriptTarget.Latest,true,ts.ScriptKind.TSX);
const expression=value=>{
 if(value===null)return ts.factory.createNull();
 if(typeof value==='string')return ts.factory.createStringLiteral(value);
 if(typeof value==='number')return value<0?ts.factory.createPrefixUnaryExpression(ts.SyntaxKind.MinusToken,ts.factory.createNumericLiteral(-value)):ts.factory.createNumericLiteral(value);
 if(typeof value==='boolean')return value?ts.factory.createTrue():ts.factory.createFalse();
 if(Array.isArray(value))return ts.factory.createArrayLiteralExpression(value.map(expression));
 return ts.factory.createObjectLiteralExpression(Object.entries(value).map(([k,v])=>ts.factory.createPropertyAssignment(ts.factory.createStringLiteral(k),expression(v))));
};
const attr=(key,value)=>ts.factory.createJsxAttribute(ts.factory.createIdentifier(key),ts.factory.createJsxExpression(undefined,expression(value)));
const typeMap={simple_resistor:['resistor','resistance'],simple_capacitor:['capacitor','capacitance'],simple_inductor:['inductor','inductance']};
const restored=[];
const transformed=ts.transform(source,[context=>{
 const visit=node=>{
  if(ts.isJsxSelfClosingElement(node)&&node.tagName.getText(source)==='chip'){
   const nameAttr=node.attributes.properties.find(x=>ts.isJsxAttribute(x)&&x.name.getText(source)==='name');
   const name=nameAttr?.initializer&&ts.isStringLiteral(nameAttr.initializer)?nameAttr.initializer.text:null;
   const c=components.get(name);
   if(c){
    const values={};let tag='chip';
    if(typeMap[c.ftype]){const [t,key]=typeMap[c.ftype];tag=t;values[key]=c[key];restored.push({name,ftype:c.ftype,value:c[key]});}
    if(c.manufacturer_part_number)values.manufacturerPartNumber=c.manufacturer_part_number;
    if(c.supplier_part_numbers)values.supplierPartNumbers=c.supplier_part_numbers;
    const pinAttributes={};
    for(const p of j.filter(x=>x.type==='source_port'&&x.source_component_id===c.source_component_id)){
     const a={};for(const [from,to] of Object.entries({requires_power:'requiresPower',requires_ground:'requiresGround',do_not_connect:'doNotConnect',is_passive:'isPassive'}))if(p[from]!==undefined)a[to]=p[from];
     if(Object.keys(a).length)pinAttributes['pin'+p.pin_number]=a;
    }
    if(Object.keys(pinAttributes).length)values.pinAttributes=pinAttributes;
    const props=node.attributes.properties.filter(x=>!ts.isJsxAttribute(x)||(!(x.name.getText(source) in values)&&!(tag!=='chip'&&['noSchematicRepresentation','pinLabels'].includes(x.name.getText(source)))));
    props.push(...Object.entries(values).map(([k,v])=>attr(k,v)));
    return ts.visitEachChild(ts.factory.updateJsxSelfClosingElement(node,ts.factory.createIdentifier(tag),node.typeArguments,ts.factory.createJsxAttributes(props)),visit,context);
   }
  }
  if(ts.isJsxSelfClosingElement(node)){
   const tag=node.tagName.getText(source);
   const removals=new Set();
   if(tag==='platedhole')removals.add('height'); // redundant unsupported prop; hole/outer dimensions retained
   if(tag==='silkscreenrect'){
    const r=node.attributes.properties.find(x=>ts.isJsxAttribute(x)&&x.name.getText(source)==='pcbRotation');
    if(r){if(!ts.isStringLiteral(r.initializer)||r.initializer.text!=='0deg')throw Error('Nonzero silk rotation needs explicit geometry conversion');removals.add('pcbRotation');}
   }
   if(removals.size)return ts.factory.updateJsxSelfClosingElement(node,node.tagName,node.typeArguments,ts.factory.createJsxAttributes(node.attributes.properties.filter(x=>!ts.isJsxAttribute(x)||!removals.has(x.name.getText(source)))));
  }
  return ts.visitEachChild(node,visit,context);
 };
 return root=>ts.visitNode(root,visit);
}]);
writeFileSync('index.tsx',ts.createPrinter({newLine:ts.NewLineKind.LineFeed}).printFile(transformed.transformed[0]));
transformed.dispose();
writeFileSync('dist/restored-component-types.json',JSON.stringify({restored},null,2));
console.log(`Restored types and values for ${restored.length} passive components`);
