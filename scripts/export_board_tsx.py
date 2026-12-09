"""Writes board/ : the checked carrier (dist/carrier-display/circuit.json, the routed native build that passed
scripts/check_carrier_display.sh) as a self-contained tscircuit project, the same way the RK3566 module repo does it
(rk3566-lpddr4-module/source/tsx/gen.ts):

  board/index.tsx          the board: outline, rules, schematic sheets, every part, every pad's net, the saved copper
  board/parts/<sheet>.tsx  the parts of one schematic sheet, each with its exact footprint (pads, holes, silkscreen,
                           courtyard, fab notes), supplier/manufacturer numbers, 3D model, pcb placement and
                           schSheetName. Resistors, capacitors, inductors and diodes use tscircuit's own elements (so
                           the schematic has real symbols); everything else is a <chip> with its pin names.
  board/data/*.ts          ports (pad -> net), traces, vias and copper pours, split into ~400 kB modules holding one
                           JSON string each (the tscircuit registry refuses large single files; a string, not a literal
                           type, keeps the type checker small)

Nothing is rerouted: every trace point, via and pour outline is copied as built. Routed copper is attached to its net
through the first <trace> of that net (tscircuit numbers source traces in element order: source_trace_i is the i-th
<trace> of index.tsx), as in the RK3566 module.

Usage: python3 scripts/export_board_tsx.py [circuit.json]   (default dist/carrier-display/circuit.json)
"""
import json, math, re, sys, shutil, collections
from pathlib import Path

R = Path(__file__).resolve().parents[1]
SRC = Path(sys.argv[1]) if len(sys.argv) > 1 else R / 'dist/carrier-display/circuit.json'
OUT = R / 'board'
j = json.loads(SRC.read_text())
by = collections.defaultdict(list)
for e in j: by[e['type']].append(e)

comp = {c['source_component_id']: c for c in by['source_component']}
pcomp = {p['pcb_component_id']: p for p in by['pcb_component']}
pc_of = {p['source_component_id']: p for p in by['pcb_component'] if p.get('source_component_id') in comp}
cad_of = {c['source_component_id']: c for c in by['cad_component'] if c.get('source_component_id')}
sport = {p['source_port_id']: p for p in by['source_port'] if p['source_component_id'] in comp}
pport = {p['pcb_port_id']: p for p in by['pcb_port']}
netname = {n['source_net_id']: n['name'] for n in by['source_net']}

# ---------------------------------------------------------------- nets ----------------------------------------------
# a port's nets: the named nets of the source traces through it; ports joined only port-to-port get the name of a net
# they share through a chain of such traces, else a synthetic N_<ref>_<pin>
port_nets = collections.defaultdict(set)
uf = {}
def find(a):
    while uf.setdefault(a, a) != a: uf[a] = uf[uf[a]]; a = uf[a]
    return a
for t in by['source_trace']:
    ps = t.get('connected_source_port_ids', []); ns = [netname[n] for n in t.get('connected_source_net_ids', []) if n in netname]
    for p in ps: port_nets[p].update(ns)
    for a, b in zip(ps, ps[1:]): uf[find(a)] = find(b)
for n in by['source_net']:
    pass
groups = collections.defaultdict(set)
for p in sport: groups[find(p)].add(p)
for g in groups.values():
    names = set().union(*(port_nets[p] for p in g))
    if len(g) > 1 and not names:
        p0 = sport[min(g)]; names = {f"N_{comp[p0['source_component_id']]['name']}_{p0.get('pin_number')}"}
    for p in g: port_nets[p] |= names

def ident(s): return re.sub(r'[^A-Za-z0-9_]', '_', s)
def pin_of(sp): return f"pin{sp['pin_number']}"

