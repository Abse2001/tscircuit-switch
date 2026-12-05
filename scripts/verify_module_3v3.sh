#!/usr/bin/env bash
set -euo pipefail
switch_python="${SWITCH_PYTHON:-python3}"
npm run check
node --import tsx scripts/build_module_3v3.tsx
node scripts/check_routing_candidate.mjs dist/module-3v3
"$switch_python" scripts/validate_routing_candidate.py dist/module-3v3 evidence/power/module-3v3/routing-plan.json
"$switch_python" scripts/analyze_ground_islands.py dist/module-3v3
"$switch_python" scripts/analyze_ctrl_3v3_islands.py dist/module-3v3
"$switch_python" scripts/analyze_controller_5v_islands.py dist/module-3v3
"$switch_python" scripts/analyze_haptic_supply_islands.py dist/module-3v3
for hub_rail in MODULE_5V NVME_3V3 HP_3V3 USB_PORT1_VBUS USB_PORT2_VBUS HUB_BUCK_SW HUB_1V8_CORE HUB_1V8_PLL HUB_XTAL1 HUB_XTAL2 HUB_3V3 CTRL_CORE_1V1 CTRL_HAPTIC_ENABLE CTRL_ADC_RIGHT_X MODULE_3V3; do
 "$switch_python" scripts/analyze_haptic_supply_islands.py dist/module-3v3 "$hub_rail" "$hub_rail-islands.json"
done
"$switch_python" scripts/audit_inner_via_clearance.py dist/module-3v3/circuit.json dist/module-3v3/inner-via-clearance.json
"$switch_python" scripts/audit_thermal_plane_drills.py dist/module-3v3
node scripts/verify_controller_usb_reference_cad.mjs dist/module-3v3
"$switch_python" scripts/verify_display_connectors.py dist/module-3v3/circuit.json --relocated-display
"$switch_python" scripts/analyze_controller_usb_references.py dist/module-3v3
"$switch_python" scripts/audit_dual_module_controls.py dist/module-3v3
"$switch_python" scripts/analyze_module_3v3.py
"$switch_python" scripts/verify_module_3v3.py
"$switch_python" scripts/plot_module_3v3.py
