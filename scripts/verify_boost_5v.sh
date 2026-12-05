#!/usr/bin/env bash
set -euo pipefail
switch_python="${SWITCH_PYTHON:-python3}"
npm run check
node --import tsx scripts/build_boost_5v.tsx
node scripts/check_boost_placement.mjs
"$switch_python" scripts/recover_auxiliary_supplier_models.py dist/boost-5v/pcb.circuit.json evidence/power/boost-5v/supplier-geometry.json 'Isolated23-part boost study; not connected to carrier'
node scripts/verify_boost_supplier_cad.mjs
"$switch_python" scripts/analyze_boost_5v.py
"$switch_python" scripts/review_boost_output_path.py
"$switch_python" scripts/verify_boost_5v.py
"$switch_python" scripts/plot_boost_5v.py
node scripts/verify_auxiliary_supplier_cad.mjs
