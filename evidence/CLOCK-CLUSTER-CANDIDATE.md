# Checked local clock rework — goal ACTIVE

2026-12-05. This is a checked development layout, not an order-ready carrier or a qualified oscillator. `index.tsx`, `dist/index` and the registry receipt remain at verified 1.0.17. The previous checked development candidate at Git commit 7f37ce4 remains intact.

Current source: `studies/oscillator-cluster-rework.tsx`. Native output: `dist/oscillator-cluster-rework/circuit.json`, SHA256 `e95ea64e50bc36ae0312b52e47fcd82e722783ea47768640ef4182c883279182`.

## Result

- 254 traces / 308 full-stack .45 mm pad, .30 mm drill vias.
- 153 selected nets / 749 selected ports, all connected.
- 791 unresolved board port findings plus one retained preflight error. Independent routing/placement checks report no other errors.
- All 343 GND pads remain in one physical connected component.
- Zero drill-to-inner-wire gaps below the unchanged 0.20 mm requirement.
- 293 actual placed CAD meshes load without failure. J30 remains the only missing exact model. R602, C602, C608 and Y60 are checked vertex by vertex against their required rigid CAD transforms; all other CAD records stay exact.
- Two trace style warnings, 114 isolated-pour warnings and one missing-courtyard warning remain. No full fabrication or hardware acceptance is implied.

## Exact scope

The two previously unrouted clock output nets, CTRL_XOUT and CTRL_XTAL_OUT, are now connected. The existing XIN path is replaced with a shorter route. C602 and C608 rotate and move below the MCU, R602 rotates and moves between the capacitors and crystal, and Y60 moves 0.30 mm downward. All parts, values and pin nets are unchanged. Only ten of 1,369 pads move, each by its part's rigid transform.

The affected PLUS/MINUS first-via escapes and the complete local U60-to-R603 reset branch are reworked to make space. Their other branches and all long PLUS/MINUS routes are retained exactly. One GND stitch moves from (0.8,-23.8201) to (1.925,-23.9951). Every wire and via outside the explicitly authored changes is checked by exact geometric counters against the previous checked candidate, input SHA256 `efb1b8ea3b38a38c443f440730719129308401c8f3bf9c7d097d7675995dc9b2`.

The 0.05 mm grid search operates only in this local region and treats all retained copper and pads as obstacles. Visibility smoothing checks full segments, including the stronger drill-to-inner-wire condition. It does not change carrier fabrication rules or replace unrelated routes. Component courtyards, source pin/net graph, moved pad polygons, all retained copper, native DRC, actual ground connectivity and actual mesh transforms are separate gates.

## Clock and power limits

| Net | Previous wire length | New wire length | New vias |
| --- | ---: | ---: | ---: |
| CTRL_XIN | 12.2142 mm | 7.6209 mm | 2 |
| CTRL_XOUT | Unrouted | 2.9543 mm | 0 |
| CTRL_XTAL_OUT | Unrouted | 5.7419 mm | 2 |

These are summed wire lengths, including load-capacitor branches, not a field-solved loop model. Abracon ABM8-272-T3, the 1 kΩ series resistor and two 15 pF capacitors stay installed. Ideal capacitor series load is 7.5 pF versus the crystal's nominal 10 pF load, leaving 2.5 pF for nominal parasitics. Actual parasitics, drive level, startup margin, temperature behavior and frequency stability remain unqualified. Reference: [Raspberry Pi hardware design guide, section 2.3](https://datasheets.raspberrypi.com/rp2040/hardware-design-with-rp2040.pdf). Completion of copper is not oscillator acceptance.

Decoupling power routes remain unfinished. Straight-line pin-to-capacitor distance for C602 increases from 1.6665 to 1.9095 mm; C608 decreases from 1.7965 to 1.6300 mm. These geometric distances do not qualify the eventual power/return loops. Complete short 3.3 V and core 1.1 V distribution before hardware acceptance.

## Evidence and reproduction

Use the pinned dependencies and a Shapely-enabled Python environment:

```
SWITCH_PYTHON=/path/to/venv/bin/python scripts/verify_clock_cluster_candidate.sh
```

All constituent build/check commands were run successfully for the final source. TypeScript also passes. The script builds only this candidate; its checked baseline artifacts are committed. `scripts/route_oscillator_cluster.py dist/manufacturer-cad-repair` can regenerate the saved local paths. The saved paths are the input to the native build. Mesh verification needs the hash-verified private supplier cache described in the previous handoff.

The main reports are `acceptance.json`, `bounded-cluster-verification.json`, `ground-islands.json`, `inner-via-clearance.json`, `cad-verification.json`, `clock-layout-review.json` and `decoupling-placement-review.json`, all under `dist/oscillator-cluster-rework`. The actual before/after routing image is `local-clock-routing.png`. `node scripts/verify_oscillator_cluster_cad.mjs --glb` produces `/workspace/task-private/carrier-clock-cluster-review.glb`; no credentials or private session material are included.

Rejected work remains explicitly separate: the single-resistor courtyard trial, the early hand-path screen, a ground-via/reset contact caught by independent DRC, and a 0.197 mm smoothing regression caught by the unchanged fabrication gate. Their compressed geometry and reasons are in `evidence/controller/*rejected*`. None is imported by the accepted source.

## Next work

Complete MCU 1.1 V/3.3 V decoupling and distribution, then qualify the autonomous auxiliary supply and PD input switch/inrush path. Charging and other unqualified power branches remain disabled. Continue differential USB/PCIe and display bridge/bias/backlight qualification, exact dual-module interface/mechanics, real panel/touch cable folding and battery/enclosure fit. The existing CDN/CORS issue for older supplier models and the absent J30 CAD model remain open; offline mesh loading is not a browser-delivery fix. No registry release, progress-site publication, order, payment or merge was made for this checkpoint.
