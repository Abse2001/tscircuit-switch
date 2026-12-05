# 5 V boost development and output-path constraints

The carrier goal remains active and **not order-ready**. The retained carrier is unchanged: `studies/haptic-supply.tsx`, 359 tracks / 397 vias / 605 unresolved port findings, native SHA256 `3adfe47d2b0e3f5d88edbfe27642e8a8943f9f43ad0a418e738764c608dd79f0`. This checkpoint adds an **isolated 23-part boost study**, not a powered or routed carrier source. Canonical source/build and registry remain verified 1.0.17. No registry/site publication, order, payment or merge.

Source: `studies/boost-5v.tsx`. Output: `dist/boost-5v/pcb.circuit.json`, SHA256 `5f2df88abafd0412f7d42c06a83d6bf5a406e7264f592e2bdaf247414d10dadf`. Native schematic and placement builds report zero errors; an independent placement check passes. **There are zero copper routes.** The native board uses the retained carrier's fabrication baseline: 1.6 mm FR-4, four layers, no blind/buried vias, 0.30 mm minimum via drill / 0.45 mm pad and identical routing/edge/drill clearances. Static verification compares these fields directly; this does not accept fabrication or power layout. Full manufacturer-land/assembly, switching layout and power operation are not accepted. `dist/boost-5v/static-verification.json` verifies pin functions, values, boundary isolation and unchanged carrier bytes.

## Circuit

U194 uses the already-imported **TPS61288LRQQR / JLC C7498841**. L194 is the manufacturer-reference-table **Sumida 104CDMCCDS-2R2MC / C2639076**, 2.2 µH. A 68 kΩ 0.1% plus 6.2 kΩ 1% series upper divider and 10 kΩ 0.1% lower resistor set **5.052 V nominal**. COMP has a 10 kΩ series resistor and two parallel 10 nF capacitors to signal ground, giving 20 nF. Bootstrap capacitance connects BST to SW, not ground; both SW pins are on the same switch net; VCC is an internal-regulator output with a 2.2 µF bypass. The start input retains a 100 kΩ ground pull-down.

The output bank is ten supplier **22 µF / 25 V / 0805** capacitors (220 µF nominal). Input bypass is 10 µF plus 100 nF. Values are actual supplier parts with editable source; effective capacitance, ESR/ESL and temperature behavior are not established merely by these nominal values. The study requires a qualified protected 1S system boundary at **3.0–4.4 V at the converter**, not a direct raw cell or USB-PD connection. Its output is `B5_RAW_OUTPUT_REVIEW`, never `SYS_5V` or `MODULE_5V`. The start-permit boundary is not connected to the carrier or an unpowered MCU.

## Analytical screens and rejected assumptions

The design envelope is a provisional **3 A** output hypothesis; **4 A is stress only**, and neither is a verified full-carrier budget. The input/switch-current ratings must not be described as output-current ratings. At 3 V, 3 A output, the conditional high output voltage and an assumed 85% efficiency imply about **6.11 A average input**, **7.04 A inductor peak** and **2.75 W total converter loss**. That loss is distributed among the converter, magnetics and PCB; it is not an IC junction-temperature prediction. The previously screened 5035 pack's 2 A cable limit does not support this operating point. Actual pack, protection, wiring, VH interface/polarity, NTC and hot/current derating remain required.

The initial six-capacitor bank, screened at a hypothetical 40 µF effective / 8 mΩ ESR, estimated about **128 mV peak-to-peak ripple** and was rejected. The retained ten-capacitor bank must establish at least **100 µF effective and at most 2 mΩ ESR**. The 100–300 µF / .5–2 mΩ analytical grid estimates at most **42.9 mV peak-to-peak**; these effective limits are requirements to verify, not guaranteed BOM properties. Startup, load-step response and switch-node parasitics remain unqualified.

