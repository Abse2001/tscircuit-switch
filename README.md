# tscircuit Switch

Four-layer Linux handheld carrier for the official Raspberry Pi CM4 and the abse RK3566 module. **Partially routed engineering draft; compatibility and manufacturing are not yet qualified.**

[GitHub repository](https://github.com/Abse2001/tscircuit-switch) · [Public tscircuit project](https://tscircuit.com/abse/tscircuit-switch) · [Progress snapshots and source archive](https://abse-handheld-progress.absesoftwaredev.chatgpt.site/#project-checkpoint)

## PCB review

![Reconstructed PCB placement](dist/reconstructed.svg)

[Open the exported SVG](https://github.com/Abse2001/tscircuit-switch/blob/main/dist/reconstructed.svg) if the interactive viewer cannot start. The cloud review browser lacks a WebGPU adapter; this is a viewer limitation, not a successful visual hardware check.

## Source provenance

This editable TSX is newly reconstructed, not the missing original source. It combines the preserved 183-component Circuit JSON, the older 406-component schematic and machine-readable geometry from the v31 layout SVG. Those evidence files remain unchanged in `evidence/`.

There are 278 placed electrical components, including 20 restored 47 kΩ button pull-ups imported from JLCPCB C25792. The native build also emits one graphics container. Two reconstructed 100 nF additions bring the intended logical count to 408, but the latest complete 34-sheet schematic has not been regenerated.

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
- All 1,206 conductive-pad pin-to-net mappings and the four-layer outline.
- All 200 passive types and values: 115 capacitors, 84 resistors and one inductor.
- All 321 recorded manufacturer/supplier metadata fields.

Strict TypeScript checking passed. Seven default autorouter phases connect 56 selected nets across 151 PCB ports, with 95 traces and 76 vias. An independent rerun found no selected-port connectivity errors and no other routing or placement errors. It still reports **1,868 unconnected-port findings**, while the native output retains one autorouting-preflight error and 136 warnings. This is a partial routing checkpoint, not a complete-board DRC pass.

The original 1,206 conductive pads and their geometry/nets are preserved; 40 supplier-imported pads were added for the 20 pull-ups and 64 for the display/touch connectors. See `dist/carrier-additions-verification.json` and `dist/routing-candidate/acceptance.json`.

## Economy fabrication settings

The routing rules follow the actual `gameboy-advance-dual-rp2350@0.3.19` reference: 0.30 mm through-via drills, 0.45 mm via pads, 0.10 mm minimum trace width, 0.12 mm trace-to-pad clearance, 0.15 mm pad-to-pad/via-to-pad clearance, 0.24 mm via-hole spacing and 0.45 mm plated-hole drill spacing. All 76 generated vias were checked against these dimensions and span all four layers. The router remains `default`, with explicit phases.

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

Release 1.0.4 was uploaded with prebuilt `dist` files. The registry confirmed `build_source: local` and no cloud build; all 73 uploaded files matched their local SHA-256 hashes. See `PUBLICATION.json`. Source and prebuilt outputs are backed up in the public GitHub repository. Release 1.0.5 adds the selected display/touch connectors and is prepared with current native board output; see the publication receipts for confirmed releases.

`npm run prepare:registry` creates `dist/index.js` and `dist/index/circuit.json` and verifies them against the editable component and saved native output. See `PUBLISHING.md` for the checkpoint process. No project license has been selected.

## Recovered model checkpoint (1.0.6, publishing pending)

After the cloud workspace reset, the verified 1.0.5 source was restored from GitHub. Reproducible imports now restore 164 JLCPCB model assignments, bringing electrical-model coverage to 276 of 278 components. J30 (C841645) and L15 (C2041716) have no 3D model in the retrieved supplier library entries; no substitute geometry is claimed for them. CAD assignment preserves all lands, nets and the validated 95 traces / 76 vias. Connector mating and full electrical readiness remain unqualified.

The [official 200-pin CM4 comparison](dist/cm4-official-pin-comparison.csv) now uses the manufacturer PDF and records its hash. Reserved pins remain empty and GPIO_VREF uses the module 3.3 V output. Native microSD support requires a CM4 Lite; eMMC variants do not expose that native SD bus. Pin 75 SD power control, PCIe coupling/clock architecture, and power sequencing remain open.
