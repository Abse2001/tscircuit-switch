import {Circuit} from '@tscircuit/core';
import {writeFileSync, mkdirSync} from 'node:fs';
import {convertCircuitJsonToPcbSvg} from 'circuit-to-svg';
import Board from '../studies/control-reconstruction';

const out = 'dist/control-reconstruction';
mkdirSync(out + '/checkpoints', {recursive: true});
const circuit = new Circuit();
circuit.schematicDisabled = true;
for (const event of ['autorouting:start', 'autorouting:end', 'autorouting:error'] as const) {
  circuit.on(event, (e: any) => {
    console.log(JSON.stringify({event, phase: e.phaseName, router: e.autorouterName, error: e.error?.message}));
    if (event === 'autorouting:end' && e.autorouterName !== 'precomputed' && e.pcbTracePaths && e.phaseName?.startsWith('reconstructed-')) {
      writeFileSync(out + '/checkpoints/' + e.phaseName + '.paths.json', JSON.stringify(e.pcbTracePaths));
    }
  });
}
circuit.add(<Board/>);
await circuit.renderUntilSettled();
const json = circuit.getCircuitJson();
writeFileSync(out + '/circuit.json', JSON.stringify(json, null, 2));
writeFileSync(out + '/pcb.svg', convertCircuitJsonToPcbSvg(json, {width: 1800, height: 900}));
console.log(JSON.stringify({traces: json.filter(x => x.type === 'pcb_trace').length,
  vias: json.filter(x => x.type === 'pcb_via').length,
  errors: json.filter(x => x.type.endsWith('_error')).length}));
