"""Reconstruct the lost control batch from the hash-verified 1.0.14 source.

No endpoints, component placement, existing paths, or board rules are changed.
Run before route_control_reconstruction.tsx. Saved paths are replayed on reruns.
"""
import collections
import gzip
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
baseline = ROOT / 'evidence/recovery/pre-reconstruction-1.0.14.circuit.json.gz'
raw = gzip.decompress(baseline.read_bytes()) if baseline.exists() else (ROOT / 'dist/index/circuit.json').read_bytes()
assert hashlib.sha256(raw).hexdigest() == '987774e0af4d30655024db065cf71d7ab5f957847c8574e50bd2619ce0b29b5b'
j = json.loads(raw)
components = {x['source_component_id']: x['name'] for x in j if x['type'] == 'source_component'}
ports = {x['source_port_id']: x for x in j if x['type'] == 'source_port'}
nets = {x['source_net_id']: x['name'] for x in j if x['type'] == 'source_net'}
endpoints = collections.defaultdict(set)
for trace in j:
    if trace['type'] != 'source_trace':
        continue
    for net in trace.get('connected_source_net_ids', []):
        for port_id in trace.get('connected_source_port_ids', []):
            port = ports[port_id]
            endpoints[nets[net]].add((components[port['source_component_id']], port['pin_number']))
selected = ['AON_FAULT_N', 'CTRL_RUN',
            'HAPTIC_DRIVER_ENABLE', 'USB_PORT5_OVERCURRENT_N', 'USB_PORT5_POWER_EN']
plan = json.loads((ROOT / 'evidence/audio/rework-routing-plan.json').read_text())
start = max(p.get('phaseIndex', -1) for p in plan['phases']) + 1
phases = [{'name': 'reconstructed-' + net.lower().replace('_', '-'),
           'phaseIndex': start + [0, 2, 3, 4, 5][i], 'nets': [net],
           'connections': [f'.{ref} > .pin{pin}' for ref, pin in sorted(endpoints[net])]}
          for i, net in enumerate(selected)]
assert all(len(p['connections']) >= 2 for p in phases)
plan['phases'] += phases
plan['status'] = 'Reconstructed candidate; independent checks and physical ground required before promotion'
plan['baseline_circuit_sha256'] = hashlib.sha256(raw).hexdigest()
plan['deferred_reconstruction'] = ['CTRL_BTN_LEFT_STICK_CLICK_N: ground island regression; no accepted replacement']
directory = ROOT / 'evidence/control-reconstruction'
directory.mkdir(exist_ok=True)
(directory / 'routing-plan.json').write_text(json.dumps(plan, indent=2) + '\n')
source = ['import React, {Children, cloneElement} from "react";',
          'import {readFileSync, existsSync} from "node:fs";',
          'import Board from "./baselines/1.0.14/index";',
          'export default () => { const base = Board(); return cloneElement(base, {}, ...Children.toArray(base.props.children),']
for p in phases:
    path = 'dist/control-reconstruction/checkpoints/' + p['name'] + '.paths.json'
    source.append('<autoroutingphase name=' + json.dumps(p['name']) + ' phaseIndex={' + str(p['phaseIndex']) +
                  '} connections={' + json.dumps(p['connections']) + '} pcbTracePaths={existsSync(' +
                  json.dumps(path) + ') ? JSON.parse(readFileSync(' + json.dumps(path) + ', "utf8")) : undefined}/>,')
ground_path = ROOT / 'evidence/control-reconstruction/ground-repair.json'
if ground_path.exists():
    for via in json.loads(ground_path.read_text())['vias']:
        source.append('<via name=' + json.dumps(via['name']) + ' pcbX={' + str(via['x']) +
                      '} pcbY={' + str(via['y']) + '} holeDiameter="0.3mm" outerDiameter="0.45mm"' +
                      ' fromLayer="top" toLayer="bottom" connectsTo="net.GND" tented="both_sides"/>,')
source.append('); };')
(ROOT / 'studies/control-reconstruction.tsx').write_text('\n'.join(source) + '\n')
print(json.dumps({'reconstructed_nets': selected, 'new_phases': len(phases), 'first_phase_index': start}))
