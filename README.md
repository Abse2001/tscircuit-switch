# tscircuit Switch

Four-layer Linux handheld carrier for the official Raspberry Pi CM4 and the abse RK3566 module. **Partially routed engineering draft; compatibility and manufacturing are not yet qualified.**

[GitHub repository](https://github.com/Abse2001/tscircuit-switch) · [Public tscircuit project](https://tscircuit.com/abse/tscircuit-switch) · [Older progress site (historical snapshot)](https://abse-handheld-progress.absesoftwaredev.chatgpt.site/#project-checkpoint)

[View the current PNG snapshot](https://raw.githubusercontent.com/Abse2001/tscircuit-switch/main/dist/pcb-review-1.0.17.png) — no interactive viewer required.

## Current state (2026-12-09)

The carrier is routed and written out as one tscircuit project in [`board/`](board/README.md): 352 parts, 755 tracks, 922 vias, four layers, top-side assembly, a 26-sheet schematic. tscircuit builds it to the same circuit JSON as the routed design (`scripts/check_board_parity.py`). Gerbers, BOM and placement files are in `dist/board/fab`.

**It is not order-ready:** the netlist has no power input path (nothing feeds SYS_5V, MODULE_5V or AON_3V3). The [handoff](HANDOFF.md) lists what blocks an order. The sections below are the project's history.

## Earlier checkpoint (1.0.17)

Version 1.0.17 reconstructs five control nets and three HDMI controls from the byte-verified 1.0.14 backup. The left-stick click route was rejected for ground isolation. This is a new 807-finding layout; the recorded lost 804-finding layout is not claimed recovered. [Current work state](WORK-STATE.md) and [handoff](HANDOFF.md) distinguish recovered files, reconstructed copper and remaining blockers.

The actual exporter loaded 292 placed component meshes with no failures, using privately cached supplier geometry. J30/L15 are still missing. The supplier panel also has a verified flat-tail export; folded installation and touch assembly fit remain open. Public model references remain unchanged because the working supplier download endpoint lacks browser CORS support. [CAD evidence](evidence/cad-recovery/placed-mesh-verification.json) records the actual loads.

## PCB review

![Reconstructed PCB placement](dist/reconstructed.svg)

[Open the exported SVG](https://github.com/Abse2001/tscircuit-switch/blob/main/dist/reconstructed.svg) if the interactive viewer cannot start. The cloud review browser lacks a WebGPU adapter; this is a viewer limitation, not a successful visual hardware check.

Supplier component source: **[JLCEDA/EasyEDA Official Library](https://easyeda.com)** ([JLCEDA](https://lceda.cn/)); see [source notices](SOURCING-NOTICES.md).

## Source provenance

This editable TSX is newly reconstructed, not the missing original source. It combines the preserved 183-component Circuit JSON, the older 406-component schematic and machine-readable geometry from the v31 layout SVG. Those evidence files remain unchanged in `evidence/`.

There are 294 placed electrical components, including 20 restored 47 kΩ button pull-ups imported from JLCPCB C25792. The native build also emits one graphics container. Six SD power components and ten USB-C PD controller support components have been added. The complete schematic has not been regenerated.

## Rebuild and checks

Install the pinned dependencies with `npm ci`, then run from this directory:

```sh
npm run check
npm run build
npm run verify
npm run prepare:registry
python3 scripts/package_review.py
```

`npm run reconstruct` followed by `npm run generate` regenerates the source from the preserved evidence. **Regeneration overwrites `index.tsx`; preserve later edits before using it.**

The saved independent checks preserve:

- 1,196 SMT pad shapes, 10 plated holes and 10 non-plated holes.
- All 1,206 original conductive-pad identities and the four-layer outline; explicit SD and PCIe net changes are recorded below.
- All 200 passive types and values: 115 capacitors, 84 resistors and one inductor.
- All 321 recorded manufacturer/supplier metadata fields.

Sixty-three saved default-router phases and three ground pours form the current partial checkpoint: **249 traces, 297 economy full-stack vias, 149 selected nets / 740 ports, and all 343 ground pads physically joined**. Independent routing and placement checks pass the selected scope, while **807 unconnected-port findings** plus the remaining-connectivity preflight error remain. Two trace-angle warnings, isolated-pour warnings and source/connector metadata warnings remain. Inner1 carries signals, so its GND pour is not an unbroken reference plane. All 233 prior traces, 259 prior vias and 1,369 pads are preserved; the lost newer layout was reconstructed only where accepted. See `dist/index/acceptance.json` and `preservation-verification.json`.

The original 1,206 conductive pads and their land shapes are preserved; C605 and C609 were deliberately translated/rotated to restore ground access while staying near MCU supply pads. Every other original pad center is unchanged. 40 supplier-imported pads were added for the 20 pull-ups, 64 for the display/touch connectors, 16 for the SD power circuit, and 43 for USB-C PD support. Seven previously empty J1 pins are explicitly connected to the verified SD interface. J30 pins 50 and 52 now join the host PCIe reset and clock-request nets; all other original pin/net assignments are preserved. PCIe reference clock, differential data, SSD supply and firmware still need qualification. See `dist/carrier-additions-verification.json` and `dist/index/acceptance.json`.

## USB-C PD checkpoint

The STUSB4500QTR C2678061 is now placed beside the top-edge USB-C connector, with four bypass capacitors and five pull/reset resistors. CC1, CC2 and both internal-regulator bypass nets use validated default-router paths. The new main output exactly matches the independently checked study. All 1,326 previous pad geometries, pin nets and component values, plus all 208 previous traces, are preserved. See [addition checks](dist/index/addition-verification.json).

This does not enable charging yet. Input FETs/protection, discharge, source-current control, AON supply and NVM configuration remain unfinished. The additional open connections are retained in diagnostics; the higher finding count reflects added unfinished circuitry. The previous board and controller fixture are losslessly preserved in `evidence/usb-pd`, and the source baseline is frozen at `studies/baselines/1.0.11`.

The next PD control-routing study also passes after adding one economy ground-stitch via: 224 traces, 254 vias, all 343 ground pads connected, with the previous copper preserved. It is saved separately for the next board version. The seven-component AON supply and six-component startup-limit reference are isolated electrical studies; they are not yet installed. [Recovery and next steps](evidence/usb-pd/next-work.json) links the exact outputs and remaining qualification work.

## Economy fabrication settings

The routing rules follow the actual `gameboy-advance-dual-rp2350@0.3.19` reference: 0.30 mm through-via drills, 0.45 mm via pads, 0.10 mm minimum trace width, 0.12 mm trace-to-pad clearance, 0.15 mm pad-to-pad/via-to-pad clearance, 0.24 mm via-hole spacing and 0.45 mm plated-hole drill spacing. All 297 vias were checked against these dimensions and span all four layers. The router remains `default`, with explicit phases. The supplemental current-supplier drill-to-inner-wire audit flags five inherited measurements below 0.20 mm; these remain fabrication blockers. See `evidence/fanout-review/inner-via-clearance.json`.

Target fabrication is four-layer 1.6 mm FR-4, 1 oz outer / 0.5 oz inner copper and green solder mask. No blind/buried vias, HDI or via-in-pad processing is requested. Lead-free HASL is a cost target pending fine-pitch assembly review; high-speed impedance and stackup are not yet qualified. These are cost-oriented settings, not a price quote or free-board guarantee. [JLCPCB capabilities](https://jlcpcb.com/capabilities/pcb-capabilities) and `evidence/fabrication-profile.json` document the basis.

To reproduce routing, run `npm run route`, `npm run verify:routing` and `python3 scripts/verify_additions.py dist/routing-candidate/circuit.json`. Inspect the candidate before promoting it to the canonical dist output.

## Selected display connectors

The board includes JLCPCB-imported **J120 C19273957**, HC-FPC-0.5-50P-CSH20 (50-pin display), and **J121 C49166976**, HC-FPC-0.5-10P-FHH10 (10-pin capacitive touch). Both use their actual library OBJ/STEP model references and supplier pin tables. J120 signal land width is adjusted to the manufacturer’s 0.35 mm nominal recommendation; the untouched library imports are retained for comparison.

The four new routed nets only join duplicated connector contacts. Video, touch control and display power remain unfinished; the screen is not yet operational. The supplier’s original [display CAD](evidence/display/supplier-cad/ER-TFT070-6.x_t), drawings and user-uploaded EK79001 datasheet are preserved. The original display model has been imported locally as a 34-body, 581-face mesh with no missing faces. The flat supplier pose is available in mechanical/ER-TFT070-6-supplier.obj and circuits/supplier-display-review.tsx; folded cable insertion and capacitive-overlay fit remain unqualified. See [display integration](DISPLAY-INTEGRATION.md) and [connector verification](dist/display-connector-verification.json).

## Module connector audit

The [200-pin comparison](dist/module-interface-pinout.csv) and [audit report](dist/module-interface-audit.json) compare the actual public RK module Circuit JSON from releases 0.1.25 and 0.1.26 with this carrier. Module connector assignments are unchanged across these releases. All 97 assigned carrier pins correspond to assigned module pins; pins 76, 104 and 106 remain unconnected. These checks do not establish signal equivalence, voltage compatibility or usable copper connectivity.

The nominal connector center spacing is 33.92 mm on both boards. The module centers translate by (-40, 0) mm to the carrier centers. Male/female footprint solder-pad rows differ; their pad centers must not be forced to coincide. Manufacturer mating drawings, pin orientation, height and CAD remain necessary.

The [review notes](dist/module-interface-review.md) identify power, recovery and PCIe blockers. Extracted evidence and source SHA-256 hashes are preserved in `evidence/module-interface-extract.json`. Reproduce with:

```sh
python3 scripts/audit_module_interface.py /path/to/module-0.1.25/index.circuit.json /path/to/module-0.1.26/dist/index/circuit.json
```

## Hardware work remaining

- Exact CM4/RK3566 connector mating, pin compatibility, power limits and display/PCIe behavior.
- Single-cell battery charging, protection, thermal design, fuel gauge integration and real runtime.
- Selected ER-TFT070-6 RGB display: video bridge, power, touch operation, flex cables and enclosure fit.
- SSD/SD integration, antenna implementation, control mechanics and firmware.
- Routing, complete schematic regeneration, manufacturer courtyards/CAD and full-layout validation.

The top USB-C, two-pin rechargeable battery connector and bottom cable notch are preserved. Added courtyards are provisional pad envelopes. Some connectors, buttons and the crystal still use generic chip representations with their saved pin mappings.

## Publication

Release 1.0.9 was verified on tscircuit with 509 uploaded files matching SHA-256 and `build_source: local`; no cloud build ran. This release adds eight controller signal nets and the documented C605/C609 adjustment. See `publication-receipts/1.0.9.json` for the verified receipt. GitHub retains the full source and reference PDFs, including files too large for a bounded registry upload. `scripts/publish_prebuilt.py` checks exact source/build hashes, uploads prebuilt dist and verifies downloaded bytes without a cloud-build fallback.

`npm run prepare:registry` creates `dist/index.js` and `dist/index/circuit.json` and verifies them against the editable component and saved native output. See `PUBLISHING.md` for the checkpoint process. No project license has been selected.

## Recovered models

After the cloud workspace reset, the verified 1.0.5 source was restored from GitHub. Reproducible imports now restore 164 JLCPCB model assignments, bringing electrical-model coverage to 276 of 278 components at version 1.0.6. The six new SD components also include their exact supplier library models (282 of 284 electrical components now). J30 (C841645) and L15 (C2041716) have no 3D model in the retrieved supplier library entries; no substitute geometry is claimed for them. Model restoration preserved all original lands and net assignments. The later seven SD pin connections are separately documented and verified. Connector mating and full electrical readiness remain unqualified.

The [official 200-pin CM4 comparison](dist/cm4-official-pin-comparison.csv) now uses the manufacturer PDF and records its hash. Reserved pins remain empty and GPIO_VREF uses the module 3.3 V output. Native microSD support requires a CM4 Lite; eMMC variants do not expose that native SD bus. Pin 75 SD power control is implemented through the TPS2553; firmware sequencing, PCIe coupling/clock architecture, and system power sequencing remain open.


## SD and SSD storage

The native microSD socket is connected to the module SD interface and a JLCPCB-imported TPS2553 current-limited supply. It supports the intended CM4 **Lite** / RK3566 connection; official CM4 eMMC variants do not expose native SD. The SSD connector remains present, with PCIe/power integration still unfinished. Global supply routing and electrical/firmware acceptance are still required; all 343 ground pads now share a checked physical copper network. See [SD pinout and power design](SD-STORAGE.md), [SD verification](dist/index/sd-verification.json), and [recovery notes](WORK-STATE.md).

## Ground continuity

`circuits/ground-network.tsx` defines explicit 0.2 mm-clearance pours on top, inner1 and bottom, plus eleven tented 0.45/0.30 mm through-vias. `dist/index/ground-islands.json` independently checks physical copper intersections using Shapely, including plated connector barrels and via annuli. All 334 ground pads form one component. This establishes continuity only: 84 isolated-pour warnings, return-path design, antenna keep-outs and thermal qualification remain open. To reproduce, install Shapely in a Python environment and run `python scripts/analyze_ground_islands.py dist/index`.

## Controller route verification

Eight controller nets (boot button, QSPI chip select/clock/data and XIN) have saved default-router paths. C605 and C609 retain exact values, nets, land shapes and supplier models; their two documented placement changes avoid isolating ground after fanout. One extra ground via joins the MCU ground island. `dist/index/controller-verification.json` compares against the losslessly preserved 1.0.8 baseline: 1,322 other pads and all 178 prior traces are unchanged. Clock/flash timing and decoupling performance remain unqualified. The display checker now defaults to the current native build, rather than an older routing candidate.

## PCIe compatibility work

[Exact module PCIe review](evidence/pcie/INTEGRATION-REVIEW.md) confirms the RK control-bank supply, CLKREQ pull-up, on-module transmit coupling and host-to-SSD data pin mapping. Clock electrical compatibility, reset/CLKREQ links, SSD power and physical routing remain unfinished. Run `python3 scripts/audit_pcie_interface.py` to reproduce the graph check.

## USB-C control checkpoint 1.0.13 (historical)

Five additional default-router phases connect the PD controller reset, interrupt, attach and I²C lines to the AON MCU. A new 0.30/0.45 mm through-via keeps U90 ground pads connected. Full-board checks preserve every existing pad/net/value and all 214 prior traces and 228 prior vias. The accepted subset is 136 nets/702 ports; 883 unconnected-port findings remain. This does not establish functioning PD power or charging. The prior source and helpers are frozen under `studies/baselines/1.0.12`.

The seven-component AON regulator and six-component charger startup-reference studies are backed up in GitHub. Both are isolated from the carrier; their power, current-limit, stability and startup qualifications are still open. See `evidence/usb-pd/next-work.json`.

## Audio bypass integration 1.0.14

Five PCM2912A supply/bypass nets now have saved routes. Each local bypass connection is 1.93–2.42 mm long, 0.20 mm wide and entirely on the top layer. Two manual shortcuts required rerouting the four branches of AUDIO_DAC_R; a local detour avoids an existing ground via. VG13 joins the affected ground island. The other 220 prior traces, all 1,369 pads and every existing pin/net/value are unchanged. The exact four old DAC-only vias may change; all 250 other prior vias remain.

The full-board checks pass their stated scopes: selected connectivity, independent clearance/placement, all 343 ground pads, preserved geometry/nets/values, display connectors, SD/PCIe assignments and the bounded audio edit. The build still has 855 unconnected-port findings and a preflight routing error. This is **not an order-ready board**; power, display, high-speed, RF, firmware, mechanics and manufacturing qualification remain open.

For current copper-preservation checks, pass `--audio-rework` to the PD, controller and PCIe checkers in addition to their existing flags. Run `python3 scripts/verify_audio_candidate.py dist/index --dac-rework`. Historical defaults remain strict. The exception payload is hash-pinned in `scripts/audio_rework_allowances.py`.

### Schematic preview limitation

The registry may show the isolated AON regulator study in its schematic preview. That study is not the complete carrier schematic. The PCB preview and versioned PCB snapshot show the carrier; a complete current schematic remains unfinished.
