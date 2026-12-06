#!/usr/bin/env bash
set -euo pipefail
switch_python="${SWITCH_PYTHON:-python3}"
d=dist/hub-upstream-pair
npm run check
"$switch_python" scripts/verify_hub_upstream_plan_geometry.py
GROUND_REPAIR=1 CHANNEL_PULLUP=1 node --import tsx scripts/build_hub_upstream_pair.tsx
"$switch_python" scripts/analyze_ground_islands.py "$d"
"$switch_python" scripts/analyze_ctrl_3v3_islands.py "$d"
node scripts/check_routing_candidate.mjs "$d"
"$switch_python" scripts/validate_routing_candidate.py "$d" evidence/controller/hub-upstream-pair/routing-plan.json
for net in SYS_5V AON_3V3 HUB_3V3 USB_PORT4_OVERCURRENT_N USB_PORT4_POWER_EN HUB_STRAP_40 HUB_STRAP_17 HUB_STRAP_31 MODULE_3V3 PD_SCL HUB_RBIAS HUB_UPSTREAM_N HUB_UPSTREAM_P; do
 "$switch_python" scripts/analyze_haptic_supply_islands.py "$d" "$net" "$net-islands.json"
done
"$switch_python" scripts/analyze_controller_usb_references.py "$d"
"$switch_python" scripts/analyze_audio_clock_reference.py "$d"
"$switch_python" scripts/measure_audio_ground_corridors.py "$d"
"$switch_python" scripts/analyze_hub_upstream_reference.py "$d"
"$switch_python" scripts/audit_inner_via_clearance.py "$d/circuit.json" "$d/inner-via-clearance.json"
"$switch_python" scripts/audit_thermal_plane_drills.py "$d"
"$switch_python" scripts/audit_outer_via_drill_clearance.py "$d"
"$switch_python" scripts/verify_hub_upstream_pair.py
