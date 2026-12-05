"""Require exact named-net wire segments and via geometry across saved replay.

Core inserts zero-length wire records at vias during saved-path replay. They
carry no copper. Ignore only zero-length records and segment direction; require
every nonzero segment's exact endpoints, layer and width without tolerance.
The original baseline trace-record gate remains strict in its separate script.
"""
import collections
import hashlib
import json
import sys
from pathlib import Path

root = Path(__file__).resolve().parents[1]
before_path, after_path = (root / p for p in sys.argv[1:3])
refinement = '--usb5-dfm-refinement' in sys.argv
old_via = (2.974186016215458, 14.491209126671645)
new_via = (2.9671149484035926, 14.484138058859779)
if refinement:
    assert hashlib.sha256(before_path.read_bytes()).hexdigest() == 'd490769ad4e8bfdf8e75fb08252ae9b68bbf2203aad4630bdacc38491a5e1e3f'
def copper(path):
    rows = json.loads(path.read_text())
    nets = {r['source_net_id']: r['name'] for r in rows if r['type'] == 'source_net'}
    traces = {r['source_trace_id']: r for r in rows if r['type'] == 'source_trace'}
    wire, via = collections.Counter(), collections.Counter()
    trace_nets = {}
    for row in rows:
        if row['type'] != 'pcb_trace':
            continue
        source = row.get('source_trace_id')
        named = tuple(sorted(nets[n] for n in traces.get(source, {}).get('connected_source_net_ids', [])))
        named = named or (nets[source],) if source in nets else named
        assert named, ('Unidentified net', row['pcb_trace_id'])
        if refinement and path == before_path and named == ('USB_PORT5_OVERCURRENT_N',):
            for point in row['route']:
                if (point['x'], point['y']) == old_via:
                    point['x'], point['y'] = new_via
        trace_nets[row['pcb_trace_id']] = named
        for a, b in zip(row['route'], row['route'][1:]):
            if a['route_type'] == b['route_type'] == 'wire' and a['layer'] == b['layer']:
                p, q = (a['x'], a['y']), (b['x'], b['y'])
                if p != q:
                    wire[(named, a['layer'], a['width'], b['width'], *sorted((p, q)))] += 1
    moved = 0
    for row in rows:
        if row['type'] == 'pcb_via':
            if refinement and path == before_path and (row['x'], row['y']) == old_via:
                assert trace_nets.get(row.get('pcb_trace_id')) == ('USB_PORT5_OVERCURRENT_N',)
                row['x'], row['y'] = new_via
                moved += 1
            via[(row['x'], row['y'], row['hole_diameter'], row['outer_diameter'], tuple(row['layers']))] += 1
    if refinement and path == before_path:
        assert moved == 1, 'Refinement applies to exactly one newly added via'
    return wire, via
a, b = copper(before_path), copper(after_path)
assert not a[0] - b[0], 'Exact prior wire segment changed'
assert not a[1] - b[1], 'Exact prior via geometry changed'
if refinement:
    assert a == b, 'Only the documented new-via refinement is allowed'
report = {'result': 'PASS', 'baseline_sha256': hashlib.sha256(before_path.read_bytes()).hexdigest(),
          'input_sha256': hashlib.sha256(after_path.read_bytes()).hexdigest(),
          'exact_prior_named_net_wire_segments': sum(a[0].values()),
          'exact_prior_vias': sum(a[1].values()), 'geometric_tolerance_mm': 0,
          'ignored': 'Zero-length wire records and direction only; no removed or moved copper is allowed',
          'hardware_accepted': False}
if refinement:
    report['bounded_new_via_refinement'] = {'net': 'USB_PORT5_OVERCURRENT_N', 'old_xy': old_via,
        'new_xy': new_via, 'displacement_mm': .01, 'baseline_1_0_14_copper_changed': False,
        'reason': 'Current supplier 0.20 mm inner-layer hole-to-wire requirement'}
(after_path.parent / 'replay-copper-verification.json').write_text(json.dumps(report, indent=2) + '\n')
print(json.dumps(report, indent=2))
