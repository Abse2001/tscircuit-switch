#!/usr/bin/env bash
set -euo pipefail
switch_python="${SWITCH_PYTHON:-python3}"
npm run check
node --import tsx scripts/build_hub_supply_bypass.tsx
node scripts/check_routing_candidate.mjs dist/hub-supply-bypass
"$switch_python" scripts/validate_routing_candidate.py dist/hub-supply-bypass evidence/power/hub-3v3/routing-plan.json
"$switch_python" scripts/analyze_ground_islands.py dist/hub-supply-bypass
"$switch_python" scripts/analyze_ctrl_3v3_islands.py dist/hub-supply-bypass
"$switch_python" scripts/analyze_controller_5v_islands.py dist/hub-supply-bypass
"$switch_python" scripts/analyze_haptic_supply_islands.py dist/hub-supply-bypass
for hub_rail in MODULE_5V NVME_3V3 HP_3V3 USB_PORT1_VBUS USB_PORT2_VBUS HUB_BUCK_SW HUB_1V8_CORE HUB_1V8_PLL HUB_XTAL1 HUB_XTAL2 HUB_3V3; do
 "$switch_python" scripts/analyze_haptic_supply_islands.py dist/hub-supply-bypass "$hub_rail" "$hub_rail-islands.json"
done
"$switch_python" scripts/audit_inner_via_clearance.py dist/hub-supply-bypass/circuit.json dist/hub-supply-bypass/inner-via-clearance.json
"$switch_python" scripts/audit_thermal_plane_drills.py dist/hub-supply-bypass
node scripts/verify_hub_supply_bypass_cad.mjs dist/hub-supply-bypass
"$switch_python" scripts/analyze_hub_supply_bypass.py
"$switch_python" scripts/verify_display_connectors.py dist/hub-supply-bypass/circuit.json --relocated-display
"$switch_python" scripts/verify_hub_supply_bypass.py dist/hub-supply-bypass
"$switch_python" scripts/plot_hub_supply_bypass.py
