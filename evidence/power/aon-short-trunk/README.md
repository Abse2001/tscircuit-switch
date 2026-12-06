# Short AON trunk replaces the 303 mm perimeter route (source qualification still open)

Working engineering source: `studies/aon-short-trunk.tsx`, flags `GROUND_REPAIR=1 CHANNEL_PULLUP=1`. Native `dist/aon-short-trunk/circuit.json`, SHA256 **267a22066c6bbbdae3a747289d96529737b506c31c20fbd2ee81377eb6b85845**. **553 tracks / 611 full-stack 0.45 mm pad, 0.30 mm drill vias / 264 unresolved port findings**. Same baseline as the previous trunk: USB-tuned native `4e3fa995…` (unchanged). The previous `aon-global-trunk` candidate (`cb66427b…`) is kept in place for comparison and is superseded. Not order-ready.

![Before/after](before-after.png)

## What changed

The previous trunk joined the two AON_3V3 trees (15 MCU-region pads, 6 PD-region pads) with a 0.4 mm **top-layer route around the left half of the board perimeter: 303.0 mm** from C934.1 to R1903.1. That trunk is gone. A **0.4 mm trunk of 84.59 mm** now joins **R934.1** (MCU tree) to **R1900.1** (PD tree) almost directly up the middle of the board:

| Segment | Layer | Note |
| --- | --- | --- |
| R934.1 pad escape | top → via | 0.5 mm stub |
| first leg | bottom → inner2 → bottom | 9.1 mm inner2 hop under the MCU-region bottom congestion |
| centre run | bottom | about 50 mm |
| crossing | top | 10.9 mm hop over a bottom-layer via/trace band at y≈25–35 |
| final run | bottom → via → R1900.1 | 0.5 mm stub |

That makes 6 trunk vias (0.45/0.30 mm, full stack). Clearance reservations are the same as the previous planner: 1.25 mm same-layer edge spacing to RF/SD/HDMI/PCIe/DSI copper, a reserved reference strip on the adjacent plane, and NPTH and via-annulus allowances. Measured results: same-layer gap to that reserved copper is at least **2.46 mm** on both top and bottom; the inner2 span keeps at least **1.19 mm** from bottom-layer reserved signals; minimum NPTH gap is 6.55 mm. The planner's octilinear cleanup straightened all off-angle spans except one 6.5 mm top segment, which is too tightly hemmed in, so trace-style warnings are 70 (baseline 69).

One pad, **R100.pin2**, was cut off from ground by the trunk's top hop; the core connectivity check then marks every GND port as unconnected (it requires all same-net pads to share one pour component). One 0.25 mm fanout and a standard via at (7.71, 18.70) to the inner1 main GND restore it. This is the same method as the previous ground plan, with the frozen pre-stitch candidate `before-ground-restoration.circuit.json.gz` (`4c4695d9…`) as feedback. The three perimeter-induced stitches of the old candidate are no longer needed, because the perimeter trunk no longer exists.

## Validation (scripts/check_aon_short_trunk.sh → trunk-verification.json, PASS)

- All 551 baseline tracks and all 604 baseline barrels exact; parts/pads/poses/logic/CAD/holes/board settings exact.
- AON_3V3: one 21-pad component. GND 346/346, CTRL 72/72. 193 selected nets / 1013 ports pass. SYS_5V, HUB_3V3, MODULE_3V3, mux, PD and HDMI partitions are the same as baseline.
- Inner main GND planes change only inside the new copper regions (trunk barrels, the inner2 span, the stitch); measured difference outside those regions is 0 mm².
- Outer/inner/plane drill findings 0. Module USB return annuli intact. Module/hub/controller/audio/clock reference metrics are no worse than baseline.
- 295 placed meshes load, 0 failures; exact J30/U62 still missing. `npm run check` passes.
- Warnings: 70 trace style / 447 isolated pour (previously 69 / 440; the 7 extra are small pour slivers next to the new trunk, part of the existing isolated-pour cleanup) / 1 courtyard.

Wire-only resistance (excludes the 6 barrels, the source and the return path): 35 µm at 20 °C **0.104 Ω** (previously 0.373 Ω); hypothetical 18 µm at 125 °C 0.286 Ω (previously 1.025 Ω). This is not a current or thermal rating. The AON source, load/startup budget and back-power remain unqualified.

## Reproduce

```sh
cd scripts && python plan_aon_short_trunk.py && cd ..
# ground plan: build once with an empty ground-plan.json, freeze circuit + ground-islands as
# before-ground-restoration.*, then: (cd scripts && python plan_aon_short_ground.py)
npm run check
GROUND_REPAIR=1 CHANNEL_PULLUP=1 node --import tsx scripts/build_aon_short_trunk.tsx
SWITCH_PYTHON=python bash scripts/check_aon_short_trunk.sh
```
