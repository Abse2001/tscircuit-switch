#!/usr/bin/env bash
set -euo pipefail
switch_python="${SWITCH_PYTHON:-python3}"
npm run check
node --import tsx scripts/build_audio_usb_pair.tsx
"$switch_python" scripts/analyze_ground_islands.py dist/audio-usb-pair
"$switch_python" scripts/analyze_ctrl_3v3_islands.py dist/audio-usb-pair
node scripts/check_routing_candidate.mjs dist/audio-usb-pair
"$switch_python" scripts/validate_routing_candidate.py dist/audio-usb-pair evidence/controller/audio-usb/routing-plan.json
"$switch_python" scripts/analyze_controller_5v_islands.py dist/audio-usb-pair
"$switch_python" scripts/analyze_haptic_supply_islands.py dist/audio-usb-pair
for hub_rail in MODULE_5V NVME_3V3 HP_3V3 USB_PORT1_VBUS USB_PORT2_VBUS HUB_BUCK_SW HUB_1V8_CORE HUB_1V8_PLL HUB_XTAL1 HUB_XTAL2 HUB_3V3 CTRL_CORE_1V1 CTRL_HAPTIC_ENABLE CTRL_ADC_RIGHT_X MODULE_3V3 USB_PORT3_VBUS USB_PORT7_VBUS AUDIO_XTI AUDIO_XTO USB_PORT4_VBUS USB_PORT5_VBUS USB_PORT6_VBUS USB_PORT6_POWER_EN USB_PORT6_OVERCURRENT_N USB_PORT7_POWER_EN USB_PORT7_OVERCURRENT_N; do
 "$switch_python" scripts/analyze_haptic_supply_islands.py dist/audio-usb-pair "$hub_rail" "$hub_rail-islands.json"
done
"$switch_python" scripts/audit_inner_via_clearance.py dist/audio-usb-pair/circuit.json dist/audio-usb-pair/inner-via-clearance.json
"$switch_python" scripts/audit_thermal_plane_drills.py dist/audio-usb-pair
node scripts/verify_controller_usb_reference_cad.mjs dist/audio-usb-pair
"$switch_python" scripts/verify_display_connectors.py dist/audio-usb-pair/circuit.json --relocated-display
"$switch_python" scripts/analyze_controller_usb_references.py dist/audio-usb-pair
"$switch_python" scripts/analyze_audio_clock_reference.py dist/audio-usb-pair
"$switch_python" scripts/audit_dual_module_controls.py dist/audio-usb-pair
"$switch_python" scripts/analyze_haptic_supply_islands.py dist/audio-usb-pair SYS_5V SYS_5V-islands.json
"$switch_python" scripts/analyze_haptic_supply_islands.py dist/audio-usb-pair AON_3V3 AON_3V3-islands.json
"$switch_python" scripts/analyze_haptic_supply_islands.py dist/audio-usb-pair AUDIO_USB_N AUDIO_USB_N-islands.json
"$switch_python" scripts/analyze_haptic_supply_islands.py dist/audio-usb-pair AUDIO_USB_P AUDIO_USB_P-islands.json
"$switch_python" scripts/analyze_audio_usb_pair.py
"$switch_python" scripts/verify_audio_usb_pair.py
"$switch_python" scripts/plot_audio_usb_pair.py