# ---------------------------------------------------------------- sheets --------------------------------------------
SHEETS = [  # (name, display name, anchor parts): small sheets, so the A4 auto layout stays readable
 ('module', 'Compute module connectors', ['J1', 'J2']),
 ('usb_pd', 'USB-C input and PD sink', ['U90', 'J90']),
 ('power_mcu', 'Power MCU and battery connector', ['U97', 'SW97', 'J98']),
 ('regulators', 'System 3.3 V regulator', ['U15', 'L15']),
 ('usb_hub', 'USB hub', ['U10', 'Y10']),
 ('usb_power', 'USB port power switches', ['U20', 'U21', 'U110']),
 ('usb_switch', 'USB switches and module recovery', ['U50', 'U112', 'U113']),
 ('controller', 'Controller MCU', ['U60', 'Y60', 'SW60', 'SW61']),
 ('controller_support', 'Controller flash and 3.3 V regulator', ['U61', 'U62']),
 ('buttons_left', 'Buttons, left side', []),
 ('buttons_right', 'Buttons, right side', []),
 ('sticks_imu', 'Sticks and IMU', ['U63']),
 ('haptics', 'Haptics', ['U64', 'U65', 'U66', 'U67', 'U68', 'U69']),
 ('audio_codec', 'USB audio codec', ['U70', 'Y70']),
 ('audio_power', 'Audio 3.3 V regulator', ['U73']),
 ('audio_amp', 'Speaker and headphone amplifiers', ['U71', 'U72', 'J70', 'J71']),
 ('display_bias', 'Display bias supply', ['U231', 'U232', 'L230', 'D230', 'D231']),
 ('display_panel', 'Display panel, backlight and touch', ['J120', 'J121', 'U233', 'L231', 'D232']),
 ('hdmi', 'HDMI output', ['J80', 'U220', 'U221', 'U222']),
 ('storage', 'NVMe and microSD', ['J30', 'J140', 'U140']),
]
sheet_of = {}
for s, _, parts in SHEETS:
    for p in parts: sheet_of[p] = s
names = {c['name']: c for c in comp.values()}
xy = {comp[k]['name']: (v['center']['x'], v['center']['y']) for k, v in pc_of.items()}
for n in names:
    if n.startswith('SW6') and n not in ('SW60', 'SW61'): sheet_of.setdefault(n, 'buttons_left' if xy.get(n, (0, 0))[0] < 0 else 'buttons_right')
    if n.startswith('TP60'): sheet_of[n] = 'controller'
    if n.startswith('TP97'): sheet_of[n] = 'power_mcu'
    if n.startswith(('TP64', 'TP65')): sheet_of[n] = 'haptics'
PASSIVE_CHIP = re.compile(r'^(SW|Y|J|D)\d+$|^U22[01]$')
POWER = re.compile(r'^(GND|.*_?[0-9]V[0-9]*$|.*3V3.*|.*5V.*|.*1V8.*|.*1V1.*|SYS_.*|.*VBUS.*|.*_VIN$|.*_REG$|USB_HOST_ID)$')
ports_by_comp = collections.defaultdict(list)
for sp in sport.values(): ports_by_comp[sp['source_component_id']].append(sp)
comps_on_net = collections.defaultdict(set)
for sp in sport.values():
    for n in port_nets[sp['source_port_id']]: comps_on_net[n].add(comp[sp['source_component_id']]['name'])
for _ in range(3):   # passives: the sheet of the nearest placed part they share a signal net with, else a rail
    for n, c in names.items():
        if n in sheet_of: continue
        nets = set().union(*(port_nets[sp['source_port_id']] for sp in ports_by_comp[c['source_component_id']]))
        for pick in ([x for x in nets if not POWER.match(x)], list(nets)):
            cand = {m for x in pick for m in comps_on_net[x] if m != n and m in sheet_of}
            if cand:
                m = min(cand, key=lambda m: math.dist(xy.get(m, (0, 0)), xy.get(n, (0, 0)))); sheet_of[n] = sheet_of[m]; break
for n in names: sheet_of.setdefault(n, 'regulators')

# ---------------------------------------------------------------- footprints ----------------------------------------
def loc(p, c):
    a = -math.radians(c['rotation']); dx, dy = p['x'] - c['center']['x'], p['y'] - c['center']['y']
    return round(dx * math.cos(a) - dy * math.sin(a), 6), round(dx * math.sin(a) + dy * math.cos(a), 6)
def num(v):
    t = f'{round(v, 6):.6f}'.rstrip('0').rstrip('.')
    return '0' if t in ('-0', '') else t
def mm(v): return f'"{num(v)}mm"'
def js(v): return json.dumps(v)
def ptsloc(pts, c): return [{'x': q[0], 'y': q[1]} for q in (loc(p, c) for p in pts)]
children = collections.defaultdict(list)
for e in j:
    if e.get('pcb_component_id') in pcomp and e['type'] not in ('pcb_component', 'pcb_port'): children[e['pcb_component_id']].append(e)
