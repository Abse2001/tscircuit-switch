import {Circuit} from '@tscircuit/core';
import {mkdirSync, writeFileSync} from 'node:fs';
import {convertCircuitJsonToPcbSvg} from 'circuit-to-svg';
import Board from '../studies/haptic-supply';
const circuit = new Circuit();
circuit.schematicDisabled = true;
circuit.add(<Board/>);
await circuit.renderUntilSettled();
const rows = circuit.getCircuitJson();
if(rows.filter(x=>x.type==='pcb_trace').length!==359)throw new Error('Unexpected haptic routing count; inspect native autorouting errors');
const out = 'dist/haptic-supply';
mkdirSync(out, {recursive: true});
writeFileSync(out + '/circuit.json', JSON.stringify(rows, null, 2));
writeFileSync(out + '/pcb.svg', convertCircuitJsonToPcbSvg(rows, {width: 1800, height: 900}));
console.log(JSON.stringify({traces: rows.filter(x => x.type === 'pcb_trace').length,
  vias: rows.filter(x => x.type === 'pcb_via').length, errors: rows.filter(x => x.type.endsWith('_error')).length}));
