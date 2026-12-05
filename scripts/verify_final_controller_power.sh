#!/usr/bin/env bash
set -euo pipefail
switch_python="${SWITCH_PYTHON:-python3}"
npm run check
"$switch_python" scripts/plan_ctrl_3v3_final_escape.py dist/ctrl-3v3-repair
node --import tsx scripts/build_ctrl_3v3_final_escape.tsx
node scripts/check_routing_candidate.mjs dist/ctrl-3v3-final-escape
"$switch_python" scripts/validate_routing_candidate.py dist/ctrl-3v3-final-escape evidence/controller/completed-3v3-routing-plan.json
"$switch_python" scripts/analyze_ground_islands.py dist/ctrl-3v3-final-escape
"$switch_python" scripts/analyze_ctrl_3v3_islands.py dist/ctrl-3v3-final-escape
"$switch_python" scripts/audit_inner_via_clearance.py dist/ctrl-3v3-final-escape/circuit.json dist/ctrl-3v3-final-escape/inner-via-clearance.json
"$switch_python" scripts/audit_final_plane_drills.py
"$switch_python" scripts/analyze_final_core_dc.py
node scripts/verify_final_escape_cad.mjs
"$switch_python" scripts/verify_ctrl_3v3_final_escape.py
"$switch_python" scripts/verify_display_connectors.py dist/ctrl-3v3-final-escape/circuit.json --relocated-display
"$switch_python" scripts/plot_final_controller_power.py
