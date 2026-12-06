"""Attribute measured lateral reference gaps to actual adjacent-layer metal."""
from pathlib import Path
import json, hashlib
from shapely.geometry import Polygon, LineString, Point
from shapely.ops import unary_union, linemerge
from local_routing_context import Context

R = Path(__file__).resolve().parents[1]
D = R / 'dist/audio-ground-corridors-six-repaired'
raw = (D / 'circuit.json').read_bytes()
sha = hashlib.sha256(raw).hexdigest()
assert sha == '517c42c38af7f0268e8da69a5e2b5d1b316cb49df913ac3bbdd6f5ebeb353773'
c = Context(D / 'circuit.json', sha)
ground = json.loads((D / 'ground-islands.json').read_text())
assert ground['input_sha256'] == sha
ids = set(ground['groups'][0]['pour_ids'])
pair = [t for t in c.j if t['type'] == 'pcb_trace' and t['pcb_trace_id'] in ['upstream_pair_USB_PORT3_N_0', 'upstream_pair_USB_PORT3_P_0']]
zones = unary_union([Point(v['x'], v['y']).buffer(.6) for t in pair for v in t['route'] if v['route_type'] == 'via'])
gaps = []
for layer, adj in [('top', 'inner1'), ('bottom', 'inner2')]:
    polys = []
    for p in c.j:
        if p['type'] != 'pcb_copper_pour' or p['layer'] != adj or p['pcb_copper_pour_id'] not in ids:
            continue
        b = p['brep_shape']
        polys.append(Polygon([(v['x'], v['y']) for v in b['outer_ring']['vertices']], [[(v['x'], v['y']) for v in h['vertices']] for h in b.get('inner_rings', [])]))
    plane = unary_union(polys)
    for t in pair:
        lines = [LineString([(a['x'], a['y']), (b['x'], b['y'])]) for a, b in zip(t['route'], t['route'][1:]) if a['route_type'] == b['route_type'] == 'wire' and a['layer'] == b['layer'] == layer and (a['x'], a['y']) != (b['x'], b['y'])]
        missing = linemerge(unary_union(lines)).buffer(.3, cap_style=2).difference(zones).difference(plane)
        for g in getattr(missing, 'geoms', [missing]):
            if g.area < 1e-7:
                continue
            nearby = [o for o in c.objects if adj in o['layers'] and o['net'] != 'GND' and o['net'] != 'GND_REFERENCE_RESERVATION' and o['g'].distance(g) < .202]
            gaps.append({'track': t['pcb_trace_id'], 'layer': layer, 'adjacent_layer': adj, 'area_mm2': g.area, 'bounds_mm': list(g.bounds), 'nearby_physical_objects': [{'id': o['id'], 'kind': o['kind'], 'net': o['net'], 'distance_to_gap_mm': o['g'].distance(g), 'object_bounds_mm': list(o['g'].bounds)} for o in sorted(nearby, key=lambda o: o['g'].distance(g))]})
out = {'status': 'DIAGNOSTIC_ATTRIBUTION_NOT_ROUTING_OR_USB_ACCEPTANCE', 'input_sha256': sha, 'extra_lateral_margin_mm': .15, 'via_exclusion_radius_mm': .6, 'gaps': gaps, 'order_ready': False}
dest = R / 'evidence/controller/audio-reference-margin'
dest.mkdir(exist_ok=True)
(dest / 'gap-attribution.json').write_text(json.dumps(out, indent=2) + '\n')
for g in gaps:
    print(g['layer'], round(g['area_mm2'], 6), g['bounds_mm'], [(o['id'], o['net']) for o in g['nearby_physical_objects']])
