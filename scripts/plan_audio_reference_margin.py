"""Try bounded relocation of six identified barrels, preserving USB geometry.

Only immediate wire vertices coincident with each barrel move. Other vertices,
all endpoints, net bindings and widths remain exact. No native board is changed.
"""
from pathlib import Path
import json, math, copy
from shapely.geometry import Point, LineString
from shapely.strtree import STRtree
from local_routing_context import Context

R = Path(__file__).resolve().parents[1]
D = R / 'evidence/controller/audio-reference-margin'
c = Context(R / 'dist/audio-ground-corridors-six-repaired/circuit.json', '517c42c38af7f0268e8da69a5e2b5d1b316cb49df913ac3bbdd6f5ebeb353773')
targets = {'hub_control_HUB_STRAP_40_0': 23, 'saved_phase_null_16_4': 8, 'hub_bulk_HUB_3V3_0': 6, 'saved_phase_null_0_7': 4, 'saved_phase_null_16_5': 13, 'saved_phase_null_0_8': 14}
tracks = {t['pcb_trace_id']: t for t in c.j if t['type'] == 'pcb_trace'}
for t in tracks.values():
    if t['pcb_trace_id'] not in ['upstream_pair_USB_PORT3_N_0', 'upstream_pair_USB_PORT3_P_0']:
        continue
    for a, b in zip(t['route'], t['route'][1:]):
        if a['route_type'] == b['route_type'] == 'wire' and a['layer'] == b['layer'] and (a['x'], a['y']) != (b['x'], b['y']):
            c.objects.append({'kind': 'wire', 'id': 'new-USB-reference-reservation', 'g': LineString([(a['x'], a['y']), (b['x'], b['y'])]).buffer(.38), 'layers': {'inner1' if a['layer'] == 'top' else 'inner2'}, 'net': 'GND_REFERENCE_RESERVATION'})
paths, trials = [], []
for key, index in targets.items():
    t, net = tracks[key], c.trace_nets[key]
    v = t['route'][index]
    assert v['route_type'] == 'via'
    oldxy = (v['x'], v['y'])
    # All unaffected metal, including other barrels of this same track, stays.
    objects = [o for o in c.objects if not o['id'].startswith(key + ':')]
    own_retained = [o for o in c.objects if o['id'].startswith(key + ':') and not o['id'] == key + ':via' + str(index)]
    # Same-net wires are not clearance obstacles, but retained barrels and pads
    # remain drill/assembly constraints.
    obstacles = objects + [o for o in own_retained if o['kind'] == 'via']
    tree = STRtree([o['g'] for o in obstacles])
    def legal(q):
        for z in tree.query(q.buffer(.65)):
            o = obstacles[int(z)]
            if o['kind'] == 'pad': need = .22501 if o['net'] == net else .37501
            elif o['kind'] == 'via': need = .376
            elif o['net'] == net: continue
            else: need = .35001 if {'inner1', 'inner2'} & o['layers'] else .34501
            if q.distance(o['g']) < need: return False
        return True
    def wires_legal(route, moved):
        for i, (a, b) in enumerate(zip(route, route[1:])):
            if i not in moved and i + 1 not in moved: continue
            if a['route_type'] != 'wire' or b['route_type'] != 'wire' or a['layer'] != b['layer'] or (a['x'], a['y']) == (b['x'], b['y']): continue
            g = LineString([(a['x'], a['y']), (b['x'], b['y'])]); w = max(a['width'], b['width'])
            for z in tree.query(g.buffer(w / 2 + .14)):
                o = obstacles[int(z)]
                if o['net'] == net or a['layer'] not in o['layers']: continue
                need = w / 2 + (.126 if o['kind'] == 'via' and a['layer'] in ['inner1', 'inner2'] else .121 if o['kind'] == 'via' else .12001)
                if g.distance(o['g']) < need: return False
        return True
    moved = {index}
    for direction in [-1, 1]:
        i = index + direction
        while 0 <= i < len(t['route']) and t['route'][i]['route_type'] == 'wire' and (t['route'][i]['x'], t['route'][i]['y']) == oldxy:
            moved.add(i); i += direction
    points = sorted(((dx * .05, dy * .05) for dx in range(-40, 41) for dy in range(-40, 41) if dx or dy), key=lambda q: math.hypot(*q))
    winner = None; checked = 0
    for dx, dy in points:
        xy = (round(oldxy[0] + dx, 8), round(oldxy[1] + dy, 8)); checked += 1
        if not legal(Point(*xy)): continue
        route = copy.deepcopy(t['route'])
        for i in moved: route[i].update(x=xy[0], y=xy[1])
        if not wires_legal(route, moved): continue
        winner = {'replaces_track': key, 'net': net, 'old_via_xy_mm': list(oldxy), 'new_via_xy_mm': list(xy), 'moved_original_nodes': sorted(moved), 'route': route}; break
    trials.append({'track': key, 'candidate_sites_checked': checked, 'found': winner is not None})
    if winner:
        paths.append(winner)
        c.objects = [o for o in c.objects if not o['id'].startswith(key + ':')]
        c.emit(winner['route'], net, key)
        print('MOVED', key, oldxy, '->', winner['new_via_xy_mm'], flush=True)
    else:
        print('BLOCKED', key, flush=True)
out = {'status': 'PLAN_REQUIRES_NATIVE_AND_ALL_OLD_NET_REFERENCE_CHECKS' if len(paths) == len(targets) else 'PARTIAL_UNAPPLIED', 'baseline_sha256': c.sha, 'paths': paths, 'trials': trials, 'all_USB_geometry_frozen': True, 'deliberately_relocated_old_barrels': len(paths), 'order_ready': False, 'hardware_accepted': False}
(D / 'barrel-relocation-plan.json').write_text(json.dumps(out, indent=2) + '\n')
