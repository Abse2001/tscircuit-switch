# Controller regulator and 5 V input development candidate

This is a local engineering candidate; the order-ready goal remains active. Canonical source/build and registry remain verified 1.0.17. No new registry/site publication, order, payment or merge.

The completed 330-track controller supply remains reproducible at `studies/ctrl-3v3-final-escape.tsx`. This candidate adds the thermally enhanced U62 package and the regulator input supply cluster through `studies/controller-thermal-ldo.tsx` and `studies/controller-5v.tsx`. **341 traces / 384 .45/.30 mm full-stack vias / 641 unresolved port findings**. All 156 selected nets / 835 ports pass, all 72 CTRL_3V3, seven CTRL_SYS_5V and 344 GND pads are physically connected; no new hard DRC errors. Five style warnings, 154 isolated-pour warnings, one missing-courtyard warning and the retained unrouted preflight error remain. Final output and metrics are recorded in `dist/controller-5v/bounded-verification.json`; do not infer acceptance from successful rendering alone.

## Regulator correction

U62 was TLV75533PDBVR, a DBV SOT-23-5 without a thermal pad. TI's 60.3 °C/W headline belongs to the DYD package on its evaluation board, not DBV. TI gives JEDEC reference values of 231.1 °C/W for DBV and 92.5 °C/W for DYD. At the deliberately assumed 5.25 V input, low-tolerance output, 200 mA and 50 °C ambient, those reference values imply about 142.5 °C and 87.0 °C respectively. These calculations do not predict this enclosure's temperature and do not qualify the regulator.

The candidate uses **TLV75533PDYDR**, listed as JLCPCB **C28642215**. Pins 1–5 retain IN/GND/EN/NC/OUT. The exposed pad is an additional ground contact. The JLC import is retained in `imports/TLV75533PDYDR.tsx`; its rectangular exposed-pad land does not reproduce TI's example. The carrier uses the checked, oriented TI **DYD0005A drawing 4228946/C, June 2026**, in `circuits/controller-thermal-ldo.tsx`: five .865 × .6 mm contact lands and a beveled .934 × 1.7 mm exposed-pad land. Alternate supplier land patterns are not automatically invalid; this candidate explicitly follows TI's example.

Four .8 mm top-copper heat-spreading paths connect the exposed ground land to external full-stack .45/.30 mm vias. The vias are outside the solder land, with a .1 mm planner reservation around ground lands. This is not a verified solder-mask/paste/assembly process. No via-in-pad fabrication is assumed. The old 3.3 V output feed moves only its first anchor by about 17.6 µm to match the new contact position; all other pre-existing wire/barrel geometry is preserved.

## Load and thermal screen

`scripts/analyze_controller_load_thermal.py` derives all 72 supply ports and 30 pull-up resistors from circuit JSON. There are 21 × 47 kΩ, 5 × 10 kΩ and 4 × 4.7 kΩ. An all-low pull-up screen at the high output tolerance and assumed 1% low resistance totals 6.083 mA. Device allocations total 238.083 mA; a proposed 250 mA design envelope and 300 mA stress case are engineering assumptions, **not a guaranteed all-corner load bound**. RP2040's permitted GPIO source current is not its total internal I/O supply current. The IMU and dynamic MCU/USB/logic allowances still need firmware-state limits and measurements. U67/U68/U69 B-side currents belong to HAPTIC_3V3 separately.

Full assumptions, source URLs, reference thermal results and unresolved requirements are in `evidence/controller/thermal-ldo/load-thermal-screen.json`. TI's EVM and JEDEC values describe their reference boards. Actual heat spreading, local display/battery/enclosure ambient, capacitor DC bias/tolerance, dropout margin and startup are unqualified.

## Input cluster and rejected trials

The 5 V candidate connects all seven CTRL_SYS_5V pads: U110 OUT, C1101, U62 IN/EN, C615, U66 IN and C630. Six new supply paths use .5 mm copper except the .4 mm long haptic branch. The U66 bypass connection currently changes layers through two vias; a tighter local bypass/return loop remains a qualification task. The shared TPS2051B switch's nominal 500 mA rating is not a verified controller-plus-haptic budget. Its current-limit tolerance, motor transients, input droop and startup dependency remain open. Previously disabled upstream circuits remain disabled.

The first supply trial isolated U62 pin2 from its ground pour. A direct connection to the exposed ground land then contacted the existing BOOTSEL trace and was rejected. The retained candidate reserves an external ground via, bends only the new EN feed around it and returns U62 pin2 to the inner ground plane explicitly. Existing BOOTSEL and every previously accepted track/via remain unchanged. The final supply stage adds six supply tracks, one ground-return track and seven vias; the thermal stage adds four ground tracks and four vias. Together these add 11 tracks and 11 vias to the completed controller-supply baseline, with only its U62 OUT anchor re-positioned. The route-only DC screen gives about 8.30/8.15 mV drop to controller/haptic inputs at assumed 250/150 mA, and 14.47/15.67 mV with thinner copper at assumed 300/200 mA. These allocations do not qualify the shared switch, motor load, capacitors or startup. Supplemental inner-wire and inner-pour drill gates are required; a single successful plot is insufficient.

## CAD and mechanical status

All **292 available actual component meshes** load from the reset-safe repository bundle, with no failed mesh loads. Exact **J30** geometry remains missing. The new **U62 DYD** supplier entry has no 3D model: its native bounding box is explicitly a placeholder and is not counted as a real mesh. The earlier DBV design still has its 293 verified real meshes; reusing that model for DYD would hide a package change.

The true BuyDisplay ER-TFT070-6 manufacturer geometry and Bourns SRN3015 inductor mesh remain retained and unchanged. Folded LCD/touch ribbon reach, STEP round-trip, bezel/view/touch clearance, bottom C602 cavity fit, exact module compatibility, and full mechanical assembly are still unqualified. No claim of a repaired remote CAD viewer is made.

## Reproduction and next work

Run `SWITCH_PYTHON=/workspace/switch-python/bin/python bash scripts/verify_controller_thermal_input.sh`. Node modules and the Python geometric dependencies must be installed. Supplier import is optional and not needed to rebuild; if refreshing the public library through this environment's proxy, use `NODE_USE_ENV_PROXY=1 node scripts/import_controller_thermal_ldo.mjs`. Raw supplier responses stay outside the repo; only design geometry/source and bounded receipts are retained.

Continue with the actual shared power-switch/controller/haptic budget, startup path and local bypass loops, then remaining route clusters and CM4/RK3566 electrical compatibility. These checks are necessary before enabling unqualified circuits. Display bridge/panel bias/backlight, battery and charging protections, fabrication stack/clearance checks, complete mechanical fit and hardware acceptance remain separate ordering blockers.

Sources: [TI TLV755P datasheet and DYD land drawing](https://www.ti.com/lit/ds/symlink/tlv755p.pdf), [JLCPCB exact DYD part listing](https://jlcpcb.com/partdetail/TexasInstruments-TLV75533PDYDR/C28642215), [official RP2040 datasheet](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf).
