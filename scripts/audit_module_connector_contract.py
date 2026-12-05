"""Read-only connector identity, drawing and footprint comparison.

No cross-brand mating or electrical acceptance is inferred from land coordinates.
Run with python3 scripts/audit_module_connector_contract.py.
"""
import hashlib
import json
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'evidence/module-qualification/connector-fit'


def load(path, expected=None):
    raw = (ROOT / path).read_bytes()
    digest = hashlib.sha256(raw).hexdigest()
    if expected:
        assert digest == expected, (path, digest)
    return json.loads(raw), {'path': path, 'sha256': digest}


def connector(data, name=None):
    source = next(x for x in data if x['type'] == 'source_component'
                  and (name is None or x.get('name') == name))
    component = next(x for x in data if x['type'] == 'pcb_component'
                     and x['source_component_id'] == source['source_component_id'])
    pads = [dict(x, local_x=x['x']-component['center']['x'],
                 local_y=x['y']-component['center']['y']) for x in data
            if x['type'] == 'pcb_smtpad' and x['pcb_component_id'] == component['pcb_component_id']]
    cad = [x for x in data if x['type'] == 'cad_component'
           and x.get('source_component_id') == source['source_component_id']]
    return source, component, pads, cad


def label(pad):
    return pad['port_hints'][0]


carrier, carrier_receipt = load('dist/hub-control-escape/circuit.json',
    'e77e41647b79cbe31c50716bfba84aad48ca7a3ec3538bb9aa1fb19a025fed19')
module, module_receipt = load('evidence/module-0.1.26.circuit.json',
    '6f8fee300fea33b9c559b555e1edd67e28abf0248dfb34e9e97abe47419008f0')
supplier, supplier_receipt = load('dist/module-connector-footprint/circuit.json')
ss, sc, sp, sm = connector(supplier)
result = {'inputs': [carrier_receipt, module_receipt, supplier_receipt],
          'carrier_modified': False, 'module_modified': False,
          'mating_accepted': False, 'order_ready': False, 'connectors': []}
for name in ['J1', 'J2']:
    cs, cc, cp, cm = connector(carrier, name)
    ms, mc, mp, mm = connector(module, name)
    assert len(mp) == len(sp) == 104
    # Nearest positions only: retain every mismatch rather than force pin identity.
    pairs = []
    for p in mp:
        q = min(sp, key=lambda q: math.hypot(p['local_x']-q['local_x'], p['local_y']-q['local_y']))
        pairs.append({'module_pad': label(p), 'supplier_pad': label(q),
                      'center_delta_mm': math.hypot(p['local_x']-q['local_x'], p['local_y']-q['local_y']),
                      'module_size_mm': [p['width'], p['height']],
                      'supplier_size_mm': [q['width'], q['height']]})
    assert len({x['supplier_pad'] for x in pairs}) == 104
    urls = [v for cad in mm for k, v in cad.items() if k.startswith('model_') and k.endswith('_url')]
    assert urls and all('/C531031.' in u for u in urls)
    assert ms['supplier_part_numbers']['jlcpcb'] == ['C53200820']
    signal = [x for x in pairs if not x['module_pad'].startswith('MH')]
    retention = [x for x in pairs if x['module_pad'].startswith('MH')]
    assert len(signal) == 100 and len(retention) == 4
    # Manufacturer drawing: 0.23+/-0.02 signal land width and 0.65+/-0.02 length.
    assert all(.21 <= x['module_size_mm'][1] <= .25 and .63 <= x['module_size_mm'][0] <= .67 for x in signal)
    result['connectors'].append({
        'name': name, 'carrier_mpn': cs['manufacturer_part_number'],
        'module_mpn': ms['manufacturer_part_number'], 'module_cad_urls': urls,
        'module_cad_matches_bom': False,
        'nominal_center_translation_mm': {k: cc['center'][k]-mc['center'][k] for k in ['x','y']},
        'signal_pad_max_center_delta_mm': max(x['center_delta_mm'] for x in signal),
        'retention_pad_max_center_delta_mm': max(x['center_delta_mm'] for x in retention),
        'module_signal_lands_within_drawing_dimensions': True,
        'supplier_signal_land_width_below_drawing_minimum': all(x['supplier_size_mm'][1] < .21 for x in signal),
        'module_retention_land_width_below_drawing_minimum': all(x['module_size_mm'][1] < .33 for x in retention),
        'retention_land_review_required': True,
        'pad_correspondence': pairs})
result['current_contract'] = {
    'rated_A_per_contact': .3, 'module_5V_positive_contacts': [77,79,81,83,85,87],
    'nominal_balanced_sum_A': 1.8, 'sum_is_qualified_load_limit': False,
    'provisional_3A_load_average_A_per_contact': .5,
    'converter_capacity_forces_load_current': False,
    'contact_resistance_max_ohm': .09, 'contact_resistance_min_ohm': None,
    'equal_six_contact_parallel_resistance_at_max_ohm': .015,
    'total_path_15mOhm_assumption_qualified': False,
    'requires': ['load profile including module-sourced peripheral loads',
                 'contact current sharing and temperature review',
                 'cross-brand mating qualification or exact qualified mating pair']}
OUT.mkdir(parents=True, exist_ok=True)
(OUT/'connector-contract.json').write_text(json.dumps(result, indent=2)+'\n')
print(json.dumps({k:v for k,v in result.items() if k != 'connectors'}, indent=2))
for c in result['connectors']:
    print(c['name'], 'signal center delta', c['signal_pad_max_center_delta_mm'],
          'retention center delta', c['retention_pad_max_center_delta_mm'])
