#!/usr/bin/env bash
set -euo pipefail
switch_python="${SWITCH_PYTHON:-python3}"
repo_root="$(pwd)"
d=dist/remaining-nets-batch1
"$switch_python" scripts/analyze_ground_islands.py "$d"
"$switch_python" scripts/analyze_ctrl_3v3_islands.py "$d"
node scripts/check_routing_candidate.mjs "$d"
"$switch_python" scripts/validate_routing_candidate.py "$d" evidence/routing/remaining-nets-batch1/acceptance-plan.json
for n in SYS_5V AON_3V3 HUB_3V3 MODULE_3V3 USB_MUX_OE_N USB_MUX_SELECT_RECOVERY; do
 "$switch_python" scripts/analyze_haptic_supply_islands.py "$d" "$n" "$n-islands.json"
done
for n in PD_RESET PD_SCL HDMI_DDC_SCL HDMI_HPD; do
 "$switch_python" scripts/analyze_haptic_supply_islands.py "$d" "$n" "$n-islands.json"
done
"$switch_python" scripts/analyze_module_usb_connectivity.py "$d"
"$switch_python" scripts/audit_outer_via_drill_clearance.py "$d" dist/aon-short-trunk
"$switch_python" scripts/audit_inner_via_clearance.py "$d/circuit.json" "$d/inner-via-clearance.json"
"$switch_python" scripts/audit_thermal_plane_drills.py "$d"
"$switch_python" scripts/analyze_module_usb_reference.py "$d"
"$switch_python" scripts/analyze_controller_usb_references.py "$d"
"$switch_python" scripts/analyze_audio_clock_reference.py "$d"
"$switch_python" scripts/analyze_hub_upstream_reference.py "$d"
"$switch_python" scripts/analyze_controller_clock_reference.py "$d"
node scripts/verify_module_usb_cad.mjs "$d"
"$switch_python" scripts/assess_module_usb_returns.py "$d" native-assessment.json evidence/routing/remaining-nets-batch1
for n in USB_C_SHIELD USB_C_INPUT_VBUS SPEAKER_L_P SPEAKER_L_N SPEAKER_R_P SPEAKER_R_N; do "$switch_python" scripts/analyze_haptic_supply_islands.py "$d" "$n" "$n-islands.json"; done
"$switch_python" scripts/verify_remaining_nets_batch1.py
