# Hub downstream USB: USB_PORT2 (U10 → U113 mux) and USB_PORT7 (U10 → U97 controller)

Source `studies/hub-usb-ports.tsx` (on top of `pcie-pairs`), flags `GROUND_REPAIR=1 CHANNEL_PULLUP=1`. Native `dist/hub-usb-ports/circuit.json`, SHA256 `cd18c2584a3208081acec88411049fa6447a860f51bf6c2eb4086c6d81109a08`. **574 tracks / 662 vias / 202 unresolved port findings** (was 218). Exactly the eight USB_PORT2/7 pads leave the unconnected list. No netlist change. Not order-ready.

![New copper](new-copper.png)

| Pair | Lengths P / N | Route |
| --- | --- | --- |
| USB_PORT2 (U10 pins 4/3 → U113 pins 1/2) | 66.3 / 68.3 mm | 0.15/0.15 mm; leaves the hub's escape vias on inner1, runs south on inner1, inner2 and bottom, and reaches U113 on top from the south; 3 layer changes |
| USB_PORT7 (U10 pins 56/55 → U97 pins 33/32) | 79.2 / 80.2 mm | 0.15/0.15 mm; leaves on inner2, swings north of the hub, then runs down the left side on bottom with an inner2 hop, and reaches U97 on top; 4 layer changes and one P/N twist |

**How:**
- Each hub pin pair drops from a short top stub to a via pair, 0.9 mm apart, inside the pin row. The HUB_3V3 pin 57, which sat between PORT7 and HUB_UPSTREAM, gets its own 0.2 mm stub and via in the same strip.
- The escape vias go through every layer, so each corridor may start on bottom, inner1 or inner2. A layer change next to the hub would need a 1.35 mm field-via site, and none fits there.
- Both lead directions are tried, and the shorter clean candidate wins.
- After each layer change the corridor runs 0.8 mm straight on, so no field via sits on a hairpin.
- When the P/N order at the hub and at the destination disagrees for every planar route (PORT7), P takes one 2-via hop to the other outer layer while N crosses over it.
- The planner's extra same-layer RF keep-out is halved for these two corridors only, from 0.30 to 0.15 mm beyond real clearance. That gives ≥ 0.27 mm edge spacing to neighbouring RF pairs. With the full margin, the only routes looped north round the hub (> 90 mm).

**Existing copper changed:** 11 tracks, re-laid under their own trace ids, endpoints and source traces unchanged.

| Track | Net | Width (mm) | Before → after |
| --- | --- | --- | --- |
| `hub_3v3_11`, `hub_bypass_supply_5` | HUB_3V3 | 0.3 | Start and end at the new pin-57 strip via: 7.8 → 11.9 mm and 6.9 → 10.3 mm |
| `hub_3v3_15`, `hub_3v3_17` | HUB_3V3 | 0.3 | About the same length |
| `hub_bypass_supply_6` | HUB_3V3 | 0.2 (was 0.3) | 2.5 mm |
| `saved_phase_null_0_14` | HUB_RBIAS | 0.1 | 15.7 → 11.7 mm |
| `saved_phase_null_0_5`, `saved_phase_null_0_10` | HUB_STRAP_50, HUB_STRAP_47 | 0.1 | One section each: +6.5 / +5.0 mm, 3 more vias each |
| `saved_phase_null_16_4`, `saved_phase_null_16_5` | USB_PORT4_OVERCURRENT_N, USB_PORT4_POWER_EN | 0.1 | One section each |
| `saved_phase_null_5_1` | CTRL_BTN_VOLUME_DOWN_N | 0.1 | One section: the top-layer diagonal that sealed the pocket south of U113's pins |

7 barrels of those tracks are removed; every other old barrel is exact.

**Ground:** no stitch was needed. The frozen pre-stitch candidate in this folder already has GND 346/346; the stitch planner returns an empty plan.

**Checks** (`scripts/check_hub_usb_ports.sh` → `dist/hub-usb-ports/batch-verification.json`, PASS):
- Every preserved record type is identical, including source traces.
- Each new net and each re-laid net is one connected component. HUB_3V3 is 31/31.
- GND, CTRL, AON and all previously checked partitions, including the PCIe and batch-1 nets, are unchanged.
- Drill findings 0. Reference audits are no worse than baseline. Inner GND changes only at new copper. 295 meshes load. `npm run check` passes.
- Warnings: 79 style (73 before), 469 isolated pour, 1 courtyard. The +6 net style warnings are segments 4–15° off 45° on the new pairs and on three re-laid traces: two straps and PORT4 OC.

**Limits (open):**
- Impedance is not designed or verified: 0.15/0.15 mm is geometric, not a stackup-derived 90 Ω.
- Intra-pair P−N mismatch is 2.0 mm (PORT2) and 0.9 mm (PORT7), untuned.
- Both pairs have inner-layer sections: PORT2 on inner1/inner2, PORT7 on inner2. They also cross other copper on the adjacent layers. Reference continuity is not qualified.
- PORT7 is about 76 mm of centreline against about 52 mm in a straight line. It swings north of the hub because the area south of the pin row is full.
- The re-laid HUB_3V3 drops add vias and length near the hub; one bypass drop is narrowed to 0.2 mm. Decoupling loop inductance is not assessed.
- 6 extra off-45° style warnings.

## Reproduce
```sh
cd scripts && python plan_hub_usb_ports.py && cd ..          # ~25 min; PLAN_CACHE=<file> caches the re-lay step for debugging
# ground: empty ground-plan.json -> PREGROUND=1 OUT=dist/hub-usb-ports-preground build -> analyze_ground_islands -> freeze
#   before-ground-* here -> (cd scripts && python plan_ground_stitches.py evidence/routing/hub-usb-ports) -> build
GROUND_REPAIR=1 CHANNEL_PULLUP=1 node --import tsx scripts/build_hub_usb_ports.tsx
SWITCH_PYTHON=python bash scripts/check_hub_usb_ports.sh
```
