"""Writes board/ : the checked carrier as a self-contained tscircuit project that tscircuit renders to the same circuit
JSON as the routed build (dist/carrier-power/circuit.json), element for element and id for id.

It does not rebuild the board from the circuit JSON. It writes out the routed design's own element tree
(studies/carrier-power.tsx, recorded by scripts/dump_design_tree.tsx) in the same order: the board, every part with
its footprint, the nets and traces, the routing phases, the copper pours and the vias. tscircuit numbers what it
creates in element order, so the same tree gives the same ids. The phases that were routed by this repo's planners
(custom solvers behind tscircuit's algorithmFn interface) replay the traces those solvers handed to tscircuit in the
checked build (board/lib/replay.ts); phases with saved paths keep them as pcbTracePaths. Pours are poured by tscircuit
from the same <copperpour> elements, vias and trace ids come out of the same routing phases.

  board/index.tsx            the board and its children in order (parts by name, connectivity and routing blocks)
  board/parts/<sheet>.tsx    the parts of one schematic sheet, each an element with its exact footprint
  board/sections/NN-*.tsx    runs of nets/traces and of routing phases/pours/vias, in board order
  board/data/*.ts            saved routes (replayed traces, pcbTracePaths) and pour outlines, ~400 kB JSON strings
  board/lib/replay.ts        the replay algorithmFn

On top of the routed tree it only adds what the schematic needs, none of which touches the PCB: schematic sheets,
schSheetName and a schematic position per part (a spaced grid per sheet, replacing the old schematic coordinates),
power/ground/passive pin attributes, and it drops noSchematicRepresentation. scripts/check_board_parity.py proves the result against the routed build.

Usage: python3 scripts/export_board_tsx.py [design-tree.json] [circuit.json]
"""
import json, math, re, sys, shutil, collections
from pathlib import Path

R = Path(__file__).resolve().parents[1]
TREE = Path(sys.argv[1]) if len(sys.argv) > 1 else R / 'dist/carrier-power/design-tree.json'
SRC = Path(sys.argv[2]) if len(sys.argv) > 2 else R / 'dist/carrier-power/circuit.json'
OUT = R / 'board'
D = json.loads(TREE.read_text())
j = json.loads(SRC.read_text())
tree, replays = D['tree'], D['replays']
assert tree['t'] == 'board'
by = collections.defaultdict(list)
for e in j: by[e['type']].append(e)

def flat(cs):
    for c in cs:
        if c['t'] == 'fragment': yield from flat(c['c'])
        else: yield c
F = list(flat(tree['c']))
PART = ('chip', 'capacitor', 'resistor', 'inductor', 'diode', 'led')
CONN = ('net', 'trace')
ROUTE = ('autoroutingphase', 'copperpour', 'via')
for c in F:
    if c['t'] not in PART + CONN + ROUTE: raise SystemExit(f"element {c['t']} is not handled")
    if c['c']: raise SystemExit(f"{c['t']} has children")

# ---------------------------------------------------------------- nets per pin (for sheets and pin attributes) ------
comp = {c['source_component_id']: c for c in by['source_component']}
pc_of = {p['source_component_id']: p for p in by['pcb_component'] if p.get('source_component_id') in comp}
sport = {p['source_port_id']: p for p in by['source_port'] if p['source_component_id'] in comp}
netname = {n['source_net_id']: n['name'] for n in by['source_net']}
port_nets = collections.defaultdict(set); uf = {}
def find(a):
    while uf.setdefault(a, a) != a: uf[a] = uf[uf[a]]; a = uf[a]
    return a
for t in by['source_trace']:
    ps = t.get('connected_source_port_ids', []); ns = [netname[n] for n in t.get('connected_source_net_ids', []) if n in netname]
    for p in ps: port_nets[p].update(ns)
    for a, b in zip(ps, ps[1:]): uf[find(a)] = find(b)