A TI-equation **averaged continuous-conduction model** checks 512 assumed corners at 2 A / 3 A, including capacitor, inductance, compensation and engineering gm/Kcomp variations. The mathematical grid passes the allocated >45° phase and crossover restrictions, with minimum model phase margin **63.56°** and crossovers about **546 Hz–6.03 kHz**. This is **not a switching/SPICE simulation or hardware stability qualification**. gm/Kcomp tolerance bounds are not guaranteed; PFM/SOO light-load behavior, gain margin, sampling/delay/parasitics and startup/shutdown are not qualified. The output capacitor hypotheses and actual compensation must be checked with manufacturer-supported models and bench measurements.

The conditional reference/resistor/TCR/bias screen gives **4.913–5.193 V** before dynamic and series losses. TCR values and a 20 nA bias allowance remain assumptions requiring full rating confirmation. With allocated ±25 mV ripple, 50 mV droop and 25 mV overshoot, a 3 A module path has only **29.35 mΩ total series-resistance budget**. This includes switch, copper and connector losses. It is not permission to assume a matching CM4/RK3566 voltage requirement without qualifying Abse's exact module.

**TPS259470 / C3662793 was considered but not installed.** TI gives 45 mΩ maximum at 3 A across operating temperature. Under the stated allocation, that switch alone yields about **4.703 V** after ripple/droop, before PCB/connectors. It therefore fails this allocation despite its useful reverse-blocking functions. Continue with a lower-loss isolated path or revise the regulator/load/transient budget. Boost EN alone does not establish true output disconnection; its 19 V OVP is not protection for a 5 V module. Safe UV/OV, reverse/backfeed, reset, inrush, short-circuit and valid-power sequencing still need a complete design.

![Conditional model and voltage/current screens](../dist/boost-5v/electrical-screens.png)

## CAD, rendering and reproduction

A further actual supplier OBJ for the Sumida inductor is hashed and bundled. All **22 available actual meshes** in this 23-part fixture load with finite vertices/indices and recorded placed bounds. **Exact U194/TPS61288 CAD is missing** after a fresh successful library query; its bounding box is not counted as real geometry. Six distinct library geometries serve this fixture. The repository now retains 43 bundled supplier OBJ files plus the separate true Bourns geometry. These counts do not change the carrier's 292 actual meshes or its missing J30/U62 models. The unchanged auxiliary-startup fixture still loads all 17 actual meshes.

Native schematic/placement SVG and PNG exports are included. A too-small real-mm schematic sheet had cropped the legacy schematic coordinates and caused a PNG-renderer failure; the corrected sheet dimensions now export the entire circuit. This fixes this study's local export only, not a remote CAD viewer or the carrier's full mechanical fit.

Run:

```bash
SWITCH_PYTHON=/workspace/switch-python/bin/python bash scripts/verify_boost_5v.sh
```

The **entire script completed successfully**, including typecheck, both native builds and PNG rendering, independent placement, actual mesh loads, electrical screens, static pin/value/isolation verification and the prior auxiliary CAD regression. It rebuilds from committed sources/meshes without requiring a fresh supplier sign-in. Full raw supplier responses, accounts, auth or session data are not bundled.

Continue with lower-loss output isolation/current protection and valid-power sequencing, then the independent protected battery/PD/AON path and full carrier load budget before integrating/routing this converter. Hot saturation/fault limits, effective capacitor values, gain/transient/thermal/EMI behavior, exact module compatibility and complete mechanics remain open. The study's generous 48 × 36 mm placement is not an accepted compact power-loop or carrier placement.

Sources: [TI TPS61288 Rev C and design equations](https://www.ti.com/lit/ds/symlink/tps61288.pdf), [TI TPS25947 Rev C](https://www.ti.com/lit/ds/symlink/tps25947.pdf), [exact Sumida JLC part](https://jlcpcb.com/partdetail/Sumida-104CDMCCDS2R2MC/C2639076). Reference hashes and supplier geometry receipts are in `evidence/power/boost-5v/`; current stock/price and hardware qualification are not claimed.