def hints(e, sp):
    return js([pin_of(sp)] if sp else [h for h in e.get('port_hints', []) if h.startswith('pin')][:1] or ['NC'])
def footprint(pc):
    c = pc; out = []
    rot = c['rotation']
    for e in children[c['pcb_component_id']]:
        t = e['type']; sp = sport.get(pport.get(e.get('pcb_port_id'), {}).get('source_port_id'))
        if t == 'pcb_smtpad':
            sh = e['shape']; ph = hints(e, sp); x, y = loc(e, c) if 'x' in e else (0, 0)
            if sh in ('rect', 'pill'):
                w, h = (e['height'], e['width']) if rot % 180 else (e['width'], e['height'])
                extra = f' radius={mm(e["radius"])}' if sh == 'pill' and 'radius' in e else ''
                out.append(f'<smtpad portHints={{{ph}}} shape="{sh}" pcbX={mm(x)} pcbY={mm(y)} width={mm(w)} height={mm(h)}{extra} />')
            elif sh in ('rotated_pill', 'rotated_rect'):
                r = (e['ccw_rotation'] - rot) % 360
                if r % 90 == 0:
                    w, h = (e['height'], e['width']) if r % 180 else (e['width'], e['height'])
                    s2 = 'pill' if sh == 'rotated_pill' else 'rect'
                    extra = f' radius={mm(e["radius"])}' if s2 == 'pill' else ''
                    out.append(f'<smtpad portHints={{{ph}}} shape="{s2}" pcbX={mm(x)} pcbY={mm(y)} width={mm(w)} height={mm(h)}{extra} />')
                else:
                    extra = f' radius={mm(e["radius"])}' if sh == 'rotated_pill' else ''
                    out.append(f'<smtpad portHints={{{ph}}} shape="{sh}" pcbX={mm(x)} pcbY={mm(y)} width={mm(e["width"])} height={mm(e["height"])} ccwRotation={{{r}}}{extra} />')
            elif sh == 'circle':
                out.append(f'<smtpad portHints={{{ph}}} shape="circle" pcbX={mm(x)} pcbY={mm(y)} radius={mm(e["radius"])} />')
            elif sh == 'polygon':
                out.append(f'<smtpad portHints={{{ph}}} shape="polygon" points={{{js(ptsloc(e["points"], c))}}} />')
            else: raise SystemExit(f'pad shape {sh}')
        elif t == 'pcb_plated_hole':
            x, y = loc(e, c); ph = hints(e, sp); sh = e['shape']; r = (e.get('ccw_rotation', 0) - rot) % 360
            if sh == 'circle':
                out.append(f'<platedhole portHints={{{ph}}} shape="circle" pcbX={mm(x)} pcbY={mm(y)} holeDiameter={mm(e["hole_diameter"])} outerDiameter={mm(e["outer_diameter"])} />')
            elif sh == 'pill':
                ow, oh, hw, hh = e['outer_width'], e['outer_height'], e['hole_width'], e['hole_height']
                if rot % 180: ow, oh, hw, hh = oh, ow, hh, hw
                out.append(f'<platedhole portHints={{{ph}}} shape="pill" pcbX={mm(x)} pcbY={mm(y)} outerWidth={mm(ow)} outerHeight={mm(oh)} holeWidth={mm(hw)} holeHeight={mm(hh)} />')
            elif sh == 'pill_hole_with_rect_pad':
                pw, ph_, hw, hh = e['rect_pad_width'], e['rect_pad_height'], e['hole_width'], e['hole_height']
                if rot % 180: pw, ph_, hw, hh = ph_, pw, hh, hw
                out.append(f'<platedhole portHints={{{ph}}} shape="pill_hole_with_rect_pad" holeShape="pill" padShape="rect" pcbX={mm(x)} pcbY={mm(y)} rectPadWidth={mm(pw)} rectPadHeight={mm(ph_)} holeWidth={mm(hw)} holeHeight={mm(hh)} />')
            else: raise SystemExit(f'plated hole {sh}')
        elif t == 'pcb_hole':
            x, y = loc(e, c)
            if e['hole_shape'] == 'circle': out.append(f'<hole pcbX={mm(x)} pcbY={mm(y)} diameter={mm(e["hole_diameter"])} />')
            else:
                w, h = (e['hole_height'], e['hole_width']) if rot % 180 else (e['hole_width'], e['hole_height'])
                out.append(f'<hole shape="pill" pcbX={mm(x)} pcbY={mm(y)} width={mm(w)} height={mm(h)} />')
        elif t == 'pcb_silkscreen_path':
            out.append(f'<silkscreenpath route={{{js(ptsloc(e["route"], c))}}} strokeWidth={mm(e.get("stroke_width", .1))} />')
        elif t == 'pcb_silkscreen_circle':
            x, y = loc(e['center'], c); out.append(f'<silkscreencircle pcbX={mm(x)} pcbY={mm(y)} radius={mm(e["radius"])} strokeWidth={mm(e.get("stroke_width", .1))} />')
        elif t == 'pcb_silkscreen_rect':
            x, y = loc(e['center'], c); w, h = (e['height'], e['width']) if ((rot - e['ccw_rotation']) if 'ccw_rotation' in e else rot) % 180 else (e['width'], e['height'])
            out.append(f'<silkscreenrect pcbX={mm(x)} pcbY={mm(y)} width={mm(w)} height={mm(h)} />')
        elif t == 'pcb_silkscreen_text':
            x, y = loc(e['anchor_position'], c); r = (e.get('ccw_rotation', 0) - rot) % 360
            txt = '{NAME}' if e['text'] == comp[pc['source_component_id']]['name'] else e['text']
            out.append(f'<silkscreentext text={js(txt)} pcbX={mm(x)} pcbY={mm(y)} anchorAlignment={js(e.get("anchor_alignment", "center"))} fontSize={mm(e["font_size"])} pcbRotation={{{r}}} />')
        elif t == 'pcb_courtyard_outline':
            out.append(f'<courtyardoutline outline={{{js(ptsloc(e["outline"], c))}}} />')
        elif t == 'pcb_courtyard_rect':
            x, y = loc(e['center'], c); w, h = (e['height'], e['width']) if ((rot - e['ccw_rotation']) if 'ccw_rotation' in e else rot) % 180 else (e['width'], e['height'])
            out.append(f'<courtyardrect pcbX={mm(x)} pcbY={mm(y)} width={mm(w)} height={mm(h)} />')
        elif t == 'pcb_fabrication_note_path':
            out.append(f'<fabricationnotepath route={{{js(ptsloc(e["route"], c))}}} strokeWidth={mm(e.get("stroke_width", .1))} />')
        elif t == 'pcb_fabrication_note_text':
            x, y = loc(e['anchor_position'], c)
            out.append(f'<fabricationnotetext text={js(e["text"])} pcbX={mm(x)} pcbY={mm(y)} anchorAlignment={js(e.get("anchor_alignment", "center"))} fontSize={mm(e["font_size"])} />')
    return '<footprint>\n      ' + '\n      '.join(out) + '\n    </footprint>'

