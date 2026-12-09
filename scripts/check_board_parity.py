"""Proves the TSX project (board/, built to dist/board/circuit.json) is the routed build (dist/carrier-display).

Every element tscircuit emits for the routed design must be in the TSX build, at the same position among the
non-schematic elements, with the same id and the same content: parts, ports, nets, source traces, pads, holes, pcb
traces (ids, source_trace_id, every route point), vias (ids, layers, net keys), copper pours, silkscreen, errors and
warnings. The only differences allowed are the ones the schematic overlay asks for, listed in ALLOWED below.

Usage: python3 scripts/check_board_parity.py [routed circuit.json] [board circuit.json]     (exit 1 on any difference)
"""
import json, sys, collections, hashlib
from pathlib import Path
R = Path(__file__).resolve().parents[1]
A = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 and not sys.argv[1].startswith('--') else R / 'dist/carrier-display/circuit.json'
B = Path(sys.argv[2]).resolve() if len(sys.argv) > 2 and not sys.argv[1].startswith('--') else R / 'dist/board/circuit.json'
a = json.loads(A.read_text()); b = json.loads(B.read_text())

# (element type, key): keys the schematic overlay may add or change, and why
ALLOWED = {
 ('source_port', 'requires_power'): 'pinAttributes for the schematic pin checks',
 ('source_port', 'requires_ground'): 'pinAttributes for the schematic pin checks',
 ('source_port', 'is_passive'): 'pinAttributes for the schematic pin checks',
 ('source_port', 'must_be_connected'): 'pinAttributes for the schematic pin checks',
 ('source_board', 'title'): 'board title',
}
# element types that exist only because the schematic is drawn (the routed build renders with the schematic off)
def schematic_only(e): return e['type'].startswith('schematic_') or e['type'] in SCHEMATIC_TYPES
SCHEMATIC_TYPES = set()
if '--schematic-types' in sys.argv: SCHEMATIC_TYPES = set(sys.argv[sys.argv.index('--schematic-types') + 1].split(','))

# warnings the overlay's pin attributes answer (fewer in the TSX build is the point; more would be a problem)
RESOLVED = ('source_component_pins_underspecified_warning', 'source_no_ground_pin_defined_warning', 'source_no_power_pin_defined_warning')
import re
def norm(e):   # tscircuit prints its internal render id in messages (<chip#2763 ...>); the sheets shift that counter
    return {k: re.sub(r'#\d+', '#', v) if k == 'message' and isinstance(v, str) else v for k, v in e.items()}
def idkey(e): return next((e[k] for k in (e['type'] + '_id',) if k in e), None)
fa = [norm(e) for e in a if not schematic_only(e)]; fb = [norm(e) for e in b if not schematic_only(e)]
resolved = {t: [sum(e['type'] == t for e in fa), sum(e['type'] == t for e in fb)] for t in RESOLVED}
fa = [e for e in fa if e['type'] not in RESOLVED]; fb = [e for e in fb if e['type'] not in RESOLVED]
extra_a = collections.Counter(e['type'] for e in a if schematic_only(e))
extra_b = collections.Counter(e['type'] for e in b if schematic_only(e))
ca = collections.Counter(e['type'] for e in fa); cb = collections.Counter(e['type'] for e in fb)
problems = []; allowed_hits = collections.Counter()
for t in sorted(set(ca) | set(cb)):
    if ca[t] != cb[t]: problems.append({'count': t, 'routed': ca[t], 'board': cb[t]})
# compare per type in order (a type's elements keep their order; the schematic may interleave its own elements)
pa = collections.defaultdict(list); pb = collections.defaultdict(list)
for e in fa: pa[e['type']].append(e)
for e in fb: pb[e['type']].append(e)
diff_keys = collections.Counter()
for t in pa:
    for i, (x, y) in enumerate(zip(pa[t], pb[t])):
        if x == y: continue
        for k in sorted(set(x) | set(y)):
            if x.get(k, '<absent>') == y.get(k, '<absent>'): continue
            if (t, k) in ALLOWED: allowed_hits[f'{t}.{k}'] += 1; continue
            diff_keys[f'{t}.{k}'] += 1
            if len(problems) < 60: problems.append({'type': t, 'index': i, 'id': idkey(x), 'key': k, 'routed': json.dumps(x.get(k, '<absent>'))[:160], 'board': json.dumps(y.get(k, '<absent>'))[:160]})
# overall order of the non-schematic elements
order_same = [(e['type'], idkey(e)) for e in fa] == [(e['type'], idkey(e)) for e in fb]
ids = lambda t, k: [e.get(k) for e in pa[t]] == [e.get(k) for e in pb[t]]
out = {
 'routed': {'file': str(A.relative_to(R)), 'sha256': hashlib.sha256(A.read_bytes()).hexdigest(), 'elements': len(fa)},
 'board': {'file': str(B.relative_to(R)), 'sha256': hashlib.sha256(B.read_bytes()).hexdigest(), 'elements': len(fb), 'schematic_elements': dict(extra_b)},
 'same_counts': ca == cb, 'same_order': order_same,
 'counts': {t: ca[t] for t in ('source_component', 'source_port', 'source_net', 'source_trace', 'pcb_component', 'pcb_smtpad', 'pcb_plated_hole', 'pcb_hole', 'pcb_port', 'pcb_trace', 'pcb_via', 'pcb_copper_pour')},
 'same_ids': {t: ids(t, t + '_id') for t in ('source_component', 'source_port', 'source_net', 'source_trace', 'pcb_component', 'pcb_smtpad', 'pcb_port', 'pcb_trace', 'pcb_via', 'pcb_copper_pour')},
 'different_keys': dict(diff_keys), 'allowed_differences': {k: {'elements': v, 'why': ALLOWED[tuple(k.split('.', 1))]} for k, v in allowed_hits.items()},
 'pin_warnings_resolved': {t: {'routed': v[0], 'board': v[1]} for t, v in resolved.items()},
 'problems': problems,
 'pass': not problems and not diff_keys and ca == cb and order_same and all(v[1] <= v[0] for v in resolved.values()),
}
(B.parent / 'parity.json').write_text(json.dumps(out, indent=1) + '\n')
print(json.dumps({k: out[k] for k in ('same_counts', 'same_order', 'counts', 'same_ids', 'different_keys', 'allowed_differences', 'pin_warnings_resolved', 'pass')}, indent=1))
for p in problems[:25]: print(json.dumps(p))
sys.exit(0 if out['pass'] else 1)
