# AON supply trunk and ground restoration — source qualification remains open

Working engineering source: `studies/aon-global-trunk.tsx`, flags `GROUND_REPAIR=1 CHANNEL_PULLUP=1`. Native `dist/aon-global-trunk/circuit.json` SHA256 **cb66427b15b542b92a988536ad2510cf7cf4ba17f39a0f04f7ebb3e9d7efc901**. **555 tracks / 607 full-stack 0.45 mm pad, 0.30 mm drill vias / 264 unresolved port findings**. Previous USB-tuned native baseline4e3fa9959d523a8a80e58b17eaeee4364f7614ff13c2fc5da7d3b0da0a94067b remains immutable. Root/publication receipts stay1.0.17. Not order-ready.

## Scope and result

The two existing AON supply trees, previously15 MCU-region pads and6 PD-region pads, are now one independently verified **21-pad physical component**. A new0.4 mm top-layer trunk joins C934.1 to R1903.1, a pad in the already connected PD tree. It feeds the existing local distribution copper; it does not route power through the pull-up resistor body. The trunk is303.009753722 mm long and has **zero vias**. Perimeter routing retains clearance from the fixed central wiring and RF reference areas. No source, regulator, firmware, charging or enable circuit is added. Voltage/current allocation, sequencing/back-power and startup remain unqualified.

Native pour regeneration initially separated13 ground pads in one region and R1904.2 in another. Three0.25 mm ground fanouts with one standard via each restore continuity, distributed between the MCU, left buttons and PD region:

| Ground source | New via x (mm) | New via y (mm) |
| --- | ---: | ---: |
| C933.2 | -18.920116 | -38.400000 |
| SW617.2 | -107.899994 | -38.540000 |
| R1904.2 | 6.132816 | 45.500000 |

All **346 ground pads** connect again, and all72 CTRL supply pads remain connected. All551 previous track geometries/bindings and all604 previous barrel geometries/bindings/settings remain exact. All parts, pads, component poses, logical pin/net assignments, CAD records, mechanical holes and board settings are exact. Both connected inner main GND polygon sets have zero measured symmetric-difference area from the prior candidate. Existing USB wire-length balance, reference diagnostics and four module return-via annuli are preserved. Outer pours regenerate and are not claimed unchanged. New ground stitches are connectivity/geometry repairs, not qualified return-inductance measurements.

[Native overview and endpoint details](native-trunk.png), [verification](../../../dist/aon-global-trunk/trunk-verification.json), [power route](routing-plan.json), [ground plan](ground-plan.json) and [physical AON graph](../../../dist/aon-global-trunk/AON_3V3-islands.json) accompany editable source. Overview highlights the trunk centreline; endpoint zooms use native maximum-width copper and actual adjacent GND. Violet rings mark new ground stitches. No geometry placeholder is substituted for supplier CAD.

## Validation and electrical limits

Typecheck, native build and independent hard routing/placement checks pass. All **193 selected nets / 1013 ports** pass, including the newly selected21 AON pads. Prior supply/control partitions are preserved; module minimum-width continuity and previous USB/audio/clock reference screens pass. Outer, inner and plane drill screens report zero findings. All ten nonplated holes and board-edge clearances are checked against all new copper. Minimum new-trunk-to-NPTH copper gap is2.000050 mm; minimum new-stitch via-to-pad edge gap is0.154998 mm. The trunk's measured top-layer edge spacing to the reserved RF/SD/HDMI/control set is at least9.479903 mm, exceeding its1.25 mm search reservation. This is not SI or a full fabrication-tolerance acceptance.

All295 available placed meshes actually load, with zero failures. Exact J30 LOTES APCI0146-P001A and U62 TLV75533PDYDR remain missing. Display capacitive-assembly geometry, folded ribbons, insertion orientation, bezel and enclosure fit remain open.

