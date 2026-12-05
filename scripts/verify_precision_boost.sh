#!/usr/bin/env bash
set -euo pipefail
switch_python="${SWITCH_PYTHON:-python3}"
npm run check
node --import tsx scripts/build_precision_boost_5v.tsx
node scripts/check_precision_boost_placement.mjs
"$switch_python" scripts/recover_auxiliary_supplier_models.py dist/precision-boost-5v/pcb.circuit.json evidence/power/precision-boost-5v/supplier-geometry.json 'Isolated 23-part precision divider study; not connected to carrier'
node scripts/verify_precision_boost_cad.mjs
"$switch_python" scripts/analyze_boost_5v.py
"$switch_python" scripts/verify_boost_5v.py
"$switch_python" scripts/analyze_boost_5v.py dist/precision-boost-5v evidence/power/precision-boost-5v evidence/power/precision-boost-5v/divider-assumptions.json
"$switch_python" scripts/verify_precision_boost.py
