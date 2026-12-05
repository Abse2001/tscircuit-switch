"""Audit actual shared connector control topology; no electrical acceptance implied."""
from pathlib import Path
import gzip, hashlib, json, sys
R = Path(__file__).resolve().parents[1]
directory = R / (sys.argv[1] if len(sys.argv) > 1 else 'dist/controller-usb-reference')
raw = (directory / 'circuit.json').read_bytes()
module_raw = gzip.decompress((R / 'evidence/module-0.1.26.circuit.json.gz').read_bytes())
assert hashlib.sha256(module_raw).hexdigest() == '6f8fee300fea33b9c559b555e1edd67e28abf0248dfb34e9e97abe47419008f0'

def topology(data):
    components = {x['source_component_id']: x for x in data if x['type'] == 'source_component'}
    ports = {x['source_port_id']: x for x in data if x['type'] == 'source_port'}
    parent = {}
    def find(x):
        parent.setdefault(x, x)
        if parent[x] != x:
            parent[x] = find(parent[x])
        return parent[x]
    for trace in data:
        if trace['type'] != 'source_trace':
            continue
        ids = trace.get('connected_source_port_ids', []) + trace.get('connected_source_net_ids', [])
        for item in ids[1:]:
            parent[find(item)] = find(ids[0])
    nets, members, by_pin = {}, {}, {}
    for item in data:
        if item['type'] == 'source_net':
            nets.setdefault(find(item['source_net_id']), []).append(item['name'])
    for pid, port in ports.items():
        component = components.get(port['source_component_id'])
        if component is None:  # Manual stitching-via layer ports are not supplier components.
            continue
        member = {'component': component['name'], 'pin': port.get('pin_number'), 'name': port['name']}
        members.setdefault(find(pid), []).append(member)
        by_pin[(component['name'], str(port.get('pin_number')))] = pid
    def at(ref, pin):
        root = find(by_pin[(ref, str(pin))])
        return {'nets': sorted(nets.get(root, [])), 'members': sorted(members.get(root, []), key=lambda x: (x['component'], str(x['pin'])))}
    return at, {c['name']: c for c in components.values()}

carrier, cc = topology(json.loads(raw))
module, mc = topology(json.loads(module_raw))
reserved = [76, 104, 106]
for pin in reserved:
    for at in (carrier, module):
        assert at('J1' if pin <= 100 else 'J2', pin if pin <= 100 else pin - 100)['nets'] == []
assert carrier('J1', 78)['nets'] == carrier('J1', 84)['nets'] == carrier('J1', 86)['nets'] == ['MODULE_3V3']
for pin, net in [(93, 'RECOVERY_GROUND_ONLY'), (99, 'GLOBAL_EN_OPEN_DRAIN')]:
    result = carrier('J1', pin)
    assert result['nets'] == [net] and result['members'] == [{'component': 'J1', 'pin': pin, 'name': result['members'][0]['name']}], result
for pin in [88, 90, 92, 100]:
    assert carrier('J1', pin)['nets'] == []
assert mc['R37']['resistance'] == 1000 and module('R37', 2)['nets'] == ['EMMC_CLK']
assert mc['R30']['resistance'] == 100000 and module('R30', 1)['nets'] == ['VCC5V0_SYS']
assert module('R30', 2)['nets'] == module('J1', 99)['nets'] == ['EN_3V3']
assert cc['U50']['manufacturer_part_number'] == 'TS3USB221ERSER'
assert carrier('U50', 10)['nets'] == ['MODULE_3V3']
assert cc['R500']['resistance'] == 10000 and carrier('R500', 2)['nets'] == ['USB_MUX_OE_N']
pins = [78, 84, 86, 88, 90, 92, 93, 99, 100]
report = {
    'status': 'PASS_TOPOLOGY_GUARDS_ELECTRICAL_COMPATIBILITY_UNQUALIFIED',
    'input_sha256': hashlib.sha256(raw).hexdigest(),
    'module_input_sha256': hashlib.sha256(module_raw).hexdigest(),
    'module_reference_release': '0.1.26; frozen reference, not a latest-release claim',
    'reserved_pins_clear': reserved,
    'pin_93_no_carrier_pullup_or_ground_switch': True,
    'pin_99_no_carrier_driver_or_pullup': True,
    'pins': {str(pin): {'carrier': carrier('J1', pin), 'rk_module': module('J1', pin)} for pin in pins},
    'resistor_endpoints': {ref: {'ohms': mc[ref]['resistance'], 'pin1': module(ref, 1), 'pin2': module(ref, 2)} for ref in ['R30', 'R37', 'R40', 'R41']},
    'carrier_module_3v3_loads': carrier('J1', 84),
    'findings': [
        'RK pin93 reaches EMMC_CLK through R37 1kohm. A common CM4 recovery ground switch would load the RK clock; preserve isolation until module-specific recovery is qualified.',
        'RK pin99 reaches SY8113BADC EN, with R30 100kohm to VCC5V0_SYS. The carrier net name alone does not implement open-drain shutdown; presently only its connector pad belongs to this net.',
        'Carrier pin78 ties to module-output pins84/86. RK VCCIO6 supplies U1 1L4/1L5 and GPIO2/3 pullups; verify actual SoC ball functions, voltage limits and startup sequencing before accepting this tie.',
        'MODULE_3V3 also supplies U50 USB mux and the native SD power-switch input. Qualify summed GPIO-bank, mux and SD currents against each module rail and connector limits.',
        'Pin92 and pin100 are unassigned on the carrier. No shared reset or power-good implementation is established.',
        'Logical topology does not prove routed contact, no-backpower behavior, connector mating, power sequencing or functional Linux support.'
    ],
    'electrical_compatibility_accepted': False,
    'manufacturing_ready': False,
}
(directory / 'dual-module-controls.json').write_text(json.dumps(report, indent=2) + '\n')
print(json.dumps({k: v for k, v in report.items() if k not in ['pins', 'resistor_endpoints', 'carrier_module_3v3_loads', 'findings']}, indent=2))
