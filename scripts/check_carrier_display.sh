#!/usr/bin/env bash
# Independent checks of the routed carrier with the MIPI DSI panel (dist/carrier-display).
set -euo pipefail
switch_python="${SWITCH_PYTHON:-python3}"
d=dist/carrier-display
"$switch_python" scripts/analyze_ground_islands.py "$d" | tail -1 | grep -qx 'OUTSIDE MAIN: \[\]'
"$switch_python" scripts/analyze_ctrl_3v3_islands.py "$d" | tail -1 | grep -qx 'OUTSIDE MAIN: \[\]'
node scripts/check_routing_candidate.mjs "$d"
"$switch_python" scripts/check_via_sizes.py "$d"
"$switch_python" scripts/audit_inner_via_clearance.py "$d/circuit.json" "$d/inner-via-clearance.json"
"$switch_python" scripts/audit_outer_via_drill_clearance.py "$d" dist/carrier-refclk | grep -q '"new_or_changed_findings": 0'
"$switch_python" scripts/audit_thermal_plane_drills.py "$d"
# every panel net and every re-laid slow line is one connected copper island
for n in DSI1_D0_P DSI1_D0_N DSI1_D1_P DSI1_D1_N DSI1_D2_P DSI1_D2_N DSI1_D3_P DSI1_D3_N DSI1_CLK_P DSI1_CLK_N \
 LCD_RESET_N LCD_BL_PWM LCD_AVDD LCD_VGH LCD_VGL LCD_VCOM LCD_LED_A LCD_LED_K LCD_BIAS_SW LCD_BIAS_VIN LCD_BL_SW \
 HDMI_DDC_SCL HDMI_DDC_SDA CTRL_BTN_HOME_N PD_SDA CTRL_BTN_DPAD_UP_N CTRL_BTN_MINUS_N PCIE_PERST_N POWER_BUTTON_N \
 CTRL_BTN_DPAD_LEFT_N CTP_SDA CTP_SCL CTP_RESET CTP_INT MODULE_3V3 POWER_SWDIO POWER_SWCLK AON_FAULT_N AON_3V3 \
 HAPTIC_LEFT_OUT_P HAPTIC_LEFT_OUT_N HAPTIC_RIGHT_OUT_P HAPTIC_RIGHT_OUT_N HUB_ATTACH_ENABLE HUB_3V3 HAPTIC_3V3; do
 "$switch_python" scripts/analyze_haptic_supply_islands.py "$d" "$n" "$n-islands.json" | tail -1 | grep -qx 'OUTSIDE MAIN: \[\]' || { echo "split: $n"; exit 1; }
done
# SYS_5V's open islands (U15, U222, U110, U20, U21 feeds) predate the panel: they must match dist/carrier-hdmi's exactly
a=$("$switch_python" scripts/analyze_haptic_supply_islands.py dist/carrier-hdmi SYS_5V SYS_5V-islands.json | tail -1)
b=$("$switch_python" scripts/analyze_haptic_supply_islands.py "$d" SYS_5V SYS_5V-islands.json | tail -1)
git checkout -q dist/carrier-hdmi 2>/dev/null || true
[ "$a" = "$b" ] || { echo "SYS_5V islands changed: $b"; exit 1; }
echo CARRIER_DISPLAY_CHECKS_PASS
