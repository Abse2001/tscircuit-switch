# Carrier fix 1: PCIe reference clock J2 → J30, module USB OTG ID → GND

Source `studies/carrier-refclk.tsx` (on top of `hub-usb-ports`), flags `GROUND_REPAIR=1 CHANNEL_PULLUP=1`. Native `dist/carrier-refclk/circuit.json`, SHA256 `544e8708dd8ff0daab78cf4fad173aa434574892f1668e145bd53bf162073321`. **576 tracks / 668 vias / 192 unresolved port findings** (was 202). Exactly five pads leave the unconnected list: J2 pins 110, 112 and 101, and J30 pins 55 and 53. Not order-ready.

These are the first of the carrier changes from the RK3566 module compatibility check. That check covered rk3566-lpddr4-module v0.1.31, which follows the CM4 pinout.

![New copper](new-copper.png)

**Netlist change** (three source traces appended at the end of the board, so no existing source id moves):

| Pad | Was | Now | Why |
| --- | --- | --- | --- |
| J30 pin 55 (M.2 REFCLKp) | NVME_REFCLK_P (single pad) | joined to PCIE_REFCLK_P (J2 pin 110) | The module sources the 100 MHz HCSL reference clock. Its TX AC-coupling caps are on the module. |
| J30 pin 53 (M.2 REFCLKn) | NVME_REFCLK_N (single pad) | joined to PCIE_REFCLK_N (J2 pin 112) | as above |
| J2 pin 101 (USB OTG ID) | USB_HOST_ID (single pad) | joined to GND | The carrier uses the module's USB port as host into the hub. |

The old names stay declared and now name the same connected nets. NVME_PEDET (J30 pin 69) stays unconnected.

| Pair | Lengths P / N | Route |
| --- | --- | --- |
| PCIE_REFCLK (J2 pins 110/112 → J30 pins 55/53) | 71.6 / 70.5 mm | 0.15/0.15 mm coupled pair. Leaves J2 through an escape via pair in the free top pocket north-east of its pins, runs south on inner2 under J2's pin column and west at y ≈ −13.5, changes to bottom at x ≈ −27 (one field via pair), and runs west under J1 to an escape via pair north of J30's pins. 3 vias per leg, all 0.30/0.45 mm. |

**How:** the first attempt arrived at J2 on top from the east. That end turned out sealed in by the PCIe RX stubs, the J2 column and a USB_PORT7 via, and every corridor search failed. Both ends now use escape via pairs, found by a grid search like the PCIe data pairs. The obstacle model is the same as hub-usb-ports, including the halved RF keep-out for pair corridors.

**Ground:** no stitch was needed. The pre-stitch candidate already has GND 347/347, including the newly grounded J2 pin 101 through the top pour.

**Checks** (`scripts/check_carrier_refclk.sh` → `dist/carrier-refclk/batch-verification.json`, PASS):
- Every preserved record type is identical. Source ports, source nets and vias are compared without connectivity keys, which the joins renumber.
- The port partition differs from the baseline only by the three joins.
- All 574 old tracks and all old barrels are exact.
- Each refclk net is one connected component (2/2 ports). The island script takes the old name as an alias.
- GND, CTRL, AON and all previously checked partitions are unchanged.
- Drill findings 0. Reference audits are no worse than baseline. Inner GND changes only at new copper. 295 meshes load. Every via is 0.30/0.45 mm. `npm run check` passes.
- Warnings: 79 style (unchanged), 487 isolated pour (was 469; the inner2 run splits small pour pieces), 1 courtyard.

**Limits (open):**
- Impedance is not designed or verified: 0.15/0.15 mm is geometric, not a stackup-derived 85/100 Ω.
- Intra-pair P−N mismatch is 1.1 mm, untuned. That is uncritical for a 100 MHz clock.
- The pair has a 20 mm inner2 stripline section and crosses other copper on the adjacent layers. Reference continuity is not qualified.
- CLKREQ is already joined (pcie-controls). No spread-spectrum or clock-buffer review was done.

## Reproduce
```sh
cd scripts && python plan_carrier_refclk.py && cd ..          # ~20 min
# ground: empty ground-plan.json -> PREGROUND=1 OUT=dist/carrier-refclk-preground build -> analyze_ground_islands -> freeze
#   before-ground-* here -> (cd scripts && python plan_ground_stitches.py evidence/routing/carrier-refclk) -> build
GROUND_REPAIR=1 CHANNEL_PULLUP=1 node --import tsx scripts/build_carrier_refclk.tsx
SWITCH_PYTHON=python bash scripts/check_carrier_refclk.sh
```
