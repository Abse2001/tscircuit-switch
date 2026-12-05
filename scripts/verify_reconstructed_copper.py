"""Strict additive-copper gate: retain every baseline route, via, pad and net.

Usage: python verify_reconstructed_copper.py CANDIDATE [BASELINE]
Uses geometry and named electrical identities, independent of generated IDs.
"""
import collections
import gzip
import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
directory = ROOT / sys.argv[1]
baseline = ROOT / (sys.argv[2] if len(sys.argv) > 2 else 'evidence/recovery/pre-reconstruction-1.0.14.circuit.json.gz')
before_raw = gzip.decompress(baseline.read_bytes()) if baseline.suffix == '.gz' else (baseline / 'circuit.json').read_bytes()
raw = (directory / 'circuit.json').read_bytes()
before, after = json.loads(before_raw), json.loads(raw)

def canonical(rows):
    components = {r['source_component_id']: r['name'] for r in rows if r['type'] == 'source_component'}
    ports = {r['source_port_id']: r for r in rows if r['type'] == 'source_port'}
    pcb_ports = {r['pcb_port_id']: r for r in rows if r['type'] == 'pcb_port'}
    nets = {r['source_net_id']: r['name'] for r in rows if r['type'] == 'source_net'}
    pin_nets = collections.defaultdict(set)
    for trace in rows:
        if trace['type'] == 'source_trace':
            for p in trace.get('connected_source_port_ids', []):
                pin_nets[p].update(nets[n] for n in trace.get('connected_source_net_ids', []))
    def pin(source_port_id):
        port = ports[source_port_id]
        return components[port['source_component_id']], port.get('pin_number', port['name'])
    pads = {}
    for row in rows:
        if row['type'] not in ('pcb_smtpad', 'pcb_plated_hole'):
            continue
        identity = pin(pcb_ports[row['pcb_port_id']]['source_port_id'])
        pads[identity] = {k: v for k, v in row.items()
                          if not k.endswith('_id') and k not in ('port_hints', 'subcircuit_id')}
    trace_routes = collections.Counter(json.dumps([
        {k: v for k, v in point.items() if k not in ('start_pcb_port_id', 'end_pcb_port_id')}
        for point in row['route']], sort_keys=True)
        for row in rows if row['type'] == 'pcb_trace')
    vias = collections.Counter(json.dumps({k: row.get(k) for k in
        ('x', 'y', 'hole_diameter', 'outer_diameter', 'layers')}, sort_keys=True)
        for row in rows if row['type'] == 'pcb_via')
    pin_map = {pin(p): sorted(n) for p, n in pin_nets.items()}
    board = next(r for r in rows if r['type'] == 'pcb_board')
    board = {k: v for k, v in board.items() if not k.endswith('_id')}
    return pads, trace_routes, vias, pin_map, board

a, b = canonical(before), canonical(after)
assert a[0] == b[0], 'Conductive pad geometry changed'
assert a[3] == b[3], 'Pin/net identities changed'
assert a[4] == b[4], 'Board geometry or rules changed'
assert not a[1] - b[1], 'Baseline trace copper removed or modified'
assert not a[2] - b[2], 'Baseline via geometry removed or modified'
digest = hashlib.sha256(raw).hexdigest()
checks = json.loads((directory / 'independent-checks.json').read_text())
ground = json.loads((directory / 'ground-islands.json').read_text())
acceptance = json.loads((directory / 'acceptance.json').read_text())
assert checks['input_sha256'] == ground['input_sha256'] == digest, 'Stale checks'
assert acceptance['phase_candidate_passes'], 'Independent routing candidate rejected'
assert ground['ground_ports'] == 343 and ground['disconnected_ground_ports'] == 0, 'Ground continuity regressed'
report = {'result': 'PASS', 'input_sha256': digest,
          'baseline_sha256': hashlib.sha256(before_raw).hexdigest(),
          'baseline_traces_preserved': sum(a[1].values()),
          'baseline_vias_preserved': sum(a[2].values()), 'pads_unchanged': len(a[0]),
          'all_pin_nets_unchanged': True, 'board_and_rules_unchanged': True,
          'added_traces': sum((b[1] - a[1]).values()), 'added_vias': sum((b[2] - a[2]).values()),
          'ground_ports_connected': 343,
          'remaining_findings': acceptance['remaining_port_connectivity_findings'],
          'hardware_accepted': False}
(directory / 'preservation-verification.json').write_text(json.dumps(report, indent=2) + '\n')
print(json.dumps(report, indent=2))
