#!/usr/bin/env bash
set -euo pipefail
switch_python="${SWITCH_PYTHON:-python3}"
npm run check
node --import tsx scripts/build_controller_usb_placement.tsx
node scripts/check_routing_candidate.mjs dist/controller-usb-placement
"$switch_python" scripts/validate_routing_candidate.py dist/controller-usb-placement evidence/controller/usb-pair/joint-routing-plan.json
"$switch_python" scripts/analyze_ground_islands.py dist/controller-usb-placement
"$switch_python" scripts/analyze_ctrl_3v3_islands.py dist/controller-usb-placement
"$switch_python" scripts/analyze_controller_5v_islands.py dist/controller-usb-placement
"$switch_python" scripts/analyze_haptic_supply_islands.py dist/controller-usb-placement
for hub_rail in MODULE_5V NVME_3V3 HP_3V3 USB_PORT1_VBUS USB_PORT2_VBUS HUB_BUCK_SW HUB_1V8_CORE HUB_1V8_PLL HUB_XTAL1 HUB_XTAL2 HUB_3V3 CTRL_CORE_1V1 CTRL_HAPTIC_ENABLE CTRL_ADC_RIGHT_X CTRL_QSPI_SD3 CTRL_BTN_R_N; do
 "$switch_python" scripts/analyze_haptic_supply_islands.py dist/controller-usb-placement "$hub_rail" "$hub_rail-islands.json"
done
"$switch_python" scripts/audit_inner_via_clearance.py dist/controller-usb-placement/circuit.json dist/controller-usb-placement/inner-via-clearance.json
"$switch_python" scripts/audit_thermal_plane_drills.py dist/controller-usb-placement
node scripts/verify_controller_usb_placement_cad.mjs dist/controller-usb-placement
"$switch_python" scripts/analyze_controller_usb_placement.py
"$switch_python" scripts/verify_display_connectors.py dist/controller-usb-placement/circuit.json --relocated-display
"$switch_python" scripts/analyze_controller_usb_references.py dist/controller-usb-placement
"$switch_python" scripts/verify_controller_usb_placement.py dist/controller-usb-placement
"$switch_python" scripts/plot_controller_usb_placement.py
