"""Audit logical connector assignments; never treat this as electrical/DRC approval.
Usage: python3 scripts/audit_module_interface.py <module-v25.json> <module-v26.json>
Inputs are public Circuit JSON from abse/rk3566-lpddr4-module releases 0.1.25/0.1.26.
"""
import csv, hashlib, json, math, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]

def extract(path):
    raw = path.read_bytes()
    data = json.loads(raw)
    parent = {}
    def find(x):
        parent.setdefault(x, x)
        if parent[x] != x:
            parent[x] = find(parent[x])
        return parent[x]
    for t in data:
        if t['type'] == 'source_trace':
            ids = t.get('connected_source_port_ids', []) + t.get('connected_source_net_ids', [])
            for x in ids[1:]:
                parent[find(x)] = find(ids[0])
    nets = {}
    for n in data:
        if n['type'] == 'source_net':
            nets.setdefault(find(n['source_net_id']), set()).add(n['name'])
    components = {c['source_component_id']: c for c in data if c['type'] == 'source_component'}
    connectors = {k: v for k, v in components.items() if v.get('name') in ('J1', 'J2')}
    pcb = {c['source_component_id']: c for c in data if c['type'] == 'pcb_component'}
    pads = {p['source_port_id']: p for p in data if p['type'] == 'pcb_port' and 'source_port_id' in p}
    members = {}
    for p in data:
        if p['type'] == 'source_port':
            c = components.get(p['source_component_id'], {'name': p['source_component_id']})
            members.setdefault(find(p['source_port_id']), []).append({'component': c.get('name'), 'port': p.get('name'), 'resistance': c.get('resistance'), 'capacitance': c.get('capacitance')})
    pins = {}
    for p in data:
        if p['type'] != 'source_port' or p['source_component_id'] not in connectors:
            continue
        c = connectors[p['source_component_id']]
        number = int(p['pin_number']) + (100 if c['name'] == 'J2' else 0)
        pad = pads[p['source_port_id']]
        pins[number] = {'connector': c['name'], 'local_pin': int(p['pin_number']), 'label': p['name'], 'nets': sorted(nets.get(find(p['source_port_id']), [])), 'x': pad['x'], 'y': pad['y'], 'do_not_connect': p.get('do_not_connect', False)}
    assert set(pins) == set(range(1, 201)), 'Expected two complete 100-pin connectors'
    return {'sha256': hashlib.sha256(raw).hexdigest(), 'pins': pins, 'connectors': {c['name']: {'mpn': c.get('manufacturer_part_number'), 'center': pcb[k]['center'], 'layer': pcb[k]['layer'], 'rotation': pcb[k]['rotation']} for k, c in connectors.items()}, 'critical_net_members': {n: members.get(k, []) for k, names in nets.items() for n in names if n in ('VCCIO6', 'CM4_nRPIBOOT', 'EN_3V3', 'PCIE20_REFCLKP', 'PCIE20_REFCLKN')}}

def main():
    if len(sys.argv) != 3:
        raise SystemExit(__doc__)
    old, new = [extract(Path(p)) for p in sys.argv[1:]]
    carrier = extract(ROOT / 'dist/native-roundtrip.circuit.json')
    changes = [i for i in old['pins'] if old['pins'][i]['nets'] != new['pins'][i]['nets']]
    missing = [i for i, p in carrier['pins'].items() if p['nets'] and not new['pins'][i]['nets']]
    reserved = [76, 104, 106]
    reserved_clear = all(not board['pins'][i]['nets'] for board in (carrier, old, new) for i in reserved)
    offsets = {j: {a: carrier['connectors'][j]['center'][a] - new['connectors'][j]['center'][a] for a in ('x', 'y')} for j in ('J1', 'J2')}
    report = {
        'scope': 'Logical net assignment and nominal connector geometry only; not electrical compatibility or fabrication approval',
        'module_project': 'https://tscircuit.com/abse/rk3566-lpddr4-module',
        'module_inputs': {'0.1.25': {'path': 'index.circuit.json', 'sha256': old['sha256']}, '0.1.26': {'path': 'dist/index/circuit.json', 'sha256': new['sha256']}},
        'carrier_input_sha256': carrier['sha256'],
        'module_revision_assignment_changes': changes,
        'module_revision_max_pad_center_change_mm': max(math.hypot(old['pins'][i]['x']-new['pins'][i]['x'], old['pins'][i]['y']-new['pins'][i]['y']) for i in old['pins']),
        'carrier_assigned_pins': sum(bool(p['nets']) for p in carrier['pins'].values()),
        'module_assigned_pins': sum(bool(p['nets']) for p in new['pins'].values()),
        'carrier_assigned_but_module_unassigned': missing,
        'reserved_pin_numbers_checked': reserved,
        'reserved_pins_unconnected': reserved_clear,
        'connector_center_translation_mm': offsets,
        'status': 'UNQUALIFIED',
        'unresolved': ['Official CM4 full pin table requires fresh manufacturer-source verification; carrier labels alone are not authoritative.', 'Pin 78 VCCIO6 voltage and sequencing need verification against CM4 GPIO_VREF.', 'Pin 93 recovery path uses a 1 kohm resistor on RK module; verify voltage and grounding behavior.', 'Pin 99 EN_3V3 behavior and 5 V power budget need qualification.', 'PCIe reference clock coupling, direction and clock architecture need qualification.', 'Male/female solder-pad centers are not mating contact centers; obtain manufacturer mating drawings and CAD.', 'HDMI, DSI, SD boot behavior and all used pins need functional electrical review.'],
    }
    (ROOT / 'evidence/module-interface-extract.json').write_text(json.dumps({'module_0.1.25': old, 'module_0.1.26': new, 'carrier': carrier}, indent=2)+'\n')
    (ROOT / 'dist/module-interface-audit.json').write_text(json.dumps(report, indent=2)+'\n')
    with (ROOT / 'dist/module-interface-pinout.csv').open('w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(['global_pin', 'connector', 'local_pin', 'carrier_label', 'carrier_nets', 'module_0.1.25_nets', 'module_0.1.26_nets', 'carrier_do_not_connect'])
        for i, p in carrier['pins'].items():
            writer.writerow([i, p['connector'], p['local_pin'], p['label'], '|'.join(p['nets']), '|'.join(old['pins'][i]['nets']), '|'.join(new['pins'][i]['nets']), p['do_not_connect']])
    print(json.dumps(report, indent=2))
    assert reserved_clear and not changes and not missing, 'Interface regression requires review'

if __name__ == '__main__':
    main()