def cadmodel(sid, pc):
    c = cad_of.get(sid)
    if not c or not (c.get('model_obj_url') or c.get('model_step_url') or c.get('model_wrl_url')): return ''
    d = {}
    if c.get('model_obj_url'): d['objUrl'] = c['model_obj_url']
    if c.get('model_step_url'): d['stepUrl'] = c['model_step_url']
    if c.get('model_wrl_url'): d['wrlUrl'] = c['model_wrl_url']
    if c.get('model_origin_position'): d['modelOriginPosition'] = c['model_origin_position']
    rz = (c.get('rotation', {}).get('z', 0) - pc['rotation']) % 360
    rx, ry = c.get('rotation', {}).get('x', 0), c.get('rotation', {}).get('y', 0)
    if rz or rx or ry: d['rotationOffset'] = {'x': rx, 'y': ry, 'z': rz}
    if c.get('position') and abs(c['position'].get('z', 0)) > 1e-9 and False: pass
    return f' cadModel={{{js(d)}}}'

def fmt_value(c):
    if c['ftype'] == 'simple_resistor': return f' resistance={{{c["resistance"]:g}}}'
    if c['ftype'] == 'simple_capacitor': return f' capacitance={{{c["capacitance"]:g}}}'
    if c['ftype'] == 'simple_inductor': return f' inductance={{{c["inductance"]:g}}}'
    return ''

