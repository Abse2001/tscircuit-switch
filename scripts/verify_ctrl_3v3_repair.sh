#!/usr/bin/env bash
set -euo pipefail
switch_python="${SWITCH_PYTHON:-python3}"
npm run check
"$switch_python" scripts/route_ctrl_3v3_completion.py dist/ctrl-3v3-local
"$switch_python" scripts/plan_ctrl_3v3_placement.py dist/ctrl-3v3-local
"$switch_python" scripts/route_ctrl_3v3_west_rework.py dist/ctrl-3v3-local
"$switch_python" scripts/route_ctrl_3v3_haptic_rework.py dist/ctrl-3v3-local
"$switch_python" scripts/assemble_3v3_repair_plan.py
node --import tsx scripts/build_ctrl_3v3_repair.tsx
node scripts/check_routing_candidate.mjs dist/ctrl-3v3-repair
"$switch_python" scripts/validate_routing_candidate.py dist/ctrl-3v3-repair evidence/controller/mcu-core-routing-plan.json
"$switch_python" scripts/analyze_ground_islands.py dist/ctrl-3v3-repair
"$switch_python" scripts/analyze_ctrl_3v3_islands.py dist/ctrl-3v3-repair
"$switch_python" scripts/audit_inner_via_clearance.py dist/ctrl-3v3-repair/circuit.json dist/ctrl-3v3-repair/inner-via-clearance.json
"$switch_python" scripts/audit_repair_plane_drills.py
"$switch_python" scripts/analyze_3v3_repair_escape_dc.py
node scripts/verify_3v3_repair_cad.mjs
"$switch_python" scripts/verify_ctrl_3v3_repair.py
"$switch_python" scripts/verify_display_connectors.py dist/ctrl-3v3-repair/circuit.json --relocated-display
"$switch_python" scripts/plot_ctrl_3v3_repair.py
