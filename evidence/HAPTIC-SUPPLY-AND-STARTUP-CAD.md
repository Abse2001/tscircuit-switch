# Haptic supply routing and autonomous startup CAD recovery

The goal remains active. This is a checked local routing candidate, not order-ready hardware. Canonical source/build and registry remain verified 1.0.17; there is no new registry/site publication, order, payment or merge.

Development source: `studies/haptic-supply.tsx`. Native output: `dist/haptic-supply/circuit.json`, SHA256 `3adfe47d2b0e3f5d88edbfe27642e8a8943f9f43ad0a418e738764c608dd79f0`.

## Copper and checks

**359 tracks / 397 full-stack .45/.30 mm vias / 605 unresolved port findings.** Exactly 17 new .4/.5 mm supply routes connect all 18 HAPTIC_3V3 pads; one .25 mm ground return and one additional via restore C642 pin2's connection after the new supply copper enclosed its former pour contact. The first unstitched trial is rejected: its native SHA was `8167d1ec56234a569d023c72f630a92bcabd3c5469e3205344f97326b3de1317`, with only 343/344 ground pads in the main component. That output is not the retained design.

All previous tracks and vias are exact, including MCU/core/clock/control routing, the previous 5 V cluster, U62 thermal ground and the already-routed DRV2605L REG bypass paths. All device specifications, parts, pads, CAD records and source pin/net relationships are unchanged. The bounded proof compares physical pin identities and net names, not generated numeric IDs.

All **157 selected nets / 853 ports** pass. Independent Shapely checks find all **344 ground**, **72 controller 3.3 V**, **seven switched 5 V** and **18 haptic 3.3 V** pads connected. Independent native routing/placement checks report no new hard geometry errors. Six style warnings, 158 isolated-pour warnings, one missing courtyard and the retained unrouted native preflight error remain. Drill-edge-to-inner-wire minimum is .200 mm; the all-inner-pour/drill screen minimum is .27295 mm. These supplemental screens exclude PTH qualification and do not replace fabrication/stack review.

The conditional route-only DC screen allocates 150 mA across both drivers and translator loads, or 200 mA with thinner copper. Worst sink drops are about 6.46 mV and 11.99 mV respectively. Neither split is an approved actuator demand. The 1.1 V core DC screen remains unchanged at 12.46/17.78 mV at its 100 mA allocation. Bypass return loops, distributed PDN response, EMC and thermal behavior remain open.

A short planar U66 input-capacitor path was rejected because the preserved CTRL_HAPTIC_ENABLE wire crosses that corridor. The previously checked two-via input path remains exact. No control wire was moved merely to improve the routing count.

![Actual haptic region copper on four layers](../dist/haptic-supply/haptic-supply-layers.png)

## Power findings

`evidence/controller/haptic-supply/shared-power-review.json` inventories the actual source graph and nominal capacitance. U110 TPS2051BDBVR enables from SYS_5V itself, so its enable does not depend on the RP2040. Its recommended continuous output is **500 mA**; TI's full-temperature short-circuit range at 5 V is **.7–1.3 A**, not a 500 mA protection threshold. The DBV maximum on-resistance is .14 Ω at the specified 5 V/3.3 V, 500 mA test conditions. R634/R635 remain separate 47 kΩ ground pull-downs for the haptic LDO and driver enables; this is a source-graph check, not a verified power-on waveform or firmware implementation.

A 250 mA controller plus 250 mA haptic allocation already consumes the switch rating before regulator ground currents and startup margin. The proposed 250/150 mA split is conditional. The 40 µA ground-current assumption for each LDO comes from no-load data and is not a guaranteed loaded maximum. Nominal capacitance totals are 5.4 µF on switched 5 V, 6.8 µF on controller 3.3 V and 6.7 µF on haptic 3.3 V; DC bias, tolerance, ramp time, inrush and ESR/ESL are not bounded.

The actuator output nets currently terminate only at U64/U65: **no actual actuator MPNs or mating connectors are defined**. Do not treat no-load driver current as motor demand. Exact resistance/inductance, blocked/startup/braking behavior, simultaneous peaks and duty cycle must fit an enforceable combined envelope, or the supply branches need redesign.

**SYS_5V still lacks an integrated source on the carrier.** Its existing endpoints are converter/audio/switch inputs, U110 input/enable and bypass capacitors. TPS61288 is imported in a separate power review; the protected input, autonomous AON path and boost circuits are not integrated or qualified as carrier sources. Continue that power architecture next. The existing 17-part autonomous startup study is a useful starting point, not a completed startup circuit.

## CAD work

Five additional supplier OBJ files were retrieved, hashed and bundled for U193/AP63203, L193/SWPA6045, D193/D194/SS14, U191/TPS63031 and L191/SPM6530. Together with three already-bundled geometries, they provide **eight distinct supplier meshes for all 17 placed components** in `dist/auxiliary-startup/pcb.circuit.json`. Actual renderer loads passed with finite vertices/indices and recorded placed bounds. This replaces the earlier unresolved HTTP403 availability report. The bundle now contains 42 distinct supplier OBJ files; the separate true Bourns geometry is also retained.

Receipts: `evidence/cad-recovery/auxiliary-supplier-geometry.json`, `auxiliary-placed-meshes.json`, and updated `evidence/usb-pd/aon-cad-availability.json`. The auxiliary fixture's source and native output are unchanged and remain separate from the carrier. Its power operation, layout, thermal/EMI and enclosure fit are unqualified.

Carrier CAD remains **292 actual meshes loaded**, zero failed loads; exact **J30/APCI0146-P001A** and **U62/TLV75533PDYDR** are still missing. Fresh successful public-library queries for both parts, plus a same-DYD-package comparison part, produced no converted 3D models. No alternate connector, regulator or generic package model was installed. `remaining-model-queries.json` records this distinction. True supplier panel geometry remains intact; folded LCD/touch cable reach, STEP round-trip, bezel/touch opening and full mechanics remain unverified. No remote viewer fix is claimed.

## Reproduction and continuation

Run `SWITCH_PYTHON=/workspace/switch-python/bin/python bash scripts/verify_haptic_supply.sh` with the repository's Node/Python dependencies. Its individual retained-candidate steps have passed; the full script is supplied for repeatability. Rebuilding the auxiliary fixture and loading its committed meshes works offline. Refreshing public supplier queries is optional; use `NODE_USE_ENV_PROXY=1 node scripts/check_remaining_supplier_models.mjs` in a proxy environment. No raw account/auth/session data is bundled.

Continue with integrating and qualifying the protected battery/PD input, autonomous AON startup and SYS5V boost, then actual actuator selection/current budget, remaining routes and exact CM4/RK3566 compatibility. The display bridge/bias/backlight, charging/pack protection, fabrication stack, signal integrity and complete mechanical/hardware acceptance remain ordering blockers.

Primary sources: [TI TPS2051B Rev Q, Oct2026](https://www.ti.com/lit/ds/symlink/tps2051b.pdf), [TI TLV755P](https://www.ti.com/lit/ds/symlink/tlv755p.pdf), [TI DRV2605L](https://www.ti.com/lit/ds/symlink/drv2605l.pdf). Supplier geometry attribution and URLs are retained in the receipts.
