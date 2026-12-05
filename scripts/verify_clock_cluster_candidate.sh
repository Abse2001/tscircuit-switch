#!/usr/bin/env bash
set -euo pipefail
# Previous checked candidate artifacts are committed and hash-bound by the scope gate.
switch_python="${SWITCH_PYTHON:-python3}"
npm run check
node --import tsx scripts/build_oscillator_cluster_rework.tsx
node scripts/check_routing_candidate.mjs dist/oscillator-cluster-rework
"$switch_python" scripts/validate_routing_candidate.py dist/oscillator-cluster-rework evidence/controller/oscillator-cluster-routing-plan.json
"$switch_python" scripts/analyze_ground_islands.py dist/oscillator-cluster-rework
"$switch_python" scripts/audit_inner_via_clearance.py dist/oscillator-cluster-rework/circuit.json dist/oscillator-cluster-rework/inner-via-clearance.json
"$switch_python" scripts/verify_oscillator_cluster_scope.py
"$switch_python" scripts/verify_display_connectors.py dist/oscillator-cluster-rework/circuit.json --relocated-display
node scripts/verify_oscillator_cluster_cad.mjs
"$switch_python" scripts/plot_oscillator_cluster.py
