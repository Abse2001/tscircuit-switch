#!/usr/bin/env bash
set -euo pipefail
switch_python="${SWITCH_PYTHON:-python3}"
npm run check
node --import tsx scripts/build_contact_rails.tsx
node scripts/check_routing_candidate.mjs dist/contact-rails
"$switch_python" scripts/validate_routing_candidate.py dist/contact-rails evidence/power/contact-rails/routing-plan.json
"$switch_python" scripts/analyze_ground_islands.py dist/contact-rails
"$switch_python" scripts/analyze_ctrl_3v3_islands.py dist/contact-rails
"$switch_python" scripts/analyze_controller_5v_islands.py dist/contact-rails
"$switch_python" scripts/analyze_haptic_supply_islands.py dist/contact-rails
for contact_rail in MODULE_5V NVME_3V3 HP_3V3 USB_PORT1_VBUS; do
 "$switch_python" scripts/analyze_haptic_supply_islands.py dist/contact-rails "$contact_rail" "$contact_rail-islands.json"
done
"$switch_python" scripts/audit_inner_via_clearance.py dist/contact-rails/circuit.json dist/contact-rails/inner-via-clearance.json
"$switch_python" scripts/audit_thermal_plane_drills.py dist/contact-rails
node scripts/verify_controller_thermal_cad.mjs dist/contact-rails
"$switch_python" scripts/analyze_contact_rail_dc.py
"$switch_python" scripts/verify_contact_rails.py
"$switch_python" scripts/verify_display_connectors.py dist/contact-rails/circuit.json --relocated-display
"$switch_python" scripts/plot_contact_rails.py
# Backward-compatible default rail diagnostic regression on the retained baseline.
"$switch_python" scripts/analyze_haptic_supply_islands.py dist/haptic-supply
