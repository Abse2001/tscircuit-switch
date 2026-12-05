# Seven hub bypass capacitors relocated

Current development source `studies/hub-supply-bypass.tsx`, native `dist/hub-supply-bypass/circuit.json`, SHA256 `6eef226c08840b6eb66c1d05a82c055c7e6f9563771932472b06ea1509d954c1`. **439 tracks /445 full-stack .45/.30 mm vias /477 unresolved port findings**. Adds14 traces/nine vias and moves C100–C106; no parts or logical connections added. Full `scripts/verify_hub_supply_bypass.sh` passed. Goal ACTIVE; **not order-ready**. Canonical root/build/registry remain verified1.0.17.

All168 selected nets/919 physical ports and344 ground pads connect. All original logical source, values/BOM, other parts/pads/placements and every original track/via are exact. Fourteen pads undergo the expected rigid transforms. Pours recalculate and pass the all-ground checks. Independent hard geometry errors: zero. Drill/wire clearance≥.200 mm; drill/inner-pour clearance≥.2729535 mm. Thirteen trace-style,179 isolated-pour and one missing-courtyard warning remain, plus native unrouted preflight. Floating copper remains fabrication cleanup work.

## Distances and branch tradeoffs

All capacitors remain actual C1525 / CL05B104KO5NNNC,100 nF nominal. The table compares each supply pin's closest old capacitor among all seven against its new designated capacitor. Old reference names are not treated as a prior electrical assignment; every capacitor shares HUB_3V3.

| Hub pin / new capacitor | Old nearest pad distance, mm | New pad distance, mm | New routed supply mm / vias |
|---|---:|---:|---:|
| 5 / C100 | 5.31 | 1.18 | 1.18 / 0 |
| 10 / C101 | 7.79 | 1.18 | 1.18 / 0 |
| 24 / C102 | 11.42 | 1.48 | 4.07 / 2 |
| 46 / C103 | 4.27 | 1.72 | 1.72 / 0 |
| 52 / C104 | 2.65 | 1.25 | 1.25 / 0 |
| 57 / C105 | 2.61 | 1.87 | 1.87 / 0 |
| 64 / C106 | 2.72 | 2.21 | 5.29 / 0 |

The local ground branches are approximately0.5–0.55 mm and one via each to the real inner1 main ground component. This is a bounded geometry result, not an extracted high-frequency return or inductance measurement.

The core pin24 branch falls from the prior route-tree15.43 mm/two vias to4.07 mm/two vias. Its two-via escape remains unqualified. PLL supply pin64 changes from3.03 mm/two vias to5.29 mm/top-only. **Do not describe every new branch as shorter or claim measured HF improvement.** The PLL loop needs a further placement/return review. `branch-tradeoffs.json` retains actual before/after branch comparisons.

Microchip recommends100 nF near each analog supply, a shared1 µF bulk capacitor, local1 µF plus100 nF at core supply pin24, and100 nF at digital supply46. This study relocates the inherited100 nF parts; it does **not** close the local core1 µF requirement or claim the distant10 µF C109 is equivalent. Effective capacitance under bias/temperature/tolerance, ESR/ESL, impedance peaks, startup, transient and regulator stability remain unqualified. Conditional DC comparisons assume arbitrary100 mA per partial loop and exclude the plane, hub return, existing parallel wires and source impedance. Those currents are not capacitor DC loads or accepted pin-current budgets.

## Replay, placement and CAD verification

Placement searches use actual pads, wires, vias and rotated courtyards, plus a conservative9.7 mm square U10 placement envelope. That envelope is a placement constraint, not a substitute CAD model or full mechanical-fit acceptance. The supplier-model check loads293 actual meshes, compares every vertex/triangle index of all seven moved meshes against the rigid transforms (2e-5 mm coordinate tolerance), and finds no moved-model AABB overlaps greater than20 µm with other loaded component models. Other CAD records are exact. Exact J30 and U62 models remain missing. Panel/cable/enclosure fit is separate and unaccepted.

A later autorouting phase can replace earlier same-net paths. The source therefore emits original and local HUB_3V3 paths together, and original/local ground restoration paths together, preserving each original PCB trace's source-trace ID. New paths bind to the hash-pinned baseline source pin and intended net. Minimum track guards and the independent exact-copper proof catch omitted routing. Shared `saved_local_fanout.ts` is unchanged.

Early rejected renders omitted saved routing; an aborted zero-trace render was initially used for local planning and its candidate was rejected. The corrected planning snapshot retains all425 traces/436 vias from parent `acfe0d8` with only the seven pose records replaced. Its pads/components/logical source/tracks/vias were proved equivalent to the real native placement-stage output. New planning requires at least those predecessor copper counts. Rejected artifacts are retained as evidence and are never promoted. Native short checks were never waived, and no global clearance or pour-margin change is retained.

![Actual native copper and planes](../dist/hub-supply-bypass/hub-bypass-layers.png)

Reproduce: `SWITCH_PYTHON=/workspace/switch-python/bin/python scripts/verify_hub_supply_bypass.sh`. For path regeneration, render `HUB_BYPASS_STAGE=placement node --import tsx scripts/build_hub_supply_bypass.tsx /tmp/switch-bypass-stage`, then run `scripts/plan_hub_supply_bypass_paths.py /tmp/switch-bypass-stage`, then rerun the full verification. Placement-stage port findings are not acceptance. Frozen placement-stage geometry and rejected cases are under `evidence/power/hub-bypass-placement`.

Next: local1 µF core capacitance and a better core/PLL escape/return; joint controller USB repair; protected battery/charging/PD/AON startup; exact CM4/RK voltage/function/sequence compatibility; SSD, display bridge/bias/backlight and mechanical/fabrication closure. No qualified SYS5V source or enable change was added. No order/payment/merge or site/registry publication.

Primary reference: [Microchip USB2517 design checklist](https://ww1.microchip.com/downloads/en/DeviceDoc/USB2517-Hardware-Design-Checklist-00004211.pdf), pages1–2. Its PLL-output pin23 typo is resolved by its figure and the main datasheet: use62; no source pin mapping changed.
