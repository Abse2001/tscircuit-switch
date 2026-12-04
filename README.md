# tscircuit Switch

Four-layer Linux handheld carrier for the official Raspberry Pi CM4 and the abse RK3566 module. **Reconstructed, unrouted engineering draft; compatibility and manufacturing are not yet qualified.**

[GitHub repository](https://github.com/Abse2001/tscircuit-switch) · [Public tscircuit project](https://tscircuit.com/abse/tscircuit-switch) · [Progress snapshots and source archive](https://abse-handheld-progress.absesoftwaredev.chatgpt.site/#project-checkpoint)

## PCB review

![Reconstructed PCB placement](dist/reconstructed.svg)

[Open the exported SVG](https://api.tscircuit.com/package_files/download?package_release_id=da7846e7-fa6f-41af-b203-10f0d3f67c55&file_path=dist%2Freconstructed.svg) if the interactive viewer cannot start. The cloud review browser lacks a WebGPU adapter; this is a viewer limitation, not a successful visual hardware check.

## Source provenance

This editable TSX is newly reconstructed, not the missing original source. It combines the preserved 183-component Circuit JSON, the older 406-component schematic and machine-readable geometry from the v31 layout SVG. Those evidence files remain unchanged in `evidence/`.

There are 256 placed electrical components. The native build also emits one graphics container. Two reconstructed 100 nF additions bring the intended logical count to 408, but the latest complete 34-sheet schematic has not been regenerated.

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

Strict TypeScript checking passed. Native generation completed with **2,048 unrouted-port errors, one autorouting-preflight error and 128 warnings**. Those diagnostics are retained in the published files. Successful generation and reconstruction fidelity do not establish electrical correctness or a routed DRC pass.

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
- Display interface, touch, final panel selection, flex cables and enclosure fit.
- SSD/SD integration, antenna implementation, control mechanics and firmware.
- Routing, complete schematic regeneration, manufacturer courtyards/CAD and full-layout validation.

The top USB-C, two-pin rechargeable battery connector and bottom cable notch are preserved. Added courtyards are provisional pad envelopes. Some connectors, buttons and the crystal still use generic chip representations with their saved pin mappings.

## Publication

Release 1.0.0 was uploaded with prebuilt `dist` files. The registry confirmed `build_source: local` and no cloud build; all 36 uploaded files matched their local SHA-256 hashes. See `PUBLICATION.json`. Source and prebuilt outputs are backed up in the public GitHub repository. The interface-audit increment is prepared as release 1.0.3 with unchanged native board output.

`npm run prepare:registry` creates `dist/index.js` and `dist/index/circuit.json` and verifies them against the editable component and saved native output. See `PUBLISHING.md` for the checkpoint process. No project license has been selected.
