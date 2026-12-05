#!/usr/bin/env bash
set -euo pipefail
switch_python="${SWITCH_PYTHON:-python3}"
npm run check
node --import tsx scripts/build_haptic_supply.tsx
node scripts/check_routing_candidate.mjs dist/haptic-supply
"$switch_python" scripts/validate_routing_candidate.py dist/haptic-supply evidence/controller/haptic-supply/routing-plan.json
"$switch_python" scripts/analyze_ground_islands.py dist/haptic-supply
"$switch_python" scripts/analyze_ctrl_3v3_islands.py dist/haptic-supply
"$switch_python" scripts/analyze_controller_5v_islands.py dist/haptic-supply
"$switch_python" scripts/analyze_haptic_supply_islands.py dist/haptic-supply
"$switch_python" scripts/audit_inner_via_clearance.py dist/haptic-supply/circuit.json dist/haptic-supply/inner-via-clearance.json
"$switch_python" scripts/audit_thermal_plane_drills.py dist/haptic-supply
node scripts/verify_controller_thermal_cad.mjs dist/haptic-supply
"$switch_python" scripts/analyze_final_core_dc.py dist/haptic-supply
"$switch_python" scripts/analyze_haptic_supply_dc.py
"$switch_python" scripts/verify_haptic_supply.py
"$switch_python" scripts/verify_display_connectors.py dist/haptic-supply/circuit.json --relocated-display
"$switch_python" scripts/analyze_shared_controller_haptic_power.py
"$switch_python" scripts/plot_haptic_supply.py
node --import tsx scripts/build_auxiliary_startup.tsx
node scripts/verify_auxiliary_supplier_cad.mjs
