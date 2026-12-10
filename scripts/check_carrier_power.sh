#!/usr/bin/env bash
# Independent checks of the routed carrier with the MIPI DSI panel with the battery system (dist/carrier-power).
set -euo pipefail
switch_python="${SWITCH_PYTHON:-python3}"
d=dist/carrier-power
"$switch_python" scripts/analyze_ground_islands.py "$d" | tail -1 | grep -qx 'OUTSIDE MAIN: \[\]'
"$switch_python" scripts/analyze_ctrl_3v3_islands.py "$d" | tail -1 | grep -qx 'OUTSIDE MAIN: \[\]'
node scripts/check_routing_candidate.mjs "$d"
"$switch_python" scripts/check_via_sizes.py "$d"
"$switch_python" scripts/audit_inner_via_clearance.py "$d/circuit.json" "$d/inner-via-clearance.json"
"$switch_python" scripts/audit_outer_via_drill_clearance.py "$d" dist/carrier-display | grep -q '"new_or_changed_findings": 0'
"$switch_python" scripts/audit_thermal_plane_drills.py "$d"
# every panel net, every battery-system net (SYS_5V, MODULE_5V and USB_C_INPUT_VBUS included) and every re-laid slow line is one connected copper island
for n in DSI1_D0_P DSI1_D0_N DSI1_D1_P DSI1_D1_N DSI1_D2_P DSI1_D2_N DSI1_D3_P DSI1_D3_N DSI1_CLK_P DSI1_CLK_N \
 LCD_RESET_N LCD_BL_PWM LCD_AVDD LCD_VGH LCD_VGL LCD_VCOM LCD_LED_A LCD_LED_K LCD_BIAS_SW LCD_BIAS_VIN LCD_BL_SW \
 HDMI_DDC_SCL HDMI_DDC_SDA CTRL_BTN_HOME_N PD_SDA CTRL_BTN_DPAD_UP_N CTRL_BTN_MINUS_N PCIE_PERST_N POWER_BUTTON_N \
 CTRL_BTN_DPAD_LEFT_N CTP_SDA CTP_SCL CTP_RESET CTP_INT MODULE_3V3 POWER_SWDIO POWER_SWCLK AON_FAULT_N AON_3V3 \
 HAPTIC_LEFT_OUT_P HAPTIC_LEFT_OUT_N HAPTIC_RIGHT_OUT_P HAPTIC_RIGHT_OUT_N HUB_ATTACH_ENABLE HUB_3V3 HAPTIC_3V3 \
 AON_3V3 BAT_SYS BOOST_5V BOOST_BST BOOST_COMP BOOST_COMP_RC BOOST_FB BOOST_SW BOOST_VCC CHG_BATP CHG_BTST1 CHG_BTST2 CHG_DPDM CHG_ILIM CHG_LED_A CHG_PMID CHG_PROG CHG_REGN CHG_SDRV CHG_STAT CHG_SW1 CHG_SW2 CHG_TS CTP_SCL CTP_SDA LIPO_1S_NEG_ISOLATED LIPO_1S_POS_ISOLATED MODULE_5V PACK_BUS_EN SW5M_CT SW5_CT SYS_5V USB_C_INPUT_VBUS; do
 "$switch_python" scripts/analyze_haptic_supply_islands.py "$d" "$n" "$n-islands.json" | tail -1 | grep -qx 'OUTSIDE MAIN: \[\]' || { echo "split: $n"; exit 1; }
done
echo CARRIER_POWER_CHECKS_PASS
