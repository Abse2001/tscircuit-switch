#!/usr/bin/env bash
set -euo pipefail
switch_python="${SWITCH_PYTHON:-python3}"
d=dist/audio-ground-corridors-six-repaired
npm run check
# Uses the hash-checked six-crossing predecessor saved with this checkpoint.
GROUND_REPAIR=1 CHANNEL_PULLUP=1 node --import tsx scripts/build_audio_ground_corridors.tsx
"$switch_python" scripts/analyze_ground_islands.py "$d"
"$switch_python" scripts/analyze_ctrl_3v3_islands.py "$d"
node scripts/check_routing_candidate.mjs "$d"
"$switch_python" scripts/validate_routing_candidate.py "$d" evidence/controller/audio-upstream-channel/routing-plan.json
for net in HUB_3V3 USB_PORT4_OVERCURRENT_N HUB_STRAP_48 USB_PORT3_N USB_PORT3_P SYS_5V AON_3V3 HUB_STRAP_47 CTRL_HAPTIC_RIGHT_SDA CTRL_HAPTIC_RIGHT_SCL CTRL_IMU_SCL CTRL_IMU_SDA CTRL_IMU_INTERRUPT; do
 "$switch_python" scripts/analyze_haptic_supply_islands.py "$d" "$net" "$net-islands.json"
done
node scripts/verify_controller_usb_reference_cad.mjs "$d"
"$switch_python" scripts/verify_display_connectors.py "$d/circuit.json" --relocated-display
"$switch_python" scripts/analyze_controller_usb_references.py "$d"
"$switch_python" scripts/analyze_audio_clock_reference.py "$d"
"$switch_python" scripts/audit_inner_via_clearance.py "$d/circuit.json" "$d/inner-via-clearance.json"
"$switch_python" scripts/audit_thermal_plane_drills.py "$d"
"$switch_python" scripts/audit_dual_module_controls.py "$d"
"$switch_python" scripts/measure_audio_ground_corridors.py "$d"
"$switch_python" scripts/verify_audio_ground_corridors.py
"$switch_python" scripts/plot_audio_ground_corridors.py
