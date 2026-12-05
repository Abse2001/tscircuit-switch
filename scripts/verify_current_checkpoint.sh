#!/usr/bin/env bash
set -euo pipefail
# Run from the repository root after build + prepare:registry.
# Use a Shapely-enabled virtual environment without changing the system Python.
switch_python="${SWITCH_PYTHON:-python3}"
"$switch_python" scripts/restore_module_backup.py
node scripts/check_routing_candidate.mjs dist/index
"$switch_python" scripts/validate_routing_candidate.py dist/index evidence/hdmi-reconstruction/routing-plan.json
"$switch_python" scripts/analyze_ground_islands.py dist/index
"$switch_python" scripts/verify_reconstructed_copper.py dist/index
"$switch_python" scripts/verify_usb_pd_candidate.py dist/index --audio-rework
"$switch_python" scripts/verify_usb_pd_mcu.py dist/index --audio-rework --reconstructed-controls
"$switch_python" scripts/verify_controller_candidate.py dist/index --pcie-controls --usb-pd --audio-rework
"$switch_python" scripts/verify_pcie_controls.py dist/index --usb-pd --audio-rework
"$switch_python" scripts/verify_sd_study.py dist/index --pcie-controls
"$switch_python" scripts/verify_audio_candidate.py dist/index --dac-rework --reconstructed-controls
"$switch_python" scripts/verify_additions.py
"$switch_python" scripts/verify_display_connectors.py
"$switch_python" scripts/audit_inner_via_clearance.py
