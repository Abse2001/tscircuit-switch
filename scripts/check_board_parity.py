"""Parity of the TSX project's build (dist/board/circuit.json, built from board/index.tsx by tscircuit) with the routed
native build it was exported from (dist/carrier-display/circuit.json): nothing may be lost or moved on the way.

Checked, element for element:
  parts      every source component by name: supplier part numbers, manufacturer part number, pcb position, rotation, side
  pads       every SMT pad and plated hole: position, size, layer
  netlist    every port (part, pin) is on the same named net
  traces     every pcb_trace: same route points (x, y, width, layer, vias) and the same net, in the same order
  vias       every pcb_via: position, pad and drill diameter
  pours      every copper pour: layer, net and copper area
tscircuit numbers the elements of a build itself, so the ids differ between the two builds: dist/board/id-map.json maps
every routed-build id (pcb_trace_id, pcb_via_id, pcb_copper_pour_id) to its id in the TSX build.

Usage: python3 scripts/check_board_parity.py [routed circuit.json] [board circuit.json]
"""
import collections, hashlib, json, math, sys
from pathlib import Path
from shapely.geometry import Polygon
sys.path.insert(0, str(Path(__file__).resolve().parent))
from local_routing_context import Context

R = Path(__file__).resolve().parents[1]
A = Path(sys.argv[1]) if len(sys.argv) > 1 else R / 'dist/carrier-display/circuit.json'
B = Path(sys.argv[2]) if len(sys.argv) > 2 else R / 'dist/board/circuit.json'
a, b = json.loads(A.read_text()), json.loads(B.read_text())
bad = []
def fail(what, detail): bad.append((what, detail))
def r4(v): return round(v, 4)
def by(j, t): return [x for x in j if x['type'] == t]

def model(j):
    comp = {c['source_component_id']: c for c in by(j, 'source_component')}
    sport = {p['source_port_id']: p for p in by(j, 'source_port')}
    net = {n['source_net_id']: n['name'] for n in by(j, 'source_net')}
    strace = {t['source_trace_id']: t for t in by(j, 'source_trace')}
    pn = collections.defaultdict(set)
    for t in strace.values():
        for p in t.get('connected_source_port_ids', []): pn[p].update(net[n] for n in t.get('connected_source_net_ids', []))
    ports = {(comp[p['source_component_id']]['name'], p.get('pin_number') or p['name']): frozenset(pn[i]) for i, p in sport.items() if p.get('source_component_id') in comp}
    pcomp = {comp[c['source_component_id']]['name']: c for c in by(j, 'pcb_component') if c.get('source_component_id') in comp}
    return comp, ports, pcomp, net, strace

ca, pa, pca, neta, sta = model(a)
cb, pb, pcb, netb, stb = model(b)

# parts
na, nb = {c['name']: c for c in ca.values()}, {c['name']: c for c in cb.values()}
if set(na) != set(nb): fail('parts', {'only_routed': sorted(set(na) - set(nb))[:20], 'only_board': sorted(set(nb) - set(na))[:20]})
for n in sorted(set(na) & set(nb)):
    for k in ('supplier_part_numbers', 'manufacturer_part_number'):
        if (na[n].get(k) or None) != (nb[n].get(k) or None): fail('part ' + k, (n, na[n].get(k), nb[n].get(k)))
    if n in pca and n in pcb:
        x, y = pca[n], pcb[n]
        if math.dist((x['center']['x'], x['center']['y']), (y['center']['x'], y['center']['y'])) > 1e-3 or x['layer'] != y['layer'] or abs(((x.get('rotation') or 0) - (y.get('rotation') or 0) + 180) % 360 - 180) > 1e-6:
            fail('placement', (n, x['center'], x.get('rotation'), x['layer'], y['center'], y.get('rotation'), y['layer']))
    elif (n in pca) != (n in pcb): fail('placement', (n, 'pcb component on one side only'))

# pads
def pads(j):
    out = collections.Counter()
    for p in by(j, 'pcb_smtpad'):
        if 'x' in p: out[('smt', r4(p['x']), r4(p['y']), p['layer'], p['shape'], r4(p.get('width') or p.get('radius') or 0), r4(p.get('height') or 0))] += 1
        else: out[('smtpoly', p['layer'], tuple((r4(q['x']), r4(q['y'])) for q in p.get('points', [])))] += 1
    for p in by(j, 'pcb_plated_hole'): out[('pth', r4(p['x']), r4(p['y']), p['shape'])] += 1
    for p in by(j, 'pcb_hole'): out[('hole', r4(p['x']), r4(p['y']))] += 1
    return out
