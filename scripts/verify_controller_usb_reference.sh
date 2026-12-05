#!/usr/bin/env bash
set -euo pipefail
switch_python="${SWITCH_PYTHON:-python3}"
npm run check
node --import tsx scripts/build_controller_usb_reference.tsx
node scripts/check_routing_candidate.mjs dist/controller-usb-reference
"$switch_python" scripts/validate_routing_candidate.py dist/controller-usb-reference evidence/controller/usb-pair/joint-routing-plan.json
"$switch_python" scripts/analyze_ground_islands.py dist/controller-usb-reference
"$switch_python" scripts/analyze_ctrl_3v3_islands.py dist/controller-usb-reference
"$switch_python" scripts/analyze_controller_5v_islands.py dist/controller-usb-reference
"$switch_python" scripts/analyze_haptic_supply_islands.py dist/controller-usb-reference
for hub_rail in MODULE_5V NVME_3V3 HP_3V3 USB_PORT1_VBUS USB_PORT2_VBUS HUB_BUCK_SW HUB_1V8_CORE HUB_1V8_PLL HUB_XTAL1 HUB_XTAL2 HUB_3V3 CTRL_CORE_1V1 CTRL_HAPTIC_ENABLE CTRL_ADC_RIGHT_X; do
 "$switch_python" scripts/analyze_haptic_supply_islands.py dist/controller-usb-reference "$hub_rail" "$hub_rail-islands.json"
done
"$switch_python" scripts/audit_inner_via_clearance.py dist/controller-usb-reference/circuit.json dist/controller-usb-reference/inner-via-clearance.json
"$switch_python" scripts/audit_thermal_plane_drills.py dist/controller-usb-reference
node scripts/verify_controller_usb_reference_cad.mjs dist/controller-usb-reference
"$switch_python" scripts/analyze_controller_usb_reference.py
"$switch_python" scripts/verify_display_connectors.py dist/controller-usb-reference/circuit.json --relocated-display
"$switch_python" scripts/analyze_controller_usb_references.py dist/controller-usb-reference
"$switch_python" scripts/verify_controller_usb_reference.py dist/controller-usb-reference
"$switch_python" scripts/plot_controller_usb_reference.py
