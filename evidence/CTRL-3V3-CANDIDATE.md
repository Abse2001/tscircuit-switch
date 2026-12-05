# Partial controller 3.3 V distribution candidate

Development study, not manufacturing acceptance. Canonical source/build and the published registry remain verified 1.0.17. No upstream power enable, charger, pin assignment or BOM changes. Both module qualification and the complete carrier remain unfinished.

Source: `studies/ctrl-3v3-local.tsx`, chained from the checked MCU core study. Native output: `dist/ctrl-3v3-local/circuit.json`, SHA256 `5db054a71e9c48f2a8580431c330cac02c44b1cbdc73fdbf1a4fd1a32604de61`.

## Checked scope

- Adds 63 tracks, 53 full-stack .45/.30 mm vias and an inner2 CTRL_3V3 pour. Total 322 tracks / 364 vias; 673 unresolved port findings, down from 779, plus the retained preflight placement error. This is a partial rail: 64 of its 72 physical pads share the component containing U62 output.
- Existing 259 tracks / 311 vias, pads, placements, values, source pin/net multiset and CAD records stay exactly preserved. All 154 previously completed selected nets / 755 ports pass independently; no previously connected port regresses.
- All 343 ground pads stay physically connected. The initial two-pad ground regression is explicitly rejected and archived. Planning guards reserve the existing ground exits near C609, C607 and U69; these guards add no physical copper or logical connections.
- Sixty-two paths use .25 mm copper. R607's short escape uses .15 mm copper after the .20/.25 mm searches fail. No blind/buried vias or via-in-pad are introduced. Conservative local-track DC screening at 100 mA per path gives a maximum 1.636 mV drop; this excludes shared feed current, plane spreading, regulator regulation and transients, and does not qualify the supply.
- Independent routing/placement checks find no new hard geometry errors. Three inherited trace-style warnings, 150 isolated-pour warnings and one missing-courtyard warning remain. The complete board is not DRC-clean or accepted.
- Supplemental via-drill to inner-wire audit: minimum .200 mm, zero sub-.20 findings. New plane versus existing different-net via drills and new power vias versus inner1 ground: minimum .27295 mm, zero sub-.20 findings. Other fabrication/PTH/stackup and electrical checks remain open.
- Actual supplier CAD count remains 293, inherited through exact CAD-record equality against the hash-bound core and clock checkpoints. Exact J30/APCI0146-P001A/C841645 mesh remains unavailable; no placeholder is counted. Folded display/touch cable reach, full assembly and STEP roundtrip remain unqualified.

The eight physically disconnected rail pads are U60 pins10/22, C602/C604/C606/C607 pin1, U113 pin10 and U69 pin1. The planner also reports no authored escape for U60 pin43; the native geometry joins it through adjacent same-net copper, so it is already in the main rail component. Local bypass placement/loop qualification is incomplete; a common plane alone is not proof of acceptable decoupling.

## Native fanout and pours

The pinned core's native fanout was tested on the actual carrier. Three GND pour layers make implicit plane inference ambiguous; explicit `fanoutPourNetMap` resolves that configuration problem. The subsequent 1 mm padding attempt fails with only 84/124 logical connections escaping. There are 72 physical rail pads and 52 duplicate source-only logical records; duplication is observed, not proven to be the sole solver failure. Rejected reports and compressed native output are in `evidence/fanout-review/`.

The saved fanout path interface also rejects multiple logical connections at one selected port. `scripts/saved_local_fanout.ts` therefore uses the supported `algorithmFn` interface to emit the locally planned geometry once per physical pad. It checks each SRJ source trace against the original rail's source-trace set. It does not deduplicate or rewrite the design netlist. Geometry is independently checked after native rendering. This is not a claim that the native fanout solver completed the carrier.

The large inner2 plane is an engineering distribution study. RF antenna keepouts, full return-path/SI, plane current distribution and fabrication stackup qualification are still open. Existing GND pours remain on their original layers; their cutouts update around the new conductors.

## Regulator qualification remains open

`evidence/controller/ctrl-3v3-load-thermal-review.json` records the current TI TLV755P datasheet and DBV package assumptions. Do not apply the exposed-pad DYD headline thermal figure to the fitted DBV SOT-23-5 part. At 5.25 V input and 50 C ambient, the JEDEC reference calculation reaches about 119 C junction at 150 mA and 142.5 C at 200 mA, exceeding the 125 C recommended junction limit in the latter case. These are reference calculations, not actual-board thermal predictions or a verified load budget. The full rail's average/peak loads, capacitor effective values, startup and thermal behavior still need qualification. HAPTIC_3V3 is a separate, unchanged rail, including TCA9800 B-side supply and level-shifter VCCB.

## Reproduce

With the pinned npm dependencies, Python Shapely and matplotlib installed:

```sh
SWITCH_PYTHON=/workspace/switch-python/bin/python bash scripts/verify_ctrl_3v3_candidate.sh
```

The script rebuilds this study, independently checks it, checks immutable geometry/netlists/CAD, ground/rail components, drill clearances and the local DC screen. It deliberately does not assert full 3.3 V or full-carrier completion. Actual local copper is shown in `dist/ctrl-3v3-local/3v3-local-review.png`; `pcb.svg` contains the complete board view. Continue with the eight disconnected pads, bypass/PDN and regulator qualification, then remaining carrier routing, module electrical compatibility and mechanical checks. No orders, payments, merges or new registry/site publication were made.
