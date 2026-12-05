"""Authorize only the exact eight-net extension in the reconstruction plan.

Historical verifiers keep their original selected-net counts by default. This
explicit mode requires the strict baseline-copper report for the same artifact.
No routing, placement, geometry, via or physical-ground threshold is relaxed.
"""
import hashlib
import json
from pathlib import Path

ADDED = {'AON_FAULT_N', 'CTRL_RUN', 'HAPTIC_DRIVER_ENABLE',
         'USB_PORT5_OVERCURRENT_N', 'USB_PORT5_POWER_EN',
         'HDMI_DDC_SCL', 'HDMI_DDC_SDA', 'HDMI_HPD'}

def selected_count(original, directory, enabled=False):
    if not enabled:
        return original
    assert original == 141, 'Reconstruction gate requires the accepted audio baseline'
    root = Path(__file__).resolve().parents[1]
    base = json.loads((root / 'evidence/audio/rework-routing-plan.json').read_text())
    plan = json.loads((root / 'evidence/hdmi-reconstruction/routing-plan.json').read_text())
    names = lambda p: {n for phase in p['phases'] for n in phase['nets']}
    assert len(names(base)) == original
    assert names(plan) == names(base) | ADDED and not names(base) & ADDED
    raw = (directory / 'circuit.json').read_bytes()
    digest = hashlib.sha256(raw).hexdigest()
    preservation = json.loads((directory / 'preservation-verification.json').read_text())
    assert preservation['result'] == 'PASS' and preservation['input_sha256'] == digest
    assert preservation['baseline_sha256'] == '987774e0af4d30655024db065cf71d7ab5f957847c8574e50bd2619ce0b29b5b'
    assert preservation['baseline_traces_preserved'] == 233 and preservation['baseline_vias_preserved'] == 259
    assert preservation['pads_unchanged'] == 1369 and preservation['ground_ports_connected'] == 343
    accept = json.loads((directory / 'acceptance.json').read_text())
    assert accept['selected_pcb_ports'] == 740 and not accept['selected_unconnected_ports']
    return original + len(ADDED)
