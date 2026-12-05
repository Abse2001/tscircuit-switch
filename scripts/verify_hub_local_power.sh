#!/usr/bin/env bash
set -euo pipefail
switch_python="${SWITCH_PYTHON:-python3}"
npm run check
node --import tsx scripts/build_hub_local_power.tsx
node scripts/check_routing_candidate.mjs dist/hub-local-power
"$switch_python" scripts/validate_routing_candidate.py dist/hub-local-power evidence/power/hub-local-power/routing-plan.json
"$switch_python" scripts/analyze_ground_islands.py dist/hub-local-power
"$switch_python" scripts/analyze_ctrl_3v3_islands.py dist/hub-local-power
"$switch_python" scripts/analyze_controller_5v_islands.py dist/hub-local-power
"$switch_python" scripts/analyze_haptic_supply_islands.py dist/hub-local-power
for hub_rail in MODULE_5V NVME_3V3 HP_3V3 USB_PORT1_VBUS USB_PORT2_VBUS HUB_BUCK_SW HUB_1V8_CORE HUB_1V8_PLL; do
 "$switch_python" scripts/analyze_haptic_supply_islands.py dist/hub-local-power "$hub_rail" "$hub_rail-islands.json"
done
"$switch_python" scripts/audit_inner_via_clearance.py dist/hub-local-power/circuit.json dist/hub-local-power/inner-via-clearance.json
"$switch_python" scripts/audit_thermal_plane_drills.py dist/hub-local-power
node scripts/verify_hub_local_cad.mjs dist/hub-local-power
"$switch_python" scripts/analyze_hub_local_dc.py
"$switch_python" scripts/verify_hub_local_power.py dist/hub-local-power
"$switch_python" scripts/verify_display_connectors.py dist/hub-local-power/circuit.json --relocated-display
"$switch_python" scripts/plot_hub_bypass.py
"$switch_python" scripts/plot_hub_support.py
