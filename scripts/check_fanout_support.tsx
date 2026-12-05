// Isolated capability probe for the pinned core; no carrier copper is changed.
import {Circuit} from '@tscircuit/core';
import {mkdirSync, writeFileSync} from 'node:fs';
import {runAllRoutingChecks, runAllPlacementChecks} from '@tscircuit/checks';

const circuit = new Circuit();
circuit.schematicDisabled = true;
circuit.add(<board width="30mm" height="20mm" layers={4} thickness="1.6mm"
  autorouter="default" routeRemaining={false} allowBlindAndBuriedVias={false}
  pcbStyle={{viaPadDiameter: .45, viaHoleDiameter: .3}} minTraceWidth="0.1mm"
  minViaPadDiameter="0.45mm" minViaHoleDiameter="0.3mm"
  minTraceToPadEdgeClearance="0.12mm" minViaEdgeToPadEdgeClearance="0.15mm">
  <chip name="U1" pcbX={-5} pinLabels={{pin1: 'STATUS'}} footprint={<footprint>
    <smtpad portHints={['pin1']} pcbX={0} pcbY={0} width="0.3mm" height="0.8mm" shape="rect"/>
  </footprint>}/>
  <chip name="U2" pcbX={5} pinLabels={{pin1: 'STATUS'}} footprint={<footprint>
    <smtpad portHints={['pin1']} pcbX={0} pcbY={0} width="0.3mm" height="0.8mm" shape="rect"/>
  </footprint>}/>
  <net name="STATUS" connectsTo={['.U1 > .pin1', '.U2 > .pin1']}/>
  <autoroutingphase name="fanout-probe" phaseIndex={0} autorouter="fanout"
    connections={['.U1 > .pin1']} fanoutBoundaryPadding="1mm" fanoutRoutingLayers={['top', 'inner2']}/>
  <autoroutingphase name="fanout-completion-probe" phaseIndex={1} connections={['.U2 > .pin1']}/>
</board>);
await circuit.renderUntilSettled();
const json = circuit.getCircuitJson();
const routing = await runAllRoutingChecks(json);
const placement = await runAllPlacementChecks(json);
const out = 'evidence/fanout-review';
mkdirSync(out, {recursive: true});
writeFileSync(out + '/capability-probe.circuit.json', JSON.stringify(json, null, 2));
writeFileSync(out + '/capability-probe.json', JSON.stringify({
  core_version: '0.0.2502', test: 'Source-only fanout followed by default-router completion',
  traces: json.filter(x => x.type === 'pcb_trace').length,
  vias: json.filter(x => x.type === 'pcb_via').length,
  native_errors: json.filter(x => x.type.endsWith('_error')),
  independent_errors: [...routing, ...placement].filter(x => x.type.endsWith('_error')),
  carrier_changed: false, hardware_accepted: false,
}, null, 2));
console.log(JSON.stringify({traces: json.filter(x => x.type === 'pcb_trace').length,
  routing_errors: routing.filter(x => x.type.endsWith('_error')).length}));
