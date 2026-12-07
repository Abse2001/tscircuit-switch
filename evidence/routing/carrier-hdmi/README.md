# Carrier fix 2: HDMI TMDS J2 → U220/U221 ESD → J80, CEC, +5 V switch

Source `studies/carrier-hdmi.tsx` (on top of `carrier-refclk`), flags `GROUND_REPAIR=1 CHANNEL_PULLUP=1`. Native `dist/carrier-hdmi/circuit.json`, SHA256 `00b3ae4bdbc8f58281e1ba44f134767ce8d1ee05921a2a57273fa929e6ba3d23`. **613 tracks / 694 vias / 154 unresolved port findings** (was 192). Exactly 19 pads leave the unconnected list: J2's eight TMDS pins and CEC, and J80's eight TMDS pins, CEC and +5 V. Not order-ready.

The module now carries the HDMI PHY, DDC level shifting and the HPD resistor. The carrier therefore only routes the lanes to J80 and adds port protection.

![New copper](new-copper.png)

**Netlist change.** Nine source traces are appended at the end of the board, so no existing source id moves. J80 pins 1, 3, 4, 6, 7, 9, 10, 12 and 13 join the module's HDMI_D2/D1/D0/CLK _P/_N and HDMI_CEC nets. The old HDMI_PORT_* names now name the same nets.

**Added parts:**

| Ref | Part | Role |
| --- | --- | --- |
| U220, U221 | ESD7104MUTAG (LCSC C2987068), 0.3 pF 4-line TVS | Flow-through, directly behind J80. U220 covers D2/D1, U221 covers D0/CLK. |
| U222 | TPS2051BDBVR (C24593), 0.5 A current-limited switch | SYS_5V → J80 pin 18 (HDMI +5 V). EN is tied to IN, as on U110. The fault output is unused. |
| C2220 | 100 nF 0402 (C1525) | U222 input bypass |

The ESD part was imported with `scripts/import_hdmi_esd_part.mjs`; the supplier data is in `evidence/jlcpcb/C2987068.raweasy.json`. Its 3D model is recorded in `evidence/cad-recovery/carrier-hdmi-models.json`.

**TMDS lanes.** Four 0.15/0.15 mm coupled pairs, 1.2 mm lane pitch, 2 vias per leg.

| Pair | Carrier length | P − N | Meander amplitude | Module + carrier − CLK |
| --- | --- | --- | --- | --- |
| D2 | 103.16 mm | −0.10 mm | 2.87 mm | 0.00 mm |
| D1 | 92.23 mm | −0.10 mm | 1.28 mm | 0.00 mm |
| D0 | 98.55 mm | −0.30 mm | 0.91 mm | 0.00 mm |
| CLK | 89.50 mm | −0.10 mm | none | reference |

On the module, D2, D1 and D0 are 13.66, 2.73 and 9.05 mm shorter than CLK. The carrier meanders add exactly those amounts, so the module-plus-carrier lengths match CLK.

**How the lanes run:**
- **Lane order.** J2 runs D2…CLK north to south on its east column. J80 runs them west to east. Leaving J2 westwards and entering J80 from the south would mirror both the lane order and P/N.
- **J2 end.** The lanes drop through escape via pairs in J2's inter-column gap. Per pair, the P via is at (−22.45, pad +0.05) and the N via at (−23.35, pad −0.4).
- **Bus.** The lanes run west on inner2, then north in one column per lane, with each lane's meander window inside its column.
- **Mounting hole.** The NE diagonals split around the module mounting hole at (−23.5, 24): D2/D1 pass south-east of it, D0/CLK north-west. CLK stays clear of the CTRL_BTN_MINUS_N inner2 diagonal.
- **J80 end.** The lanes run east at y 26.5–30.1 and turn south into a staggered row of via pairs under the ESD arrays. Turning south off an eastbound bus keeps D2 west and P west.
- **Top legs.** These run north through ESD pin 1 then pin 10 (or 4 then 7, and so on) to J80, so the TVS diodes sit on the line with no stub.
- **Intra-pair skew.** P is the inner leg of 270° of turns. Dropping each P via 0.74 mm lower offsets that.
- **Track split.** Each leg is three tracks: J2 → lower ESD pad → upper ESD pad → J80. Core counts a port as connected only when a track ends on it.

**Ground:**
- Each J80 shield pin (2, 5, 8, 11), enclosed by its pair's legs, gets a via at y 34.45.
- Each ESD array gets a via just below its pin 3, between the two pairs' legs, with pin 8 strapped to pin 3. The rule against vias in pads forbids a via between the pads.
- No ground stitch was needed: GND is 353/353 pads.

