# PCIe x1 RX/TX pairs: J2 (CM4 module) → J30 (M.2)

Source `studies/pcie-pairs.tsx` (on top of `remaining-nets-batch1`), flags `GROUND_REPAIR=1 CHANNEL_PULLUP=1`. Native `dist/pcie-pairs/circuit.json`. **570 tracks / 630 vias / 218 unresolved port findings** (was 234). Exactly the eight PCIe pads leave the unconnected list. Not order-ready.

![New copper](new-copper.png)

**Netlist change (deliberate):** P and N are swapped within each lane at the SSD connector, J30 pins 41↔43 (RX) and 47↔49 (TX). The four `.J30 > .imported_pcb_port_80/82/86/88` selectors are swapped in both `net` and `trace` elements. Without the swap, each pair must cross over between the module and the connector. Every PCIe receiver must support lane polarity inversion, so link training corrects the inversion. Recorded in `acceptance-plan.json` → `intentional_pin_net_changes`.

| Pair | Lengths P / N | Route |
| --- | --- | --- |
| PCIE_HOST_TX | 71.7 / 70.2 mm | 0.15 mm traces, 0.15 mm gap; top from J2 down past J2's pin column and west along the D-pad channel; one via pair at x≈−62; bottom into J30 |
| PCIE_HOST_RX | 76.7 / 75.2 mm | same; outer pair, ≥0.37 mm edge-to-edge from TX; staggered via pair at x≈−57 |

Each pair is routed as one centreline corridor (`paired_corridor_router`) offset ±0.15 mm. A layer change becomes two side-by-side 0.45/0.30 mm vias, 0.90 mm apart. The pairs reach J2 on the top layer, so the J2 escape vias were dropped (no via stub at the module). They leave J30 through bottom-side escape vias. TX, the inner pair, is routed first while RX's outer lane is reserved; then RX. Both use fixed 0.5 mm lead-ins, perpendicular to each via pair, so P/N sides match at both ends.

**Existing copper changed:** two slow-signal traces, re-laid under their own trace ids, endpoints and source traces unchanged:
- `saved_phase_null_3_16`, CTRL_BTN_DPAD_LEFT_N (SW602.3 → U60.GPIO2). Its 45° drop under the J1 pads now happens at x≈−55 instead of −57.8. It also gains a short bottom-side crossing south of J2 (x −21.0…−17.5, two vias). Before, the pairs could reach the channel only between its two vias at x≈−15, where one pair fits.
- `saved_phase_null_69_0`, CTRL_BTN_LEFT_STICK_CLICK_N (U60.GPIO12 → R662.2). Its inner1 tail ran 13 mm directly under the channel and dropped to the bottom inside it at (−56.89, −15.16). The tail is now octilinear: one inner1 diagonal crossing under the pairs and a via at (−47.3, −11.5), north of the channel. That barrel is the only existing one removed; every other old barrel is exact.

**Ground:** the bottom-side approach to J30 split J30's 14 odd-numbered GND pins from the main pour. One stitch to the inner1 main GND restores them (`scripts/plan_ground_stitches.py`, frozen pre-stitch feedback in this folder). GND 346/346 connected.

**Checks** (`scripts/check_pcie_pairs.sh` → `dist/pcie-pairs/batch-verification.json`, PASS):
- Every other preserved record type is identical, except the documented swap: 8 source-trace records, because the baseline carries each J30 trace twice, and 4 port connectivity keys.
- Each PCIe net and both re-laid nets are one connected component.
- GND, CTRL, AON and all previously checked partitions, including batch 1's nets, are unchanged.
- Drill findings 0. Reference audits are no worse than baseline. Inner GND changes only at new copper. 295 meshes load. `npm run check` passes.
- Warnings: 73 style (unchanged), 459 isolated pour, 1 courtyard.

**Limits (open):**
- Impedance is not designed or verified: 0.15/0.15 mm is a geometric choice, not a stackup-derived 85 Ω.
- Intra-pair length mismatch is about 1.5 mm P−N in each lane, untuned and well above usual PCIe intra-pair skew budgets. It needs serpentine tuning.
- The pairs cross one inner1 signal (the re-laid stick-click tail) and run over inner1 for the top-layer sections. Reference continuity is not qualified.
- No AC-coupling capacitors are on the TX lane in this netlist. Check whether the CM4 module and SSD provide them.
- REFCLK and CLKREQ/PERST architecture are unchanged and out of scope.

## Reproduce
```sh
cd scripts && python plan_pcie_pairs.py && cd ..
# ground: empty ground-plan.json -> PREGROUND=1 OUT=dist/pcie-pairs-preground build -> analyze_ground_islands -> freeze
#   before-ground-* here -> (cd scripts && python plan_ground_stitches.py evidence/routing/pcie-pairs) -> build
GROUND_REPAIR=1 CHANNEL_PULLUP=1 node --import tsx scripts/build_pcie_pairs.tsx
SWITCH_PYTHON=python bash scripts/check_pcie_pairs.sh
```
