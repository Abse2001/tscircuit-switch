# Module USB fields checkpoint — engineering only

Native source: `studies/module-usb-fields.tsx` with `GROUND_REPAIR=1 CHANNEL_PULLUP=1`. Output: `dist/module-usb-fields-initial/circuit.json`, SHA256 **6393981b03abde5536a3b7930b9b6f2b6a56fa5326d5603700104783acc31eaa**. 551 tracks / 604 full-stack 0.45 mm pad, 0.30 mm drill vias / 264 unresolved port findings. This is not an order-ready carrier or an accepted USB channel.

## Scope and measured result

Relative to the frozen module-usb-return candidate (9ac59c6cbcd39cd9ce2f4a53f026550cd5a085a5c0e56fb1dc40d027734c938a), four tracks change: the two module USB legs, PD_SCL, and HDMI_HPD. All 547 other tracks retain exact copper and bindings. Two existing signal barrels move: USB_HOST_N (-23.8,7.85) to (-24,7.85), and HDMI_HPD (-22.665,7.873) to (-22.45,6.8), in mm. The other 602 barrels retain geometry, bindings and settings. No vias or parts are added. All original parts, pads, poses, logic, CAD records, GND window and four return vias remain exact. P-leg bottom copper remains exact; the N bottom fan is raised 0.1 mm.

Both legs now have zero measured centreline gaps outside the unchanged own 0.45 mm transition disks, and zero missing lateral reference area for copper half-width plus 0.15 mm outside the unchanged own 0.6 mm zones. The previous P-leg lateral missing area was 1.238391123 mm². These geometric diagnostic exclusions are not an electrical qualification of the transitions. All four ground-return annuli remain fully contained in connected main GND on both inner planes. See [native geometry plot](native-field-reference.png), [assessment](native-assessment.json), and [verification](../../../dist/module-usb-fields-initial/field-verification.json).

Native, typecheck, independent geometry and continuity checks pass. All 192 selected nets / 992 ports pass; 346 GND pads and 72 CTRL supply pads connect. Supply and control partitions are preserved. Outer, inner and plane drill screens report zero findings. Previous USB, audio and clock reference metrics are unchanged; an additional per-segment lateral-strip comparison also passes. Existing warnings remain: 70 trace style, 437 isolated pour, one missing courtyard. Those warnings and the remaining port findings still require resolution.

All 295 available placed meshes actually load, with zero load failures. Exact J30 LOTES APCI0146-P001A and U62 TLV75533PDYDR models remain absent. Panel capacitive-assembly geometry, folded ribbon reach, insertion orientation, bezel and enclosure fit remain unverified; no substitute model is claimed as supplier geometry.

Connector escapes retain native 0.1 mm width; the coupled corridor is 0.25 mm wide with nominal 0.15 mm separation. Two U50/common-port endpoint markers are emitted with a 0.25 mm maximum envelope instead of the planned 0.1 mm marker; these are explicitly recorded and bounded in verification. Continuity uses the minimum width and clearance uses the maximum envelope. Export/taper suitability is still open. Centreline lengths are N 27.108782370 mm / P 24.512358995 mm, difference 2.596423375 mm, excluding via propagation. No accepted impedance, full-channel skew, return inductance, eye, enumeration or hardware result is implied.

## Reproduction

Run from the repository root, using a Python environment with Shapely:

```sh
/workspace/switch-python/bin/python scripts/plan_module_usb_top_field.py
/workspace/switch-python/bin/python scripts/plan_module_usb_fields.py
npm run check
GROUND_REPAIR=1 CHANNEL_PULLUP=1 node --import tsx scripts/build_module_usb_fields.tsx
SWITCH_PYTHON=/workspace/switch-python/bin/python bash scripts/check_module_usb_fields.sh
MPLCONFIGDIR=/tmp/switch-matplotlib XDG_CACHE_HOME=/tmp/switch-font-cache /workspace/switch-python/bin/python scripts/plot_module_usb_fields.py
```

The immutable prior native candidate is the planner input. Final reports bind their input hashes to the native output. `rejected-e8aa8bfc4fcb.circuit.json.gz` preserves the first candidate with tiny remaining lateral gaps; its assessment is retained. `width-review-4713d0dcde68.circuit.json.gz` had clear reference geometry but undesired connector width envelopes, subsequently corrected. Neither is the current output.

## Remaining work

Qualify the actual chosen JLCPCB stackup and full module/mux/hub USB channel, including connector and package transitions and skew budget. Complete host/recovery enable logic and BSP compatibility, startup/protection/charging and global rails, both-module boot/current/mating validation, the actual RGB display bridge and panel power, mechanical acceptance and missing supplier CAD, then full DFM and hardware acceptance. The mux remains default-disabled. No new user decision blocks the present engineering work.

Root version and publication receipts remain 1.0.17. This checkpoint is not a registry verification, release or site publication. No order, payment or merge was performed. Goal remains ACTIVE.
