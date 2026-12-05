#!/usr/bin/env bash
set -euo pipefail
switch_python="${SWITCH_PYTHON:-python3}"
npm run check
"$switch_python" scripts/route_ctrl_3v3_local.py dist/mcu-core-power
node --import tsx scripts/build_ctrl_3v3_local.tsx
node scripts/check_routing_candidate.mjs dist/ctrl-3v3-local
"$switch_python" scripts/validate_routing_candidate.py dist/ctrl-3v3-local evidence/controller/mcu-core-routing-plan.json
"$switch_python" scripts/analyze_ground_islands.py dist/ctrl-3v3-local
"$switch_python" scripts/analyze_ctrl_3v3_islands.py dist/ctrl-3v3-local
"$switch_python" scripts/audit_inner_via_clearance.py dist/ctrl-3v3-local/circuit.json dist/ctrl-3v3-local/inner-via-clearance.json
"$switch_python" scripts/audit_power_plane_drills.py
"$switch_python" scripts/analyze_3v3_escape_dc.py
"$switch_python" scripts/verify_ctrl_3v3_local.py
"$switch_python" scripts/verify_display_connectors.py dist/ctrl-3v3-local/circuit.json --relocated-display
"$switch_python" scripts/plot_ctrl_3v3_local.py
