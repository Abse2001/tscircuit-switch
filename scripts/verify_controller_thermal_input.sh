#!/usr/bin/env bash
set -euo pipefail
switch_python="${SWITCH_PYTHON:-python3}"
npm run check
node --import tsx scripts/build_controller_thermal_ldo.tsx
node scripts/check_routing_candidate.mjs dist/controller-thermal-ldo
"$switch_python" scripts/validate_routing_candidate.py dist/controller-thermal-ldo evidence/controller/completed-3v3-routing-plan.json
"$switch_python" scripts/analyze_ground_islands.py dist/controller-thermal-ldo
"$switch_python" scripts/analyze_ctrl_3v3_islands.py dist/controller-thermal-ldo
"$switch_python" scripts/audit_inner_via_clearance.py dist/controller-thermal-ldo/circuit.json dist/controller-thermal-ldo/inner-via-clearance.json
"$switch_python" scripts/audit_thermal_plane_drills.py
node scripts/verify_controller_thermal_cad.mjs
"$switch_python" scripts/verify_controller_thermal_ldo.py
"$switch_python" scripts/analyze_controller_load_thermal.py
node --import tsx scripts/build_controller_5v.tsx
node scripts/check_routing_candidate.mjs dist/controller-5v
"$switch_python" scripts/validate_routing_candidate.py dist/controller-5v evidence/controller/thermal-ldo/5v-routing-plan.json
"$switch_python" scripts/analyze_ground_islands.py dist/controller-5v
"$switch_python" scripts/analyze_ctrl_3v3_islands.py dist/controller-5v
"$switch_python" scripts/analyze_controller_5v_islands.py dist/controller-5v
"$switch_python" scripts/audit_inner_via_clearance.py dist/controller-5v/circuit.json dist/controller-5v/inner-via-clearance.json
"$switch_python" scripts/audit_thermal_plane_drills.py dist/controller-5v
node scripts/verify_controller_thermal_cad.mjs dist/controller-5v
"$switch_python" scripts/analyze_final_core_dc.py dist/controller-5v
"$switch_python" scripts/analyze_controller_5v_dc.py
"$switch_python" scripts/verify_controller_5v.py
"$switch_python" scripts/verify_display_connectors.py dist/controller-5v/circuit.json --relocated-display
"$switch_python" scripts/plot_controller_regulator.py dist/controller-5v
