# Controller supply routing completed — development checkpoint

**The carrier is not order-ready.** This checkpoint completes physical routing of CTRL_3V3, not its electrical/hardware qualification or the whole board. Source: `studies/ctrl-3v3-final-escape.tsx`. Native output: `dist/ctrl-3v3-final-escape/circuit.json`, SHA256 `9a4724af43489283c022aafa3fea280a342ec087e950a35073fabdd88b1967af`.

The candidate has **330 traces / 373 .45/.30 mm full-stack vias / 655 unresolved port findings**, plus the retained native preflight placement error. All **72 CTRL_3V3 pads** share the component containing U62 output. All **343 GND pads** remain connected. Independent checks pass all **155 selected nets / 827 physical ports**, with no hard routing/placement geometry errors. Four trace-style warnings, 151 isolated-pour warnings and one missing-courtyard warning remain. Canonical source/build and the published registry remain verified 1.0.17.

## Bounded physical changes

- U60 pin22 reaches inner2 CTRL_3V3 through a short .15 mm top escape and one .45/.30 mm full-stack via at (.18,-22.12) mm.
- C602 stays at (-1.3,-23) mm and rotation180, but moves to the **bottom** side. Its two pads mirror in x, retain their exact source pin/net identities, and pin1 joins the new supply barrel through .25 mm bottom copper. Bottom assembly clearance remains unqualified.
- The short U60 DVDD23-to-C608 core track becomes .15 mm copper. The C608 core escape uses a short .15 mm top neck and .25 mm inner1 trunk; its via moves (.45,-22.5) → (.75,-22.35) mm. The inner1 trunk from (1.45,-22) mm onward remains exact.
- One local section of CTRL_BTN_CAPTURE_N changes from inner2 to bottom, using its original first full-stack barrel and one new return via. Its source prefix through the original barrel and long suffix from (-4.1701155,-22.60003756) mm onward are preserved. This is a low-speed button route, not a high-speed interface qualification.
- **MCU placement, clock geometry, every other part/pad, every other track/via, and all source pin/net relationships and part values are unchanged.** The verifier reconstructs the exact expected conductor multiset from the three replaced tracks and two new supply tracks.

Earlier probes moving the MCU or its fanout introduced new clearances errors and were rejected. Those moves are not in the accepted candidate. The final solution keeps the MCU and all clock copper fixed. No blind/buried via or via-in-pad substitution was used.

## Electrical and fabrication screens

The core DC model uses actual per-segment widths, noded centerlines and full-length barrel resistance. At the explicit 100 mA allocation, the longest DVDD23 path drops **12.46 mV** in the nominal/80 C case and **17.78 mV** in the thin-copper/85 C case, within the allocated **22 mV routing budget**. This budget is an engineering allocation, not a datasheet voltage tolerance. Parallel-path benefit is ignored; copper/plating assumptions are not guaranteed fabrication minima. Pad spreading, regulator tolerance, transients, bypass-loop inductance and thermal behavior remain excluded.

The supplemental via-drill-to-inner-wire check has zero sub-.20 mm findings, minimum .200 mm. A separate check of every inner1/inner2 pour against every different-net via drill has zero sub-.20 mm findings, minimum .27295 mm. PTHs, the full fabrication stack and electrical performance still require separate qualification. Existing native design rules are not relaxed.

The fitted TLV75533PDBVR is the DBV package: its full load/thermal/startup budget remains open, as recorded in `evidence/controller/ctrl-3v3-load-thermal-review.json`. Connecting the rail does not qualify a 500 mA continuous output on this PCB. HAPTIC_3V3, upstream power/charging enables and other default-disabled unqualified circuits remain unchanged.

## Actual CAD and mechanics

All **293 available actual supplier meshes load**, zero failures. C602's **845 vertices** are checked against a rigid x/z reflection of its original supplier mesh, maximum error 2.3e-16 mm. Its body now occupies z = **-1.30 to -0.80 mm**, placing the real .5 mm body below the 1.6 mm PCB. Every other CAD record is exact, including U60 and the display/touch connectors. The 71 existing supplier receipt records resolve to 37 distinct OBJ files (15,005,606 bytes), now durably bundled under `mechanical/supplier-models/`. Each original supplier hash is checked before loading; no workspace cache or login/session data is required. The separate Bourns and manufacturer panel geometry remain in their existing files. Bundling the meshes does not verify remote viewer/CDN delivery. The count excludes the missing exact **J30/APCI0146-P001A/C841645** model; no placeholder is counted.

This verifies the model transform and physical routing, **not** bottom-side cavity/battery clearance, folded display/touch cable fit, the complete touch/bezel assembly or STEP roundtrip. The two display connectors still pass their exact supplier pin/pad/layer checks. Display bridge/bias/backlight qualification and CM4/exact RK3566 module compatibility remain unfinished.

## Reproduce and continue

```sh
SWITCH_PYTHON=/workspace/switch-python/bin/python bash scripts/verify_final_controller_power.sh
```

The complete pipeline rebuilds the local plan and native output, reruns independent checks and the exact scope gate, verifies 72 supply / 343 ground pads, checks both drill gates, runs the width-aware core DC model, loads actual CAD and verifies the bottom model, and checks display connectors. It uses pinned npm dependencies, Python Shapely/matplotlib and the bundled, hash-checked supplier geometry. The saved-plan adapter now anchors paths using their recorded layer, supporting the bottom capacitor while retaining the prior top-side behavior.

Actual four-layer copper image: `dist/ctrl-3v3-final-escape/controller-power-layers.png`; full board: `pcb.svg`. Continue with supply load/thermal/startup and bypass qualification, remaining carrier routing, exact module electrical checks, display/power/storage/RF interfaces and complete mechanics. **655 port findings remain.** No orders, payments, merges, new registry release or progress-site publication were made.
