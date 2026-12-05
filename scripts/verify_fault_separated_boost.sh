#!/usr/bin/env bash
set -euo pipefail
switch_python="${SWITCH_PYTHON:-python3}"
npm run check
node --import tsx scripts/build_fault_separated_boost.tsx
node scripts/check_fault_separated_boost_placement.mjs
"$switch_python" scripts/recover_auxiliary_supplier_models.py dist/fault-separated-boost/pcb.circuit.json evidence/power/fault-separated-boost/supplier-geometry.json 'Isolated retuned23-part boost; no protection or carrier integration'
node scripts/verify_fault_separated_boost_cad.mjs
"$switch_python" scripts/analyze_boost_5v.py dist/fault-separated-boost evidence/power/fault-separated-boost evidence/power/fault-separated-boost/divider-assumptions.json
"$switch_python" scripts/audit_carrier_power_ledger.py
"$switch_python" scripts/analyze_separated_boost_limits.py
"$switch_python" scripts/verify_fault_separated_boost.py
"$switch_python" scripts/plot_separated_boost_limits.py
