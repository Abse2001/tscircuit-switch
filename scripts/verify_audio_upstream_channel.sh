#!/usr/bin/env bash
set -euo pipefail
switch_python="${SWITCH_PYTHON:-python3}"
npm run check
CHANNEL_PULLUP=1 node --import tsx scripts/build_audio_upstream_channel.tsx
"$switch_python" scripts/analyze_ground_islands.py dist/audio-upstream-pullup
"$switch_python" scripts/analyze_ctrl_3v3_islands.py dist/audio-upstream-pullup
node scripts/check_routing_candidate.mjs dist/audio-upstream-pullup
"$switch_python" scripts/validate_routing_candidate.py dist/audio-upstream-pullup evidence/controller/audio-upstream-channel/routing-plan.json
for net in HUB_3V3 USB_PORT4_OVERCURRENT_N HUB_STRAP_48 USB_PORT3_N USB_PORT3_P SYS_5V AON_3V3; do
 "$switch_python" scripts/analyze_haptic_supply_islands.py dist/audio-upstream-pullup "$net" "$net-islands.json"
done
node scripts/verify_controller_usb_reference_cad.mjs dist/audio-upstream-pullup
"$switch_python" scripts/verify_display_connectors.py dist/audio-upstream-pullup/circuit.json --relocated-display
"$switch_python" scripts/analyze_controller_usb_references.py dist/audio-upstream-pullup
"$switch_python" scripts/analyze_audio_clock_reference.py dist/audio-upstream-pullup
"$switch_python" scripts/audit_inner_via_clearance.py dist/audio-upstream-pullup/circuit.json dist/audio-upstream-pullup/inner-via-clearance.json
"$switch_python" scripts/audit_thermal_plane_drills.py dist/audio-upstream-pullup
"$switch_python" scripts/audit_dual_module_controls.py dist/audio-upstream-pullup
"$switch_python" scripts/analyze_audio_upstream_channel.py
"$switch_python" scripts/verify_audio_upstream_channel.py
"$switch_python" scripts/plot_audio_upstream_channel.py
