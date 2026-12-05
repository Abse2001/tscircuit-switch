# Local AON supply trees and joint ground escape

Verified editable source: `studies/aon-local-supplies.tsx`. Native: `dist/aon-local-supplies/circuit.json`, SHA256 **5ac86f0aaf0bb6359606f9d15ecfeac743eb0eac6d4b883ab9d1d13662540aec**. **539 tracks / 546 full-stack 0.45 mm pad, 0.30 mm drill vias / 298 unresolved findings**, compared with parent 4b0770b at 516 / 530 / 334.

Nineteen new AON paths form two independent local trees: **15 MCU-region pads** and **6 PD-region pads**. Five direct MCU bypass-to-pin paths and the PD input-capacitor path stay on top. Supply interconnects use 0.20/0.25/0.30 mm widths; six connections use two vias each. Four additional 0.25 mm GND stitches use one via each. Total addition is 23 tracks / 16 vias. No old track/via, component, pad, value, placement, pin-net assignment, CAD record or rule changed. No source, global AON trunk, control signal, enable policy or firmware was installed.

## Supply pins and capacitors

The [ST STM32L072 datasheet](https://www.st.com/resource/en/datasheet/stm32l072cb.pdf), DS10689 Rev5, is hash-receipted in `mcu-primary-source.json`. Figure8, page41, was visually checked for the actual LQFP48 package: **1/24/48 VDD, 9 VDDA, 36 VDD_USB; 8/23/35/47 ground**. Pin1 is VDD, not a separate battery-backup input. The existing source pin assignments match these supply pins and remain unchanged.

Figure14, page61, specifies nominal VDD decoupling of one 100 nF per supply and a shared 10 µF, with 100 nF plus 1 µF for the analog supply. Existing C930/C931/C933 serve the three VDD pins, C935/C936 serve VDDA, C932 serves VDD_USB and C934 is shared 10 µF. The three AON pull-ups R931/R933/R934 join this local tree. The PD tree joins U90.22 VSYS, C1901 and four existing pull-ups R1900–R1903. USB operation still requires the USB supply's specified voltage; a nominal 3.3 V label is not tolerance/sequence acceptance.

These are nominal population and physical-connectivity checks. Effective capacitance, bulk-capacitor distance, analog noise/return layout, USB power sequencing, AON load profile and the actual regulator remain unqualified. A nominal 10 µF part is not a guarantee of 10 µF effective capacitance under bias/temperature/tolerance. The earlier isolated AON study's 20 mA assumption is not a complete carrier load budget. Existing PD startup and I2C constraints in `evidence/usb-pd/controller-review.json` remain open, including valid battery-only AON power and bus timing.

## Rejected initial candidate and joint repair

Initial native 535-track/542-via output, SHA256 **a62c56631739f4f9a750e68af5efdca3bd79a20f4d0f31fe2037e5f9774702ee**, had 898 findings and only 335/346 GND pads on the main tree. It was rejected and frozen as `before-restoration.circuit.json.gz`.

Four regions were stranded: seven pads (C613.2, C614.2, C932.2, R2521.2, U97.35, Y60.2/Y60.4), two pads (U90.10/U90.25), and U97.8 and U97.23 separately. Three direct ground-stitch searches succeeded. U97.23 remained blocked even with wider bounds and narrower trial widths at the same clearance rules. No partial ground plan was promoted.

The joint search reserves the ground escape before replanning **only two new candidate paths**: C931→C935 and R933→C931 (indices6/12 in `initial-paths.json`). All 4b0770b copper stays immutable. The joint result retains all nineteen supply paths and fits four **0.25 mm** ground stitches; no narrower ground trial is used in the accepted output. Final physical checks connect all 346 GND pads. `joint-search.json`, the original plan, partial-search evidence and frozen native feedback preserve this distinction.

## Verification and limits

Native and TypeScript checks pass. Independent routing/placement has zero hard errors, with **45 trace-style / 289 isolated-pour / 1 missing-courtyard warnings**, 298 port findings and full-board unrouted preflight still open. All 184 previously selected nets / 975 pads pass, and every prior physical rail partition is exact, including the seven SYS_5V local trees. All 21 AON pads belong to the intended 15/6 trees; every new endpoint pair is connected.

Minimum checked drill-to-foreign-inner-wire clearance is 0.200 mm and drill-to-inner-pour is 0.272953509 mm. Controller USB reference coverage does not worsen, and audio-clock reference coverage remains exact. All 295 actual carrier supplier meshes load; exact J30/U62 remain missing. Display connector and dual-module control checks pass without making a module compatibility or mechanical-fit claim. The actual top/bottom MCU/PD copper plot was inspected.

The wire-only conditional screen has a maximum branch length of 12.369 mm and maximum thin/hot resistance of 0.05033 Ω. It excludes vias, source/return/contact impedance, capacitor impedance, transients and thermal effects. Its per-amp normalization is not an AON load allocation or current rating.

Run the full gate with:

```sh
SWITCH_PYTHON=/workspace/switch-python/bin/python bash scripts/verify_aon_local_supplies.sh
```

Stages passed separately; no redundant full-wrapper run is claimed. Optional planning replay is `plan_aon_local_supplies.py`, then `plan_aon_local_ground.py` (reports a partial plan), then `complete_aon_joint_ground.py`. The final native source accepts only the complete nineteen-path/four-stitch plan. No new source CAD is introduced, and the canonical registry/site remain unchanged.

**Not order-ready.** The two local AON trees and seven SYS_5V trees still need qualified sources/trunks. Continue protected power/startup/fault/load qualification, both-module electrical/mechanical/boot qualification, high-speed routing, real panel bridge/ribbons/enclosure and fabrication closure. No order, payment or merge.