ELEM = {'simple_resistor': 'resistor', 'simple_capacitor': 'capacitor', 'simple_inductor': 'inductor', 'simple_diode': 'diode'}
internal = collections.defaultdict(list)
for ic in by['source_component_internal_connection']:
    internal[ic['source_component_id']].append([pin_of(sport[p]) for p in ic['source_port_ids']])
parts_by_sheet = collections.defaultdict(list); skipped = []
for sid, c in sorted(comp.items(), key=lambda kv: kv[1]['name']):
    pc = pc_of.get(sid)
    if not pc: skipped.append(c['name']); continue
    ports = sorted(ports_by_comp[sid], key=lambda p: p.get('pin_number') or 0)
    if not ports: skipped.append(c['name']); continue
    el = ELEM.get(c['ftype'], 'chip')
    if el == 'diode' and len(ports) != 2: el = 'chip'
    props = [f'name={js(c["name"])}']
    props.append(fmt_value(c).strip()) if fmt_value(c) else None
    if c.get('manufacturer_part_number'): props.append(f'manufacturerPartNumber={js(c["manufacturer_part_number"])}')
    if c.get('supplier_part_numbers'): props.append(f'supplierPartNumbers={{{js(c["supplier_part_numbers"])}}}')
    if c.get('do_not_place'): props.append('doNotPlace')
    if el == 'chip':
        labels, seen = {}, collections.Counter()
        for p in ports:
            nm = ident(p['name']) if p.get('name') and not re.fullmatch(r'pin\d+', p['name']) else None
            if nm:
                seen[nm] += 1
                labels[pin_of(p)] = nm if seen[nm] == 1 else f'{nm}_{seen[nm]}'
        if labels: props.append(f'pinLabels={{{js(labels)}}}')
        if internal.get(sid): props.append(f'internallyConnectedPins={{{js(internal[sid])}}}')
        # rails and ground for the schematic's power checks
        attrs = {}
        for p in ports:
            ns = port_nets[p['source_port_id']]
            if 'GND' in ns or 'USB_HOST_ID' in ns: attrs[pin_of(p)] = {'requiresGround': True}
            elif any(POWER.match(n) for n in ns): attrs[pin_of(p)] = {'requiresPower': True}
        # switches, crystals, connectors, diodes and ESD arrays have no supply pin:
        # their terminals are passive, so the power/ground pin checks do not apply
        if PASSIVE_CHIP.match(c['name']) and not any(v.get('requiresPower') for v in attrs.values()):
            has_gnd = any(v.get('requiresGround') for v in attrs.values())
            for p in ports:
                k = pin_of(p)
                attrs[k] = {**attrs.get(k, {}), 'isPassive': True, **({} if has_gnd else {'requiresGround': False})}
        if attrs: props.append(f'pinAttributes={{{js(attrs)}}}')
    props += [f'layer={js(pc.get("layer", "top"))}', f'pcbX={{{round(pc["center"]["x"], 6)}}}', f'pcbY={{{round(pc["center"]["y"], 6)}}}',
              f'pcbRotation={{{pc["rotation"]}}}', f'schSheetName={js(sheet_of[c["name"]])}']
    cm = cadmodel(sid, pc)
    parts_by_sheet[sheet_of[c['name']]].append(f'  <{el} key={js(c["name"])} {" ".join(props)}{cm}\n    footprint={{{footprint(pc)}}}\n  />')

# ---------------------------------------------------------------- copper --------------------------------------------
ports = []
for sp in sorted(sport.values(), key=lambda p: (comp[p['source_component_id']]['name'], p.get('pin_number') or 0)):
    if sp['source_component_id'] not in pc_of: continue
    for n in sorted(port_nets[sp['source_port_id']]):
        ports.append({'sel': f".{comp[sp['source_component_id']]['name']} > .{pin_of(sp)}", 'net': n})
first = {}
for i, p in enumerate(ports): first.setdefault(p['net'], i)
key_net = {}
for sp in sport.values():
    ns = port_nets[sp['source_port_id']]
    if len(ns) == 1 and sp.get('subcircuit_connectivity_map_key'): key_net.setdefault(sp['subcircuit_connectivity_map_key'], next(iter(ns)))
