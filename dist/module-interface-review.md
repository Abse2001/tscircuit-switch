# Connector interface review

Status: **UNQUALIFIED**. This increment adds an auditable logical pin map; it does not modify carrier copper, footprints or the module.

## Verified from source data

- All 200 J1/J2 pin assignments are unchanged between module releases 0.1.25 and 0.1.26. Pad coordinates are unchanged within floating-point precision.
- The module assigns 147 pins and this carrier assigns 97. None of the carrier's assigned pins is blank on the module. Net-name equivalence alone is not an electrical test.
- Reserved-pin guards for 76, 104 and 106 pass on both module releases and the carrier.
- Module connector MPN: XY-100DP-DF40C; carrier connector MPN: DF40HC(3.0)-100DS-0.4V(51). Both nominal center spacings are 33.92 mm. Cross-manufacturer mating remains unverified.

## Electrical review still required

| Pin(s) | Actual RK module assignment | Required review |
|---|---|---|
| 78 | VCCIO6; includes U1 bank pins, C130/C138 and R40/R41 | Confirm carrier 3.3 V GPIO reference, voltage direction and sequencing against both modules. |
| 77/79/81/83/85/87 | VCC5V0_SYS | Qualify total connector current, transient supply and thermal limits. |
| 93 | CM4_nRPIBOOT through R37, 1 kohm | Verify recovery ground-only behavior and eMMC-side voltage before host control. |
| 99 | EN_3V3 to U5 EN and R30, 100 kohm | Check enable thresholds, pull-up rail and open-drain operation with both modules. |
| 110/112 | PCIE20_REFCLKP/N directly associated with U1 and connector | Resolve reference clock electrical architecture and AC-coupling requirements before SSD routing. |
| 116/118, 122/124 | PCIE20_RXP/N and PCIE20_TXP_C/N_C | Verify host/device direction, coupling placement and differential layout requirements. |

The official manufacturer PDF has now been retrieved and all 200 pin names extracted with completeness checks. See cm4-official-pin-comparison.csv and evidence/cm4-official-pin-comparison.json for source hashes, reserved-pin checks and unresolved electrical findings. CM4 Lite alone exposes the native SD interface; eMMC versions cannot use it for an additional SD card. Signal names alone do not establish functional electrical compatibility.

## Mechanical boundary

The module connector centers align with the carrier centers under a nominal (-40, 0) mm translation in the supplied coordinate systems. That is not a qualified mating transform. The male and female solder-pad row separations differ, so a 0.185 mm solder-pad-center difference does not establish a contact misalignment. Confirm mating faces, bottom/top orientation, pin 1, body dimensions, stack height, mounting holes, component clearance and enclosure CAD against manufacturer drawings.

## Reproduction

Run `scripts/audit_module_interface.py` with the two original module Circuit JSON files. The script records their SHA-256 hashes, extracts connector evidence, walks logical trace connectivity and emits the complete 200-row CSV. Neither the module's routing claims nor the carrier's successful data conversion are treated as acceptance evidence. The recovered routed checkpoint contains 95 traces and 76 vias; 1,868 unconnected-port findings and one native autorouting guard remain.
