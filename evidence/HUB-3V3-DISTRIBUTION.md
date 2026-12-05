# Hub 3.3 V distribution routing

Development source `studies/hub-3v3.tsx` inherits `studies/hub-clock.tsx`. Native output `dist/hub-3v3/circuit.json`, SHA256 `4468ecec6b41d83eb88063c2ae3562116983f0a3a89a806c8bebdaa0bb8053e7`. **425 tracks /436 vias /477 unresolved port findings**,58 fewer. Full `scripts/verify_hub_3v3.sh` passed:168 selected nets/919 ports and344 GND pads connected, zero independent hard geometry errors. Goal ACTIVE; **not order-ready**. Root source/build and registry remain verified1.0.17.

The inherited HUB_3V3 net had29 isolated physical ports and no supply tracks. The supply candidate adds28 tracks and20 .45/.30 mm full-stack vias, plus five ground-restoration tracks/vias:33 tracks and25 vias in total. It connects L15 output, output capacitor C152, TPS62162 VOS pin6, R151 pullup, hub bulk capacitor C109, seven existing bypass capacitors C100–C106, all seven USB2517 supply pins, existing hub bias/strap pullups and seven downstream power-switch pullups. Logical source, parts/values, pads/placements, enables, all CAD records and every old track/via remain exact. No SYS5V source or default enable was added.

The primary hub feed runs from L15 pin2 directly to C109 pin1: **18.64 mm,0.40 mm wide, top only**. It does not feed the hub through the regulator VOS pin6 branch. C152 connects locally with2.81 mm of0.30 mm top wire; the VOS connection is5.00 mm of0.20 mm top wire. The R151 branch has two vias and0.20 mm wire. Other paths are0.30 mm, except any0.20 mm fine escape explicitly reported in the plan. Regulator sense-loop, input/output loop area, capacitor effectiveness, transient/thermal behavior and stability remain unqualified.

The planner first retained local buck paths, then built the wide feed and capacitor branches. Bulk hub loads use L15/capacitor feed anchors. Low-current R123/R124 and R210–R216 groups may branch from another same-group pullup terminal. This avoids treating a sense-pin or small pullup branch as the bulk power backbone. Frozen seed/path JSON includes the exact baseline hash; all seed paths are independently checked together with the final native output.

## Electrical limits

Microchip DS00001598C Table8-2 gives420 mA typical/460 mA maximum for seven high-speed ports, all hub supplies combined; note8-6 describes the maximum's measurement conditions. This is not an arbitrary per-pin allocation or a universal startup/fault peak bound. The resistance comparison concentrates460 mA at each of seven hub supply pins in turn, plus a hypothetical1 mA per pullup terminal. It reports nominal and thin/hot/etched copper cases, conservatively charging full1.6 mm via barrels. These are comparison scenarios, not accepted actual load bounds.

The intended route tree omits additional same-net crossings/parallel copper, ground return, source impedance/regulation, PDN impedance and dynamic load. A low calculated DC drop does not qualify bypass placement, C/ESR/ESL, stability, EMI or regulator current/thermal margin. In particular the inherited row C100–C106 is distant from several hub supply pins; those local bypass branches need placement/HF review before order acceptance. Upstream SYS5V is still not supplied by an integrated qualified power source.

## Controller USB trial retained, rejected

The haptic-only removal does not open a complete usable escape. Removing the haptic and joystick-right-X ADC routes and routing P before N produces geometric paths for all four existing USB nets. The endpoints are asserted against the actual logical netlist: U60 pin46→R600 pin1 and pin47→R601 pin1; R600 pin2→U113 pin7, R601 pin2→U113 pin8. No pin connection changed.

However, neither excluded control can be restored within the tested bounds after those four paths occupy the available escapes. **The combined candidate is rejected and was never applied to native design.** The report and reproducible planner remain under `evidence/controller/usb-pair` and `scripts/plan_controller_usb_rework.py`. A successful single trace or partial pair is not proof of a complete circuit. A joint fanout/placement rework is still required. Raspberry Pi's hardware guide requires27 Ω termination close to RP2040, approximately90 Ω differential routing and uninterrupted ground below the pair; the existing resistor distance, stack/width/gap, skew, return transitions and selector path are not qualified by these trials.

## CAD and remaining acceptance

The verifier loads all293 actual supplier meshes and checks every existing CAD record is exact. Exact J30 and U62 models remain missing; no substitute was inserted. True panel geometry is retained; folded display/touch ribbon reach, STEP roundtrip, insertion/bezel/cavity fit remain unaccepted. Full CM4/RK voltage/function/sequence compatibility, protected battery/PD/AON startup, actual display bridge/bias/backlight, SSD/power budgets, floating-pour cleanup and whole-board fabrication/hardware acceptance remain open.

![Actual routed layers](../dist/hub-3v3/hub-3v3-layers.png)

Reproduce: `SWITCH_PYTHON=/workspace/switch-python/bin/python scripts/verify_hub_3v3.sh`. Regenerate the geometric tree with `scripts/plan_hub_3v3.py dist/hub-clock` using the pinned distribution seed; planner success alone is not acceptance. No order, payment, merge or registry/site publication.

Sources: [Microchip USB2517 datasheet](https://ww1.microchip.com/downloads/aemDocuments/documents/UNG/ProductDocuments/DataSheets/USB2517-USB2517i-Data-Sheet-00001598C.pdf), [Raspberry Pi hardware design guide](https://datasheets.raspberrypi.com/rp2040/hardware-design-with-rp2040.pdf).

The first native candidate connected all29 supply ports but broke seven ground pads into five isolated groups: C109/C638/C639, R201, R202, U10 pin19 and U10 exposed pad65. Native connectivity uses the isolated hub ground anchor and consequently reported335 selected ports unconnected, while the independent ground graph found337 of344 pads still in the main component. That output is retained compressed as rejected evidence. Five explicit ground paths target only inner1 pours belonging to the actual337-pad main component, using annulus-sized landing checks. One pin19 escape is0.15 mm wide; others use the planned widths. The repaired output passed fresh native checks and all344-pad continuity.

The repaired native render has425 tracks/436 vias/478 native errors (477 remaining port findings plus the retained unrouted-board preflight). Full independent and all-ground checks passed; hardware/manufacturing acceptance remains open. The conditional route-tree screen gives37.65 mV nominal and71.67 mV thin/hot worst hub-pin drop under the documented concentrated-current hypotheses; source and ground drop are excluded.

To regenerate ground plans, extract the retained rejected no-stitch native gzip into a temporary directory as `circuit.json`, run `scripts/analyze_ground_islands.py` on that directory, then `scripts/plan_hub_3v3_ground.py` on it. It must reproduce the pinned input hash. The default source always includes the saved stitches; no rejected circuit replaces the verified root.

Retained warnings:13 trace-style,178 isolated pours and one missing courtyard, plus native unrouted-board preflight. Drill/wire clearance stays≥.200 mm and drill/inner-pour clearance≥.2729535 mm. The generated layer plot was inspected. Existing source pin functions were audited for all seven hub3V3 pins, TEST19/GND, exposed-pad65/GND, internal1V8 pins25/62 and crystal pins60/61; this is not a full carrier compatibility audit.
