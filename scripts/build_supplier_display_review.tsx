import {Circuit} from '@tscircuit/core';
import {writeFileSync,mkdirSync} from 'node:fs';
import Board from '../circuits/supplier-display-review';
const c=new Circuit();c.schematicDisabled=true;c.add(<Board/>);await c.renderUntilSettled();const j=c.getCircuitJson();
const cad=j.filter(x=>x.type==='cad_component');if(cad.length!==1||!cad[0].model_obj_url?.endsWith('ER-TFT070-6-supplier.obj'))throw Error('Supplier CAD record missing');
mkdirSync('dist/supplier-display-review',{recursive:true});writeFileSync('dist/supplier-display-review/circuit.json',JSON.stringify(j,null,2));console.log('Original supplier CAD exported in separate unfolded review; installation not accepted');
