# Local USB ground reference with preserved signal copper

Verified development: `studies/controller-usb-reference.tsx`, native `dist/controller-usb-reference/circuit.json`, SHA256 `7d25b1ebf70f165b0aaaa5502bc8563d55743e75a61ec3d91839f93959164a0d`. **455 tracks /465 full-stack .45/.30 mm vias /461 unresolved findings**. Adds eight .25 mm CTRL3V3 bridges and five ordinary tented GND stitches to parent `ba9432e`. No part moves, BOM/value/pin/net/enable changes or original track/via changes. Canonical root/build/registry remain verified1.0.17. **Goal ACTIVE; not order-ready.**

Full `scripts/verify_controller_usb_reference.sh` passes: TypeScript, native rebuild, independent routing/placement,172 selected nets/931 ports, all346 GND and72 CTRL3V3 ports, all prior supply/clock/control graphs, both drill gates, actual CAD loading, display connector checks, exact original-copper/parts/pinout proof, conditional power screen, connected-reference audit and inspected plot. The ground graph explicitly proves that all five new stitches belong to the main GND component. Five via primitives add20 source layer ports and five PCB components; these are GND-only PCB stitches, not new supplier BOM parts. **295 actual supplier meshes load with zero failures; all CAD records remain exact.** Exact J30 APCI0146-P001A and U62 TLV75533PDYDR models remain missing.

Native/independent hard geometry errors: zero. Drill edge to different-net inner wire≥.200 mm; drill edge to inner pour≥.2729535 mm. Fourteen trace-style,208 isolated-pour and one missing-courtyard warning remain, plus native unrouted preflight. PTH review, floating copper cleanup and fabrication acceptance remain open. No native clearance was relaxed.

## What the reference audit proves

The actual adjacent layers are top→inner1 and bottom→inner2. The audit uses real native pour polygons, including holes, and excludes disconnected GND islands. It reports full centerline coverage and a separate diagnostic excluding .45 mm disks at each signal's own transition vias; those disks are not a qualified permitted-return-interruption rule.

| USB copper | Total mm | Old mm without connected adjacent GND | New mm without connected adjacent GND |
|---|---:|---:|---:|
| Top |14.437|6.642|6.642|
| Bottom |16.450|16.450|4.986|
| Bottom, outside own transition disks |—|12.853|1.571|

Thus11.463 mm of16.450 mm of bottom centerlines now has connected adjacent GND, previously zero. **This is incomplete reference coverage, not USB electrical acceptance.** The remaining top/bottom gaps, plane width, coupling, transitions, existing foreign-net antipads and return inductance still need qualification. Nearest eligible main-GND-via distances change from1.045–6.599 mm to .650–2.280 mm; geometric distance is not a return-inductance pass criterion. Signal widths and resistor placement remain unchanged: these are independent .10 mm paths, not a qualified90Ω pair. Controller FS rate does not waive that work.

The inner2 GND region spans x−1..12.15/y−15.75..−9.65 mm. Four intentionally overlapping same-net CTRL3V3 regions cover its exterior, with a .20 mm design gap and the original board/cutout margins. Existing GND vias plus five new plated stitches join the reference region to the main ground. The original source power-plane extent remains x±112.4/y−40..43 mm; the board remains236×96 mm,1.6 mm FR4/four layers, with the original battery cutout.

Replacing power copper requires explicit restoration of its contacts. Six via contacts were inside the new GND region, and two more lost main-plane continuity near its boundary. The first native candidate had68/72 connected CTRL3V3 ports and was rejected. Frozen first-pass native/rail feedback is retained. Final bridges target the actual connected native power copper, not just a predicted rectangle edge. The proper parent source-trace bindings also restore the native ADC_AVDD connectivity finding. All original source/pad/copper geometry is independently exact after those corrections.

## Power and CAD limits

The eight added .25 mm inner2 bridges are1.233–8.676 mm long. The conditional comparison uses15.2 µm nominal inner copper or12 µm/20 µm width etch loss at85°C. The100 mA comparisons are arbitrary, not accepted per-branch currents or a total regulator load budget. Source/plane/contact/barrel/parallel impedance, transient bypass effectiveness, ADC noise, regulator stability and thermal behavior remain unqualified. No qualified SYS5V source or enable change is added.

Missing exact CAD is not filled with generic models. The actual panel mesh remains; folded ribbons, STEP roundtrip, connector mating/reach, bezel/touch opening and enclosure fit are separate and unaccepted. The legacy `pcie-controls.tsx` change only adds `flatMap<React.ReactNode>` to resolve TypeScript inference; its runtime connections and geometry are unchanged.

![Actual generated copper and planes](../dist/controller-usb-reference/usb-reference-layers.png)

Reproduce:

```sh
SWITCH_PYTHON=/workspace/switch-python/bin/python bash scripts/verify_controller_usb_reference.sh
/workspace/switch-python/bin/python scripts/plan_controller_usb_reference.py dist/controller-usb-joint
```

The planner pins the verified parent and the saved first-pass native/rail feedback. It searches actual clearances, preserves a diagnostic USB return corridor while escaping power, and records actual stitch locations instead of treating preferred sites as real. The .10 mm extra planning corridor is an engineering constraint, not a reduction of board DRC or an impedance guarantee. Full replay and physical graph checks are mandatory after planning.

The closer-termination alternative is **rejected/inactive**, not a successor board. See `evidence/controller/usb-placement/STATUS.md`: its three actual moved models fit, but the complete power/control escape cluster could not be restored. Its native placement stages are not routed-board acceptance.

Next: resolve remaining reference gaps and coupled USB/termination geometry through a broader controller fanout plan; qualify PDN and the changed plane contacts. Protected battery/charging/PD/AON startup, actual CM4/RK function/voltage/sequence compatibility, SSD/display interfaces, mechanics and fabrication closure remain. Board-only checks and powered hardware acceptance remain separate. No user input currently blocks independent work. No order/payment/merge/site/registry publication.

Design references: [Raspberry Pi RP2040 hardware design](https://datasheets.raspberrypi.com/rp2040/hardware-design-with-rp2040.pdf), §2.4.1; [JLCPCB stackups](https://jlcpcb.com/impedance); [JLCPCB fabrication capabilities](https://jlcpcb.com/capabilities/pcb-capabilities).