**Slow signals and power:**

| Net | Route |
| --- | --- |
| HDMI_CEC (new) | J80 pin 13 → J2 pin 51, 43.3 mm (top / inner2 / top) |
| HDMI_DDC_SCL | Re-laid, 55.8 → 55.1 mm: top / inner1 / inner2 / top. The old inner2 diagonal ran through the J80 via field. |
| HDMI_DDC_SDA | Re-laid, 58.1 → 55.8 mm: top / bottom / top. The old bottom diagonal crossed the U221 ground via. |
| HDMI_HPD | Re-laid, 48.7 → 44.8 mm: top / bottom / inner2 / top. The old top run passed under J80 pin 18, and its inner1 run crossed over all four lanes. |
| HDMI_PORT_5V (new) | J80 pin 18 → U222 OUT, 18.7 mm, 0.3 mm wide (top / inner1 / top) |
| SYS_5V | U222 IN → EN and → C2220, then C2220 → C150 (existing SYS_5V copper), 0.3–0.4 mm |

- The re-laid tracks keep their trace ids, source traces and endpoints.
- The new and re-laid routes keep off inner1 directly under the top legs and above the inner2 lanes.
- **Why the SYS_5V tracks sit in the replayed SYS_5V phase:** core removes a net from every earlier phase plan once a later phase selects one of its ports. Selecting U222's SYS_5V pins in the host phase emptied phase 124, so the U222/C2220 SYS_5V tracks are added to that replayed `system-local-5v` phase (trace ids `hdmi_sys_*`) instead.

**Checks** (`scripts/check_carrier_hdmi.sh` → `dist/carrier-hdmi/batch-verification.json`, PASS):
- **Records.** Every preserved record type is identical apart from the four added components' records. Source traces add only the nine joins and the new parts' own traces.
- **Port partition.** On the old ports it differs from the baseline only by the nine joins.
- **Old copper.** 573 old tracks and every barrel not on a re-laid track are exact.
- **New and re-laid nets.** Each TMDS net is one component of 4 ports (J2, two ESD pads, J80); CEC, DDC, HPD and +5 V are 2/2. SYS_5V keeps its earlier seven islands, with U222/C2220 on C150's island.
- **Unchanged.** GND (353/353), CTRL (72), AON and every previously checked partition.
- **Clearance and reference.** Drill findings 0; every via is 0.30/0.45 mm; reference audits are no worse than baseline.
- **CAD.** 299 meshes load, including the four new parts.
- **Inner GND.** The plane changes only at new copper, plus three pockets the new routes cut off from the main plane:
  - inner2, 2.42 mm² next to the re-laid DDC/HPD/CEC north-east of J2;
  - inner2, 1.49 mm² among the J80 via pairs;
  - inner1, 0.01 mm².
- **Warnings.** 87 style (was 79), 563 isolated pour (was 487; mostly inner2 pour slivers inside and beside the meanders), 1 courtyard.

**Limits (open):**
- **Impedance.** Not designed or verified: 0.15/0.15 mm is geometric, not a stackup-derived 100 Ω differential.
- **Length.** About 90–103 mm of carrier trace plus the module, on inner2 stripline. Loss and eye at HDMI 2.0 rates are not assessed.
- **Reference continuity** is not qualified:
  - inner1 PCIE_CLKREQ_N crosses over D1, D0 and CLK;
  - the bottom MODULE_3V3 power trace runs under all four lanes;
  - the re-laid HPD runs on bottom under the CLK/D0 via area.
- **Floating pour.** The meanders leave floating inner2 pour slivers (isolated-pour warnings).
- **Not reviewed.** Inter-pair skew uses the module numbers as given; HDMI compliance, ESD layout effectiveness and U222 thermal/fault behaviour are not reviewed.

## Reproduce
```sh
cd scripts && python plan_carrier_hdmi.py && cd ..            # ~6 min (four A* routes)
# planning baseline: HDMI_STAGE=parts OUT=dist/carrier-hdmi-parts node --import tsx scripts/build_carrier_hdmi.tsx
# ground: empty ground-plan.json -> PREGROUND=1 OUT=dist/carrier-hdmi-preground build -> analyze_ground_islands -> freeze
#   before-ground-* here -> (cd scripts && python plan_ground_stitches.py evidence/routing/carrier-hdmi) -> build
GROUND_REPAIR=1 CHANNEL_PULLUP=1 node --import tsx scripts/build_carrier_hdmi.tsx
SWITCH_PYTHON=python bash scripts/check_carrier_hdmi.sh
```
