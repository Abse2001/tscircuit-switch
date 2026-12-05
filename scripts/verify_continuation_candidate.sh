#!/usr/bin/env bash
set -euo pipefail
# Build chain in order; every stage preserves the previous candidate by explicit gates.
switch_python="${SWITCH_PYTHON:-python3}"
npm run check
for stage in fabrication_via_rework display_connector_relocation control_relocated_ground_repair manufacturer_cad_repair; do
 node --import tsx "scripts/build_${stage}.tsx"
done
for stage in fabrication-via-rework display-connector-relocation control-relocated-ground-repair manufacturer-cad-repair; do
 node scripts/check_routing_candidate.mjs "dist/${stage}"
 "$switch_python" scripts/analyze_ground_islands.py "dist/${stage}"
 "$switch_python" scripts/audit_inner_via_clearance.py "dist/${stage}/circuit.json" "dist/${stage}/inner-via-clearance.json"
 if [[ "$stage" == control-relocated-ground-repair || "$stage" == manufacturer-cad-repair ]]; then
  "$switch_python" scripts/validate_routing_candidate.py "dist/${stage}" evidence/control-escapes/relocated-routing-plan.json
 else
  "$switch_python" scripts/validate_routing_candidate.py "dist/${stage}" evidence/hdmi-reconstruction/routing-plan.json
 fi
done
"$switch_python" scripts/verify_bounded_via_rework.py dist/fabrication-via-rework
"$switch_python" scripts/verify_display_relocation_scope.py
"$switch_python" scripts/verify_relocated_controls_scope.py
"$switch_python" scripts/verify_relocated_controls_scope.py dist/manufacturer-cad-repair
node scripts/verify_relocated_cad.mjs
"$switch_python" scripts/verify_display_connectors.py dist/manufacturer-cad-repair/circuit.json --relocated-display