strace = {t['source_trace_id']: t for t in by['source_trace']}
def net_of_trace(t):
    sid = t.get('source_trace_id')
    if sid in netname: return netname[sid]
    st = strace.get(sid)
    if st:
        ns = [netname[n] for n in st.get('connected_source_net_ids', []) if n in netname]
        if ns: return ns[0]
        for p in st.get('connected_source_port_ids', []):
            if port_nets[p]: return sorted(port_nets[p])[0]
    for q in t['route']:
        for k in ('start_pcb_port_id', 'end_pcb_port_id'):
            if q.get(k) in pport:
                ns = port_nets[pport[q[k]]['source_port_id']]
                if ns: return sorted(ns)[0]
    return key_net.get(t.get('subcircuit_connectivity_map_key'))
KEEP = ('route_type', 'x', 'y', 'width', 'layer', 'from_layer', 'to_layer')
traces, unknown = [], []
for t in by['pcb_trace']:
    n = net_of_trace(t)
    if n is None or n not in first: unknown.append(t['pcb_trace_id']); continue
    traces.append({'id': t['pcb_trace_id'], 'net': n, 'st': f'source_trace_{first[n]}', 'route': [{k: v for k, v in q.items() if k in KEEP} for q in t['route']]})
# vias that are points of a routed trace come with the <pcbtrace>; only the free-standing ones (stitching, plane drops)
# are laid as <via>
in_route = {(round(q['x'], 4), round(q['y'], 4)) for t in by['pcb_trace'] for q in t['route'] if q.get('route_type') == 'via'}
vias = []
for v in by['pcb_via']:
    if (round(v['x'], 4), round(v['y'], 4)) in in_route: continue
    n = netname.get(v.get('source_net_id')) or key_net.get(v.get('subcircuit_connectivity_map_key'))
    if n is None:
        st = strace.get(v.get('source_trace_id'))
        if st: n = net_of_trace({'source_trace_id': st['source_trace_id'], 'route': []})
    if n is None: unknown.append(v['pcb_via_id']); continue
    vias.append({'id': v['pcb_via_id'], 'x': v['x'], 'y': v['y'], 'd': v['outer_diameter'], 'hole': v['hole_diameter'], 'net': n})

def area(r): return sum(r[i]['x'] * r[(i + 1) % len(r)]['y'] - r[(i + 1) % len(r)]['x'] * r[i]['y'] for i in range(len(r))) / 2
def orient(r, ccw): return list(r) if (area(r) > 0) == ccw else list(reversed(r))
def cross(o, a, b): return (a['x'] - o['x']) * (b['y'] - o['y']) - (a['y'] - o['y']) * (b['x'] - o['x'])
def near(a, b): return abs(a['x'] - b['x']) < 1e-9 and abs(a['y'] - b['y']) < 1e-9
def crosses(a, b, c, d):
    if near(a, c) or near(a, d) or near(b, c) or near(b, d): return False
    d1, d2, d3, d4 = cross(c, d, a), cross(c, d, b), cross(a, b, c), cross(a, b, d)
    return ((d1 > 0) != (d2 > 0)) and ((d3 > 0) != (d4 > 0)) and 0 not in (d1, d2, d3, d4)
def keyhole(outer, holes):
    """one outline for a pour with holes: each hole joined to the ring by a zero-width cut (rk3566 gen.ts method)"""
    ring = orient(outer, True)
    rest = sorted((orient(h, False) for h in holes), key=lambda h: -max(p['x'] for p in h))
    while rest:
        hole = rest.pop(0); m = max(range(len(hole)), key=lambda i: hole[i]['x']); M = hole[m]
        edges = [(r[i], r[(i + 1) % len(r)]) for r in [ring, hole, *rest] for i in range(len(r))]
        order = sorted(range(len(ring)), key=lambda i: math.dist((ring[i]['x'], ring[i]['y']), (M['x'], M['y'])))
        pick = next((i for i in order if not any(crosses(M, ring[i], a, b) for a, b in edges)), None)
        if pick is None: raise SystemExit('keyhole: no visible vertex')
        P = ring[pick]; loop = hole[m:] + hole[:m] + [M]
        ring = ring[:pick + 1] + loop + [P] + ring[pick + 1:]
    return ring