The long trunk needs a real power budget before acceptance. Native finite spans retain at least0.4 mm width. Using copper resistivity1.724e-5 Ω·mm at20°C, illustrative **wire-only** resistance is:

| Thickness/temperature scenario | Resistance |
| --- | ---: |
| 35 µm,20°C | 0.373135 Ω |
| 18 µm,20°C | 0.725540 Ω |
| 18 µm,85°C | 0.910879 Ω |
| 18 µm,125°C | 1.024934 Ω |

The18 µm cases are sensitivity assumptions, not an agreed fabrication minimum. At a hypothetical50 mA, the last case alone gives51.25 mV drop. This excludes the old branches, regulator/source, contacts, return path, capacitor impedance, inductance and transients; it is not a current or thermal rating. Neither the earlier20 mA AON assumption nor the charger100 mA minimum setting becomes a complete load allowance. Actual source location, DC tolerance, startup/current limit and dynamic droop can require revising this route. The isolated REF3312 startup study remains uninstalled and unqualified.

Remaining warnings are69 trace-style /440 isolated-pour /one missing-courtyard warning, unchanged from the prior candidate. Unresolved port findings remain264. Full routing, pour cleanup, Gerber/tolerance and hardware acceptance are still required.

## Fanout/pour integration lessons and rejected evidence

In this pinned project, adding a separate phase for the already routed AON net reassigned its routing and dropped19 existing local tracks and12 vias. Preservation guards rejected that533-track/592-via build (`rejected-phase-reassignment-5f1045365dc1.*`). The final adapter extends the existing AON phase instead. It also extends the existing ground-restoration phase, retaining every old trace. This is observed behavior of this project's pinned pipeline, not a universal claim about every tscircuit version.

The first preserved-trace power candidate joined AON but stranded14 grounds; frozen `before-ground-restoration.circuit.json.gz` (bd0254457d67146ba86af8d7410ffed18553963a3c142635855b40f18ccc99e7) and its ground report retain that failure. The final three stitches restore those pads. Left/right interior and capacitor-entry searches are retained as unapplied/rejected plans. A broad initial search was interrupted in favor of bounded corridors; it made no carrier change. Ground and source-net labels alone were not treated as proof of physical connectivity.

The raw final native report initially mislabeled the total three added vias as trunk vias. That field label is corrected to zero trunk vias and three ground vias, consistent with the native route/barrel inventory and current builder. The original report is retained in `native-build-before-via-field-label-fix.json`; no circuit geometry or checks were changed by that metadata correction.

## Reproduction and next work

Run from repository root with pinned Node dependencies and Python with Shapely:

```sh
/workspace/switch-python/bin/python scripts/plan_aon_global_trunk.py
/workspace/switch-python/bin/python scripts/plan_aon_global_ground.py
npm run check
GROUND_REPAIR=1 CHANNEL_PULLUP=1 node --import tsx scripts/build_aon_global_trunk.tsx
SWITCH_PYTHON=/workspace/switch-python/bin/python bash scripts/check_aon_global_trunk.sh
MPLCONFIGDIR=/tmp/switch-matplotlib XDG_CACHE_HOME=/tmp/switch-font-cache /workspace/switch-python/bin/python scripts/plot_aon_global_trunk.py
```

The ground planner uses the frozen before-restoration candidate as feedback. Final constituent checks were run in independent groups with dependent reports awaited. Plan replay hashes are checked without repeating the native build. Native/reference/drill/mesh/partition reports bind to the same final circuit hash.

Next qualify the actual AON source and complete load/startup/voltage-drop budget, protected input/charging and global system rails. Continue both-module electrical/current/mating/boot validation, USB channel timing/field/eye and enable/BSP work, actual RGB bridge/panel power and folded-cable/enclosure mechanics, remaining routing, exact CAD and complete DFM. Existing default-disabled unqualified circuits remain unchanged. Board-only design checks and hardware acceptance remain separate. Goal ACTIVE; nothing currently needed from the user. No order, payment, merge, site or registry publication.