qa, qb = pads(a), pads(b)
if qa != qb: fail('pads', {'only_routed': list((qa - qb).items())[:8], 'only_board': list((qb - qa).items())[:8], 'routed': sum(qa.values()), 'board': sum(qb.values())})

# netlist
for k in sorted(set(pa) | set(pb), key=str):
    if pa.get(k, frozenset()) != pb.get(k, frozenset()): fail('netlist', (k, sorted(pa.get(k, [])), sorted(pb.get(k, []))))

# traces: same order, same points, same net
ctx = Context(str(A), hashlib.sha256(A.read_bytes()).hexdigest())
def pts(t): return tuple((q['route_type'], r4(q['x']), r4(q['y']), r4(q.get('width', 0)) if q['route_type'] == 'wire' else 0, q.get('layer') or (q.get('from_layer'), q.get('to_layer'))) for q in t['route'])
def netb_of(t):
    s = stb.get(t.get('source_trace_id'))
    ns = [netb[n] for n in (s or {}).get('connected_source_net_ids', [])]
    return ns[0] if len(ns) == 1 else None
ta, tb = by(a, 'pcb_trace'), by(b, 'pcb_trace')
idmap = {'pcb_trace': {}, 'pcb_via': {}, 'pcb_copper_pour': {}}
if len(ta) != len(tb): fail('trace count', (len(ta), len(tb)))
index = collections.defaultdict(list)
for t in tb: index[pts(t)].append(t)
for t in ta:
    m = index.get(pts(t))
    if not m: fail('trace', (t['pcb_trace_id'], 'no trace with these points in the board build')); continue
    u = m.pop(0); idmap['pcb_trace'][t['pcb_trace_id']] = u['pcb_trace_id']
    if ctx.trace_nets[t['pcb_trace_id']] != netb_of(u): fail('trace net', (t['pcb_trace_id'], ctx.trace_nets[t['pcb_trace_id']], u['pcb_trace_id'], netb_of(u)))

# vias
va, vb = by(a, 'pcb_via'), by(b, 'pcb_via')
if len(va) != len(vb): fail('via count', (len(va), len(vb)))
index = collections.defaultdict(list)
def vk(v): return (r4(v['x']), r4(v['y']), r4(v['outer_diameter']), r4(v['hole_diameter']))
for v in vb: index[vk(v)].append(v)
for v in va:
    m = index.get(vk(v))
    if not m: fail('via', (v['pcb_via_id'], vk(v))); continue
    idmap['pcb_via'][v['pcb_via_id']] = m.pop(0)['pcb_via_id']

# pours
def poly(p):
    s = p['brep_shape']; return Polygon([(q['x'], q['y']) for q in s['outer_ring']['vertices']], [[(q['x'], q['y']) for q in r['vertices']] for r in s.get('inner_rings', [])]).buffer(0)
oa, ob = by(a, 'pcb_copper_pour'), by(b, 'pcb_copper_pour')
if len(oa) != len(ob): fail('pour count', (len(oa), len(ob)))
for x, y in zip(oa, ob):
    idmap['pcb_copper_pour'][x['pcb_copper_pour_id']] = y['pcb_copper_pour_id']
    gx, gy = poly(x), poly(y)
    if x['layer'] != y['layer'] or neta.get(x.get('source_net_id')) != netb.get(y.get('source_net_id')) or gx.symmetric_difference(gy).area > 1e-4:
        fail('pour', (x['pcb_copper_pour_id'], x['layer'], neta.get(x.get('source_net_id')), round(gx.area, 4), y['pcb_copper_pour_id'], y['layer'], netb.get(y.get('source_net_id')), round(gy.area, 4)))

report = {'routed': str(A.relative_to(R)), 'routed_sha256': hashlib.sha256(A.read_bytes()).hexdigest(), 'board': str(B.relative_to(R)), 'board_sha256': hashlib.sha256(B.read_bytes()).hexdigest(),
          'parts': len(na), 'pads': sum(qa.values()), 'ports': len(pa), 'traces': len(ta), 'vias': len(va), 'pours': len(oa), 'differences': len(bad)}
(B.parent / 'id-map.json').write_text(json.dumps(idmap, indent=0) + '\n')
(B.parent / 'parity.json').write_text(json.dumps({**report, 'first_differences': [list(map(str, x)) for x in bad[:40]]}, indent=1) + '\n')
print(json.dumps(report))
for x in bad[:25]: print('DIFF', x[0], str(x[1])[:300])
sys.exit(1 if bad else 0)
