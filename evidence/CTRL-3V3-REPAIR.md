# Controller supply repair — bounded development checkpoint

**Not order-ready.** Current source: `studies/ctrl-3v3-repair.tsx`; native output: `dist/ctrl-3v3-repair/circuit.json`, SHA256 `d896160d22ef0e38329ed1503da8350d251c58efb5864852905da55601c48162`. Canonical root/build and published registry remain verified 1.0.17.

The candidate has **328 tracks / 371 .45/.30 mm full-stack vias / 661 unresolved port findings** plus the retained native preflight placement error. It adds six supply routes and seven vias relative to the preceding 322/364/673 checkpoint: four power escape vias and three control vias. The 3.3 V rail's main component now includes 70 of 72 physical pads and U62 output. **U60 pin22 and C602 pin1 remain disconnected.** Board-only acceptance and hardware acceptance both remain open.

## Exact changes

- C607 and U113 supply escapes are routed without moving either part.
- C604 moves (5.5,-16.3) → (5.5,-15.8) mm; C606 moves (5.5,-14.5) → (5.7,-14.7) mm. Their four pads and actual supplier model vertices move rigidly; rotation, pin nets, capacitance and real part references stay unchanged. Both supply pads receive local plane escapes. Courtyard and ground-return checks constrain the placement search.
- U60 pin10 joins C601 through a short .20 mm track. The CTRL_BTN_L_N top escape is replaced by a local top/inner1 path to its original full-stack barrel; the long route after that barrel is exact. The original barrel remains at its original coordinates and now transfers inner1 to inner2. One new full-stack via is added.
- U69 pin1 joins C644 through .25 mm top copper. The one obstructing CTRL_BTN_VOLUME_DOWN_N top segment is replaced locally using two new full-stack vias; the rest of that long route stays exact. HAPTIC_DRIVER_ENABLE's prefix to its original first via changes, with all following route points exact. This does not enable the separate HAPTIC_3V3 supply or qualify a haptic driver.
- Every other wire, existing via position/size, pad, part and source pin/net relationship is preserved. Bounded conductor-multiset checks independently reconstruct the expected output from the authored changes.

## Verification

All 154 previously completed selected nets / 755 ports pass independently. All **343 GND pads** remain in one physical component. Independent routing/placement checks report no new hard geometry errors; four trace-style warnings, 153 isolated-pour warnings and one missing-courtyard warning remain. The board is not globally accepted or complete.

The separate drill-to-inner-wire screen has zero sub-.20 mm findings, minimum .200 mm. The new-plane/different-net-via-drill screen has zero sub-.20 mm findings, minimum .27295 mm. Full-stack .45/.30 mm via sizes and absence of blind/buried or via-in-pad substitutions are checked.

Local supply-track DC screening remains below the allocated 33 mV budget at the deliberately conservative 100 mA-per-path test, maximum 1.636 mV under the recorded thin-copper/85 C assumptions. This does not qualify shared feed current, plane spreading, transients, per-pin loading, the regulator or thermal performance. Existing 1.1 V core copper is unchanged; the earlier core DC screen remains applicable to that exact geometry.

All **293 available actual CAD meshes load**, with zero failures. Vertexwise rigid-transform errors for the two moved capacitor meshes are below 2e-15 mm; every other CAD record is exact. **J30's exact APCI0146-P001A/C841645 model remains missing.** Display/touch folded cable reach, complete touch/bezel stack, model delivery to a remote viewer and STEP roundtrip remain unqualified. See `cad-verification.json` and `display-connector-verification.json`.

## Rejected attempts and next work

The initial capacitor placement attempt overlapped courtyards; the search now checks native courtyard outlines before accepting a move. Intermediate layouts also isolated C604 or C644 ground pads. Only the version with all 343 ground pads connected is retained as the current candidate; the C604 failed native circuit and hash-bound report are archived as `evidence/controller/3v3-placement-ground-rejected.*`. Planning guards reserve ground exits without adding fictitious physical or logical connections.

The two remaining supply pads are crowded between existing clock/core copper and other controls. A probe moving C602 and C608 together found no acceptable geometry in its tested grid: 462 courtyard rejections, 396 copper rejections and 142 routing trials. Its source, rejected result and log are retained as `plan_ctrl_3v3_core_placement.py` and `ctrl-3v3-core-placement-*`. **Those experimental moves/routes are not in this candidate.** Do not promote that rejected result or describe the rail as complete. A future local rework must preserve clock operation, bypass returns and the core voltage-drop budget; narrowing traces alone is not a completed solution.

Beyond those two pads, outstanding work includes regulator DBV-package load/thermal/startup qualification, effective bypass capacitance and loop qualification, complete power/charging protection, module electrical compatibility and full remaining signal/power routing. The RGB display bridge/bias/backlight, folded assembly, battery/NVMe/USB/RF interfaces and fabrication/hardware acceptance still need qualification. No orders, payments, merges, new registry release or progress-site publication were made.

## Reproduce

```sh
SWITCH_PYTHON=/workspace/switch-python/bin/python bash scripts/verify_ctrl_3v3_repair.sh
```

The script runs the planner stages, assembles the signal-repair plan, renders native output and reruns scope, DRC, ground/rail, clearance, CAD, display connector and local DC checks. Pinned npm dependencies plus Python Shapely/matplotlib are required. The private supplier cache is hash checked and contains no replacement geometry. The generalized router and saved-plan adapter retain their original defaults; their previous checkpoints remain reproducible from their original Git commits.

Actual copper image: `dist/ctrl-3v3-repair/3v3-local-review.png`; whole board: `pcb.svg`. Full script constituent checks have passed on this output. This checkpoint verifies this limited repair, not the complete carrier.