groups = collections.defaultdict(set)
for p in sport: groups[find(p)].add(p)
for g in groups.values():
    names = set().union(*(port_nets[p] for p in g))
    for p in g: port_nets[p] |= names
xy = {comp[k]['name']: (v['center']['x'], v['center']['y']) for k, v in pc_of.items()}
ports_by_comp = collections.defaultdict(list)
for sp in sport.values(): ports_by_comp[comp[sp['source_component_id']]['name']].append(sp)
comps_on_net = collections.defaultdict(set)
for sp in sport.values():
    for n in port_nets[sp['source_port_id']]: comps_on_net[n].add(comp[sp['source_component_id']]['name'])

# ---------------------------------------------------------------- sheets --------------------------------------------
SHEETS = [  # (name, display name, anchor parts): small sheets, so the A4 auto layout stays readable
 ('module', 'Compute module connectors', ['J1', 'J2']),
 ('usb_pd', 'USB-C input and PD sink', ['U90', 'J90']),
 ('power_mcu', 'Power MCU', ['U97', 'SW97']),
 ('battery', 'Battery connector, charger and fuel gauge', ['J98', 'Q300', 'SP301', 'SP302', 'U300', 'L300', 'U304']),
 ('boost_5v', '5 V boost, load switches and always-on 3.3 V', ['U301', 'L301', 'U302', 'U305', 'U303']),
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
for s, _, ps in SHEETS:
    for p in ps: sheet_of[p] = s
parts = [c for c in F if c['t'] in PART]
pnames = [c['p']['name'] for c in parts]
if len(set(pnames)) != len(pnames): raise SystemExit('duplicate part names')
for n in pnames:
    if n.startswith('SW6') and n not in ('SW60', 'SW61'): sheet_of.setdefault(n, 'buttons_left' if xy.get(n, (0, 0))[0] < 0 else 'buttons_right')
    if n.startswith('TP60'): sheet_of[n] = 'controller'
    if n.startswith('TP97'): sheet_of[n] = 'power_mcu'
    if n.startswith(('TP64', 'TP65')): sheet_of[n] = 'haptics'
PASSIVE_CHIP = re.compile(r'^(SW|Y|J|D|TP|SP|TH|Q)\d+$|^U22[01]$')
POWER = re.compile(r'^(GND|.*_?[0-9]V[0-9]*$|.*3V3.*|.*5V.*|.*1V8.*|.*1V1.*|SYS_.*|.*VBUS.*|.*_VIN$|.*_REG$|USB_HOST_ID)$')
for _ in range(3):   # passives: the sheet of the nearest placed part they share a signal net with, else a rail
    for n in pnames:
        if n in sheet_of: continue
        nets = set().union(*(port_nets[sp['source_port_id']] for sp in ports_by_comp[n])) if ports_by_comp[n] else set()
        for pick in ([x for x in nets if not POWER.match(x)], list(nets)):
            cand = {m for x in pick for m in comps_on_net[x] if m != n and m in sheet_of}
            if cand:
                m = min(cand, key=lambda m: math.dist(xy.get(m, (0, 0)), xy.get(n, (0, 0)))); sheet_of[n] = sheet_of[m]; break
for n in pnames: sheet_of.setdefault(n, 'regulators')

# ---------------------------------------------------------------- schematic layout -----------------------------------
# Every part gets a place of its own on its sheet, with room for the net labels on its pins, so no label can land on
# a neighbour: integrated circuits first (largest first), then the two-pin parts in name order, packed in rows.
# Chip box sizes and pin sides are tscircuit's own (scripts/board_schematic_boxes.json, measured from a build); schWidth
# there is the width `tsci check schematic-placement` asks for where a box is too narrow for its pin labels.
BOXES = json.loads((R / 'scripts/board_schematic_boxes.json').read_text())
CH, PADX, PADY, GAP, ROW = 0.14, 0.45, 0.55, 0.5, 27.0     # label width per character, label padding, gaps, row width
# an A4 sheet holds about 31 x 21.6 schematic units inside its margin (tscircuit: 9.24 mm per unit)
def label_len(n, pin):
    ls = [len(x) for sp in ports_by_comp[n] if sp.get('pin_number') == pin for x in port_nets[sp['source_port_id']]]
    return max(ls) if ls else 0
def cell(c):
    """(left, right, down, up) extents of a part and its labels around its centre"""
    n = c['p']['name']
    if c['t'] == 'chip' or (c['t'] in ('diode', 'led') and n in BOXES):
        b = dict(BOXES.get(n) or {'w': 2.0, 'h': 0.2 * max(2, len(ports_by_comp[n]) // 2) + 0.6, 'sides': {}})
        b['w'] = max(b['w'], b.get('schWidth', 0))
        ext = {'left': 0.0, 'right': 0.0, 'top': 0.0, 'bottom': 0.0}; over = 0.0
        for sp in ports_by_comp[n]:
            pin = sp.get('pin_number'); side = b['sides'].get(f'pin{pin}', 'left'); ln = label_len(n, pin)
            if not ln: continue
            if side in ('left', 'right'): ext[side] = max(ext[side], 0.4 + CH * ln + PADX)
            else: ext[side] = max(ext[side], 0.4 + PADY + 0.3); over = max(over, CH * ln / 2 + PADX - b['w'] / 2)
        l = max(b['w'] / 2 + ext['left'], b['w'] / 2 + over); r = max(b['w'] / 2 + ext['right'], b['w'] / 2 + over)
        return l, r, b['h'] / 2 + ext['bottom'] + 0.8, b['h'] / 2 + ext['top'] + 0.8
    if sch_rot(c) is not None:     # upright between its rails: the rail symbols sit above and below, the label beside
        half = max(0.6, CH * max(label_len(n, 1), label_len(n, 2)) + 0.4)     # a label may run either way from its pin
        return half, half, 1.35, 1.35
    return 0.75 + CH * label_len(n, 1) + PADX, 0.75 + CH * label_len(n, 2) + PADX, 0.75, 0.75
def sch_rot(c):
    """two-pin parts on a rail stand upright: the ground pin faces down, the supply pin faces up (pin 1 is drawn left)"""
    n = c['p']['name']
    if c['t'] == 'chip' or n in BOXES: return None
    if c['t'] == 'capacitor': return None     # tscircuit's upright capacitor symbols drop the pos/neg port aliases: parity first
    def rail(pin):
        ns = set().union(*[port_nets[sp['source_port_id']] for sp in ports_by_comp[n] if sp.get('pin_number') == pin] or [set()])
        return 'gnd' if 'GND' in ns else 'pwr' if any(POWER.match(x) for x in ns) else None
    r1, r2 = rail(1), rail(2)
    if r2 == 'gnd' or (r1 == 'pwr' and r2 != 'pwr'): return -90
    if r1 == 'gnd' or r2 == 'pwr': return 90
    return None
sch_pos = {}; sch_sheet = {}; sheet_height = {}; SCH_SHEETS = []   # SCH_SHEETS: (name, display name), continuation sheets included
ROWS = {'display_bias': 24.0}    # narrower rows where a rail symbol is drawn left of the parts
MAXH = 19.0                      # of the 21.6 units an A4 sheet holds: a full sheet continues on "<name>_2"
for s, d, _ in SHEETS:
    mine = [c for c in parts if sheet_of[c['p']['name']] == s and ports_by_comp[c['p']['name']]]
    big = [c for c in mine if c['t'] == 'chip']; small = [c for c in mine if c['t'] != 'chip']
    big.sort(key=lambda c: -(cell(c)[2] + cell(c)[3]))
    small.sort(key=lambda c: sch_rot(c) is None)      # stable: the upright rail parts first, then the rest, each by name order
    # rows of parts, then rows onto sheets
    rows = [[]]; x = 0.0
    for grp in (big, small):
        if rows[-1]: rows.append([]); x = 0.0
        for c in grp:
            l, r, dn, up = cell(c)
            if c['t'] == 'chip' and s.startswith('buttons'): l += 0.7; r += 0.7     # the switches' shared ground label needs room
            if rows[-1] and x + l + r > ROWS.get(s, ROW): rows.append([]); x = 0.0
            rows[-1].append((c['p']['name'], x + l, dn, up)); x += l + r + GAP
    rows = [r for r in rows if r]
    page = 1; y = 0.0; cur = s; SCH_SHEETS.append((s, d))
    for r in rows:
        h = max(up for _, _, _, up in r) + max(dn for _, _, dn, _ in r)
        if y and y + h > MAXH:
            sheet_height[cur] = round(y, 2); page += 1; cur = f'{s}_{page}'; SCH_SHEETS.append((cur, f'{d} ({page})')); y = 0.0
        top = max(up for _, _, _, up in r)
        for n, cx, _, _ in r: sch_pos[n] = (round(cx, 3), round(-(y + top), 3)); sch_sheet[n] = cur
        y += h + GAP
    sheet_height[cur] = round(y, 2)

# ---------------------------------------------------------------- data modules --------------------------------------
data = {}          # key -> value, hoisted out of the TSX
def hoist(key, v):
    if key in data: raise SystemExit(f'data key {key} twice')
    data[key] = v; return f'data[{json.dumps(key)}]'

# ---------------------------------------------------------------- JSX -----------------------------------------------
PLAIN = re.compile(r'^[^"\\{}<>\n\r&]*$')
def expr(v, ind):
    """a JS expression for a recorded prop value; elements inside it become JSX"""
    if isinstance(v, dict):
        if set(v) == {'$el'}: return jsx(v['$el'], ind + 2)
        if set(v) == {'$replay'}: raise SystemExit('replay outside algorithmFn')
        return '{' + ', '.join(f'{json.dumps(k)}: {expr(x, ind)}' for k, x in v.items()) + '}'
    if isinstance(v, list): return '[' + ', '.join(expr(x, ind) for x in v) + ']'
    return json.dumps(v)
def attr(k, v, ind):
    if v is True: return k
    if isinstance(v, str) and PLAIN.match(v): return f'{k}="{v}"'
    return f'{k}={{{expr(v, ind)}}}'
def jsx(n, ind, props=None):
    p = n['p'] if props is None else props; sp = ' ' * ind
    if n['t'] == '#text': return '{' + json.dumps(n['p']['value']) + '}'
    a = ' '.join(attr(k, v, ind) for k, v in p.items())
    head = f"<{n['t']}{' ' + a if a else ''}"
    if not n['c']: return head + ' />'
    return head + '>\n' + ''.join(f'{sp}  {jsx(c, ind + 2)}\n' for c in n['c']) + f"{sp}</{n['t']}>"

# ---------------------------------------------------------------- parts ---------------------------------------------
def pin_attrs(n):
    """power/ground/passive pin attributes for the schematic's pin checks, from the nets of the checked build"""
    attrs = {}
    ports = sorted(ports_by_comp[n], key=lambda p: p.get('pin_number') or 0)
    for p in ports:
        if p.get('pin_number') is None: continue
        ns = port_nets[p['source_port_id']]; k = f"pin{p['pin_number']}"
        if 'GND' in ns or 'USB_HOST_ID' in ns: attrs[k] = {'requiresGround': True}
        elif any(POWER.match(x) for x in ns): attrs[k] = {'requiresPower': True}
    # switches, crystals, connectors, diodes, test pads and ESD arrays have no supply pin: their terminals are passive
    if PASSIVE_CHIP.match(n) and not any(v.get('requiresPower') for v in attrs.values()):
        has_gnd = any(v.get('requiresGround') for v in attrs.values())
        for p in ports:
            if p.get('pin_number') is None: continue
            k = f"pin{p['pin_number']}"
            attrs[k] = {**attrs.get(k, {}), 'isPassive': True, **({} if has_gnd else {'requiresGround': False})}
    return attrs
added = collections.Counter()
by_sheet = collections.defaultdict(list)
for c in parts:
    p = dict(c['p']); n = p['name']
    if ports_by_comp[n]:            # a part with pins is drawn; mechanical parts (mounting holes) stay off the schematic
        if p.pop('noSchematicRepresentation', None): added['noSchematicRepresentation removed'] += 1
        for k in ('schX', 'schY', 'schWidth', 'schHeight', 'schPinSpacing'):
            if k in p: p.pop(k); added[k + ' replaced' if k in ('schX', 'schY') else k + ' removed'] += 1
        p['schSheetName'] = sch_sheet[n]; p['schX'], p['schY'] = sch_pos[n]
        if sch_rot(c) is not None: p['schRotation'] = sch_rot(c); added['schRotation'] += 1
        if BOXES.get(n, {}).get('schWidth'): p['schWidth'] = BOXES[n]['schWidth']; added['schWidth (pin labels fit)'] += 1
        if c['t'] == 'chip':
            a = pin_attrs(n); have = p.get('pinAttributes') or {}
            merged = {k: {**a.get(k, {}), **have.get(k, {})} for k in list(have) + [k for k in a if k not in have]}
            if merged: p['pinAttributes'] = merged; added['pinAttributes'] += 1
    order = ['name'] + [k for k in p if k not in ('name', 'footprint', 'symbol', 'cadModel')] + [k for k in ('cadModel', 'symbol', 'footprint') if k in p]
    p = {k: p[k] for k in order}
    simple = ' '.join(attr(k, v, 2) for k, v in p.items() if k not in ('cadModel', 'symbol', 'footprint'))
    big = ''.join(f'\n    {attr(k, p[k], 2)}' for k in ('cadModel', 'symbol', 'footprint') if k in p)
    by_sheet[sheet_of[n]].append(f"export const {n} = (\n  <{c['t']} {simple}{big}\n  />\n)\n")

GEN = '// Generated by scripts/export_board_tsx.py from the checked carrier build: edit the design, not this file.\n'
shutil.rmtree(OUT, ignore_errors=True)
for d in ('parts', 'sections', 'data', 'lib'): (OUT / d).mkdir(parents=True)
disp = {s: d for s, d, _ in SHEETS}
for s, _, _ in SHEETS:
    (OUT / 'parts' / f'{s}.tsx').write_text(GEN + f'// Sheet "{disp[s]}": {len(by_sheet[s])} parts\nimport React from "react"\n\n' + '\n'.join(by_sheet[s]))

# ---------------------------------------------------------------- sections ------------------------------------------
def kind(c): return 'parts' if c['t'] in PART else 'connectivity' if c['t'] in CONN else 'routing'
blocks = []
for c in F:
    if blocks and blocks[-1][0] == kind(c): blocks[-1][1].append(c)
    else: blocks.append([kind(c), [c]])
def route_el(c):
    p = dict(c['p'])
    if c['t'] == 'autoroutingphase':
        if 'algorithmFn' in p:
            i = p['algorithmFn']['$replay']; r = replays[i]
            if r['name'] != p['name'] or r['phaseIndex'] != p['phaseIndex']: raise SystemExit(f"replay {i} is not phase {p['name']}")
            key = hoist(f"replay:{p['name']}", r['traces'])
            rest = ' '.join(attr(k, v, 4) for k, v in p.items() if k != 'algorithmFn')
            return f"<autoroutingphase {rest} algorithmFn={{replay({key})}} />"
        if 'pcbTracePaths' in p:
            key = hoist(f"paths:{p['name']}", p['pcbTracePaths'])
            rest = ' '.join(attr(k, v, 4) for k, v in p.items() if k != 'pcbTracePaths')
            return f"<autoroutingphase {rest} pcbTracePaths={{{key}}} />"
        raise SystemExit(f"phase {p['name']} has no saved route")
    if c['t'] == 'copperpour' and 'outline' in p and len(json.dumps(p['outline'])) > 400:
        key = hoist(f"outline:{p['name']}", p['outline'])
        rest = ' '.join(attr(k, v, 4) for k, v in p.items() if k != 'outline')
        return f"<copperpour {rest} outline={{{key}}} />"
    return jsx(c, 4)
index_children = []; imports = []; nsec = 0
for k, els in blocks:
    if k == 'parts':
        line = '    '
        for c in els:
            ref = f"{{{sheet_of[c['p']['name']]}Parts.{c['p']['name']}}}"
            if len(line) + len(ref) > 118: index_children.append(line.rstrip()); line = '    '
            line += ref
        index_children.append(line.rstrip()); continue
    nsec += 1; name = f'{nsec:02d}-{k}'; var = f'{k}{nsec:02d}'
    cnt = collections.Counter(c['t'] for c in els)
    what = ', '.join(f'{v} {t}' for t, v in cnt.items())
    body = '\n'.join('    ' + (route_el(c) if k == 'routing' else jsx(c, 4)) for c in els)
    head = GEN + f'// Board order block {nsec}: {what}\nimport React from "react"\n'
    if k == 'routing': head += 'import { data } from "../data"\nimport { replay } from "../lib/replay"\n'
    (OUT / 'sections' / f'{name}.tsx').write_text(head + f'\nexport default (\n  <>\n{body}\n  </>\n)\n')
    imports.append(f'import {var} from "./sections/{name}"'); index_children.append(f'    {{{var}}}')

# data modules: one JSON string each
keys = list(data); mods = [[]]; size = 0
for k in keys:
    s = len(json.dumps(data[k]))
    if mods[-1] and size + s > 400_000: mods.append([]); size = 0
    mods[-1].append(k); size += s
for i, ks in enumerate(mods):
    txt = json.dumps({k: data[k] for k in ks}, separators=(',', ':'))
    (OUT / 'data' / f'saved-{i}.ts').write_text(GEN + f'export default {json.dumps(txt)}\n')
(OUT / 'data' / 'index.ts').write_text(GEN + '// Saved routes and pour outlines by key: "replay:<phase>", "paths:<phase>", "outline:<pour>"\n'
    + ''.join(f'import s{i} from "./saved-{i}"\n' for i in range(len(mods)))
    + 'export const data: Record<string, any> = Object.assign({}, ' + ', '.join(f'JSON.parse(s{i})' for i in range(len(mods))) + ')\n')
(OUT / 'lib' / 'replay.ts').write_text('''// A routing phase whose result is saved. The custom planners of this repo route through tscircuit's algorithmFn
// interface; in the checked build each handed tscircuit a list of traces (pcb_trace_id, source_trace_id, connection
// name, route). This gives the phase that same list again, so tscircuit lays the same copper with the same ids.
export const replay = (traces: any[]) => async (_input: any) => {
  const done: Array<(event: any) => void> = []
  return {
    on(event: string, cb: (event: any) => void) {
      if (event === "complete") done.push(cb)
    },
    start() {
      for (const cb of done) cb({ type: "complete", traces: structuredClone(traces) })
    },
    stop() {},
  }
}
''')

# ---------------------------------------------------------------- index ---------------------------------------------
bp = dict(tree['p']); bp['schTraceAutoLabelEnabled'] = True; bp['title'] = 'Linux handheld carrier (CM4 / RK3566 module)'
battrs = '\n    '.join(attr(k, v, 4) for k, v in bp.items())
sheets = '\n'.join(f'    <schematicsheet name="{s}" displayName={json.dumps(d)} sheetIndex={{{i}}} />' for i, (s, d) in enumerate(SCH_SHEETS))
(OUT / 'index.tsx').write_text(GEN + f'''// Four-layer CM4/RK3566 handheld carrier, as routed and checked. tscircuit renders this to the same circuit JSON as
// the routed build (same parts, nets, traces, vias, pours and ids): the children below are the routed design's
// elements in their original order. Parts live in parts/<sheet>.tsx, nets and traces and the routing phases, pours and
// vias in sections/, saved routes in data/. See scripts/export_board_tsx.py and scripts/check_board_parity.py.
import React from "react"
''' + ''.join(f'import * as {s}Parts from "./parts/{s}"\n' for s, _, _ in SHEETS) + '\n'.join(imports) + f'''

export default () => (
  <board
    {battrs}
  >
{sheets}
''' + '\n'.join(index_children) + '\n  </board>\n)\n')

summary = {'source_tree': str(TREE.relative_to(R)) if TREE.is_relative_to(R) else TREE.name, 'circuit_sha256': D['circuit_sha256'],
           'elements': dict(collections.Counter(c['t'] for c in F)), 'replayed_phases': sum(1 for k in data if k.startswith('replay:')),
           'replayed_traces': sum(len(data[k]) for k in data if k.startswith('replay:')),
           'saved_path_phases': sum(1 for k in data if k.startswith('paths:')), 'sheets': {s: len(by_sheet[s]) for s, _, _ in SHEETS},
           'schematic_overlay': dict(added), 'sheet_height_units': sheet_height, 'data_modules': len(mods)}
(OUT / 'export.json').write_text(json.dumps(summary, indent=1) + '\n')
(OUT / 'README.md').write_text(f"""# board/ — the carrier as one tscircuit project

Generated by `scripts/export_board_tsx.py`; do not edit by hand. `index.tsx` is the whole board: {len(parts)} parts,
{sum(1 for c in F if c['t'] == 'net')} nets, {sum(1 for c in F if c['t'] == 'trace')} traces, {sum(1 for c in F if c['t'] == 'autoroutingphase')} routing phases, {sum(1 for c in F if c['t'] == 'copperpour')} copper pours and {sum(1 for c in F if c['t'] == 'via')} placed vias, on {len(SCH_SHEETS)} schematic sheets.

It is the routed design (`studies/carrier-power.tsx`) written out as plain TSX, element for element and in the same
order, so tscircuit gives it the same circuit JSON: the same parts, ports, nets, traces, vias and pours, with the same
ids. `scripts/check_board_parity.py` checks that against `dist/carrier-power/circuit.json`.

| Path | Holds |
| --- | --- |
| `index.tsx` | the `<board>`, its schematic sheets and its children in order |
| `parts/<sheet>.tsx` | the parts of one schematic sheet, each with its footprint, part numbers and 3D model |
| `sections/NN-connectivity.tsx` | runs of `<net>` and `<trace>` |
| `sections/NN-routing.tsx` | runs of `<autoroutingphase>`, `<copperpour>` and `<via>` |
| `data/` | saved routes and pour outlines |
| `lib/replay.ts` | gives a routing phase the traces it produced in the checked build |

Routing is not searched again. Each phase either carries its saved paths (`pcbTracePaths`) or replays the traces this
repo's planners handed to tscircuit through its `algorithmFn` interface. tscircuit still does the rest itself: it
lays the traces and vias, pours the copper and runs its checks.

The schematic is the only thing added on top of the routed design: sheets, a position per part, pin attributes
(power, ground, passive) and box widths. None of it changes the PCB or the netlist.

Regenerate and check:

```bash
GROUND_REPAIR=1 CHANNEL_PULLUP=1 npx tsx scripts/dump_design_tree.tsx dist/carrier-power/design-tree.json
```

```bash
python3 scripts/export_board_tsx.py
```

```bash
npx tsx scripts/build_board_tsx.tsx
```

```bash
python3 scripts/check_board_parity.py
```

`NO_PCB=1` on the build renders the schematic only (about half a minute); `NO_SCH=1` renders the PCB only.
""")
print(json.dumps(summary))