pours = []
for p in by['pcb_copper_pour']:
    n = netname.get(p.get('source_net_id'))
    if n is None: unknown.append(p['pcb_copper_pour_id']); continue
    b = p['brep_shape']
    outline = keyhole(b['outer_ring']['vertices'], [r['vertices'] for r in b.get('inner_rings', [])])
    pours.append({'id': p['pcb_copper_pour_id'], 'layer': p['layer'], 'net': n, 'outline': [{'x': round(q['x'], 6), 'y': round(q['y'], 6)} for q in outline]})

# board-level graphics (pcb notes, silkscreen of part-less groups)
notes = []
for e in by['pcb_note_text']:
    notes.append(f'<pcbnotetext text={js(e["text"])} pcbX={{{e["anchor_position"]["x"]}}} pcbY={{{e["anchor_position"]["y"]}}} fontSize={{{e["font_size"]}}} anchorAlignment={js(e.get("anchor_alignment", "center"))} />')
for e in by['pcb_note_rect']:
    notes.append(f'<pcbnoterect pcbX={{{e["center"]["x"]}}} pcbY={{{e["center"]["y"]}}} width={{{e["width"]}}} height={{{e["height"]}}} />')
loose = [e for e in j if e['type'].startswith('pcb_silkscreen') and e.get('pcb_component_id') in pcomp and pcomp[e['pcb_component_id']].get('source_component_id') not in comp]
for e in loose:
    if e['type'] == 'pcb_silkscreen_text':
        notes.append(f'<silkscreentext text={js(e["text"])} pcbX={{{e["anchor_position"]["x"]}}} pcbY={{{e["anchor_position"]["y"]}}} fontSize={{{e["font_size"]}}} pcbRotation={{{e.get("ccw_rotation", 0)}}} anchorAlignment={js(e.get("anchor_alignment", "center"))} />')
    elif e['type'] == 'pcb_silkscreen_path':
        notes.append(f'<silkscreenpath route={{{js([{"x": q["x"], "y": q["y"]} for q in e["route"]])}}} strokeWidth={{{e.get("stroke_width", .1)}}} />')
loose_holes = [e for e in by['pcb_hole'] if pcomp.get(e.get('pcb_component_id'), {}).get('source_component_id') not in comp]
for e in loose_holes:
    notes.append(f'<hole pcbX={{{e["x"]}}} pcbY={{{e["y"]}}} diameter={{{e["hole_diameter"]}}} />')

# ---------------------------------------------------------------- write ---------------------------------------------
if OUT.exists(): shutil.rmtree(OUT)
(OUT / 'parts').mkdir(parents=True); (OUT / 'data').mkdir()
HDR = '// Generated by scripts/export_board_tsx.py from the checked carrier build: edit the design, not this file.\n'
for s, disp, _ in SHEETS:
    body = '\n'.join(parts_by_sheet.get(s, []))
    (OUT / 'parts' / f'{s}.tsx').write_text(HDR + f'// Sheet "{disp}": {len(parts_by_sheet.get(s, []))} parts\nimport React from "react"\nexport default () => (<>\n{body}\n</>)\n')
chunks = {}
for key, arr in (('ports', ports), ('traces', traces), ('vias', vias), ('pours', pours)):
    files, cur, size = [], [], 0
    def flush():
        global cur, size
        if not cur: return
        f = f'{key}-{len(files)}'; files.append(f)
        (OUT / 'data' / f'{f}.ts').write_text(HDR + f'export default JSON.parse({json.dumps(json.dumps(cur, separators=(",", ":")))}) as any[]\n')
        cur, size = [], 0
    for x in arr:
        n = len(json.dumps(x))
        if size + n > 400_000: flush()
        cur.append(x); size += n
    flush(); chunks[key] = files
