#!/usr/bin/env bash
set -euo pipefail
switch_python="${SWITCH_PYTHON:-python3}"
repo_root="$(pwd)"
d=dist/carrier-hdmi
"$switch_python" scripts/analyze_ground_islands.py "$d"
"$switch_python" scripts/analyze_ctrl_3v3_islands.py "$d"
node scripts/check_routing_candidate.mjs "$d"
"$switch_python" scripts/validate_routing_candidate.py "$d" evidence/routing/carrier-hdmi/acceptance-plan.json
for n in SYS_5V AON_3V3 HUB_3V3 MODULE_3V3 USB_MUX_OE_N USB_MUX_SELECT_RECOVERY; do
 "$switch_python" scripts/analyze_haptic_supply_islands.py "$d" "$n" "$n-islands.json"
done
for n in PD_RESET PD_SCL; do
 "$switch_python" scripts/analyze_haptic_supply_islands.py "$d" "$n" "$n-islands.json"
done
"$switch_python" scripts/analyze_module_usb_connectivity.py "$d"
"$switch_python" scripts/audit_outer_via_drill_clearance.py "$d" dist/carrier-refclk
"$switch_python" scripts/audit_inner_via_clearance.py "$d/circuit.json" "$d/inner-via-clearance.json"
"$switch_python" scripts/audit_thermal_plane_drills.py "$d"
"$switch_python" scripts/analyze_module_usb_reference.py "$d"
"$switch_python" scripts/analyze_controller_usb_references.py "$d"
"$switch_python" scripts/analyze_audio_clock_reference.py "$d"
"$switch_python" scripts/analyze_hub_upstream_reference.py "$d"
"$switch_python" scripts/analyze_controller_clock_reference.py "$d"
node scripts/verify_module_usb_cad.mjs "$d" evidence/cad-recovery/carrier-hdmi-models.json
"$switch_python" scripts/assess_module_usb_returns.py "$d" native-assessment.json evidence/routing/carrier-hdmi
for n in USB_C_SHIELD USB_C_INPUT_VBUS SPEAKER_L_P SPEAKER_L_N SPEAKER_R_P SPEAKER_R_N PCIE_HOST_RX_P PCIE_HOST_RX_N PCIE_HOST_TX_P PCIE_HOST_TX_N CTRL_BTN_DPAD_LEFT_N CTRL_BTN_LEFT_STICK_CLICK_N USB_PORT2_P USB_PORT2_N USB_PORT7_P USB_PORT7_N HUB_RBIAS HUB_STRAP_47 HUB_STRAP_50 USB_PORT4_OVERCURRENT_N USB_PORT4_POWER_EN CTRL_BTN_VOLUME_DOWN_N; do "$switch_python" scripts/analyze_haptic_supply_islands.py "$d" "$n" "$n-islands.json"; done
"$switch_python" scripts/analyze_haptic_supply_islands.py "$d" PCIE_REFCLK_P PCIE_REFCLK_P-islands.json NVME_REFCLK_P
"$switch_python" scripts/analyze_haptic_supply_islands.py "$d" PCIE_REFCLK_N PCIE_REFCLK_N-islands.json NVME_REFCLK_N
for n in D2_P D2_N D1_P D1_N D0_P D0_N CLK_P CLK_N CEC; do "$switch_python" scripts/analyze_haptic_supply_islands.py "$d" HDMI_$n HDMI_$n-islands.json HDMI_PORT_$n; done
for n in HDMI_DDC_SCL HDMI_DDC_SDA HDMI_HPD HDMI_PORT_5V; do "$switch_python" scripts/analyze_haptic_supply_islands.py "$d" "$n" "$n-islands.json"; done
"$switch_python" scripts/check_via_sizes.py "$d"
"$switch_python" scripts/verify_carrier_hdmi.py
