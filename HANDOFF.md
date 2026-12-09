# Carrier routed, written out as one TSX project (2026-12-09)

**Not order-ready.** Everything in the netlist that has two ends is routed and checked, and the board now exists as one tscircuit project. But the netlist has no power input path, so a board built from it would not power up.

## Where things are

| | |
| --- | --- |
| Routed build | `dist/carrier-display/circuit.json`, SHA256 `22a659c5541f316c78f21f473934e0ebc6817df1558df7706ff066b25f4ee827`: 755 tracks, 922 vias, 0 hard errors |
| TSX project | `board/index.tsx` (see `board/README.md`), built to `dist/board` |
| Parity | `scripts/check_board_parity.py` passes: every non-schematic element of `dist/board` equals the routed build's, same order, same ids (755 pcb traces, 922 vias, 1325 pours, 2362 source traces, 1665 ports) |
| Schematic | 26 A4 sheets, 0 schematic warnings |
| Fabrication files | `dist/board/fab`: `gerbers.zip` (tscircuit export), `bom.csv`, `cpl.csv` |

Checks on `board/index.tsx` and `dist/board`:

- `tsci check source` and `tsci check pin_specification`: 0 errors, 0 warnings.
- `tsci check netlist`: runs clean.
- `tsci check placement`: 0 errors; 3 connector-orientation warnings (J1, J2, J30); 2 courtyard overlaps (U10/C108 by 0.28 mm, U97/TP972 by 0.2 mm; TP972 is a bare test pad).
- `node scripts/check_board_drc.mjs dist/board` (tscircuit's `runAllChecks`): no shorts or clearance errors; 79 unconnected-port findings (below), 130 trace-angle warnings, 813 isolated pour-sliver warnings.
- `scripts/check_carrier_display.sh` passes on the routed build (islands per net, via sizes, drill clearances).
- `tsci check shorts` did not finish on this board at its default resolution (stopped after 30 minutes per layer).

## What blocks an order

1. **No power input.** SYS_5V, MODULE_5V and AON_3V3 have no source. USB_C_INPUT_VBUS ends at the PD controller (U90) and its bypass capacitor. The battery connector J98, the charger, the 5 V boost and the always-on supply exist only as separate studies (`evidence/usb-pd/next-work.json`). Nothing joins SYS_5V to MODULE_5V.
2. **PD controller default.** An unprogrammed STUSB4500 asks a PD charger for up to 20 V. Any path from VBUS to a 5 V rail needs either over-voltage protection or the controller's NVM programmed first.
3. **L15** (SRN3015-2R2M, the 3.3 V buck inductor) has no JLCPCB part number.
4. **One-pin nets (43).** They are pins with a net name and nowhere to go: unused hub ports 1, 4, 5 and 6, the recovery USB pair, battery and charger control lines on U97 and U90, the four stick inputs (R610–R613), the RP2040 SWD pins (it boots over USB), codec record/play buttons, NVMe PEDET, microSD card detect, DISPLAY_I2C, GLOBAL_EN and nRPIBOOT. Each needs a decision: connect it or drop the net.
5. **Unreviewed:** impedance and signal integrity of DSI, HDMI, PCIe and USB; panel and touch flex pin order against samples; JLCPCB placement rotations (confirm in their preview; tscircuit could not verify J30 and L15).

## Design changes in this round

- Touch panel on the module's I2C1 (GPIO2/3), CTP_INT on GPIO27, CTP_RESET on GPIO22. The carrier's own I2C pull-ups were removed; the module has 1.8 kΩ.
- Power MCU SWD test pads TP971–TP975. The SWDIO pad is 0.7 mm so the ground line beside it fits.
- The RP2040 has no SWD pads; it is flashed over USB (BOOTSEL).
- DRV2605L (U64, U65): the pin 10-to-6 supply bridges under the chips are gone (pin 6 may float per the datasheet); HAPTIC_3V3 is joined by two short links instead, and pin 8 ground drops through the freed space.
- CTRL_3V3 link R606–U61 where touch lines split the inner2 plane.

# Carrier MIPI DSI panel routed; 154 → 97 findings (2026-12-08)

Panel: Formike KWH070KQ40-F07 7" 4-lane DSI on J120, fed from the module's DSI1. Bias comes from a TPS65105 and the backlight from a TPS61165. All 40 parts are from JLC (29 Basic) and all sit on the top side.

Latest native: `dist/carrier-display/circuit.json`, SHA256 **e19a1a25fbafeeccf4e3f49ebe795d96e59a3aee556bca9389392a2d141d379f**, **730 tracks / 842 vias / 97 port findings / 0 hard errors**.

- **Plan:** `evidence/routing/carrier-display/routing-plan.json`, 0 failures. It covers 5 DSI lanes (117–122 mm, P−N ≤ 0.49 mm), 11 re-laid slow tracks, the bias/backlight rails, SYS_5V feeds, LCD_RESET_N and LCD_BL_PWM.
- **Checks:** `scripts/check_carrier_display.sh` passes:
  - no GND/CTRL_3V3 islands;
  - every panel net is whole;
  - SYS_5V islands are unchanged from carrier-hdmi;
  - vias are 0.30/0.45;
  - 0 new drill findings.
- **Open:**
  - panel VDD (1.8 V label vs 3.0–3.6 V table);
  - FPC pin-1 and fold;
  - scan straps;
  - backlight thermal margin;
  - VGH headroom;
  - touch J121 vs the panel's CTP tail;
  - DSI impedance and skew review;
  - Linux driver.
- Not order-ready.

[Details](evidence/routing/carrier-display/README.md).

---

# Carrier fix 2: HDMI TMDS J2→ESD→J80, CEC, +5 V switch; 192 → 154 findings (2026-12-07)

**Design rule (all future work):** minimum via 0.30 mm drill / 0.40 mm pad; the house standard is 0.30/0.45 and all 694 vias use it. Gate: `scripts/check_via_sizes.py <dist dir>`, run by the check scripts.

Latest native: `dist/carrier-hdmi/circuit.json`, SHA256 **00b3ae4bdbc8f58281e1ba44f134767ce8d1ee05921a2a57273fa929e6ba3d23**, **613 tracks / 694 vias / 154 unresolved port findings**. Source `studies/carrier-hdmi.tsx` on top of `carrier-refclk`.
- **Netlist change:** J80's TMDS and CEC pins are joined to the module's HDMI_* nets. The joins are nine source traces appended at the end of the board.
- **Added parts:** U220/U221 ESD7104MUTAG flow-through TVS arrays behind J80, and U222 TPS2051B (SYS_5V → J80 +5 V) with C2220.
- **TMDS:** four 0.15/0.15 mm pairs on inner2, 89–103 mm. Meanders add the module's lane offsets (D2 +13.66, D0 +9.05, D1 +2.73 mm against CLK), so the totals match. P−N is ≤ 0.3 mm.
- **Re-laid:** DDC_SCL, DDC_SDA and HPD, under their own ids. CEC and +5 V are new.
- No ground stitch was needed. The full check suite passes.
- **Open:** impedance and loss, reference crossings (inner1 PCIE_CLKREQ_N, bottom MODULE_3V3), and the floating pour slivers in the meanders.
- **Display decided (7 Dec):** BuyDisplay ER-TFT070-6 RGB panel (budget $10-15) driven from module DSI1 through an ICN6211 DSI-to-RGB bridge on the carrier. The Focus DSI panel pick was withdrawn on price. ICN6211/LT9211 have 0 JLC stock, so the bridge must be sourced before an order. Next carrier work: ICN6211 circuit (1.8 V, clock, I2C/EN) on DSI1, RGB bus to J120, and the panel bias rails (AVDD/VGH/VGL/VCOM).
- **Still pending user decisions:** hub unused ports, HUB_ATTACH_ENABLE, charging.

[Details](evidence/routing/carrier-hdmi/README.md).

---

# Carrier fix 1: PCIe REFCLK J2→J30 and module USB OTG ID → GND; 202 → 192 findings (2026-12-07)

Latest native: `dist/carrier-refclk/circuit.json`, SHA256 **544e8708dd8ff0daab78cf4fad173aa434574892f1668e145bd53bf162073321**, **576 tracks / 668 vias / 192 unresolved port findings**. Source `studies/carrier-refclk.tsx` on top of `hub-usb-ports`.
- **Netlist change:** J30 REFCLK pins 55/53 are joined to the module's PCIE_REFCLK_P/N (J2 pins 110/112), and the module's USB OTG ID (J2 pin 101) is joined to GND. The joins are three source traces appended at the end of the board. NVME_PEDET stays unconnected.
- The refclk pair is routed as a 0.15/0.15 mm coupled pair, 71.6/70.5 mm, from escape via pairs at both connectors, on inner2 and bottom.
- No ground stitch was needed; J2 pin 101 reaches the top GND pour. The full check suite passes.
- Open: impedance, about 1.1 mm P−N mismatch, and reference continuity of the inner2 section.
- Next: carrier fix 2, HDMI. Route the module TMDS pairs to J80 with an ESD array, a current-limited 5 V, CEC, and the module skew compensated.

[Details](evidence/routing/carrier-refclk/README.md).

---

# Hub USB_PORT2 → U113 and USB_PORT7 → U97 connected; 218 → 202 findings (2026-12-06)

Latest native: `dist/hub-usb-ports/circuit.json`, SHA256 **cd18c2584a3208081acec88411049fa6447a860f51bf6c2eb4086c6d81109a08**, **574 tracks / 662 vias / 202 unresolved port findings**. Source `studies/hub-usb-ports.tsx` on top of `pcie-pairs`. No netlist change.
- Both pairs are routed as coupled 0.15/0.15 mm pairs from via pairs inside the hub's pin rows:
  - USB_PORT2: 66/68 mm, 3 layer changes, including inner1/inner2 sections.
  - USB_PORT7: 79/80 mm, 4 layer changes, an inner2 hop and one P/N twist.
- The hub 3.3 V copper around U10 was re-laid locally under its own trace ids: five HUB_3V3 drops, with pin 57 now dropping to its own via.
- Also re-laid: HUB_RBIAS, the HUB_STRAP_47/50 sections, the USB_PORT4 OC/enable sections, and one CTRL_BTN_VOLUME_DOWN_N section that sealed U113's pins.
- No ground stitch was needed. The full check suite passes.
- Open:
  - impedance and length skew (P−N 2.0 / 0.9 mm);
  - reference continuity of the inner sections;
  - the long PORT7 detour north of the hub;
  - 6 extra off-45° style warnings.

[Details](evidence/routing/hub-usb-ports/README.md).

All multi-pad nets in the current schematic are now routed. The remaining 202 findings cover 125 pads. Each is the only placed pad of its net, because the other end is not in the schematic yet. They need schematic decisions, not routing:
- RGB bridge for J120 LCD_*;
- J80 HDMI_PORT_* versus module HDMI_*;
- PCIe REFCLK/CLKREQ architecture;
- MCU/PD spare pins;
- CTP, battery, sticks and haptics outputs.

---

# PCIe RX/TX pairs J2→J30 connected; 234 → 218 findings (2026-12-06)

Latest native: `dist/pcie-pairs/circuit.json`, SHA256 **285356f64da2cb749a1ad55152676fa0d09e61fae0b81de452cb223df6174827**, **570 tracks / 630 vias / 218 unresolved port findings**. Source `studies/pcie-pairs.tsx` on top of `remaining-nets-batch1`.
- Both PCIe lanes are routed as coupled 0.15/0.15 mm pairs, each with one via pair.
- **Netlist change:** P/N are swapped within each lane at J30 (pins 41↔43, 47↔49). This relies on PCIe's mandatory lane polarity inversion and avoids a crossover in each pair.
- Two slow-signal traces were re-laid under their own ids to open the channel: CTRL_BTN_DPAD_LEFT_N and CTRL_BTN_LEFT_STICK_CLICK_N.
- One ground stitch was added.
- The full check suite passes.
- Open: impedance, about 1.5 mm intra-pair P−N mismatch (untuned), TX AC coupling and REFCLK.

[Details](evidence/routing/pcie-pairs/README.md).

Still open at this stage, multi-pad: USB_PORT2 and USB_PORT7 (now done, see above).

---

# Remaining nets batch 1: USB-C shield/VBUS and speakers connected; 264 → 234 findings (2026-12-06)

Latest native: `dist/remaining-nets-batch1/circuit.json`, SHA256 **198c49489a26623147a6184ec83771982bddc0ffc72c4fd66c83856466e59f03**, **565 tracks / 619 vias / 234 unresolved port findings**. Source `studies/remaining-nets-batch1.tsx` on top of `aon-short-trunk`. Newly connected: USB_C_SHIELD, USB_C_INPUT_VBUS, SPEAKER_L_P/N, SPEAKER_R_P/N. One existing SYS_5V link at U71 was rerouted through two vias to free OUTR_N; two ground stitches were added. The full check suite passes. [Details](evidence/routing/remaining-nets-batch1/README.md).

Still open at batch 1, multi-pad: PCIe RX/TX (now done, see above), **USB_PORT2 (hub→U113 mux)** and **USB_PORT7 (hub→STM32)**. The hub pins for both are sealed in by existing HUB_3V3 traces and by bottom-layer strap/RBIAS traces under the pin rows, so they need a hub 3.3 V re-layout, or a move to one of the hub's free ports (a schematic decision). The other ~125 findings are single-pad nets whose other end is not in the schematic yet: RGB bridge (J120 LCD_*), J80 HDMI_PORT_* versus module HDMI_*, PCIe REFCLK architecture, MCU/PD spare pins, CTP, battery, sticks and haptics outputs.

---

# AON trunk shortened 303 mm → 84.6 mm — 2026-12-06, goal ACTIVE, not order-ready

The perimeter AON trunk (a top-layer run around the left edge of the board, C934.1→R1903.1, 303.0 mm) is **replaced** by a direct 0.4 mm trunk from R934.1 to R1900.1: **84.59 mm**, mostly on the bottom layer, with a 9 mm inner2 hop, a 10.9 mm top hop and 6 vias. Latest native: `dist/aon-short-trunk/circuit.json`, SHA256 **267a22066c6bbbdae3a747289d96529737b506c31c20fbd2ee81377eb6b85845**. **553 tracks / 611 vias / 264 unresolved port findings.** Source `studies/aon-short-trunk.tsx`, same USB-tuned baseline `4e3fa995…`. One ground stitch (R100.2 → inner1) replaces the old three. [Details, before/after plot, reproduction](evidence/power/aon-short-trunk/README.md).

`scripts/check_aon_short_trunk.sh` passes end to end. All 551 old tracks and 604 old barrels are exact. AON 21/21, GND 346/346 and CTRL 72/72 connected; 193 nets / 1013 ports pass. Drill findings 0. Reference audits are no worse than baseline. Inner GND changes only at the new copper. `npm run check` passes. Wire-only resistance falls from 0.373 Ω to 0.104 Ω (35 µm at 20 °C). Warnings: 70 style / 447 isolated pour / 1 courtyard. `dist/aon-global-trunk` (`cb66427b…`) is kept and superseded.

All open order gates below are unchanged: AON source/load/startup qualification, global rails/charging, both-module validation, USB electrical, RGB bridge/display/ribbons/enclosure, exact J30/U62 CAD, isolated-pour cleanup, full DFM and hardware acceptance. No order, payment, merge, site or registry publication. **GitHub only. Goal remains ACTIVE.**

---

# Latest GitHub checkpoint review — 2026-12-06

This commit saves the latest validated routing candidate; it is **not an all-specification pass or permission to manufacture**. Latest native: `dist/aon-global-trunk/circuit.json`, SHA256 `cb66427b15b542b92a988536ad2510cf7cf4ba17f39a0f04f7ebb3e9d7efc901`. Result: **555 tracks, 607 vias, 264 unresolved port findings**. All 21 AON pads now connect physically; existing 551 tracks and 604 barrels are preserved. See the detailed chapter below and [checkpoint evidence](evidence/power/aon-global-trunk/README.md).

Pre-push candidate check suite, TypeScript, planner hash replay and script syntax all pass. The isolated charger-reference SPICE/DC screen was rerun; [pre-push results](evidence/power/aon-global-trunk/pre-push-review.json) retain its limits. The 11 SPICE cases reproduce nine solved and two explicitly unaccepted cases (slow-ramp convergence failure; current-limited branch with gmin stepping and insufficient startup voltage). Simulation process exit zero does **not** mean all cases passed. Existing supplier model was not modified to force a pass. The simulation is an isolated reference fixture, not a simulation of the complete carrier or charger. Full-specification/simulation acceptance remains false.

Open order gates include 264 unresolved port findings, isolated copper cleanup, qualified global power rails/startup/protection/charging and load budgets, both-module mating/current/boot/electrical validation, USB impedance/timing/eye/enable/BSP, actual RGB bridge/panel power and folded-ribbon/enclosure mechanics, exact J30/U62 CAD, and complete fabrication/hardware acceptance. All 295 available placed meshes load; missing exact models remain missing. Keep unqualified circuits default-disabled. No order, payment, merge, site or registry publication. **GitHub only. Goal remains ACTIVE.**

---

# AON supply trees joined — goal ACTIVE, not order-ready

Working engineering source `studies/aon-global-trunk.tsx`, flags `GROUND_REPAIR=1 CHANNEL_PULLUP=1`. Native `dist/aon-global-trunk/circuit.json` SHA256 **cb66427b15b542b92a988536ad2510cf7cf4ba17f39a0f04f7ebb3e9d7efc901**. **555 tracks / 607 full-stack0.45/0.30 mm vias /264 unresolved port findings**. [Scope, native plot, rejected stages, limits and reproduction](evidence/power/aon-global-trunk/README.md). Prior USB-tuned4e3fa995 native remains immutable. Root/receipts stay1.0.17; no registry/site release.

A0.4 mm top-layer perimeter trunk C934.1→R1903.1 joins the existing15/6 MCU/PD AON trees into one independently verified21-pad component. Trunk length303.009754 mm, zero trunk vias. Three0.25 mm GND fanouts/0.45pad0.30drill vias restore14 pads stranded by outer-pour regeneration: C933.2(-18.920116,-38.4), SW617.2(-107.899994,-38.54), R1904.2(6.132816,45.5). No source/regulator/firmware/enable added; startup/back-power/current allocation remains unqualified.

All551 old tracks and604 old barrel geometries/bindings/settings, parts/pads/poses/logicalnets/CAD/holes/board settings remain exact. Both inner main GND polygon sets have zero symmetric difference from baseline. All346 GND and72 CTRL pads connect. Native/typecheck/independent hard geometry pass;193 selected nets/1013 ports pass. Old supply/control partitions, USB wire balance and RF reference metrics preserved; four module return annuli remain full on both inner planes. Outer/inner/plane drill findings0; all ten NPTH checked for new copper. Trunk minimum reserved-signal edge gap9.479903 mm, NPTH gap2.000050 mm; new via-pad edge gap0.154998 mm. All295 actual meshes load,0 failures; exactJ30/U62 remain missing.

The long trunk needs actual power acceptance. Wire-only scenarios:35µm20°C0.373135Ω; hypothetical18µm125°C1.024934Ω (51.25mV at hypothetical50mA), excluding old branches/source/return/contacts/caps/transients. Not a fabrication minimum/current/thermal rating. AON source and current/load/startup budget remain open; the isolated REF3312 study is uninstalled. Warnings69style/440isolatedpour/1courtyard unchanged;264 unresolved findings remain.

A separate same-net phase initially dropped19 local AON tracks/12 vias and was rejected. Final adapter extends existing AON/GND phases, preserving all old routes. Frozen before-ground candidate bd0254457d67146ba86af8d7410ffed18553963a3c142635855b40f18ccc99e7 and rejected plans document feedback. Final native report's via field label was normalized to0 trunk/3 GND vias; raw report retained, circuit unchanged.

Next qualify actual AON source/load/voltage-drop/startup, protected charging/input and global system rails; continue both-module current/boot/mating/electrical checks, USB timing/field/eye and enable+BSP, actual RGB bridge/display power/folded ribbons/enclosure, remaining routing/exact CAD/fullDFM. Existing default-disabled circuits unchanged. No order/payment/merge. Nothing currently needed from user.

---

# Charger series-reference alternative — goal ACTIVE, carrier unchanged

Carrier remains `015719d`, `studies/usb-length-tuning.tsx`, native SHA256 **4e3fa9959d523a8a80e58b17eaeee4364f7614ff13c2fc5da7d3b0da0a94067b**,551tracks/604vias/264findings, nominalPCBwiremismatch0. No carrier/source/routing/power/enable/model changes. New isolated, unrouted `studies/charger-series-reference.tsx` is **not installed or accepted startup**. [Scope, actual meshes, conditional DC corners, model failures, faults and reproduction](evidence/power/charger-series-reference/README.md).

Genuine REF3312AIDBZR/C183104 series reference replaces the earlier study's low-current TLV431 dependency as an alternative fixture. IN1=chargerREGN boundary,OUT2=1.25V,GND3; never rawVBUS. Retained((1k+1k)||47k)/10k divider,1µF input/output. Native PCB SHA **ee54a14129355b5c88d81f32145f2af9d7dc5fe08bd2e967aacc40355c30d28b**; schematic36080f8e8cd5a27b7f3a707553782a37655ff7b694f6a6bf3e0fe92bed76695c.7parts/15pads, native/typecheck pass,all7actualmeshes load/3assets/0failures. Carrier295meshes unchanged; exactJ30/U62 still missing. Supplierraw/modelpackages private; own source and hashed receipts durable.

NominalILIM1.048801370V. Two64-corner screens give25°C1.041194–1.056341V and conditionalfull-temperature1.036019–1.061550V. Do not call fullPVT or ADC acceptance: full-temp line/load rows are typical,25°C maxima reused as allowances; pinleakage±1.5µA test is at4V; resistorTCR/aging, actualADCerror and minimum100mA currentaccuracy unknown.100mAprogramming is not totalconnector consumption. REGN4.6–5.2V is two test cases,not universalbudget.

UnmodifiedTI2011REF3312model:11cases,9solvewithoutmonitoredwarnings,2notaccepted. slow5.2V/100ms aborts~4.574ms atinternalnode; hypothetical1mAavailablebranch hasgminstepping and its unaccepted trace stallsaround1.8Vinput withILIMfarbelow1V. Smallsteadycurrent doesnotprovethatstartupbudget. These are recordedfailures,notfixedbychangingvendormodel. Ideal-source capacitorcurrent spikes are not realREGNpredictions. Solved1ms case has~15.49mA peak/~108.6µA settled; actualREGN/AON/gatedrivebudget and ramps unqualified. Faultscreen notfail-safe:bottomdivideropen/topshort/referencehigh can exceedbootstrapwindow. Existingcharging/defaults unchanged.

Next establish real startup/ADC/source-current/fault/enable fallback and REGN/AON budget before integration; continue other power/globalrails,routing,dual-module boot/current/mating,USB electricaltiming,actualRGBbridge/panel/foldedribbon/enclosure and fullDFM/exactCAD. No blocker requiring userdecision currently. Root/receipts1.0.17 unchanged; noorder/payment/merge/site/registryrelease. Notorder-ready.

---

# USB PCB wire-length tuning — goal ACTIVE, not order-ready

Working engineering source `studies/usb-length-tuning.tsx`, flags `GROUND_REPAIR=1 CHANNEL_PULLUP=1`. Native `dist/usb-length-tuning/circuit.json` SHA256 **4e3fa9959d523a8a80e58b17eaeee4364f7614ff13c2fc5da7d3b0da0a94067b**. **551 tracks / 604 full-stack 0.45/0.30 mm vias / 264 unresolved port findings**. [Scope, native plot, validation, limits and reproduction](evidence/controller/usb-length-tuning/README.md). Frozen prior 6393981 native remains available. Root/receipts stay1.0.17; no registry/site release.

Only the module and hub P tracks change, using three bounded chamfered tuning sections. All549 other tracks, all604 barrels, all parts/pads/poses/logic/CAD/settings remain exact. Both connected inner main GND planes have zero symmetric-difference area versus baseline; four module return annuli still fully contained on both. Actual new sections have .25mm copper, .2mm chamfers,1mm runs and .4mm adjacent-main-GND margin without transition exclusions. Nominal parallel-leg edge spacing .35mm; self-coupling/effective delay unqualified.

Module N/P wire lengths both27.108782370mm; hub N/P both29.909346513mm. Combined wire mismatch falls5.564119093→0mm within numeric precision. This is PCB pad-centre wire balance only: six vias/leg unchanged; actual via/connector/module/package propagation, tuning coupling, tapers, impedance/skew/eye/enumeration/hardware remain open. Do not extend prior uniform7628 calculator88.677Ω result to the real channel or tuning sections. Future extraction can require revising tuning.

Typecheck/native/independent hard geometry pass;192nets/992ports pass;346GND/72CTRL pads connect; supply/control partitions preserved; minimum-width module continuity passes. Outer/inner/plane drill findings0. Old RF lateral diagnostics not worse; new three sections pass .4mm reference strips.295 actual meshes load,0 failures; exactJ30/U62 missing. Warnings69style/440isolatedpour/1courtyard (prior70/437/1); isolated-pour cleanup remains required. Acceptance reports now bind native input hashes.

Next establish full channel electrical timing/field and package/module budget, qualify tuning and transitions, then continue host/recovery/enable+BSP, startup/protection/charging/global rails, both-module current/boot/mating, actual RGB bridge/display power/folded-ribbon/enclosure, exactCAD and fullDFM/remainingrouting. Mux remains default-disabled, recovery alternative destination unrouted. Nothing needed from user currently. No order/payment/merge.

---

# USB channel length and stackup review — goal ACTIVE

Carrier remains the validated `461e19a` geometry: `studies/module-usb-fields.tsx`, native SHA256 **6393981b03abde5536a3b7930b9b6f2b6a56fa5326d5603700104783acc31eaa**, 551 tracks / 604 vias / 264 findings. This review changes no carrier copper, parts, pads, CAD, power or enable logic. [Review, public calculator receipts, exact channel topology, margin sensitivity and unapplied escape probe](evidence/controller/usb-channel-review/README.md).

Actual U50 is **TS3USB221ERSER**, not TS3USB221A. Source/net and native endpoint checks verify J2.3/5→U50.7/8→U50.2/1→U10.58/59 for enabled/select-low operation. Mux still default-disabled; recovery port 2 destination unrouted. Full carrier wire lengths N57.018128883/P51.454009790 mm, **N longer by 5.564119093 mm**: module and hub mismatches add, not cancel. Six full-stack signal vias per leg add equal nominal 9.6 mm vertical distance using current thickness; module/connector/package internals and electrical delay are excluded. No full-channel skew acceptance.

Refreshed public parameters and five request/channel-correlated JLC calculations now available: uniform coated .25/.15 mm pair is **88.677255824 Ω on JLC04161H-7628**, 68.648681812 Ω on3313 and60.794125636 Ω on1080. On7628, widths .225/.275 mm produce92.217816496/85.461768673 Ω. Width cases are sensitivity, not guaranteed fab tolerances. Model ignores actual finite GND windows/coplanar copper/escapes/vias/packages; no order stackup agreed or board impedance accepted. Public frontend matches request ID/model; probe additionally checks dedicated channel UUID. Server argument hash differs from submitted hash and is explicitly reported. Raw transport payloads stay private, no account/order/quote. Earlier503/schema attempts preserved in sanitized history.

Prior module pair zero-gap result remains valid for its **0.15mm margin outside own0.6mm zones**. Wider sensitivity exposes plane boundaries: .4mm margin gives additive per-segment missing area N3.199338/P2.048350 mm²; .75mm gives N19.476534/P13.976688 mm². Do not present geometric diagnostic exclusions as qualified transitions. Existing hub lateral residuals .017069/.019108 mm² remain. A same-via shorter connector-escape probe saves only .268811981 mm and is unapplied, not sufficient alone for full mismatch.

Next joint module/hub routing and reference-field work should reduce combined mismatch while preserving completed copper and return vias, qualify actual tapers and all six transitions, and establish module/package/skew/eye budget. Continue host/recovery+BSP, startup/protection/charging/global rails, both-module current/boot/mating, actual RGB bridge/display/folded-cable/enclosure, exact J30/U62 CAD and full DFM/hardware acceptance. Root/receipts remain1.0.17; no registry/site release/order/payment/merge. Nothing needed from user currently. Not order-ready.

---

# Module USB reference fields clear — goal ACTIVE, not order-ready

Current engineering candidate: `studies/module-usb-fields.tsx`, flags `GROUND_REPAIR=1 CHANNEL_PULLUP=1`; native `dist/module-usb-fields-initial/circuit.json`, SHA256 **6393981b03abde5536a3b7930b9b6f2b6a56fa5326d5603700104783acc31eaa**. **551 tracks / 604 full-stack 0.45/0.30 mm vias / 264 findings**. [Scope, actual CAD, geometry plot, rejected stages and reproduction](evidence/controller/module-usb-fields/README.md).

Both module USB legs have zero measured centreline and lateral reference gaps outside unchanged diagnostic transition zones. Four tracks reworked (two USB, PD_SCL, HDMI_HPD); 547 other tracks exact. Only two existing signal barrels move; 602 other barrels exact. Parts/pads/poses/logic/CAD/GND window/four ground-return positions unchanged; all four return annuli fully inside main GND on both inner planes. Native/typecheck/independent checks pass; 192 nets/992 ports, 346 GND and 72 CTRL pads connected. Old supply/control partitions and USB/audio/clock references preserved, including full lateral-strip comparisons. Outer/inner/plane drill findings zero. All 295 available meshes load; exact J30/U62 remain missing. Warnings: 70 style / 437 isolated pour / one courtyard.

This closes geometric reference repair only. Native connector escapes remain 0.1 mm; two explicitly recorded U50 endpoint width envelopes remain 0.25 mm. Pair centreline length difference 2.596423375 mm excludes via propagation. Actual stackup impedance/full-channel skew/eye/return inductance/enumeration and export/taper/hardware acceptance remain open. Next qualify chosen four-layer stackup and complete USB channel, then continue power startup/input protection/charging/global rails, both-module compatibility/boot/mating, actual RGB bridge/panel/folded-ribbon mechanics, missing exact CAD and full DFM. Mux stays default-disabled. Root/receipts remain 1.0.17, no registry or site release. Nothing currently needed from user; no order/payment/merge.

---

# Module USB return repair — goal ACTIVE; lateral via-field gaps remain

Working source `studies/module-usb-return.tsx`, flags `GROUND_REPAIR=1 CHANNEL_PULLUP=1`, native `dist/module-usb-return-initial/circuit.json` SHA256 **9ac59c6cbcd39cd9ce2f4a53f026550cd5a085a5c0e56fb1dc40d027734c938a**. **551 tracks / 604 full-stack0.45/0.30mm vias / 264 findings**. [Actual plot, measured before/after, exact scope, limits and reproduction](evidence/controller/module-usb-return/README.md). Prior b741 module candidate and older bases remain intact; root package/receipts1.0.17 unchanged, no site/registry release.

Bounded PD_RESET/PD_SCL/HDMI_DDC_SCL spans rerouted; four control vias added. New inner2 GND window (nominal[-24.8,5.7,-19.2,15.5]mm with0.27295mm CTRL cutout gap) and four ground returns added. All548 other tracks, all596 original via geometries/bindings/settings, all supplier parts/pads/poses/CAD/logic exact. Four actual GND annuli fully contact connected mainGND on both inner layers. Native/typecheck/independent checks pass,192 selected nets/992 ports pass,346 GND/72 CTRL pads connect, global supply/control partitions and old USB/audio/clock reference preserved. Drill screens zero. All295 actual available meshes load, no failures; exactJ30/U62 and panel/ribbon fit still open.

**Centreline gaps outside unchanged own0.45mm zones fall to zero on top and bottom.** Missing lateral area outside unchanged own0.6mm zones falls N7.313412→0mm², P9.920144→1.238391mm² (~92.8% total reduction). Nearest attached return vias improve to0.700–0.800mm; no return-inductance acceptance. P lateral gaps remain around hub signal antipads, HDMI_HPD via and the other module-leg connector via. Not accepted USB. Signal pair lengths and2.354576mm difference unchanged; 90ohm/stackup/skew/eye/enumeration/hardware remain open. Warnings68style/436isolated-pour/1courtyard; cleanup is still required.

Next jointly assess coupled corridor/connector fields and necessary control rework for remaining P-leg antipads, preserving all completed copper/partitions/RF coverage. Do not hide gaps by enlarging transition zones. Mux stays default-disabled; host/recovery/BSP, power startup/charging/global rails, both-module compatibility/boot/mating, actual RGB bridge/panel/mechanics and full fabrication/hardware acceptance remain open. Not order-ready; nothing needed from user. No order/payment/merge/site/registry publication.

---

# Module USB paired candidate — goal ACTIVE; reference repair open

Current working engineering candidate `studies/module-usb-pair.tsx`, flags `GROUND_REPAIR=1 CHANNEL_PULLUP=1`, native `dist/module-usb-pair-initial/circuit.json` SHA256 **b741f1aebbfde768c71368451308ceb73152c8b5ea4dbb1588619f54239c6548**. **551 tracks / 596 full-stack0.45/0.30mm vias / 264 findings**. [Scope, actual CAD, missing reference plot, rejected stages and reproduction](evidence/controller/module-usb-pair/README.md). Prior outer-drill base remains unchanged in `dist/outer-drill-repair` (549/591/272). Root package/publication receipt unchanged1.0.17; no registry/site release.

Two new paired module USB tracks J2.3/5→U50.7/8, four signal vias. Only R501 moves(-1,+0.7)mm; one select track replaced; one DC ground via(-13.8,10.55)mm reconnects its pad. All548 other tracks and591 original via geometries/bindings/settings remain exact; all other parts/pads/poses/models and logic preserved. Native/typecheck/independent checks pass,192 selected nets/992 ports pass,346 GND and72 CTRL pads connect. Existing supply/control partitions and USB/audio/clock reference geometry preserved. Outer/inner/plane drill screens zero. All295 available meshes actually load; R501 rigid transform and model AABB checks pass. ExactJ30/U62 and panel folded-ribbon/assembly-fit remain open.

**Do not treat this as accepted USB.** New lengths N25.707684/P23.353109mm, difference2.354576mm, exclude via propagation. Outside original0.45mm diagnostic transition zones,4.470785mm top/13.984259mm bottom lack adjacent mainGND. Entire bottom route is outside current inner2 GND windows. R501 via is a DC connection, not a qualified return stitch. Four core-emitted endpoint width-envelope changes are explicitly recorded; min-width continuity/max-width clearance both checked, no taper/export/SI acceptance. Next repair return planes/transitions with only necessary control rework and consider a shorter connector fanout together with real stackup/SI. Keep old RF and all supply partitions.

Mux remains safely disabled by R50010k; no active enable driver. ID101 remains connector-only; RK VBUSDET is pulled to module3V3. Host/recovery/startup/BSP remain unqualified. Frozen RK0.1.26/CM4 pin polarity verified, not full module compatibility. Global supplies/input startup/charging, module boot/mating, actual RGB bridge/panel/mechanics and full fabrication/hardware checks remain open. Not order-ready. Nothing needed from user; no order/payment/merge/publication.

---

# Outer drill clearance repair — goal ACTIVE

Current engineering source `studies/outer-drill-repair.tsx`, `GROUND_REPAIR=1 CHANNEL_PULLUP=1`. Native `dist/outer-drill-repair/circuit.json` SHA256 **70dd660a036fb033ce55cc48ecf9d6e1fa9fc05767c6501cbf3ff1640b4d829b**. **549 tracks / 591 full-stack 0.45/0.30 mm vias / 272 unresolved findings**. Root/registry stays 1.0.17. [Evidence, measured plot, exact scope and reproduction](evidence/routing/outer-drill-repair/README.md).

All 42 outer drill-to-track clearance findings repaired to zero. 32 via sites move at most 17.500018 µm; two packed sites retain their vias with neighboring supply-wire relief of at most 9.283482 / 10.316022 µm. 34 tracks change and 515 retain exact copper and bindings. Parts, pads, logic, board and CAD records remain exact; one manual GND primitive and its four ports follow its move. Via counts/dimensions/layers/tenting retained.

Native/typecheck/independent checks pass, 190 selected nets/988 ports pass, 346 GND and 72 control-supply pads connect, supply/control partitions and inner/plane drill checks pass. Existing USB/audio/clock reference coverage outside the original transition conventions is not worse. Two tiny own-antipad projection increases for moved CTRL_SWITCH_USB_N are explicitly reported in the verification and README; no transition zones enlarged. Remaining warnings: 67 style / 422 isolated pour / one courtyard.

Not full DFM, Gerber/tolerance, stackup/SI or hardware acceptance. Next continue module-to-U50 USB routing, power startup/input protection/global rails, both-module compatibility/mating/boot, actual panel/bridge/folded-ribbon mechanics and exact J30/U62 CAD. CAD meshes were not reloaded; 295 previously loaded. Not order-ready. Nothing currently needed from the user. No order/payment/merge/site/registry release.

---

# Hub upstream pair and GND windows — goal ACTIVE

Current engineering source `studies/hub-upstream-ground.tsx`, `GROUND_REPAIR=1 CHANNEL_PULLUP=1`. Native `dist/hub-upstream-pair/circuit.json` SHA256 **ba861c4e6d656f874004866e86ae852cec77a6ce1324fd4ac400c373d11952ea**. **549 tracks / 591 full-stack0.45/0.30mm vias / 272 unresolved findings**. Root/registry stays1.0.17. [Evidence, plot, rejected stages, exact scope and reproduction](evidence/controller/hub-upstream-pair/README.md).

Connected hub U10.58/59 to switch U50.2/1. Five supply and three control tracks explicitly replaced; all other539 tracks, all unlisted barrels, all original parts/pads/poses/logical/CAD/board exact. U10 lower HUB_3V3 feed now joins C101.1 on the same supply tree; independent port partition is exact. Two bounded inner2 GND windows and two return stitches close actual reference gaps. Native/typecheck/independent checks pass,190 selected nets/988 ports pass,346 GND and72 control-supply pads connect, old supply/control partitions and USB/clock reference metrics are preserved. New lateral GND coverage and stitch annuli pass geometric checks. Warnings67style/422isolated-pour/1courtyard remain.

Pair lengths29.909347/26.941651mm (difference2.967696mm),0.25mm coupled width/0.15mm gap, four signal vias per leg. No90Ω/full-channel skew/return-inductance/eye/enumeration/hardware acceptance; module-to-U50 common pins7/8 link still unrouted. HUB_RBIAS layout and switch sequencing remain unqualified. No heavy/charging/input-protection study is installed. CAD records unchanged;295 previously loaded meshes, exactJ30/U62 and folded-panel ribbons remain unresolved.

Current JLC capability review adds an explicit outer drill-to-track audit: **42 unchanged baseline findings below0.2mm, minimum0.190670mm; zero introduced/changed findings**. Existing inner drill and plane/drill screens pass. Next repair these fabrication gaps, continue module USB/channel work, actual input startup/recovery/global supplies, both-module compatibility/mating/boot and selected RGB panel/bridge/mechanics. Not order-ready. Nothing currently needed from the user. No order/payment/merge/site/registry release.

---

# Logic-current margin correction — goal ACTIVE

Carrier remains **547 tracks / 574 vias / 280 findings**, native SHA256 **af41f22f079d2ff669e2639a6dcae289601350752f866f579335f9f760d2f155**. Root/registry1.0.17; carrier source/copper/parts/CAD unchanged.

TI's unmodified inverter model exposed more normal non-rail input current than the earlier100µA hypothesis. Under an expanded500µA DC allowance the prior14k-feedback EN lower bound is1.215882V, below1.223V. New isolated `studies/pd-logic-load-margin.tsx` adds two feed branches (five total) and changes R1985 1k→4.7k (totalfeedback17.7k), preserving all inherited pin/net memberships and independentOVLO. **31parts/75pads**, zero native errors, typecheck and all31actual meshes/sixassets load; images inspected. Native PCB SHA256 **40e9ee0041c088c725dd999de7f710d41b9b9f2a9aacdf581f064d4134e2b6d9**. [Evidence, rejected initial stage, model hashes and reproduction](evidence/usb-pd/logic-load-margin/README.md).

Conditional500µA steady-current screen passes: ENhighmin1.258975V, primarycathode0.314835–11.089810mA. Nine combined nominal TI reference+logic simulations complete: stableENmin1.431739V at4.1V; backupfaultVCCpeaks2.484297/2.597736V nominal/stressed. Switching current peaks~852µA exceed the steady allowance; no PVT/real-current or stability acceptance. Slow startup gives modeled0.511V ENpulse, and0.2–0.8V logic behavior remains unqualified. Do not mistake model power-down assumptions for silicon guarantees. Unrouted fixture remains uninstalled.

Next resolve actual partial-power/enable gating and leakage/stability, OVLO/empty-battery recovery, clamps/discharge/current/inrush/thermal and real loads before compact routing/integration. Both-module compatibility/mating/boot, global supplies, USB SI, actual panel/folded ribbons and exactJ30/U62CAD remain open. Carrier CAD count stays295 previously loaded meshes. Not order-ready. Nothing currently needed from the user. No order/payment/merge/site or registry release.

---

# Backup bias clamp and reference SPICE study — goal ACTIVE

Carrier remains **547 tracks / 574 vias / 280 findings**, native SHA256 **af41f22f079d2ff669e2639a6dcae289601350752f866f579335f9f760d2f155**. No carrier copper, parts or power connection changed. Root/registry stays 1.0.17.

New isolated `studies/pd-bias-backup.tsx` adds independent U201 TLV431AIDBZR + 100k/100k backup clamp to the previous 24-part study. **27 parts / 67 pads**, all parent records/pads/CAD exact, native builds/typecheck pass, all 27 actual meshes load from six assets; schematic/PCB/plot inspected. Native PCB SHA256 **93217e862344726c34c8576d7e03e5bb7ddc4ff74aab16dd30a17111608a0067**. [Evidence, limitations and reproduction](evidence/usb-pd/bias-backup/README.md).

Thirteen nominal vendor-reference SPICE experiments completed. Primary-open at20V gives logic peak2.475191V with backup, 18.703417V in the idealized negative control without backup; stressed22V/reference/R/C gives2.589939V. Conditional steady clamp2.370880–2.684266V. The bypassed-filter diagnostic oscillates; keep current100Ω/100nF. TI generic2009 nominal reference model is unmodified, hash recorded and private; full PD/logic/eFuse models are absent. These results develop voltage containment, **not** full fault fail-closed operation, PVT/stability or hardware acceptance. Fixture remains unrouted/uninstalled.

Next qualify backup leakage/stability/feedback faults, partial-power/actual EN transitions and empty-battery/OVLO recovery, transient clamps/discharge/current/inrush and actual loads; then compact routing/integration only after qualification. Carrier global rails, module compatibility/mating/boot, USB SI, actual panel/ribbon mechanics and exactJ30/U62 models remain open. Not order-ready; nothing currently needed from the user. No order/payment/merge/site or registry release.

---

# Independent PD enable / OVLO study — goal ACTIVE

Carrier unchanged: c74ca56, **547 tracks / 574 vias / 280 findings**, native **af41f22f079d2ff669e2639a6dcae289601350752f866f579335f9f760d2f155**. Root/registry remains 1.0.17.

New isolated `studies/pd-independent-control.tsx` separates the PD control signal from overvoltage cutoff: exact TI SN74AUP1G04DBVR drives EN, and a separate 1M/57.6k precision divider drives OVLO. Native PCB SHA256 **293617630683f32ebd3b3cec9ad44c80de68302f34fb444d30147a5ea3fc78c0**. **24 parts / 60 pads**, schematic/PCB zero native errors and passing typecheck; all 24 actual fixture meshes load from six assets. The new logic mesh is bundled, not a placeholder. [Evidence, exact imports, conditional bounds and reproduction](evidence/usb-pd/independent-control/README.md).

Conditional DC input/output margins and independent cutoff pass, with TCR/tolerance, explicit unverified reference/leakage/non-rail logic-current allowances. Model OVLO trip is 21.5139 to 22.6677V, release 19.5590 to 20.6932V. The initial 21-part network failed its assumed20pF edge screen; strengthening the pull-up AND reference feed gives the current 24-part case136.904ns/V against200ns/V. Actual capacitance/waveforms are still unqualified. Source graph proves OVLO has no PD-control member, NC1 is clear, and the retained reference/current/slew graph is unchanged. Both images were inspected.

Do not integrate yet. Bias-reference open/short containment, reference/filter stability, partial-supply transitions, detach/hard-reset, transient clamps/discharge, current/inrush/SOA/thermal and actual downstream loads remain open. A return to20V after OV fault may not release every corner: verify input-reset recovery, especially empty-battery operation. Nominal0.538A current limit is not100mA pre-contract protection or a whole-carrier supply allocation. Next address bias faults/partial power, recovery and transients, then compact fixture routing and integration only after qualification. The raw supplier payloads stay private; no new charging/heavy-power path is installed.

Carrier CAD still295 previously loaded meshes, exactJ30/U62missing; display ribbons, both-module electrical/mating/boot, global supplies, high-speed and full mechanics remain open. Not order-ready. Nothing currently needed from the user. No order/payment/merge/site or registry release.

---

# Autonomous input enable/bias study — goal ACTIVE

Carrier remains c74ca56: **547 tracks / 574 vias / 280 findings**, native SHA256 **af41f22f079d2ff669e2639a6dcae289601350752f866f579335f9f760d2f155**. No carrier source, routing, component or power connection changed. Root/registry stays 1.0.17.

New isolated `studies/pd-input-enable.tsx` has 17 supplier parts/43 pads. Native schematic/PCB and typecheck pass; all 17 actual fixture meshes load from five assets, including a newly bundled true TLV431 mesh. Native PCB SHA256 **31772e17b6edef908c2528b7bd16a7018ebd3c7ad95b30813c7bd7b7647db6bb**. [Source, conditional bounds, images, rejected stages and reproduction](evidence/usb-pd/input-enable/README.md).

The raw-input-biased TLV431 reference lets the PD controller inhibit through eFuse OVLO without an already-running charger/MCU. A scaled EN divider provides conditional quasistatic sequencing margins. 262144 corner cases pass with explicit, unqualified ST off-leakage and reference-error allowances. This is not a full startup/transient/protection qualification. The first 16-part network exceeded the modeled pin ceiling and was rejected; the current 14k/100k feedback has more headroom than an intermediate 16.27k stage. AUXOFF/FLT_N labels match this exact eFuse variant. Images were inspected and label clipping corrected.

Critical remaining issue: while PD asserts OVLO low, the eFuse cannot supply independent OVLO cutoff. Do not integrate this study as complete protection. Next examine a qualified low-voltage inverter driving EN, preserving OVLO for a separate voltage divider/monitor, or an independent fault gate. SN74AUP1G04 is only an unimported candidate; check real low-voltage thresholds/drive, reference decoupling/stability, startup/power-down and exact supplier geometry before using it. Also complete real current/inrush limits, transients/discharge, downstream capacitance, source policy and compact routing. The fixture's nominal ~0.538A ILM is not a 100mA USB allowance. The bias/leakage assumptions require qualification; unknowns are not accepted zero loads.

Carrier CAD stays 295 previously loaded meshes, exact J30/U62 missing, folded ribbons unverified. Both-module electrical/mating/boot, global supplies, display bridge/bias, USB SI and mechanics remain open. No order-ready claim. Nothing currently needed from the user; independent work remains. No order/payment/merge/site or registry release.

---

# USB return stitches and input-eFuse recovery — goal ACTIVE

Current carrier source `studies/audio-transition-returns.tsx`, `GROUND_REPAIR=1 CHANNEL_PULLUP=1`; native `dist/audio-transition-returns/circuit.json`, SHA256 **af41f22f079d2ff669e2639a6dcae289601350752f866f579335f9f760d2f155**. **547 tracks / 574 full-stack 0.45/0.30 mm vias / 280 findings**. Parent remote `72dfd61c799ef726c73646fa21f3a9afec833d84`. Root/registry stays 1.0.17. [Return evidence and reproduction](evidence/controller/audio-transition-returns/README.md).

Four additive ground stitches improve several actual USB return distances while all 547 tracks, all 570 previous barrels, and all original parts/pads/poses/logical/CAD/board records remain exact (pour annotations excluded). Native/typecheck/independent checks pass; all 188 selected nets/984 pads, 346 GND and 72 CTRL supply pads connect. All four new annuli fully attach to both inner main GND pours. Maximum nearest eligible return distance decreases 2.2356 to 1.7627 mm, a geometric measurement only. Prior lateral/centreline coverage and old USB/clock metrics are preserved. Warnings: 65 style, 415 isolated-pour (416 before), one courtyard, 280 findings. Floating GND groups 265 to 264; CTRL stays 26. No USB SI/90-ohm/eye/return-inductance or hardware acceptance.

Restored TPS259470ARPWR/C3662799 from the exact public supplier library, with private raw payload retained outside the repo. Its separate single-part CAD fixture builds ten pads and actually loads the supplier OBJ (1727 vertices/3500 triangles); no part is installed on the carrier. Pin3 AUXOFF and pin4 FLT are checked for this 470A variant despite generic PG/PGTH library aliases. [Import, mesh and next power work](evidence/usb-pd/input-efuse/README.md). The manufacturer land pattern, current/inrush/transient/thermal behavior and autonomous STUSB4500-controlled enable/OVLO circuit remain unqualified. No raw-VBUS or charging path is added by this fixture.

Carrier CAD stays at its previously verified 295 meshes; exact J30/U62 and folded display ribbons are still missing/unverified. Continue actual input-power/startup circuit development and missing global supplies, USB transition/impedance closure, both-module electrical/mating/boot qualification and display/mechanics. Nothing currently needed from the user. Not order-ready. No order/payment/merge/site or registry release.

---

# USB lateral reference milestone — goal ACTIVE, not order-ready

Current source `studies/audio-reference-margin.tsx`, `GROUND_REPAIR=1 CHANNEL_PULLUP=1`. Native `dist/audio-reference-margin/circuit.json`, SHA256 **fd00443059e12ffc1c8f71aa37ce668c2bf0765c86c8ce9e886d7f8fc8aeed94**. **547 tracks / 570 full-stack 0.45/0.30 mm vias / 280 findings**. [Checks, exact six-hole rework, plot and reproduction](evidence/controller/audio-reference-margin/README.md). Parent remote checkpoint: `057c0ec8146865b5c8243583d453b66882f28257`. Root/registry remains 1.0.17.

Six nearby non-ground barrels were deliberately relocated to remove all measured extra 0.15 mm lateral ground gaps around the frozen USB pair outside diagnostic 0.6 mm signal-via zones. The other 564 barrels and 541 tracks remain unchanged; all parts/pads/poses/logical/CAD/board records and USB pair/pullup geometry are exact. Native, typecheck, independent routing, 188 selected nets/984 pads, 346 GND, 72 CTRL supply pads, affected net graphs, existing SYS/AON partitions, drill and previous USB/clock reference guards pass. The actual four-layer plot was inspected. No new CAD mesh load is claimed: records/assets are unchanged from the preceding 295-mesh load verification; exact J30/U62 and folded ribbon fit are still unresolved.

This closes a bounded geometry diagnostic, not USB SI: signal-via antipads, return inductance, 90 ohm impedance, eye and hardware operation remain unqualified. Warnings are 65 style, 416 isolated-pour (414 before), one courtyard and 280 findings. Floating GND groups 263 to 265, CTRL stays 26; all pad-bearing ground groups remain connected. General routing Context now protects the new USB adjacent-layer reference shadows. Remaining electrical, power/startup, dual-module, display and mechanical qualification is unchanged. Next: transition fields/return stitches, stackup/impedance and old-reference gaps, then viable high-speed clusters and missing global supplies. Nothing currently needed from the user. No order, payment, merge or publication.

---

# USB ground corridor milestone — goal ACTIVE, not order-ready

Current source: `studies/audio-ground-corridors.tsx` with `GROUND_REPAIR=1 CHANNEL_PULLUP=1`. Native: `dist/audio-ground-corridors-six-repaired/circuit.json`, SHA256 **517c42c38af7f0268e8da69a5e2b5d1b316cb49df913ac3bbdd6f5ebeb353773**. **547 tracks / 570 full-stack 0.45/0.30 mm vias / 280 findings**. [Evidence, reproduction and limitations](evidence/controller/audio-ground-corridors/README.md). Root/registry stays 1.0.17; previous pushed checkpoint was `4a458b621c0afe3c4f9b951d4d730157d4798b0a`.

Six inner crossing tracks were reworked; two bounded inner2 ground regions, five return stitches and three supply feeds were installed. All 555 previous drilled barrels and all original real parts, pads, poses, logical records and CAD are preserved. The other 538 old tracks, including the USB pair/pullup, have exact geometry/binding except regenerated pour annotations. Native/typecheck/independent checks pass; all 188 selected nets/984 pads, 346 GND and 72 CTRL supply pads connect. The final source rebuild reproduced the same native hash. CAD loads 295 actual meshes with zero failures; exact J30/U62 still missing. Existing SYS_5V/AON local trees keep their pad partitions. No old USB/audio-clock reference metric worsens.

USB centrelines now have adjacent connected main GND outside diagnostic 0.6 mm signal-via zones on both outer layers. Five new GND annuli fully contact both inner main planes. Extra lateral ground margins, via transitions, impedance, eye and hardware operation remain unqualified. Native warnings: 65 style, 414 isolated-pour, one courtyard; 280 port findings remain. No order readiness or full USB acceptance. Both-module electrical/mating/boot, global protected power/startup, battery, display bridge/bias, folded ribbons, enclosure and fabrication closure remain open. No user input is currently needed.

Historical intermediate and rejected studies are explicitly identified in the evidence README. Do not use their larger findings counts or incomplete pad groups as the current board. Next work: remaining lateral reference defects/transition fields, viable route clusters and global supply/startup qualification. Preserve the new USB adjacent-layer shadows in future routing planners. Goal ACTIVE. No order/payment/merge/site or registry release.

---

# Hub-to-codec routing milestone — goal ACTIVE, not order-ready

Source: `studies/audio-upstream-channel.tsx` with `CHANNEL_PULLUP=1`. Native: `dist/audio-upstream-pullup/circuit.json`, SHA256 **48cc32cb0437f71a8000173095c7076096ede2973a1068e73eec7eda5ba1d07f**. **544 tracks / 555 full-stack 0.45/0.30 mm vias / 280 findings**; parent a98c438 was 541/552/290. [Evidence, actual four-layer plot and reproduction](evidence/controller/audio-upstream-channel/README.md). Root/registry remains 1.0.17. Existing origin/main was fetched and verified at `3177068963d68c097c7a2d756c7713ae4ba48f9e` before preparing this substantial checkpoint; verify final push via git.

Adds the U10→R700/R701 pair and existing R702 D+ pullup branch. Each paired leg has four vias, nominal 0.30 mm width / 0.15 mm gap; actual minimum wire gap is 0.15 mm. Wire centrelines are 54.796068/54.939642 mm, skew 0.143574 mm, with no timing acceptance. The top-only 0.20 mm pullup branch is 10.332145 mm; stub behavior is unqualified. Four old crossing tracks are replaced with their original net, endpoint coordinates and width: hub_3v3_16 (0.30 mm, 2→0 vias), hub_3v3_18 (0.20 mm, 2→0), saved_phase_null_16_4 USB_PORT4_OVERCURRENT_N (0.10 mm, 3→2), saved_phase_null_0_4 HUB_STRAP_48 (0.10 mm, 2→2). All 537 other old track geometries/bindings are exact aside from regenerated pour-contact metadata. All original parts, pads, poses, source pin/net records, CAD and board records are exact. No clearance reduction.

Native, typecheck, independent geometry/connectivity, physical graphs, drill, CAD, display, dual-module and old-reference guards passed in stages. All 188 selected nets/984 pads, 346 GND pads and 72 CTRL_3V3 pads connect. HUB_3V3 retains 31/31 pads, overcurrent 3/3, strap 2/2. Prior SYS_5V seven trees and AON two trees retain exact pad partitions. Minimum drill→foreign inner wire is 0.200 mm; inner pour 0.272953509 mm. Prior controller USB/audio-clock reference reports are exact except hash. Actual CAD loading verified 295 meshes with zero failures; exact J30/U62 models are still missing. There are 57 style, 350 isolated-pour and one courtyard warnings, plus 280 findings and unrouted preflight. Floating physical GND groups change 242→254, CTRL 31→29; cleanup is open. The actual four-layer plot was inspected. The full wrapper was not redundantly repeated after its stages passed.

**The new USB reference is NOT qualified.** Bottom wire projections lack main adjacent GND over 36.533/36.071 mm; outside diagnostic 0.6 mm via zones, 33.886/33.113 mm remain. Top gaps outside those zones are 1.567/1.527 mm. No 90 Ω, return-inductance, SI, eye, enumeration, audio or order acceptance. Virtual 1.35 mm planning fields never enter native copper: all actual vias are 0.45/0.30. Reference-aware alternatives freeing one or three additional inner-layer tracks failed in bounded searches and are unapplied. A useful next approach is to retain the checked pair while relocating inner2 HUB_STRAP_47 (saved_phase_null_0_10) and inner1 CTRL_HAPTIC_RIGHT_SDA (saved_phase_null_12_8), CTRL_IMU_SCL (saved_phase_null_13_2), then add bounded GND corridors, return stitches and necessary CTRL feeds. These three tracks remain unchanged. Replay complete phase outputs, not just a single old ID prefix.

Initial wrapper candidate `6c24108020ea…` was rejected and frozen: 534/551/298, seven hard errors, because it omitted nine existing hub bypass/bulk paths. Corrected replay includes all 37 HUB_3V3 phase tracks. The intermediate without pullup is `82a318d4a7de…`, 543/555/282; final adds the branch. No rejected output was promoted.

Continue reference closure, protected power/global sources and full budget, both-module electrical/mating/boot qualification, actual panel/bridge/ribbons/enclosure fit and fabrication closure. Board-only order acceptance and later hardware acceptance remain separate. No order, payment, merge, new repository, site or registry publication. Goal ACTIVE. Nothing needed from the user now.

---

# Upstream USB breakout and stackup investigation — goal ACTIVE

The saved board remains local `a98c438`: **541 tracks / 552 vias / 290 findings**, SHA256 `6087fb2334b9a8676f9646f2f052072fcf49bba213ceffc22bcb38a9f0edbd8b`. No copper was applied this continuation. All 669 prior manifest paths matched before this intentional handoff update. Last verified remote is `3177068963d68c097c7a2d756c7713ae4ba48f9e`; hold small checkpoints for the next substantial routing push. [Probes, plot and reproduction](evidence/controller/audio-upstream/README.md).

Ten greedy and 576 alternative first-site hub USB fanout trials found no paired escape within the bounded search with saved copper immutable. Nine diagnostic removal cases identify `hub_3v3_18`, a HUB_3V3 underbody track, as a useful rework candidate: omitting only it permits both 0.30 mm escapes. A same-width 0.20 mm supply candidate retains its first 16 original route nodes including its first via. Only the suffix changes, still with two 0.45/0.30 mm vias. An independent screen of 14 wire segments and three newly proposed vias passes against prior copper and the reserved pair breakouts. Native board and source files are unchanged. The candidate is **unapplied and has no native, ground, power, reference or USB acceptance**. Coordinate the long paired trunk and reference before adopting it. The earlier full-track trial is retained as an unselected diagnostic. The saved/candidate top-bottom plot was inspected. CAD remains unchanged: the existing checked report records 295 loaded meshes and exact J30/U62 models missing; folded ribbon fit is unverified. No redundant native build or CAD rerun is claimed.

[Fresh public JLC parameters](evidence/fabrication/usb-stackup/README.md) identify nominal 1.6 mm, 1 oz outer / 0.5 oz inner Standard 7628 with 0.2104 mm / Er4.4 outer dielectric; 3313 and 1080 alternatives differ. The current live API's preferred mask values (1.0/0.6/1.0 mil) and taper (0.5 mil) differ from the guide's 1.2/0.6/1.2 and 0.7 mil. Record both without mixing them. The public calculator result websocket failed with HTTP503/upstream timeout before any calculation POST, so **no impedance result or 90 ohm acceptance**. No login is needed for the independent work.

Continue the complete USB channel/reference and bounded supply rework, protected power, dual-module electrical/mechanical qualification, actual display ribbons, and fabrication closure. Goal ACTIVE, not order-ready. No order, payment, merge or publication. Nothing needed from the user.

---

# Local codec USB reference checkpoint — goal ACTIVE

Latest checked development is `studies/audio-usb-pair.tsx`, native `dist/audio-usb-pair/circuit.json`, SHA256 **6087fb2334b9a8676f9646f2f052072fcf49bba213ceffc22bcb38a9f0edbd8b**: **541 tracks / 552 vias / 290 unresolved findings**. Last verified remote remains 3177068963d68c097c7a2d756c7713ae4ba48f9e (539/546/298). Hold this small engineering checkpoint locally for the next larger routing push, per the user's preference. No registry/site release. [Evidence and reproduction](evidence/controller/audio-usb/README.md).

Two codec USB paths connect R700.2→U70.3 and R701.2→U70.4. Each uses top→bottom→top and two full-stack .45/.30 vias. Two explicit tented GND reference vias add no BOM parts; only two manual-via pseudo-components/eight source layer ports are added. Every old routed track/via, part/pad/pose/value/pin-net/CAD/rule is exact. The old C705 power copper is preserved. Signal width .30mm, coupled gap .15mm, straight coupled section2.1mm. Recorded wire lengths6.951606/7.432254mm, skew.480648mm; outside-endpoint-pad lengths5.843773/6.324993mm, skew.481220mm. Provisional1mm screen is not a USB spec. An unapplied centreline-only tuning trial was rejected for source-pad shortcut ambiguity; no fake exact length match or extra loop is installed.

The corridor's old inner2 copper was CTRL3V3. A bounded source-pour cutout and new GND patch supply actual connected reference: nominal patch[26.9,-10.2,30.0,-4.1]mm; allowed margin scope[26.39,-10.71,30.51,-3.59]mm. Removes28.546189mm²CTRL and adds10.981913mm²GND; copper-union changes outside scope are numerical zero. Both new GND annuli contact main inner1/inner2. All72CTRL3V3 and346GND pads connect. No old routed copper removed. A lateral.15mm margin over the coupled strip has actual mainGND coverage100%; raw wire projection gaps at signal via antipads remain reported (~.85–.96mm/layer), with no gap outside diagnostic.6mmviazones. This is projection geometry, not return-inductance/impedance/eye acceptance. Early round-ended reference probes incorrectly extended straight-section margins into own-via antipads; final rectangular lateral probe and separate raw-gap reports correct that measurement without changing clearance rules.

Native/typecheck/independentrouting+placement/exactscope/drill/CAD/display/dualmodule/physicalgraphs/reference checks passed in stages.186selectednets/979pads pass, every old physical partition (including AON15/6 and sevenSYS5Vtrees) exact.45style/344isolatedpour/1courtyardwarnings,290findings andnativeunroutedpreflight remain. CTRLphysicalfloatinggroups stay31; GNDfloatinggroups237→242, so cleanup remains open. Minimuminnerdrillwire.200mm/pour.272953509mm. PriorUSB reference doesn't worsen, audio clock coverage exact,295actualsuppliermeshesload; exactJ30/U62missing. Inspected top/inner2/bottom plot `audio-usb-reference-layers.png`. Read-only routing context now protects adjacent-layer shadows of the new audio pair; geometry checks retain all old reservations. Parent600-path manifest changes only by this HANDOFF and the intentional reference-reservation extension.

TI PCM2912A full-speed USB and22–33ohm application series values checked; existing33ohm R700/R701 unchanged. Current JLC calculator guide's copper/mask/trapezoid assumptions recorded; no exact economical4layer1.6mm stack calculation or90ohm result claimed. Upstream U10→R700/R701 port3 pair is still unfinished. No USB enumeration/audio-operation claim. Reproduce `SWITCH_PYTHON=/workspace/switch-python/bin/python bash scripts/verify_audio_usb_pair.sh`; stages passed separately, no redundant whole-wrapper run. Plans/trials/native output/reports/source/plot kept together. Continue upstream USB pair/stackup qualification and the unfinished protected power, both-module qualification, display/ribbons/mechanics and fabrication closure. Not order-ready; no order/payment/merge. Nothing needed from user. Keep goal ACTIVE.

---

# AON local supply routing milestone — goal ACTIVE

Verified editable `studies/aon-local-supplies.tsx`, native `dist/aon-local-supplies/circuit.json`, SHA256 **5ac86f0aaf0bb6359606f9d15ecfeac743eb0eac6d4b883ab9d1d13662540aec**: **539 tracks / 546 full-stack 0.45 mm pad, 0.30 mm drill vias / 298 unresolved findings**. Parent4b0770b was516/530/334. Adds19AONlocalpaths and4GNDstitches, preserving everyoldtrack/via, part/pad/value/pose/pin-net/CAD/rule exactly. [Full evidence and reproduction](evidence/power/aon-local-supplies/README.md).

Two physical AON trees cover21pads: MCUregion15 andPDregion6. All19newendpointpairs connect. All184previousselectednets/975ports pass, all346GND and72CTRL3V3connect, andeveryoldphysicalpartitionisexact includingsevenSYS5Vtrees. No AONsource/globaltrunk/enable/firmware change. Sources andstartup/fault/load/PDN behaviorremainunqualified. FiveMCUbypasspaths plusPDcap staytop; sixconnections use2vias each; fourGNDstitches eachonevia. Widths0.20/0.25/0.30mm; finalallGND0.25mm. Wire-onlythin/hotmax0.05033ohm,maxlength12.369mm; excludesvia/source/return/cap/transient/thermal, perampnormalizationnotloadallocation.

ActualSTDS10689Rev5 downloaded/hashreceipted; visuallycheckedLQFP48Fig8/p41:1/24/48VDD,9VDDA,36VDD_USB;8/23/35/47GND. Pin1notVBAT. ExistingnominalcapacitorsmatchN100nF+shared10uF andanalog100nF+1uF population; bias/sequence/placement/effectivenessnotaccepted. Source3V3notprovenUSBvoltagebudget. No oldsourcepinassignmentschanged.

Initial535/542SHAa62c56631739f4f9a750e68af5efdca3bd79a20f4d0f31fe2037e5f9774702ee had898findings and335/346GND; rejected/frozen. Strandedregions7pads(C613.2,C614.2,C932.2,R2521.2,U97.35,Y60.2/Y60.4),2pads(U90.10/U90.25),U97.8,U97.23. First3stitchesplanned; fourthblockedwithsameclearanceevennarrowertrials. Jointplanner reservesgroundescape first and reworks ONLYtwoNEWcandidatepaths C931->C935/R933->C931(indices6/12), leaving4b0770bcopper immutable. Finalfour0.25mmstitches restoreallGND. Initialplan/blockedpartial/jointattempts/frozenfeedbackretained. Partialplanner nowreturnslabelledPARTIAL andneveroverwritesfinalcompletegroundplan; jointscriptrequiredforcompleteplanningreplay.

Native/typecheck/independentrouting+placement/physicalgraphs/exactscope/drill/CAD/displayconnector/dualmodule/reference guards passed in stages.45style/289isolatedpour/1courtyardwarnings,298portfindings andnativeunroutedpreflight remain. Innerdrillwireminimum0.200mm,innerpour0.272953509mm; priorUSBreference doesn'tworsen, audioclockcoverageexact, GNDviaattachmentcountnotdecreased.295actualsuppliermeshesload, exactJ30/U62stillmissing. InspectednativeMCU/PDtop-bottomplots. Reproduce `SWITCH_PYTHON=/workspace/switch-python/bin/python bash scripts/verify_aon_local_supplies.sh`; no redundantfullwrapperrunclaimed. Parent526pathmanifest wasexactbeforethisHANDOFFupdate.

Fetchedorigin/mainverified4b0770b7b115dd5ce87de3d3c869e36cf9db235b beforecheckpoint. Root/build/registry remainverified1.0.17; no site/registrypublication. Notorderready. Continueprotectedpower/fullbudget/dualmoduleelectrical+mechanical+boot/highspeed/ribbons/bridge/fabricationclosure; globalSYS5VandAONsources/trunks stillabsent. Board-onlyorderacceptance andlaterhardwareacceptance remainseparate. Nothingneededfromuser; noorder/payment/merge. KeepgoalACTIVE.

---

# Local supply routing milestone — goal ACTIVE

Verified editable `studies/system-local-supplies.tsx`, native `dist/system-local-supplies/circuit.json`, SHA256 **abf6c2bd5aa15ed5be4c8a65a4a74dd99e7b92160c392a65050d1ca345e36865**: **516 tracks / 530 full-stack 0.45 mm pad, 0.30 mm drill vias / 334 unresolved findings**. Parent610d0f1 was498/522/376. Adds14localSYS5Vpaths and4groundstitches, preserving every old track/via, part/pad/pose/value/pin-net/CAD/rule exactly. No source/enable/BOM changes. [Full evidence and reproduction](evidence/power/system-local-supplies/README.md).

Seven local SYS5V trees cover21pads: amplifier7, hub3, controller3, fourUSBswitch pairs2each. Physicalgraph verifiesall14newpairs. GlobalSYS5Vtrunks/source are stillabsent; localtraceconnectivity doesnot qualifythepowerbudget/PDN/bypassloops/thermal/faultbehavior. Amplifier0.45mm clears0.5mmpitch/0.28mmlands withoriginal0.12mm rule; initial0.50mm attempts failed and are recorded. Twelvepaths staytop; twoUSBswitch pathsuse2vias each. Wire-onlythin/hotcomparison max0.02190ohm;1Acomparisonnotloadallocation. Longest interpinampdetour10.875mm remainsPDNreviewitem.

Firstnative512/526 SHA391f01987f5aacca53d0ca2c2c059a604268901062cfb07cdceba6644093da41 had942findings and341/346GND; rejected/frozen. IsolatedregionsC201.2+C645.2,R740.2,U71.4,U71.12 restoredby4explicit0.25mmGNDstitches/oneviaeach. Finalall346GND and72CTRL3V3connect; everyearliercheckedrail/control/clockgraphpasses. All184previousselectednets/975ports pass; zero independentharderrors.44style/281isolatedpour/1courtyardwarnings,334portfindings andnativeunroutedpreflight remain. Innerdrillwireminimum0.200mm,innerpour0.272953509mm; originalUSBreference doesn'tworsen, audioclockcoverageexact, attachedGNDviacountnotdecreased.295actualsuppliermeshesload, exactJ30/U62stillmissing.

Native/typecheck/independentchecks/graphs/exactscope/drill/CAD/displayconnector/dualmodule/reference checks passed in stages. Inspectednative top/bottom plots forfourregions; SVG clippedtoinspectableareas toavoidirrelevantfullboardgeometry. Plotlabel-only failure onmanualvia pseudo-components corrected, no board effect. Reproduce `SWITCH_PYTHON=/workspace/switch-python/bin/python bash scripts/verify_system_local_supplies.sh`; no redundantfullwrapperrunclaimed. Savedread-onlycontext avoidsdiagnosticimportsideeffects; frozenfeedback drivesreproducibleGNDrepair. Parent457pathmanifest unchangedexceptHANDOFF,modulequalificationREADME andintentionalpower-ledgerextensionfromearlierreview; actualcarrier/modelassets unchanged.

Fetchedorigin/mainverified610d0f1 beforecheckpoint. This substantialroutingpush willalso preserve localreviewancestors e9434e2(exactmoduleconnector/CAD/current),602923c(systempower/runtime),1bc7020(actualeightpartdefaultoffbacklightstudy). Root/build/registry remainverified1.0.17; no site/registrypublication. Notorderready. Continueprotectedpower/fullbudget/dualmoduleelectrical+mechanical/USBhighspeed/ribbons/bridge/fabclosure. Board-onlyorderacceptance andlaterhardwareacceptance remainseparate. Nothingneededfromuser; noorder/payment/merge. KeepgoalACTIVE.

---

# Concrete panel backlight study — goal ACTIVE

Accepted carrier remains 610d0f1, 498tracks/522vias/376findings, native e77e41647b79cbe31c50716bfba84aad48ca7a3ec3538bb9aa1fb19a025fed19. Local e9434e2 connector audit and 602923c power/runtime screen remain held for the next substantial push. Restart completed and clean files verified intact. No carrier or upstream module changes.

New editable `studies/panel-backlight.tsx`, native `dist/panel-backlight/circuit.json`, SHA25694c80440a1432667de8bd6aba1c38ae7616e41801a79b7c3a128b6d0500ffb5e. Eight actual supplier parts, default-off isolated TPS61165DBVR/C58756 review fixture, 0tracks/0vias/0nativeerrors. Protected5V input boundary only, no rawPD/battery/MCU connection. Actual 1.5ohm sense R1960/C245932 gives133.33mAnominal; LED_K returns via resistor, not directGND. 22uH C83454,60V SS16-PEC C263359,4.7uF50V C77096 input/output,220nF C344195 COMP,100k CTRLpulldown. See [backlight-driver/README.md](evidence/display/backlight-driver/README.md) for exact topology, reproduction and gates.

Native build/typecheck/exact endpoint verification passed. PCB/schematic SVGs rendered and visually inspected. 24 conditional sense corners126.84-140.18mA/max28.60mW; feedback-bias maximum/selfheating/thermalderating unqualified.64 conditional boost corners peak<=0.520A versus0.96A specified switchlimit minimum; efficiency/effectiveL assumptions unverified, not stability/startup qualification. 8placedmeshes/7distinctactualsuppliermodels load with finite vertices/validtriangleindices, zero failures. Six existing geometries reused, one actual sense-resistor mesh recovered. First recovery rejected gzip asUTF8; genericnew-responsegzipdecode fixed it and actualplacedload passed. Existing mesh files unchanged; private rawsuppliercache stays outsidegit. Carrier modelcount295 unchanged, exactJ30/U62stillmissing.

TPS61165 primarySLVS790E downloaded/hashreceipted. CTRLlow stops switching but leaves input-L-diode-LED DCpath; no outputisolation. SWopenLEDtrip37-39V protectsdriver, not provenpanel/ribbonfaultsafe. Panel9VminVF at180mA doesnotprove darkshutdown atleakage. Need upstreamfaultisolation/panelvoltagebounds, actualcapacitorbias/inductorbias/diode/resistorderating, loopstability/EMI/currentreturn/PWMsequencing and tightpowerlayout beforeintegration. NoSPICEsimulation;ngspiceunavailable. Not accepted or order-ready. Continue qualification and nextcarrierrouteclusters, nothing neededfromuser. No order/payment/merge/site/registrypublication;holdfornextsubstantialpush.

---

# Whole-carrier power and energy screen — goal ACTIVE

Accepted carrier remains 610d0f1: 498 tracks / 522 vias / 376 findings, native e77e41647b79cbe31c50716bfba84aad48ca7a3ec3538bb9aa1fb19a025fed19. Local connector checkpoint e9434e2 remains held for the next substantial push. Workspace restart completed; files and clean checkpoint were verified intact. No carrier/module/source/enable/CAD changes in this arithmetic review.

New [system budget](evidence/power/system-budget/README.md), JSON and inspected PNG/SVG energy plot. `python3 scripts/screen_system_power_budget.py` passes LDO-vs-buck arithmetic, missing-load propagation, duplicate-unknown and current-sharing checks; hashes carrier/CM4/panel documents. Ten CM4/RK boot/idle/gaming/charging/suspend budgets remain explicitly unknown. CM4 typical 1.4 A plus hypothetical SD 0.4 A / conditional 0.502 A output at assumed 90% internal efficiency gives partial module input 1.693 / 1.768 A; not expected SD consumption, full budget or contact acceptance. Hypothetical one30mOhm/five90mOhm contact set carries0.675A in one contact at1.8Atotal, illustrating unknown sharing rather than a guaranteed distribution.

At assumed 37 Wh (10Ah x3.7V), 90% energy efficiency and CM4 typical7W alone, conditional runtime4.76h; plus hypothetical2/4/6W gives3.70/3.03/2.56h. Not measured gaming runtime or a hard minimum draw. 6-8h target unproven; do not select another battery or cell count from these sensitivities alone. Selected panel datasheet p10 visually checked:3LEDseries x9parallel, total135mAtyp/180mAmax,9-10.2V at180mA,1.836Wtableendpoint. DVDD3.6Vx25mA=.09Wendpoint. AVDD/VGH/VGL/touch/bridge/dynamicloads remainunknown. At hypothetical85%LED/90%DVDD efficiencies those two endpoints alone give2.26Winput, not full display power. VCOM row still contradictory. TPS61165DBVR/C58756 catalogued as candidate only; no circuit installed/accepted, openLED38V/shutdown/short/current/thermal review required.

Re-audited current24rail/13functionalpaths with `python3 scripts/audit_carrier_power_ledger.py dist/hub-control-escape/circuit.json`; saves new system-budget/topology.json and leaves old ledger report intact. Same nine sources missing. Model unknowns never treated aszero; capacities never expectedloads. No full native rebuild needed for read-only budget changes. Continue source/rail qualification and next route clusters; independent SD rail would require IO sequencing/backpower review before any redesign. No user input needed, no orders/payments/merge/site/registry publication, not order-ready. Hold review checkpoints for substantial next push.

---

# Exact module connector review — goal ACTIVE

Accepted carrier remains 610d0f1, 498 tracks / 522 vias / 376 findings, native SHA256 e77e41647b79cbe31c50716bfba84aad48ca7a3ec3538bb9aa1fb19a025fed19. No carrier or upstream module changes. New read-only connector audit pins this carrier and frozen module hashes and compares all 104 lands per module connector with a fresh exact XYECONN supplier-linked footprint. See [connector-fit/README.md](evidence/module-qualification/connector-fit/README.md). Run `python3 scripts/audit_module_connector_contract.py`.

RK module BOM J1/J2 is XY-100DP-DF40C/C53200820, but both upstream model references are Hirose C531031. Actual XY supplier import has no CAD model. Do not treat its fallback box as geometry or replace frozen module source. Actual single-page XY drawing downloaded, hash-receipted and visually inspected: 0.3 A/contact, 90 mOhm maximum; signal lands 0.65 +/-0.02 by 0.23 +/-0.02 mm. Frozen module signal lands meet those dimensions and centres correspond within 0.000242 mm. Fresh import signal width is 0.20 mm, below drawing minimum; frozen module retention lands are 0.30 versus drawing 0.35 +/-0.02 mm, with ~0.025 mm centre differences. Retention review and actual cross-brand mating remain open. JSON records factory-to-module numbering without changing nets.

Six positive 5 V contacts have nominal balanced sum 1.8 A, not a qualified load limit. Provisional 3 A module load averages 0.5 A/contact and is not qualified by 0.3 A specification; converter capacity does not force this load. Need justified module/peripheral current profile, sharing and temperature/mating review. 90 mOhm is a maximum, not minimum/matching data; six at that value alone consume 15 mOhm positive resistance, so earlier 15 mOhm total power-path assumption remains unqualified. Carrier's 295 actual meshes remain loaded; missing exact J30/U62 distinct from upstream module model substitutions. Isolated XY fixture built 1 part/104 pads/zero errors, with no exact CAD or mating acceptance. Hold this review for a substantial next push; no registry/site publication. Continue power tree, dual-module qualification, high-speed routing and mechanics; nothing needed from user, not order-ready.

---

# Hub controls routed and planes restored — goal ACTIVE

Verified development `studies/hub-control-escape.tsx`, native `dist/hub-control-escape/circuit.json`, SHA256 **e77e41647b79cbe31c50716bfba84aad48ca7a3ec3538bb9aa1fb19a025fed19**: **498tracks/522full-stack.45/.30vias/376findings**. Parent2c3e652was485/490/400. Four remaining port6/7enable/fault nets connectall12pads. Replaces only oldHUB_STRAP40/45tracks; everyotheroldtrack/via/part/pad/pose/value/pin-net/CAD/rule exact.15newtracks/34vias minus2oldtracks/2vias =net+13tracks/+32vias.184selectednets/975ports,346GND/72CTRL3V3 and all previously checked supply/control/clock graphs pass. Native/independentharderrors0.44style/278isolatedpour/1courtyardwarnings andunroutedpreflight remain. **Not order-ready.**

Ten-path493/517candidate stranded3GNDpads and3CTRL3V3pads; rejected/frozen8c78af79. ThreeGNDstitches andU69.5CTRLbridge restoredthose, butfirstrestoration497/521isolated15otherGNDpads; rejected/frozen5d4e214c. FourthGNDstitchfromC210.2restoresall346. CTRLbridge replaysoriginalphase74routes, preservingexistingfeeds. Finalsource-trace binding usesactualU69.5feed. FinalbranchU21.4landsontheexistingEN6treevia; actualthree-portgraphconnects. No rule waiver.

Typecheck/native/independentrouting/placement/graphs/exactscope/drill/CAD/connector/dual-module/reference checks and inspectedplots passed in stages. Reproduce `SWITCH_PYTHON=/workspace/switch-python/bin/python bash scripts/verify_hub_control_escapes.sh`; no redundant fullwrapperrun claimed. Innerdrillwire≥.200mm/pour≥.272953509mm. OriginalUSB/clockcoverage doesnotworsen; clockallowsadditionalGNDviaswhilekeepingcoverageexact.295actualsuppliermeshesload; exactJ30/U62missing. Actualpanel/touch/foldedribbons/STEP/mating/cavity remainunaccepted. See [evidence/HUB-CONTROL-ESCAPES.md](evidence/HUB-CONTROL-ESCAPES.md), finalreports/frozenfeedback/checkpointmanifest.

Nativefanoutpreset4mm failed0of6; rejecteddiagnostic retained. Joint.10mmcatalog/backtracking foundsixlocalescapes; endpoint-layerextension(originalrouterunchanged) andtreeconnection completedroutes. Tests enforceactualintermediatevias. CurrentJLCviadimensions/patternbaselinechecked; PTH, stack, impedance/CAM/DFM remainseparate. Root/build/registry unchangedverified1.0.17. Planningcheckpoint7aaa5b2waspushed/remoteverifiedbeforefinalvalidationforrecovery. Finalproofcheckpointaccompaniesthishandoff. No order/payment/merge/site/registrypublication. Continue protectedpower/fullbudget, dual-moduleelectrical/mating/boot/storage, highspeedroutes, realpanel/mechanics/fabclosure; board-onlyprototypeorder andhardwareacceptance remainseparate. No user input needed; keepgoalACTIVE.

---

# Hub fanout plan found — native verification pending, goal ACTIVE

Accepted carrier remains2c3e652 / `studies/usb-remaining-branches.tsx`, native44cb4d75469c1c6207504dbee2d826167122c82fd40b0c46caa7b6a6c51d5e60, **485tracks/490vias/400findings**. New guarded `studies/hub-control-escape.tsx` has a complete10-path/six-net **plan only**; build/checks are pending. Frozen plan `evidence/power/hub-control-escape/complete-paths.json` SHA25620892aa36a23484f9c8a097f49d1d3d1727620d8e3df1012250a5366d9496314. It proposes replacing only saved_phase_null_0_1(HUB_STRAP40) and0_0(HUB_STRAP45); all other old copper must prove exact before acceptance.10newtracks/29full-stackvias planned, subtract2oldtracks/2vias only after native confirmation. Do not claim493tracks/517vias or reducedfindings until independently verified.

Local six-pin jointfanout found at.10mm with.12001clearance/.601newvia spacing, all original rules unchanged. Native fanoutpreset4mm failed0of6; rejected483/488diagnostic preserved. Full individualpaths repeatedly trappedlaterends. New isolated endpoint-layer solver and opposite-layer-fence test pass; originalrouterunchanged. Nine-pathseed saved; final U21.4 branch now lands on existing same-net via rather than resistor coordinate, requiring actualphysicalgraph proof. See [evidence/power/hub-control-escape/STATUS.md](evidence/power/hub-control-escape/STATUS.md), inspected localplot, source/data and rejected/search logs. Nativebuildscript `scripts/build_hub_control_escapes.tsx`; fullgatewrapper `scripts/verify_hub_control_escapes.sh` has not passed yet. No new acceptedCAD/mfg claim;295loaded/missingexactJ30/U62 refer to the accepted parent.

Executor brieflydisconnected; files were verifiedintact, initialtreeattemptleftnoresult, only that attempt restarted. Origin/main fetched unchangedffbbdf3 at this stage; three earlier localcommits held. Currentengineeringcheckpoint remainsunpublished until a substantial, correctlylabelled milestone. Do not confuse the reference GameBoy package with this Switch carrier; sourcecomparisonstillpending. No user input needed; no order/payment/merge/site/registrypublication. Keep goal ACTIVE.

---

# Local USB branches routed — goal ACTIVE, held for next substantial routing push

New verified development `studies/usb-remaining-branches.tsx`, native `dist/usb-remaining-branches/circuit.json`, SHA256 **44cb4d75469c1c6207504dbee2d826167122c82fd40b0c46caa7b6a6c51d5e60**. **485tracks/490full-stack.45/.30vias/400unresolvedfindings**. Adds3tracks/6vias for U20.OUT4→C213, U21.OUT1→C214, U21.OUT2→C215 at.40mm. All previous482tracks/484vias, parts/pads/pins/placement/values/enables/CAD/rules exact.180selectednets/963ports,346GND and all previously checked graphs pass. No ground repair. Minimuminnerdrillwire.200mm/pour.272953509mm. Original controllerUSB and clock references do not worsen.295actualmeshesload; exactJ30/U62missing.30style/246isolatedpour/1courtyardwarnings remain; notorder-ready.

Nativebuild/typecheck, independentchecks, exactadditivescope, graph/drill/CAD/connector/controlchecks and inspectedplot passed in stages. Reproduce `SWITCH_PYTHON=/workspace/switch-python/bin/python bash scripts/verify_usb_remaining_branches.sh`. Long35–43mmoutputbranches and capacitor placement still require power/PDN/transient/thermal allocation; conditionalwireonlyscreens do not accept supplyperformance. No sourceintegration. See [evidence/USB-REMAINING-BRANCHES.md](evidence/USB-REMAINING-BRANCHES.md) and new checkpointmanifest.

Rejected localcapacitor work: inventory missed source_net-ID savedtracks and proposedduplicates; nativeguardrejected; diagnosticretained, unusedscaffoldsremoved, inventoryfixed. AUDIO_USB_N/P individuallyplanned but mixedlayers; reversedorder couldnotkeepbothontop withinbounds. **Neither signalpathapplied**; coordinatedpair/returnworkneeded. Three frozenpowerpathsreplayexactly; separate boundedsearchscript writesnonpromotedresults. Earlier power/display localcommits6ea2013/9b4aa9e are retained. No new remotepush for this small routingincrement. Remote origin/main remainsffbbdf3 unless externallyupdated; canonicalregistry1.0.17unchanged. Continue toward board-onlyprototypeorderready, separatehardwareacceptance. No user input needed. Noorder/payment/merge/site/registrypublication.

---

# Local display geometry audit — goal ACTIVE, pending next routing milestone push

Accepted carrier remains **ffbbdf3**, **482 tracks / 484 vias / 412 findings**, native SHA256 `ce519b6fb57a7d844fc315e541d5659c3950225c8a68b8992f36a57876ab766e`. No carrier changes. Re-read supplier capacitive drawing and all 34 actual mesh bodies. Mesh is the real **3.5 mm bare-panel/flat-tail** geometry; it does not establish the **5.1 ±0.2 mm capacitive assembly**, touch flex or folded fit. Exact J30/U62 models still missing; carrier's 295 loaded models unchanged.

Maximum panel height100.26 leaves only0.87mm eachside within102mm outer. Illustrative1mmwall+.25mmclearanceeachside needs102.76mm outer; no enclosure size changed/approved and no claim102mmimpossible. Old155.2×87opening fails conservative drawing dimension intervals. New explicit-margin study156.68×88.52 at(−1.38,+2.12) uses assumed±.25registration/±.10openingedge; productionunaccepted. Actual J120is(7.05,−30.6)bottom; historicalfitreview'slocationobsolete. RGB/touchplanardistances21.162/45.98mmto**component origins**, notmatingplanes/foldedreach. Bothribbonsremainunaccepted; bendzones/stiffeners/contactface/pin1/heights/collisionsopen.

See [evidence/mechanical/display-envelope/REVIEW.md](evidence/mechanical/display-envelope/REVIEW.md), `scripts/audit_display_envelope.py`, hashpinned JSON and inspected plot in `dist/display-envelope-audit`. Reproduction byte-matches JSON, meshboundsmatchmetadata within.0001mm, nativehashunchanged. Held locally with power review for next substantial routing push. No user input currently needed; continue dual-module/power/routing/mechanics. No order/payment/merge/site/registry publication.

---

# Local power review and retune — goal ACTIVE, pending next routing milestone push

Accepted carrier remains **ffbbdf3**, source `studies/usb-audio-supply-clock.tsx`, native SHA256`ce519b6fb57a7d844fc315e541d5659c3950225c8a68b8992f36a57876ab766e`, **482tracks/484vias/412findings**. No carrier copper, BOM, enables, CAD or source-build/registry change in this power review. All previous223checkpoint files were hash-checked unchanged before this handoff update. Keep working; not order-ready. This local development work is intentionally held for the next substantial routing checkpoint rather than another small remote push.

New `scripts/audit_carrier_power_ledger.py` audits24actual rails and13chip/inductor flows, leaving unknown loads null. Missing sources include MODULE5V/SYS5V/AON3V3/NVME3V3 and the panel rails/LEDdrive. Nine connected SSD contacts do not make a source. A3Aboost hypothesis is not a full-carrier budget; actual CM4typical1.4A excludes external3V3/1V8loads. Avoid double-counting if a chosen module-input envelope already includes them. See `evidence/power/carrier-ledger/POWER-TREE.md` and `topology.json`.

New isolated `studies/fault-separated-boost.tsx` changes **only R1941** relative to the precision study: actual C861489/RT0603BRD075K76L5.76k,0.1%/25ppm catalog. Native fixture SHA256`bdf3a34aa02b0578b32471b931da23cc4ee894fe7773cbf21507829c11488625`;23parts/0routes/0vias, default-low EN, never connected to carrier. Both native builds, independent placement, source/pad/net scope,21real meshes (missing exactU194/R1940) and512averaged heavy-CCM corners pass. Nominal5.0256V; conditional static4.905789–5.146213V; assumed3A/15mohm plus inherited dynamic allocations gives4.785789–5.196213V. These are conditional requirements/model results, not accepted power/stability or a routed layout.

Corrected the earlier **development assumption** that5.25V must also be the hard fault cutoff: normal4.75–5.25V operation, valid-power/reset and fault-stress isolation need separate criteria. Known raw5V component stress references include6V, but that does not permit operation above normal limits, establish the weakest rating of the exactRKmodule/complete carrier, or waive reliable protection. Hypothetical5.8Vfault goal and5.5V±0.7%trip remain unselected. TPS3703max30us is only at5%overdrive, not an arbitrary ramp bound; at100uF the optimistic example allows only0.872Anetfaultcharge before extra delay/ESR/energy. TPS25983intrinsic OVLO cannot span the normal peak and hypothetical5.8Vgoal; its<400ns typical short-circuit fast-trip headline is not OV-cutoff timing. Neither monitor/eFuse nor output switch is installed/accepted.

See [evidence/SEPARATED-POWER-CRITERIA.md](evidence/SEPARATED-POWER-CRITERIA.md), source receipts, exact scope, conditional screens and inspected plots. Reproduce `SWITCH_PYTHON=/workspace/switch-python/bin/python bash scripts/verify_fault_separated_boost.sh` (stages passed separately). No new carrier model claims:295actual meshes/missing exactJ30/U62 unchanged. Raw supplier response remains private; public actual converted resistor and existing geometry only.

Next: whole-carrier load/thermal allocation; complete exact-module/component stress/sequence audit; actual low-loss fast OV/UV/short/reverse/inrush cutoff and independentAON/pack/charger startup, then compact power layout/routing before carrier integration. Continue viable existing-board routing/CAD/mechanics in parallel. No user input currently blocks meaningful work. No order/payment/merge/site/registry publication. Keep the goal ACTIVE.

---

# USB audio supply/clock and ground verified — goal ACTIVE

Current verified development `studies/usb-audio-supply-clock.tsx`, native `dist/usb-audio-supply-clock/circuit.json`, SHA256`ce519b6fb57a7d844fc315e541d5659c3950225c8a68b8992f36a57876ab766e`. **482tracks/484full-stack.45/.30mm vias/412unresolved findings**. Net+17tracks/+12vias,34fewer findings than6509c7c. Adds seven USBport3audio/headphone and port7sense supply paths, six.15mm top-only clock branches, four.25mm GND repairs. **All prior465tracks/472vias, parts/pads/poses/values/pin-net/enables/CAD exact**; pours recalculate at unchanged rules.177selected nets/957ports and all346GND/72CTRL3V3/previous rails and controls pass. No qualified SYS5V source/enable change.

Typecheck/native/independent/all-rail/ground/exact-scope/drill/CAD/display/interface/reference checks pass. Wrapper stages ran separately to avoid duplicate successful build; supplemental interface review and corrected full/clock plots pass and were inspected. Reproduce `SWITCH_PYTHON=/workspace/switch-python/bin/python bash scripts/verify_usb_audio_supply_clock.sh`.24style/227isolated-pour/1courtyard warning plus unrouted preflight remain. Manufacturing/PTH/floating-copper/SI closure remains open. **Not order-ready.**

Major audio supply feeds17.557/39.616/63.053mm at.40mm each two-via; input/local branches2mm/top-only. Long port7sense98.867mm/.20mm/top-only. Wire screens are hypothetical comparisons, not accepted allocations or power performance. Six clock branches25.156mm total, zero vias;2.331mm lacks adjacent main-GND projection. Actual crystal18pF load/100ohm ESR,1Mohm feedback and22pF caps checked; nominal11pF series loading requires unknown effective parasitics. Startup/drive/frequency/return/PDN and audio/USB operation remain unqualified. ST PA10FTf sense requires firmware pullup/pulldown conditions; U97 is STM32L072, distinct from RP2040U60.

Initial thirteen-path native strands13GND pads in four groups (333/346); rejected gzip+ground graph frozen. Four local tracks/stitches from U70.6,C212.2,U70.28,U70.25 to real maininner1 restore346/346. Planners reproduce thirteen semantic paths from the pinned seven-supply seed and four byte-identical ground paths from frozen native feedback. Existing controllerUSB reference coverage does not worsen. No rule relaxation.

**295 actual supplier meshes load,0failures, all CAD exact.** ExactJ30APCI0146-P001A/U62TLV75533PDYDR remain missing. True panel preserved; STEP/ribbons/mating/bezel/touch/cavity unaccepted. Static VCCIO6/SD-limit/Linux-binding qualification from the previous local work is now included in `evidence/module-qualification`; exact-module BSP/boot setup remains unverified.

Port6/7enable/fault study is **inactive/incomplete**, never applied: U10.39escape fails tested2/4via routing; local±4mm tests find no escape at.15/.10mm, while R205can escape. Not a global impossibility claim. Preserve logs/seed/source/STATUS for wider hub fanout rework. Reporting NameError after failed search is explicitly recorded/fixed; no silent rerun or partial promotion.

See [evidence/USB-AUDIO-SUPPLY-CLOCK.md](evidence/USB-AUDIO-SUPPLY-CLOCK.md), full checks, rejected graph, primary-source receipts, conditional interface/wire screens, exact scope, plots and manifest. Root/build/registry stay verified1.0.17. Goal ACTIVE: continue protected battery/PD/charger/AON/qualified5V and PDN; exact dual-module electrical/mating/boot/storage support; oscillator/USB/fanout/remaining routes; panel and fabrication/mechanics closure. Board-only and hardware acceptance stay separate. No user input blocks independent work. No order/payment/merge/site/registry publication.

---

# Shared module-output3V3 routed and verified — goal ACTIVE

Current verified development `studies/module-3v3.tsx`, native `dist/module-3v3/circuit.json`, SHA256 `1e9947d9813900e95ed9e5e440e2094ec45a5bc1676fc1f0d1f6957e5038a429`. **465tracks/472 full-stack.45/.30mm vias/446 unresolved findings**. Adds nine MODULE_3V3 tracks and one mux GND stitch/track to parent2fd6e67: net+10tracks/+7vias,15 fewer findings. Parent has nine assigned supply pads but zero tracks/vias and nine disconnected pad groups. Now **all9 MODULE_3V3/346GND/72CTRL3V3/7controller5V/18haptic and all other prior supply/clock/control graphs connect**.173 selected nets/940ports pass. All old parts, pads, placements, values, pin-net/enable assignments, CAD,455tracks and465vias are exact; pours recalculate at unchanged rules. No qualified SYS5V source or enable change.

Typecheck, native build, all independent/checker/physical-graph gates, exact additive scope, drill gates, CAD loads, connector audit, control topology and inspected plot pass. The reproducible wrapper is `SWITCH_PYTHON=/workspace/switch-python/bin/python bash scripts/verify_module_3v3.sh`; this checkpoint ran its typecheck/build/check stages separately to avoid repeating a successful native build.19style/214isolated-pour/1courtyard warning plus unrouted preflight remain. Drill/wire≥.200mm; drill/pour≥.2729535mm. Existing actual connected USB-reference metrics do not worsen. **Not order-ready.**

Output84/86join locally, GPIO-reference78joins at.25mm. Long feeds44.389mm/.40mm SDswitch and42.904mm/.30mm mux each use two vias. SDinputcap2.843mm/.25mm uses two vias (top-only trials failed); HFbypass/PDN/sequence/current-sharing/thermal/backpower remain unqualified.100mA/300mA wire-drop numbers are arbitrary comparisons, not load allocations or voltage-margin acceptance. Initial native supply candidate connects9/9 but isolates U50.5GND (345/346); rejected native+ground report retained. One.25mm stitch to real maininner1 restores346/346. Frozen feedback is required by its planner. No clearance relaxation.

`audit_dual_module_controls.py` audits actual current source topology against exact frozenRK0.1.26 (not latest-release claim). RKpin93→R37,1kohm→**EMMC_CLK**; carrierpin93 remains a connector-only net without pullup/groundswitch. Pin99→SY8113BADCEN with100kohm to5V onRK; carrier has **no implemented enable driver**, despite OPEN_DRAIN name. VCCIO6 includes SoCballs1L4/1L5 and GPIO2/3pullups;3.3Vtie requires actual bank/sequence qualification. NC76/104/106clear; carrier88/90/92/100unassigned. Matching pin labels do not establish compatibility.

**295 actual supplier meshes load,0failures; every CAD record exact.** ExactJ30APCI0146-P001A andU62TLV75533PDYDR still missing. True panel preserved; STEP/foldedribbons/mating/bezel/touch/cavity remain unaccepted. Root/build/registry stay verified1.0.17. No order/payment/merge/site/registry publication. No user input currently blocks independent work.

See [evidence/MODULE-3V3-DISTRIBUTION.md](evidence/MODULE-3V3-DISTRIBUTION.md), current `bounded-verification.json`, complete check transcript, conditional wire screen, original/rejected ground graphs and layer plot. Next: module GPIO-bank/output-current/sequence/recovery/reset qualification and PDN; protected battery/PD/charger/AON/qualified5V; coupledUSB/fanout/reference gaps; SD/SSD/panel/mechanics and fullfabrication closure. Board-only and hardware acceptance stay separate.

---

# Local USB reference verified — goal ACTIVE

Current verified development `studies/controller-usb-reference.tsx`, native `dist/controller-usb-reference/circuit.json`, SHA256 `7d25b1ebf70f165b0aaaa5502bc8563d55743e75a61ec3d91839f93959164a0d`. **455 tracks/465 .45/.30 mm full-stack vias/461 unresolved findings**. Adds eight .25 mm CTRL3V3 bridges and five tented GND stitches to `ba9432e`; original447 tracks/460 vias, every real part/pad/placement/value/pin-net/enable and all CAD records are exact. Five via primitives add20 GND-only source layer ports/five PCB components, not supplier BOM parts. Inner2power plane is intentionally split into four overlapping same-net outer regions around a local GND reference patch. Board remains236×96 mm/1.6 mm FR4/four layers; original battery cutout unchanged.

Full `scripts/verify_controller_usb_reference.sh` passes: typecheck, native/independent hard geometry,172 selected nets/931 ports, all346 GND/72 CTRL3V3 and all previous supply/clock/control graphs, drill gates, actual CAD, connector audit, exact-copper/logic scope, power/reference analysis and inspected plot. All five new stitches physically join main GND.14 style/208 isolated-pour/one courtyard warning plus unrouted preflight remain. Drill/wire≥.200 mm; drill/pour≥.2729535 mm. Source parent-trace bindings and bridges to actual connected power copper repair an initial68/72 CTRL3V3 split and a native ADC_AVDD finding. The first-pass native/rail feedback is compressed/hash-pinned; planner reproduces identical semantic paths/provenance.

**Connected adjacent GND under bottom USB centerlines:0→11.463 of16.450 mm.** Bottom unsupported16.450→4.986 mm; outside own .45 mm transition disks12.853→1.571 mm. Top unsupported6.642 mm, outside transition disks3.149 mm, unchanged. Disks are diagnostic exclusions, not allowed-return-interruption acceptance. Nearest eligible GND-via distances1.045–6.599→.650–2.280 mm. **Not a qualified90Ω pair or complete reference/return solution.** Widths/resistor placements unchanged. Eight added power bridges1.233–8.676 mm; hypothetical100 mA comparisons are not accepted loads. PDN/noise/stability/thermal, return inductance, coupled routing, transitions and hardware remain unqualified. No qualified SYS5V source/enable change.

**295 actual supplier meshes load, zero failures; all CAD records exact.** Missing exact J30 APCI0146-P001A and U62 TLV75533PDYDR unchanged. True panel retained; STEP/folded ribbons/mating/bezel/cavity remain unaccepted. `pcie-controls.tsx` only gains `flatMap<React.ReactNode>` to fix TypeScript inference; runtime wiring unchanged.

Closer-termination experiment `studies/controller-usb-placement.tsx` is **rejected/inactive**, not the current board. Three exact supplier models/poses fit; final placement stage437 tracks/438 vias preserves all old copper except six declared escape removals. Frozen gzip plus scope/CAD reports retained; duplicate uncompressed experimental JSON/SVG removed only after byte/hash equivalence. Both MCU→resistor legs route top-only .25 mm after an inward QSPI escape. Two-via downstream trials fail; four-via trials find all USB paths but cannot restore core .25 mm supply. Reallocating a button escape also fails the tested core fanout. Incomplete `paths.json` never promoted; normal rendering requires a complete eleven-path plan. See `evidence/controller/usb-placement/STATUS.md`. This points to a broader joint MCU fanout/placement plan rather than accepting partial traces. No global impossibility claim.

See [evidence/CONTROLLER-USB-REFERENCE.md](evidence/CONTROLLER-USB-REFERENCE.md), full verification transcript, exact proof, coverage/branch tradeoffs, inspected plot and checkpoint hashes. Reproduce `SWITCH_PYTHON=/workspace/switch-python/bin/python bash scripts/verify_controller_usb_reference.sh`. Root/build/registry remain verified1.0.17. **Not order-ready.** Next: remaining reference gaps and coupled USB/termination/controller fanout; PDN; protected battery/charging/PD/AON and qualified SYS5V; exact CM4/RK compatibility, SSD/display/mechanics/fabrication closure. Board-only checks and hardware acceptance stay separate. No user input blocks independent work. No order/payment/merge/site/registry publication.

---

# Joint controller USB escapes verified — goal ACTIVE

Current development `studies/controller-usb-joint.tsx`, native `dist/controller-usb-joint/circuit.json`, SHA256 `720d513fff82973ac2642fb017d951e0e445da754b4f558d1b0a04f51b6d0740`. **447 tracks/460 .45/.30 mm full-stack vias/461 unresolved findings**,16 fewer findings than parent7020815. Four new USB paths, three explicit escape replacements; net+4 tracks/+11 vias. Full `scripts/verify_controller_usb_joint.sh` passes. All172 selected nets/931 ports,346 GND and prior rails remain connected. Replaced core1V1/haptic-enable/joystick-X graphs independently connect6/4/3 ports. Every part/value/pad/placement/source pin-net/enable/CAD remains exact; all copper exact except `saved_phase_null_11_4`, `saved_phase_null_12_6`, `saved_phase_null_73_2` and their associated vias. Pours recalculate. Native/independent hard errors zero.14 style/187 isolated-pour/one courtyard warning and unrouted preflight remain. Drill/wire≥.200 mm, drill/pour≥.2729535 mm.

Core .25 mm branch U60.50→C611.1 changes4.540 mm/top-only→4.181 mm/two vias; haptic48.407 mm/two vias→52.281 mm/three vias, retaining remote tail; joystick-X20.100→13.723 mm/two vias. **No power/analog performance improvement claimed.** Four .10 mm/two-via USB paths connect U60.46→R600.1, U60.47→R601.1, R600.2→U113.7, R601.2→U113.8. Total N15.021 mm/P15.866 mm, copper-only difference .845 mm; not electrical skew acceptance.27Ω parts/placements unchanged. **Independent geometric paths are not a qualified90Ω pair.** Solid references/returns, termination proximity, coupled geometry, core/control impedance/noise/transients and hardware operation remain unqualified. Uniform .25 mm trials failed both-leg completion and were never applied. Do not claim USB functionality from connectivity.

**295 actual supplier meshes load, zero failures, all CAD records exact**, including whole-array equality rechecked after full script. Exact J30 APCI0146-P001A and U62 TLV75533PDYDR still missing. True panel retained; STEP/folded ribbons/mating/bezel/cavity still unaccepted. No generic CAD substitution.

See [evidence/CONTROLLER-USB-JOINT.md](evidence/CONTROLLER-USB-JOINT.md), exact bounded proof, all-rail/CAD/drill reports, route tradeoffs, inspected plot, native/full verification transcript and checkpoint hashes. Reproduce `SWITCH_PYTHON=/workspace/switch-python/bin/python bash scripts/verify_controller_usb_joint.sh`. Main planner is hash-pinned to parent native2e0fb9…; `.25` environment alternative writes a separate rejected receipt. Old partial trials never applied. Boundary analysis found the core branch in addition to haptic/joystick barriers; successful plan restores all three after all four USB paths.

Next: qualify coupled USB escapes/termination/reference/returns and explicit stack; core/control tradeoffs; protected battery/charging/PD/AON startup, qualified SYS5V source, exact CM4/RK compatibility, SSD/display/mechanics/fabrication closure. **Not order-ready. No user input currently blocks independent work.** Root/build/registry remain verified1.0.17. No order/payment/merge/site/registry publication.

---

# Two nominal hub bulk capacitors verified — goal ACTIVE

Current development `studies/hub-local-bulk.tsx`, native `dist/hub-local-bulk/circuit.json`, SHA256 `2e0fb978371ec4b5036c7ad42bed61c22e3eb9df1b1bcb3a8dc2cb2da6dd2374`. **443 tracks/449 .45/.30 mm full-stack vias/477 unresolved findings**. Adds C112 core bulk and C113 shared analog bulk, both actual Samsung CL10A105KB8NNNC/C15849 nominal1 µF50V X5R0603±10%, four tracks/four vias. No existing part moves. All old parts/pads/placements/logical pin nets/tracks/vias/CAD exact; only four new HUB3V3/GND ports. Pours recalculate. Full `scripts/verify_hub_local_bulk.sh` passes:168 selected nets/923 ports,346 GND, all prior rail proofs. Native/independent hard geometry errors zero.13 style/180 isolated-pour/one courtyard warning and unrouted preflight remain. Drill/wire≥.200 mm; drill/pour≥.2729535 mm.

C112(1.05,10.55),270° directly to U10.24:6.843 mm/.30 mm/two vias; .667 mm local GND/one stitch. Earlier feed through C102 was replaced before acceptance to avoid two extra series vias. C113(-7.6,20.95),180° to C100.1:1.847 mm/.40 mm/top only; .700 mm GND/one stitch. These add the recommended nominal core/shared analog1 µF; **effective C, ESR/ESL, PDN, two-via core escape, return, startup and regulator stability remain unqualified**. Do not confuse3V3 nominal recommendation with internal1V8 output minimum. No external1V8 load/enable/qualified SYS5V source added. Catalog availability/price not committed; Samsung spec download not retrievable and third-party bias curves not accepted as limits.

**295 actual supplier meshes load, zero failures**; two new identical-MPN C610-derived models pass every-vertex/triangle transform and no AABB overlap>20 µm. Old CAD exact. Exact J30 APCI0146-P001A and U62 TLV75533PDYDR still missing; no generic substitution. True panel retained; folded ribbons/STEP/bezel/cavity/mating still unaccepted.

See [evidence/HUB-LOCAL-BULK.md](evidence/HUB-LOCAL-BULK.md), full verification transcript, bounded proof, conditional resistance screen, inspected layer plot and hashed checkpoint manifest. Reproduce `SWITCH_PYTHON=/workspace/switch-python/bin/python bash scripts/verify_hub_local_bulk.sh`. Root/build/registry remain verified1.0.17. Next: joint controller USB escape/placement and pair qualification; improve supply returns/PDN; protected battery/charging/PD/AON startup; exact CM4/RK compatibility, SSD/display/mechanics/fabrication closure. **Not order-ready. No user input currently blocks independent work.** No order/payment/merge/site/registry publication.

---

# Seven hub bypasses relocated and verified — goal ACTIVE

Current development `studies/hub-supply-bypass.tsx`, native `dist/hub-supply-bypass/circuit.json`, SHA256 `6eef226c08840b6eb66c1d05a82c055c7e6f9563771932472b06ea1509d954c1`. **439 tracks/445 .45/.30 mm full-stack vias/477 unresolved findings**. Adds14 local tracks/nine vias to `acfe0d8`; moves C100–C106 only. Full `scripts/verify_hub_supply_bypass.sh` passed. All168 selected nets/919 ports,344 GND/72 controller3V3/seven controller5V/18 haptic ports and all previous rails stay connected. Original source/BOM/other placements/pads and all prior tracks/vias exact;14 pad poses rigidly transformed. Pours recalculate and pass all-ground proof.13 style/179 isolated-pour/one courtyard warnings remain plus unrouted preflight; drill/wire≥.200 mm and drill/pour≥.2729535 mm.

All seven designated pad distances are1.18–2.21 mm. Compare against the actual closest old capacitor, not a guessed prior reference assignment. Actual core24 branch15.43 mm/two vias→4.07 mm/two vias; two-via escape still unqualified. PLL64 branch3.03 mm/two vias→5.29 mm/top-only: tradeoff, **not uniformly shorter or measured HF improvement**. Local1 µF plus100 nF at core24 is recommended; only100 nF relocation completed here, local1 µF remains pending. Distant10 µF C109 is not claimed equivalent. Effective C/ESR/ESL/PDN/return/startup/stability unaccepted; comparison100 mA currents are not accepted loads.

**293 real supplier meshes load, zero failures**. All seven moved meshes pass every-vertex rigid-transform and triangle-index checks; no moved-model AABB overlaps above20 µm with other loaded component models. Other CAD records exact. Exact J30/U62 models still missing; true panel geometry retained, folded ribbons/STEP/bezel/cavity fit unaccepted.

Replay lesson: a later same-net routing phase can discard prior paths. Combine old/local paths within each affected phase and preserve original source-trace bindings. Guard requires425 old traces for placement and439 for final; independent geometry proof checks all prior copper. Early aborted zero-trace planning input and lost-copper trials were rejected. Corrected planning retains425/436 and is proved physically/logically equivalent to real native placement stage. Shared fanout adapter unchanged; native checks never waived; no global clearance/pour-margin change retained.

See [evidence/HUB-SUPPLY-BYPASS.md](evidence/HUB-SUPPLY-BYPASS.md), exact proof/CAD reports, branch tradeoffs, retained rejected evidence and hashed checkpoint manifest. Reproduce `SWITCH_PYTHON=/workspace/switch-python/bin/python scripts/verify_hub_supply_bypass.sh`; layer plot inspected. Next: add/qualify local core1 µF; improve core/PLL escapes/returns; joint controller USB repair; protected power/battery/PD/AON startup; exact module compatibility, SSD/display/mechanics/fabrication closure. **Not order-ready**. Root/build/registry stay verified1.0.17. No order/payment/merge/site/registry publication; no user input currently blocks independent work.

---

# Hub 3V3 routed and ground restored — goal ACTIVE

Current development `studies/hub-3v3.tsx`, native `dist/hub-3v3/circuit.json`, SHA256 `4468ecec6b41d83eb88063c2ae3562116983f0a3a89a806c8bebdaa0bb8053e7`. **425 tracks /436 .45/.30 mm full-stack vias /477 unresolved findings**. Adds33 tracks/25 vias to parent `832ab98`,58 fewer findings. Full `scripts/verify_hub_3v3.sh` passed: **168 selected nets/919 ports**, all344 GND/72 CTRL3V3/seven CTRL5V/18 haptic supply ports and all previous selected rails remain connected. Every original part/value/pad/placement/source pin-net/CAD record and track/via is exact. Pours recalculated and independently checked.

HUB_3V3 now connects all29 ports: buck output/sense/capacitor, hub bulk/bypasses, seven hub supply pins, bias/strap and seven downstream power-control pullups. Main L15→C109 feed18.64 mm,0.40 mm top only; bulk loads avoid feeding through VOS or small pullup branches. First candidate split seven GND pads into five groups; retained as rejected compressed evidence. Five explicit ground stitches to the actual main inner1 plane restore them. Native's isolated hub-ground anchor produced many extra findings; independent graph quantified337/344 initially, now344/344. No clearance relaxation. Thirteen style/178 isolated-pour/one courtyard warnings and unrouted preflight remain; drill/wire≥.200 mm, drill/pour≥.2729535 mm.

Conditional route-tree drops37.65 mV nominal/71.67 mV thin-hot, concentrating hypothetical460 mA at each hub supply pin in turn plus1 mA/pullup. Microchip420 typ/460 max all-supplies figures have stated test conditions; these are not accepted per-pin/peak bounds. Ground/source impedance, dynamic PDN, bypass effective C/ESR/ESL/placement, sense/switch loops and thermal/stability remain unqualified. C100–C106 row is distant from several pins and needs local bypass review. SYS5V still has no integrated qualified source; enables unchanged.

**293 actual supplier meshes load, zero failures; all CAD records unchanged**. Exact J30/U62 still missing. True panel geometry retained; STEP roundtrip, folded ribbons, mating/reach, bezel/touch opening and cavity fit unaccepted. Root/build/registry remain verified1.0.17 (986 files per existing publication receipt), no new registry/site publication/order/payment/merge.

Controller USB combined rework **rejected, never applied**: excluding haptic plus joystick ADC and routing P before N finds four USB paths, but neither displaced control can be restored in the tested bounds. Endpoints asserted against actual netlist: U60.46→R600.1, U60.47→R601.1; R600.2→U113.7, R601.2→U113.8. A single successful trace/partial pair is not acceptance. Pair impedance/returns/skew and resistor proximity remain unqualified; develop joint fanout/placement repair, preserving proven power/ground.

See [evidence/HUB-3V3-DISTRIBUTION.md](evidence/HUB-3V3-DISTRIBUTION.md), hashed checkpoint manifest, rejected reports and planners. Reproduce `SWITCH_PYTHON=/workspace/switch-python/bin/python scripts/verify_hub_3v3.sh`. Generated layer plot inspected. Next: local hub bypass placement/HF review, joint USB escape; battery/protection/PD/AON startup; exact CM4/RK voltage/function/sequence compatibility; SSD/panel/mechanics and fabrication closure. **Not order-ready**. No user input currently blocks independent work.

---

# Hub clock routed and CAD checked — goal ACTIVE

Current development: `studies/hub-clock.tsx`, `dist/hub-clock/circuit.json`, SHA256 `cc57e45f29d3d7e42adbe0f99870ad6b324b68b404861b1308bd1eaf08eb450b`. **392 tracks / 411 .45/.30 mm full-stack vias / 535 unresolved findings**. Adds ten tracks/four vias to `ed69668`, reducing findings by twelve. All167 selected nets/890 ports pass; all344 GND,72 controller3V3,seven controller5V,18 haptic supply and prior contact/bypass ports stay connected. Original pinout/BOM and prior copper exact, except one new required resistor: **R125 C26083 1 MΩ across USB2517 XTAL1 pin61 / XTAL2 pin60**. All six clock signal tracks are top only.

Y10 moves to(-2,28.3), C110 to(-3.65,26.1)/180°, C111 to(1.25,29.2). Initial C110 placement crossed a plane gap and was rejected; a second native courtyard/pour-contact failure was also rejected. Corrected six signal centerlines all project over retained inner1 GND. Four ground returns land on actual plane geometry. Native/independent hard geometry: zero. Drill/wire≥.200 mm, drill/pour≥.2729535 mm. Ten style,165 isolated-pour (one more after re-pour),one courtyard warning and unrouted preflight remain; floating-pour cleanup pending.

**293 actual carrier meshes load, zero failures**. Three moved meshes pass every-vertex rigid-transform and triangle-index checks; new R125 uses actual supplier mesh. Missing exact J30/LOTES APCI0146-P001A and U62/TLV75533PDYDR unchanged. TI's exact-DYD CAD provider was found, but public preview names PTLV75533PDYDR and no authorized geometry download/equivalence was verified. Registration is required there; continue independent work without blocking on login. True panel mesh remains; STEP/folded ribbons/bezel/cavity fit unaccepted.

C431659 legacy/current alias is explicit in LCSC (500R07N330JV4T → TFCF500G330J1GV001T), supported by Johanson's general unchanged-part GPN policy. Exact manufacturer mapping/PCN not retrieved; bounded source retains legacy MPN. Both33 pF load caps need extracted/measured parasitics: reaching18 pF needs3 pF per arm; hypothetical1–5 pF and±5% caps gives16.175–19.825 pF. Crystal B option−20..70°C, conditional initial+stability+first-year aging72 ppm; load pulling/drive/startup and final350 ppm limit unqualified.

Full `scripts/verify_hub_clock.sh` passed (typecheck, native replay, independent DRC, all selected/rail/ground continuity, drill gates, actual CAD/pose checks, exact source/copper proof, clock projection/sensitivity screen, display connectors and inspected plot). See [evidence/HUB-CLOCK.md](evidence/HUB-CLOCK.md) and hashed checkpoint manifest. Reproduce with `SWITCH_PYTHON=/workspace/switch-python/bin/python scripts/verify_hub_clock.sh`.

Next: broader bounded controller USB escape/rework; protected power/battery/PD/AON startup; exact CM4/RK pin-function/voltage/sequence compatibility, actual SSD/panel support and mechanics/fabrication closure. SYS5V still has no integrated qualified source. **Not order-ready**. Root/build/registry remain verified1.0.17; no site/registry publication, order, payment or merge.

---

# Hub local power and second USB output routed — goal ACTIVE

Development: `studies/hub-local-power.tsx`, `dist/hub-local-power/circuit.json`, SHA256 `de0807187e09f8d8bc66b487c02526366aa0280f6a8bb9225284d52e700078b3`. **382 tracks / 407 .45/.30 mm full-stack vias / 547 unresolved findings**. Six new tracks / six vias, 16 fewer findings. All 165 selected nets / 882 ports pass. USB_PORT2_VBUS now routes at .40 mm / two vias; HUB_BUCK_SW is 1.45 mm / .50 mm top-only. Closer C107/C108 1.8 V filter placement plus explicit ground returns is routed; only these two parts move. Every old track/via and every other part/pad remains exact; all source pin/net assignments, values and enables unchanged.

C107: (3.6,11.6),0°; actual supply path 4.81 mm / two vias, with .75 mm local GND return and one GND stitch. C108: (-5.65,23.55),180°; supply 2.62 mm top-only, .667 mm GND return / one stitch. Their straight pin distances improve 11.66→3.21 mm and 8.93→2.37 mm. Nominal 2.2 µF is not proof of Microchip's ≥1 µF/ESR<.1Ω requirement; effective C/ESR, HF loop/stability and full return unaccepted. No external 1.8 V loads added. TPS62162 fixed 3.3 V pin/net audit passes; upstream source, switching loop, load, magnetics, startup and thermal qualification remain open.

All prior 344 GND / 72 CTRL_3V3 / seven CTRL_SYS_5V / 18 haptic pads and previous contact rails remain connected. Hard geometry and both drill gates pass; ten style / 164 isolated-pour /one courtyard warning and native unrouted preflight remain. All 292 actual carrier meshes load, exact J30/U62 still missing. Every vertex of the two moved actual meshes matches its expected rigid transform; other CAD metadata exact. Mechanical/STEP/folded-ribbon fit unaccepted.

See [evidence/HUB-LOCAL-POWER.md](evidence/HUB-LOCAL-POWER.md), native/CAD/preservation/DC receipts and `scripts/verify_hub_local_power.sh`. Next: hub clock/configuration and controller USB placement/routing review; filter/buck qualification, exact SSD/feed and module compatibility; protected battery/PD/AON and tighter boost regulation/protection; panel/mechanical/fabrication acceptance. **Not order-ready**. Canonical root/build/registry remain verified 1.0.17. No publication, order, payment or merge.

The full `scripts/verify_hub_local_power.sh` passed, including typecheck, native replay, independent geometry/connectivity, drill gates, actual CAD/pose checks, display verification and plots. Both layer plots were inspected.

---

# Contact / bypass routing advanced — goal ACTIVE

Current development: `studies/contact-rails.tsx`, `dist/contact-rails/circuit.json`, SHA256 `a4dacaec71bc99c8880cb5c3dc24b2eb45093b78909e023d18f252b8652544f8`. **376 tracks / 401 .45/.30 mm full-stack vias / 563 unresolved findings** (42 fewer). Adds 17 tracks / four vias for six MODULE_5V contacts, nine NVME_3V3 contacts, four HP_3V3 ports and two USB_PORT1_VBUS bypass ports. All 161 selected nets / 874 ports pass; new 21 physical ports connect. Every prior part/pad/source port/pin-net/CAD record and track/via is exact. No source, enable, pin assignment or new regulator/feed added.

Independent hard geometry passes; all prior 344 GND / 72 controller 3V3 / seven controller 5V / 18 haptic supply pads remain connected. Drill/wire ≥.200 mm and drill/inner-pour ≥.2729535 mm. Nine style, 159 isolated-pour, one courtyard warning and native unrouted-board preflight remain. All 292 actual carrier meshes load, missing exact J30/U62 unchanged. Full mechanics/STEP/folded-ribbon fit unaccepted.

Conditional thin-hot max-pair drops: MODULE5V 12.79 mV at hypothetical 3 A, NVMe 98.36 mV at 2 A, HP 7.33 mV at 0.2 A, USB 23.57 mV at 0.5 A. These are interconnect hypotheses, not source/load/thermal acceptance. SSD feed position/regulation/actual device demand especially need qualification. HP has existing U73 DBV regulator; thermal/bypass/startup unqualified. USB_PORT2_VBUS to C211 remains pending.

Controller USB trials did not alter copper: both .15/.10 mm zero/two-via escapes fail locally; four proposed haptic-via reworks rejected. Local .025 mm grid has 27 clearance-valid sites in original pocket, not a global-impossibility proof. Reproduce `scripts/review_controller_usb_escapes.py dist/haptic-supply`; see rejected-trial JSON. A broader bounded control/button rework or placement review is needed; retain all good copper and constraints meanwhile.

See [evidence/CONTACT-RAIL-ROUTING.md](evidence/CONTACT-RAIL-ROUTING.md), native/CAD/connectivity/DC proofs and `scripts/verify_contact_rails.sh`. Next: USB/bypass routing and local power review; exact SSD/feed and module compatibility; tighter boost regulation/protection and independent battery/PD/AON startup; panel/mechanical/fabrication acceptance. **Not order-ready**. Canonical source/build and registry stay verified 1.0.17. No publication, order, payment or merge.

The full `scripts/verify_contact_rails.sh` passed, including native replay, independent checks, CAD, display verification and unchanged-default haptic diagnostic regression. Layer-overlay plot inspected.

---

# Tighter divider built and rejected as robust protection — goal ACTIVE

Carrier unchanged: **359 tracks / 397 vias / 605 unresolved findings**, native `3adfe47d2b0e3f5d88edbfe27642e8a8943f9f43ad0a418e738764c608dd79f0`. Original boost unchanged at `5f2df88abafd0412f7d42c06a83d6bf5a406e7264f592e2bdaf247414d10dadf`. New `studies/precision-boost-5v.tsx` is isolated/default-off/unrouted: three divider BOM changes only, nominal 4.9938 V. Actual supplier imports for 5.23 kΩ / 10 kΩ; 68 kΩ C860482 has no importable library entry, so same-family footprint reused pending review and its old different-part CAD removed. 21 actual alternative meshes load, missing U194/R1940; carrier CAD and existing bundle unchanged.

Conditional static output 4.874807–5.113587 V; 512 averaged CCM corners pass (minimum 63.89°). **Reject as robust protection solution**: hypothetical 5.2 V±0.7% OV threshold leaves only 12.61 µV nuisance margin under inherited ripple/overshoot; 15 mΩ / 3 A low-end voltage has just 4.807 mV margin. Aging/bias/dynamics/fault timing not qualified. No threshold or switch selected. See [evidence/PRECISION-BOOST-DIVIDER.md](evidence/PRECISION-BOOST-DIVIDER.md), exact-source/native/CAD receipts, and `scripts/verify_precision_boost.sh`. Native sources, pads, pins/nets and fabrication constraints are preserved except the specified BOM.

Next: screen tighter converter/reference regulation or qualified precision/tracking divider plus defensible dynamic/path allocations; TPS61088-Q1 is only a possible separate candidate, not installed or pin-compatible. Controller USB pair routing remains pending a lane/return-path plan. Continue independent routing/CAD/mechanics. **Not order-ready**. No registry/site release, order, payment or merge.

The full alternative verification script passed, including the original boost regression. Native alternative SHA256: `25c3ef07d0bdedfb8a1234ebb35f42bf2eb930edcf60718352a67946de1c9a00`.

---

# Output protection feasibility checked — goal ACTIVE

Carrier routing and boost source are unchanged from `c8db774`: **359 tracks / 397 vias / 605 unresolved findings**; boost stays isolated/default-off. New executable `scripts/analyze_boost_protection_window.py` proves a conflict under the inherited conditional voltage/dynamic allocations: retained normal peak 5.242713 V leaves <±0.06945% total OV threshold error with zero fault-rise reserve. With a ±0.7% monitor and 15 mΩ path at 3 A, even continuous divider retuning requires nominal ≥5.007696 V and ≤4.988144 V simultaneously; no solution. Optimistic maximum path is 8.668 mΩ before fault-rise reserve and monitor-divider error.

TPS25983 has a useful low-loss path, but intrinsic OVLO alone cannot protect this narrow 5 V window (1.10–1.25 V comparator spread); external blocking FET and precision detection would be required. Not installed. TPS3703 is an accuracy benchmark only; no threshold option, fault supply or cutoff timing accepted. See [evidence/BOOST-PROTECTION-WINDOW.md](evidence/BOOST-PROTECTION-WINDOW.md), hashed source receipts, numerical JSON and plot. New script's direct worst-threshold inequality checks passed; no native rebuild claimed for this unchanged-source analytical checkpoint. No CAD geometry changed.

Next: tighten regulation/divider error or revise validated transient/path allocations before selecting/integrating protection; continue independent routing/mechanics. **Not order-ready**. No publication, order, payment or merge.

---

# Isolated 5 V boost study checked — goal ACTIVE

Carrier source/output stays `studies/haptic-supply.tsx` / `dist/haptic-supply/circuit.json`: **359 tracks / 397 .45/.30 mm vias / 605 unresolved port findings**, SHA256 `3adfe47d2b0e3f5d88edbfe27642e8a8943f9f43ad0a418e738764c608dd79f0`. No carrier copper, devices, pins or enables changed in this checkpoint.

Added `studies/boost-5v.tsx`: isolated **23-part TPS61288L + Sumida 2.2 µH** review, nominal 5.052 V, COMP 10 kΩ / 20 nF, ten 22 µF / 25 V output capacitors, EN 100 kΩ default-low, separate protected 1S/start/raw-output boundaries. `dist/boost-5v/pcb.circuit.json` SHA256 `5f2df88abafd0412f7d42c06a83d6bf5a406e7264f592e2bdaf247414d10dadf`. Source pin/value/isolation and independent placement pass; native schematic/PCB and PNG rendering pass. **Zero routes; not integrated or electrically qualified.** The full `scripts/verify_boost_5v.sh` passed, including the prior 17-part startup CAD regression.

512 assumed heavy-load CCM corners pass the analytical phase/crossover screen (minimum 63.56°), not SPICE/hardware stability. The larger output bank must prove ≥100 µF effective and ≤2 mΩ ESR; nominal 220 µF is not proof. Conditional input at 3 V / 3 A output / 85% efficiency is 6.11 A average / 7.04 A peak. The screened 5035 pack cable at 2 A is inadequate for this point. Actual pack, input/charger/AON paths and whole-carrier load budget remain unqualified.

Output path is the next constraint: conditional 3 A budget is 29.35 mΩ total including switch/PCB/connectors. TPS259470's 45 mΩ maximum fails this allocation; **not installed**. Design a lower-loss true disconnect/current-protected path and valid-power UV/OV/reset/inrush sequencing, or revise regulation/load/transient budgets before integration. Boost EN / 19 V OVP are not a qualified 5 V disconnect/protection solution.

CAD: 22 actual boost-study meshes load; exact U194/TPS61288 model missing, no substitution. One more Sumida supplier mesh is bundled: 43 supplier OBJ files total plus Bourns. Carrier 292 meshes and missing J30/U62 are unchanged; startup 17 meshes still load. Local schematic sheet sizing/export was corrected; remote viewer and full mechanical/folded-ribbon/STEP fit remain unverified.

See [evidence/BOOST-5V-DEVELOPMENT.md](evidence/BOOST-5V-DEVELOPMENT.md), receipts under `evidence/power/boost-5v/`, and `scripts/verify_boost_5v.sh`. **Not order-ready.** Continue the power path, remaining routing, exact CM4/RK3566 compatibility and display/fabrication/mechanical acceptance. Canonical source/build and registry remain verified 1.0.17. No registry/site publication, order, payment or merge.

---

# Haptic supply routing and startup CAD recovered — goal ACTIVE

Current development source: `studies/haptic-supply.tsx`; output: `dist/haptic-supply/circuit.json`, SHA256 `3adfe47d2b0e3f5d88edbfe27642e8a8943f9f43ad0a418e738764c608dd79f0`. **359 tracks / 397 .45/.30 mm full-stack vias / 605 unresolved port findings**. All 157 selected nets / 853 ports pass; all 344 GND, 72 CTRL_3V3, seven CTRL_SYS_5V and 18 HAPTIC_3V3 pads connect. Native hard geometry checks and both drill gates pass; six style warnings, 158 isolated pours, one missing courtyard and retained unrouted preflight remain.

Adds only 17 haptic supply tracks, one C642 ground-return track and 13 vias. Every previous track/via, device/pad, source pin/net and CAD record stays exact. Existing REG bypass, MCU/core/clock and enable/control routes stay unchanged. The first supply trial isolated C642 ground and was rejected; an explicit external ground stitch repairs it. Conditional 150/200 mA haptic DC screens give 6.46/11.99 mV worst drop; actuator current and thermal/transient operation remain unqualified.

CAD: **292 actual carrier meshes** load, with exact J30 and U62 DYD still missing after fresh successful library queries. Separately, five additional public supplier OBJ files are bundled and all **17 actual meshes** in the unchanged auxiliary-startup study now load (eight distinct geometries). This resolves its old 403 availability failure but does not integrate or qualify startup. There are now 42 bundled supplier OBJ files plus the separate Bourns model. Panel geometry remains retained; full mechanical/folded-ribbon/STEP fit remains unqualified.

See [evidence/HAPTIC-SUPPLY-AND-STARTUP-CAD.md](evidence/HAPTIC-SUPPLY-AND-STARTUP-CAD.md) and `scripts/verify_haptic_supply.sh`. Next: integrate and qualify protected battery/PD input, autonomous AON and **SYS5V source/boost**, which is still only an imported/separate review, not a carrier source. U110 is 500 mA continuous and does not clamp at 500 mA; actual haptic actuators/connectors are absent, so its combined budget is not qualified. Default enables/pull-downs and unqualified upstream circuits remain unchanged. Continue other routing and exact CM4/RK3566/display/fabrication/mechanical acceptance. **Not order-ready.** Canonical source/build and registry remain verified 1.0.17. No registry/site publication, order, payment or merge.

---

# Thermal regulator and input routing candidate — goal ACTIVE

Current development source: `studies/controller-5v.tsx`; output: `dist/controller-5v/circuit.json`, SHA256 `1c0a047ebacd4a736ebd363128d78c7c7c6440aa99b43ef5c529410bc09fc717`. **341 traces / 384 .45/.30 mm full-stack vias / 641 unresolved port findings**. All 156 selected nets / 835 ports pass; all 72 CTRL_3V3, seven CTRL_SYS_5V and 344 GND pads connect. Independent native geometry and both supplemental drill gates pass; five style warnings, 154 isolated pours, one missing courtyard and the retained unrouted preflight error remain.

U62 changes from DBV TLV75533PDBVR to thermal-pad DYD TLV75533PDYDR (JLC C28642215), with checked TI DYD0005A lands, explicit exposed-pad ground and four external thermal stitches. Six supply tracks and a separate ground-return track complete the regulator input cluster. All earlier copper stays exact except U62 OUT's ~17.6 µm anchor correction. The first isolated-ground trial and a direct return that crossed BOOTSEL were rejected; BOOTSEL is unchanged in this candidate. Core DC screen remains 12.46/17.78 mV at 100 mA.

Actual supplier meshes loaded: **292**, zero failed loads. Exact J30 remains missing; the new U62 DYD supplier entry has no 3D model, so its bounding box is explicitly excluded. The older completed DBV candidate still has 293 true meshes. Supplier LCD and Bourns geometry and reset-safe 37-file OBJ bundle remain intact. No remote viewer, folded ribbons, bezel/touch, bottom cavity or complete mechanical fit acceptance.

See [evidence/CONTROLLER-THERMAL-AND-INPUT.md](evidence/CONTROLLER-THERMAL-AND-INPUT.md), `scripts/verify_controller_thermal_input.sh`, and both bounded-verification JSONs. The calculated 238 mA allocation / proposed 250 mA envelope is not a guaranteed current maximum. Qualify shared TPS2051B controller/haptic load, startup, capacitor bias and local bypass/return loops next, then remaining routing, exact CM4/RK3566 compatibility and mechanical/display checks. **Not order-ready.** Canonical source/build and registry remain verified 1.0.17. No new registry/site publication, order, payment or merge.

---

# Controller supply routing completed — goal ACTIVE

Current development source: `studies/ctrl-3v3-final-escape.tsx`; output: `dist/ctrl-3v3-final-escape/circuit.json`, SHA256 `9a4724af43489283c022aafa3fea280a342ec087e950a35073fabdd88b1967af`. **330 traces / 373 .45/.30 mm full-stack vias / 655 unresolved port findings**. All 72 CTRL_3V3 pads now connect to U62 output; all 343 GND pads stay connected. All 155 selected nets / 827 ports, independent geometry checks and both supplemental drill gates pass.

The MCU and clock geometry are unchanged. C602 moves to the bottom at its existing position/rotation; two short core sections use .15 mm copper, one core via shifts .3/.15 mm, and a local capture-button segment changes layers. Every other conductor, part/pad and all source pin/net relationships remain exact. Width-aware core DC drop is 12.46/17.78 mV at 100 mA, within the allocated 22 mV routing screen. Actual supplier CAD loads stay at 293, with C602's bottom transform verified vertexwise; 37 distinct verified supplier OBJ files are now bundled in the repo for reset-safe CAD loading; exact J30 and folded/full mechanical fit remain open. **Not order-ready.**

See [evidence/COMPLETED-CONTROLLER-SUPPLY.md](evidence/COMPLETED-CONTROLLER-SUPPLY.md) and `scripts/verify_final_controller_power.sh`. Rejected MCU/fanout moves are not in this candidate. Continue with load/thermal/startup and bypass qualification, remaining carrier routing, exact CM4/RK3566 electrical compatibility and display/mechanical checks. Canonical source/build and registry remain verified 1.0.17. No new registry/site publication, order, payment or merge.

---

# Controller supply repair — goal ACTIVE

Current development source: `studies/ctrl-3v3-repair.tsx`; output: `dist/ctrl-3v3-repair/circuit.json`, SHA256 `d896160d22ef0e38329ed1503da8350d251c58efb5864852905da55601c48162`. **328 traces / 371 .45/.30 mm full-stack vias / 661 unresolved port findings**. Six supply pads are repaired; 70/72 physical CTRL_3V3 pads now share U62's output component. **U60 pin22 and C602 pin1 remain disconnected.**

Two capacitors move by .5 mm and (.2,-.2) mm; their real CAD meshes are verified vertexwise. Three explicitly bounded signal paths change to clear power/ground corridors. Every other conductor, part, pad and source pin/net stays exact. All 154 prior selected nets / 755 ports and all 343 GND pads pass. Supplemental inner-wire and plane drill gates pass. All 293 available actual meshes load; exact J30 and folded display/touch fit remain missing/unqualified. **The carrier is not order-ready.**

See [evidence/CTRL-3V3-REPAIR.md](evidence/CTRL-3V3-REPAIR.md), the rejected core/cap placement probe and `scripts/verify_ctrl_3v3_repair.sh`. Rejected C602/C608 moves are not in the candidate. Continue from the two disconnected supply pads, local bypass/core/clock constraints and regulator qualification, then the remaining carrier/module/mechanical checks. Canonical source/build and registry remain verified 1.0.17. No new registry/site publication, order, payment or merge.

---

# Partial controller 3.3 V candidate — goal ACTIVE

Current development source: `studies/ctrl-3v3-local.tsx`; output: `dist/ctrl-3v3-local/circuit.json`, SHA256 `5db054a71e9c48f2a8580431c330cac02c44b1cbdc73fdbf1a4fd1a32604de61`. **322 traces / 364 .45/.30 mm full-stack vias / 673 unresolved port findings**. Adds 63 power routes and 53 vias, preserves every earlier track/via/pad/part/pin net and CAD record. All 154 prior selected nets / 755 ports and all 343 GND pads pass. Supplemental inner-wire and new-plane drill gates pass.

The 3.3 V rail is partial: 64/72 physical pads are in the U62 output component; eight remain disconnected. The native fanout attempt failed and is retained as rejected evidence; a local planner uses the supported custom-router API without altering duplicated logical source records. Regulator DBV-package thermal/load qualification, bypass loops, whole-plane PDN and RF checks remain open. CAD stays at 293 verified actual meshes; exact J30 and folded panel/touch fit remain missing/unqualified. **Not order-ready.**

See [evidence/CTRL-3V3-CANDIDATE.md](evidence/CTRL-3V3-CANDIDATE.md) for source, evidence, rejected attempts, actual copper image and reproduction. Canonical source/build and registry remain verified 1.0.17. No new registry/site publication, order, payment or merge.

---

# Checked MCU core power candidate — goal ACTIVE

Current development source: `studies/mcu-core-power.tsx`; output: `dist/mcu-core-power/circuit.json`. **259 traces / 311 .45/.30 mm full-stack vias / 779 unresolved port findings**. All 154 selected nets / 755 ports, 343 physical GND pads and the 0.20 mm drill-to-inner-wire gate pass. Exactly five 0.25 mm power tracks and three vias complete the RP2040 1.1 V core net; all earlier copper, parts, pin nets and CAD records stay exact.

Routing-only DC scenarios give 12.15 mV and 17.17 mV drop at 100 mA to DVDD23, within the explicitly allocated 22 mV screen budget. These are calculations, not measured power qualification. Upstream 3.3 V, startup and thermal/transient behavior remain unfinished. The existing 293 actual CAD mesh proofs are inherited through exact unchanged records; J30 CAD and folded panel/touch fit remain open. **The carrier is not order-ready.**

See [evidence/MCU-CORE-POWER-CANDIDATE.md](evidence/MCU-CORE-POWER-CANDIDATE.md) for source, reports, actual copper image, rejected ground-isolation diagnostic, assumptions and reproduction. Canonical source/build and registry remain verified 1.0.17; no new registry/site publication or ordering is part of this development checkpoint.

---

# Checked clock-cluster candidate — goal ACTIVE

Current development source: `studies/oscillator-cluster-rework.tsx`, output: `dist/oscillator-cluster-rework/circuit.json`. **254 traces / 308 .45/.30 mm full-stack vias / 791 unresolved port findings**, 153 selected nets / 749 ports pass, and all 343 GND pads remain connected. Independent DRC and the separate 0.20 mm drill-to-inner-wire gate pass.

Both missing clock output nets are routed; XIN copper falls from 12.21 to 7.62 mm. Ten pads move with four parts; the affected local reset and PLUS/MINUS escapes are explicitly checked, and all other copper remains exact. All 293 available actual CAD meshes load, with the four moved meshes verified by rigid transforms. J30 CAD, oscillator operation and power/mechanical qualification remain open. **The carrier is not order-ready.**

See [evidence/CLOCK-CLUSTER-CANDIDATE.md](evidence/CLOCK-CLUSTER-CANDIDATE.md) for scope, checks, routing image, failed diagnostics and reproduction. Canonical source/build and the registry remain at verified 1.0.17; these are durable development studies in the same repository, with no new publication or ordering.

---

# Development continuation after 1.0.17 — goal ACTIVE

Checked source: `studies/manufacturer-cad-repair.tsx`; final output: `dist/manufacturer-cad-repair/circuit.json`. **251 traces / 304 .45/.30 mm full-stack vias / 801 unresolved port findings**, all 343 GND pads connected, 151 selected nets / 744 ports pass. Three bounded inherited-via adjustments remove five sub-0.20 mm drill-to-inner-wire findings. J120 relocation permits both stick-click escapes while preserving prior copper, pin nets and all real parts except the explicit rigid header translation.

Actual CAD loads: **293**, zero failures. The exact Bourns L15 manufacturer model is added; only J30 remains missing. Actual J120/J121 transforms are checked. Folded cable fit, full touch assembly and hardware readiness remain unqualified. Source, rejected diagnostics, hash-bound reports and reproduction steps: [evidence/CONTINUATION-CANDIDATE.md](evidence/CONTINUATION-CANDIDATE.md).

Canonical `index.tsx`, published `dist/index`, registry version and publication receipt remain at verified 1.0.17. This is a checked development candidate saved in the existing repository, not a new registry release. No orders, payments, merges or progress-site changes were made.

---

# tscircuit Switch — engineering handoff

Updated 2026-12-05. Goal ACTIVE. **The board is not order-ready.**

## Successor checkpoint — 1.0.17

The fresh task restored the verified 1.0.14 source and reconstructed eight nets. Current source/build: **249 traces, 297 .45/.30 mm full-stack vias, 149 selected nets / 740 ports, 807 unresolved port findings plus one preflight error**. All 343 GND pads, 233 prior traces, 259 prior vias and 1,369 pads are preserved. Native output and evidence under `dist/index` are the current source of truth.

Accepted additions: AON_FAULT_N, CTRL_RUN, HAPTIC_DRIVER_ENABLE, USB_PORT5_OVERCURRENT_N, USB_PORT5_POWER_EN and the three HDMI controls. Left-stick click remains rejected for ground continuity. The lost 804-finding layout was not recovered. `WORK-STATE.md` now describes this task and supersedes the historical workspace status below.

Actual CAD loading now verifies 292 placed meshes from 71 supplier assets, not merely references. J30 and L15 remain missing. Private offline carrier and real flat-tail supplier-panel GLBs were generated; no raw new supplier meshes or credentials are published. CDN download/CORS failures and fit limits are documented in `evidence/cad-recovery`.

The original fabrication gates stay intact. A supplemental current-supplier audit flags five preserved baseline drill-to-inner-wire gaps below 0.20 mm; a newly added via was refined by 0.01 mm to meet that requirement. No manufacturing readiness is claimed.

Run the pinned source/build workflow and `scripts/verify_current_checkpoint.sh`. See `WORK-STATE.md` for commands, CAD recovery and next routing/power work. The earlier handoff below is retained as history of the reset, missing files and prior decisions.

## Start here

This repository is the durable source of truth. The cloud workspace reset removed the newer unpushed engineering checkout. The surviving GitHub checkpoint is version 1.0.14 at commit 64ba4b29bec9c050758c557ec470c0d049c06e35. It was cloned and its canonical Circuit JSON hash verified again during recovery.

**Do not confuse recorded results from the lost checkout with recoverable source or validated files in this checkout.** This handoff preserves those results so work can be resumed without silently reverting the engineering context. No newer route geometry has been reconstructed or promoted by this recovery commit.

Public project: https://tscircuit.com/abse/tscircuit-switch
Repository: https://github.com/Abse2001/tscircuit-switch
Surviving snapshot: https://raw.githubusercontent.com/Abse2001/tscircuit-switch/main/dist/pcb-review-1.0.14.png

## User requirements and authorization

- Four-layer Linux handheld carrier for official Raspberry Pi CM4 and the exact abse RK3566 LPDDR4 module (not RK3356).
- Switch-style handheld dimensions and controls; top-facing USB-C, HDMI, SSD and SD support, WiFi/Bluetooth, improved stereo sound.
- BuyDisplay ER-TFT070-6, 7-inch 1024×600 RGB display with capacitive touch. Use actual supplier mechanical model and verify cable reach and connector mating.
- Bottom rechargeable LiPo, 10 Ah or greater target, bottom-edge two-pin JST and cable notch; CPU-accessible battery temperature/percentage. Runtime target 6–8 hours remains unproven.
- Source affordable stocked assembly parts from JLCPCB and use real supplier footprints/models. Speakers can be DigiKey sourced.
- Official CM4 reserved pins remain empty. Both modules must be checked electrically and mechanically; dual compatibility is not yet qualified.
- Default autorouter and routing phases; pcbpath/manual traces if needed. User also suggested fanout solver and copper pours, using the dual-RP2350 reference.
- Economy full-stack vias: 0.45 mm pad, 0.30 mm drill. No blind/buried vias. Preserve the original clearance/manufacturing gates.
- Focus on substantial routing batches; avoid pushing every small change. Explicit latest request authorizes this GitHub backup and handoff.
- No orders, purchases or merges. Do not resume paused CPU/RAM or MT8395 work. Do not start subagents without authorization.

## Recoverable and reverified state: 1.0.14

Canonical artifact: dist/index/circuit.json.
SHA256: 987774e0af4d30655024db065cf71d7ab5f957847c8574e50bd2619ce0b29b5b

- 233 traces, 259 economy full-stack vias, 55 saved phases.
- 141 selected nets / 716 ports.
- 855 unconnected-port findings plus one autorouting preflight error.
- Prior saved checks report all 343 ground pads physically joined, no selected-port connectivity failures, and no independent clearance/placement failures. Those physical checks were not rerun during this recovery.
- The recovered JSON contains 117 copper-pour fragments; source declares three ground pours (top, inner1, bottom). Fragment count is not the number of declared pours.
- 294 placed electrical parts, 1,369 conductive pads. Exact J30/L15 supplier CAD is still missing.
- Inner1 carries signals, so its ground pour is not a continuous reference plane.
- See dist/index acceptance and preservation reports, README.md, WORK-STATE.md and evidence/ for the surviving detailed evidence.

Existing public WORK-STATE.md includes stale local paths and pre-publication wording. Its detailed 1.0.14 engineering notes remain useful, but this handoff supersedes its workspace/publication status.

## Recorded newer progress — files missing after reset

The following was preserved in conversation context, not recovered from disk. Do not claim these outputs are available in GitHub or ready for manufacture.

### Local 1.0.15

Reported validated canonical SHA256:
c8906547c38d3a06addde0973d94d15bacb9826c37e0abf258a92fa2b572c5c2

247 traces, 298 vias, 147 selected nets / 736 ports; 816 unconnected-port findings + one preflight error. Reported all 343 ground pads connected and zero independent clearance/placement failures, preserving all 1.0.14 copper and pads.

Added nets:
AON_FAULT_N, CTRL_BTN_LEFT_STICK_CLICK_N, CTRL_RUN, HAPTIC_DRIVER_ENABLE, USB_PORT5_OVERCURRENT_N, USB_PORT5_POWER_EN.

Added 14 traces and 39 vias, including ground stitches:
VG14 (10.6,-18.1), VG15 (-1.5,-23.8201), VG16 (65.325,22.455), all 0.45/0.30 mm full-stack.

Lost files included:
circuits/control-completion-routing.tsx,
evidence/control-completion/final-routing-plan.json,
dist/control-completion-final/preservation-verification.json,
and frozen studies/baselines/1.0.15.
Typecheck, native build, registry preparation, roundtrip/geometry and preservation checks reportedly passed.

### HDMI control candidate / local 1.0.16 integration

Reported independently accepted isolated candidate SHA256:
e98094498fd5f9cc50751087cfc7ff242baded0c3e84956a9dfdd24640c8d5fa

250 traces, 304 vias, 150 selected nets / 742 ports; 804 unconnected-port findings + one preflight error. Reported all 343 ground pads connected, no independent clearance/placement failures and preservation of all 1.0.15 copper.

Added HDMI_DDC_SCL, HDMI_DDC_SDA and HDMI_HPD: three traces, six vias.

Main-source promotion created circuits/hdmi-control-routing.tsx, added it to index.tsx and changed the local package version to 1.0.16. A sequential canonical build/check command was launched. Its final logs and main artifact did not survive the reset. **Canonical 1.0.16 integration completion is unverified.** Do not recreate its claimed success merely from the isolated candidate's recorded metrics.

Lost scripts/reports included scripts/route_hdmi_controls.tsx, scripts/verify_hdmi_controls.py, studies/hdmi-controls.tsx, evidence/hdmi/control-routing-plan.json, control-pin-review.json, control-saved-paths.json and dist/hdmi-controls/.

### Deferred and rejected escape experiments

Five deferred nets:
USB_PORT6_POWER_EN, USB_PORT6_OVERCURRENT_N, USB_PORT7_POWER_EN, USB_PORT7_OVERCURRENT_N, CTRL_BTN_RIGHT_STICK_CLICK_N.

Default attempts and bounded local A* experiments did not produce an accepted improvement for these five nets.
- Right-stick signal escaped, but isolated U60 pin19 GND. No legal reconnect was found while preserving all accepted copper.
- Removing CTRL_BTN_MINUS_N or CTRL_BTN_ZL_N diagnostically opened a corridor; neither removed net was restored in an accepted layout.
- Hub escape tests temporarily replaced one HUB_STRAP_40 branch (U10 pin40 to R123 pin1), opening three USB control routes. Restoring the strap caused conflicts; ground connectivity also regressed.
- Some U21 tails conflicted with new ground via VG16. Diagnostic prefix repairs did not yield an accepted complete candidate.
- HUB_STRAP_41 also appeared as a blocker. Removing blockers is diagnostic evidence, not an accepted board.
- Do not promote these experiments or weaken clearances. Their scripts/layouts are missing after reset.

## Interface decisions worth preserving

Exact module reference: abse/rk3566-lpddr4-module@0.1.26.
Expected Circuit JSON SHA256:
6f8fee300fea33b9c559b555e1edd67e28abf0248dfb34e9e97abe47419008f0
Use scripts/fetch_module_reference.py to restore with hash verification.

HDMI mapping:
- Official CM4 pin153 = carrier J2.53 = module HDMI_HPD_PORT = J80.19.
- CM4 pin199 = J2.99 = HDMI_SDA_PORT = J80.16.
- CM4 pin200 = J2.100 = HDMI_SCL_PORT = J80.15.
Official CM4 HPD/DDC are documented as 5 V tolerant. Rockchip's dedicated HDMI PHY HPDIN supports the 5 V signal, whereas its DDC SoC pins require translation. Module R31 is 1 kΩ series and R44 is 100 kΩ pull-down (not a divider). Q1 is the module DDC MOSFET translator with pull-ups to 5 V.
Remaining: exact translator pin/rail sequencing and powered-off behavior, HPD debounce/ESD, HDMI 5 V limiting, TMDS impedance/skew and mechanical mating. Full HDMI compatibility remains unqualified.

SD works through the native interface for CM4 Lite; eMMC-equipped CM4 does not expose that SD interface. Exact RK SD pin mapping was checked. PCIe reset and CLKREQ were wired; reference clock/data/SSD supply remain unqualified.
Cross-vendor module connectors still need physical mating/stack-height verification.

## Major remaining electrical and mechanical work

USB-C input protection/FETs, discharge, current limiting and PD policy; AON cold start and charger sequencing; main supplies; USB data and high-speed interfaces; display bridge/bias/backlight/touch; WiFi/Bluetooth; actual battery/protection/temperature telemetry; full schematic, firmware, thermal/EMI, enclosure and folded-FPC fit.

BQ25798 startup dependency: CE disabled and ILIM_HIZ low can deadlock an empty-battery system if the MCU is powered only from SYS. Isolated AON/startup studies are not an installed qualified solution.
STUSB4500 POWER_OK2/3 can stay asserted after detach and must not alone qualify live charging power.
A TPS259470ARPWR C3662799 eFuse import/review was reported but not installed; those newer files are missing.
Exact J30 C841645 and L15 C2041716 CAD missing; alternate models are not automatically drop-in.

## Resume procedure

1. Preserve this recovered checkout and the public baseline. Search any separately restored workspace/backup for the lost files before reconstructing. The original missing path was /workspace/scratch/5964a7c816b6/tscircuit-switch-audio-next.
2. If the newer canonical JSON or source is recovered, verify hashes above and independently replay it. Never infer route geometry from counts.
3. Otherwise restart engineering from the verified 1.0.14 source. Rebuild the six control nets and three HDMI nets in separate candidates, retaining previous copper/pad identities and all 343 physical ground connections.
4. Review actual dual-RP2350 reference source, then test fanout support in the pinned core version. This review started but was interrupted; no fanout change was accepted. Existing ground pours already help the board; additions must be validated against islands and actual ground connectivity.
5. npm ci; NODE_OPTIONS=--max-old-space-size=4096 npm run check; npm run build; npm run verify. Routing scripts and saved acceptance plans are under scripts/ and evidence/.
6. For each candidate run independent clearance/placement checks, selected-net connectivity, economy-via validation, strict previous-copper/pad preservation, and physical ground-island analysis (requires Shapely). Original rules stay unchanged.
7. Avoid repeatedly rebuilding/publishing historical studies. Save canonical outputs, source, validation and handoff together after substantial work.
8. SHA256-MANIFEST.json belongs to the release it describes. Refresh it only for a new reviewed publication; do not claim it covers this handoff automatically.

No hardware order or manufacturing release is authorized by this handoff.
