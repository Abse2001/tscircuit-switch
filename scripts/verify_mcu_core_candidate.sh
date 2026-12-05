#!/usr/bin/env bash
set -euo pipefail
switch_python="${SWITCH_PYTHON:-python3}"
npm run check
node --import tsx scripts/build_mcu_core_power.tsx
node scripts/check_routing_candidate.mjs dist/mcu-core-power
"$switch_python" scripts/validate_routing_candidate.py dist/mcu-core-power evidence/controller/mcu-core-routing-plan.json
"$switch_python" scripts/analyze_ground_islands.py dist/mcu-core-power
"$switch_python" scripts/audit_inner_via_clearance.py dist/mcu-core-power/circuit.json dist/mcu-core-power/inner-via-clearance.json
"$switch_python" scripts/analyze_mcu_core_dc.py
"$switch_python" scripts/verify_mcu_core_power.py
"$switch_python" scripts/verify_display_connectors.py dist/mcu-core-power/circuit.json --relocated-display
"$switch_python" scripts/plot_mcu_core_power.py