imp = ''.join(f'import {f.replace("-", "_")} from "./{f}"\n' for fs in chunks.values() for f in fs)
exp = ''.join(f'export const {k} = [{", ".join("..." + f.replace("-", "_") for f in fs)}]\n' for k, fs in chunks.items())
(OUT / 'data' / 'index.ts').write_text(HDR + imp + exp)
bd = by['pcb_board'][0]; outline = bd.get('outline')
rules = {'minTraceWidth': bd.get('min_trace_width'), 'minViaHoleDiameter': bd.get('min_via_hole_diameter'), 'minViaPadDiameter': bd.get('min_via_pad_diameter'),
         'minTraceToPadEdgeClearance': bd.get('min_trace_to_pad_edge_clearance'), 'minPadEdgeToPadEdgeClearance': bd.get('min_pad_edge_to_pad_edge_clearance'),
         'minViaHoleEdgeToViaHoleEdgeClearance': bd.get('min_via_hole_edge_to_via_hole_edge_clearance'), 'minViaEdgeToPadEdgeClearance': bd.get('min_via_edge_to_pad_edge_clearance'),
         'minPlatedHoleDrillEdgeToDrillEdgeClearance': bd.get('min_plated_hole_drill_edge_to_drill_edge_clearance')}
rule_props = ' '.join(f'{k}={{{v}}}' for k, v in rules.items() if v is not None)
sheets = '\n'.join(f'    <schematicsheet name={js(s)} displayName={js(d)} sheetIndex={{{i}}} />' for i, (s, d, _) in enumerate(SHEETS))
def cname(s): return ''.join(w.capitalize() for w in s.split('_'))
sheet_imports = ''.join(f'import {cname(s)} from "./parts/{s}"\n' for s, _, _ in SHEETS)
sheet_use = '\n'.join(f'    <{cname(s)} />' for s, _, _ in SHEETS)
(OUT / 'index.tsx').write_text(HDR + f'''// Four-layer CM4/RK3566 handheld carrier, as built and checked (source: {SRC.relative_to(R)}).
// Parts and footprints live in parts/<sheet>.tsx (one schematic sheet each); every pad's net is one <trace> to net.X;
// the routed copper, vias and pours are laid as saved (data/), nothing is autorouted.
import React from "react"
import {{ ports, traces, vias, pours }} from "./data"
{sheet_imports}
// BOARD_NO_COPPER=1 leaves the saved copper out (fast schematic iterations); the board itself always has it
const COPPER = typeof process === "undefined" || process.env?.BOARD_NO_COPPER !== "1"
export default () => (
  <board width={{{bd["width"]}}} height={{{bd["height"]}}} layers={{{bd["num_layers"]}}} thickness={{{bd["thickness"]}}} material="fr4"
    outline={{{js(outline)}}}
    routingDisabled schAutoLayoutEnabled
    pcbStyle={{{{ viaPadDiameter: 0.45, viaHoleDiameter: 0.3 }}}} {rule_props}
    title="Linux handheld carrier (CM4 / RK3566 module)">
{sheets}
{sheet_use}
    {{/* board-level notes and holes */}}
    {chr(10).join("    " + n for n in notes)}
    {{/* netlist: every pad to its net */}}
    {{ports.map((p: any, i: number) => <trace key={{`n${{i}}`}} from={{p.sel}} to={{`net.${{p.net}}`}} />)}}
    {{/* saved copper */}}
    {{COPPER && traces.map((t: any, i: number) => <pcbtrace key={{`t${{i}}`}} route={{t.route}} source_trace_id={{t.st}} />)}}
    {{COPPER && vias.map((v: any, i: number) => <via key={{`v${{i}}`}} pcbX={{v.x}} pcbY={{v.y}} fromLayer="top" toLayer="bottom" holeDiameter={{v.hole}} outerDiameter={{v.d}} connectsTo={{`net.${{v.net}}`}} />)}}
    {{COPPER && pours.map((p: any, i: number) => <copperpour key={{`p${{i}}`}} connectsTo={{`net.${{p.net}}`}} layer={{p.layer}} outline={{p.outline}} clearance={{0}} coveredWithSolderMask />)}}
  </board>
)
''')
summary = {'source': str(SRC.relative_to(R)), 'parts': sum(len(v) for v in parts_by_sheet.values()), 'per_sheet': {s: len(parts_by_sheet.get(s, [])) for s, _, _ in SHEETS},
           'ports': len(ports), 'traces': len(traces), 'vias': len(vias), 'pours': len(pours), 'skipped_components': skipped, 'unattributed_copper': unknown}
(OUT / 'export.json').write_text(json.dumps(summary, indent=1) + '\n')
print(json.dumps({**summary, 'unattributed_copper': len(unknown)}))
