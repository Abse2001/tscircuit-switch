# Joint controller USB escape checkpoint

Development source: `studies/controller-usb-joint.tsx`, generated `dist/controller-usb-joint/circuit.json`, SHA256 `720d513fff82973ac2642fb017d951e0e445da754b4f558d1b0a04f51b6d0740`. **447 tracks /460 full-stack .45/.30 mm vias /461 unresolved connectivity findings**. Four USB routes are added, three old escape routes replaced, net +4 tracks/+11 vias. Native and independent hard geometry checks pass. All172 selected nets/931 ports,346 ground pads and all prior rail groups connect. The replaced core1V1, haptic-enable and joystick-X nets independently connect all6/4/3 ports respectively. This is a geometry and connectivity checkpoint; **USB signal integrity, core-supply operation and hardware acceptance remain open. Not order-ready.**

The complete `scripts/verify_controller_usb_joint.sh` passes: typecheck, native rebuild, independent routing/placement, selected-port checks, all rail/ground graphs, inner drill/wire and drill/pour clearances, actual supplier CAD loads, connector pin/pad checks, exact logical/copper scope proof, route tradeoffs and inspected layer plot. A stronger whole-CAD-record equality assertion was then added and the CAD/scope checks passed again. Fourteen trace-style,187 isolated-pour and one missing-courtyard warning remain, plus native unrouted preflight. Drill/wire clearance≥.200 mm and drill/inner-pour clearance≥.2729535 mm. No clearance rule is relaxed.

## Exact scope

Every existing part/value, pad, placement, source pin/net assignment, enable and CAD record remains exact. Every prior track and via is exact except these three explicitly replaced tracks and their associated vias:

| Existing trace | Net | Old wire mm / vias | New wire mm / vias |
|---|---|---:|---:|
| saved_phase_null_11_4 | CTRL_ADC_RIGHT_X |20.100 /2|13.723 /2|
| saved_phase_null_12_6 | CTRL_HAPTIC_ENABLE |48.407 /2|52.281 /3|
| saved_phase_null_73_2 | CTRL_CORE_1V1 |4.540 /0|4.181 /2|

Core width stays .25 mm; the two controls stay .10 mm. The core route still joins U60.50 to C611.1. The haptic remote tail from the selected inner1 splice is retained, including its far return via. A shorter wire does not offset unqualified via inductance or prove a better supply loop. The haptic route grows and adds a via. Analog noise/crosstalk, supply impedance and transient/bypass effects need qualification. Pours recalculate; all old selected-net and all-ground continuity are rechecked.

The four new .10 mm USB paths are U60.46→R600.1, U60.47→R601.1, R600.2→U113.7 and R601.2→U113.8. Each has two vias. Total copper lengths across the two series-resistor legs are N15.021 mm/P15.866 mm, difference .845 mm; resistor package, silicon and via electrical lengths are excluded. R600/R601 remain27Ω at their old placements. The routes are independent geometric paths, not a controlled coupled pair. The top/bottom transitions, reference changes and termination placement remain unqualified.

**295 actual supplier meshes load, zero failures; every CAD record is exact.** Exact J30 LOTES APCI0146-P001A/C841645 and U62 TLV75533PDYDR/C28642215 meshes remain missing. No generic substitute is introduced. The true supplier panel geometry remains; STEP roundtrip, folded ribbons, connector mating/reach, bezel/touch opening and enclosure fit remain unaccepted.

## Trials and electrical follow-up

Changing haptic/joystick route order alone and45 two-resistor placement combinations did not produce a complete cluster. Boundary analysis identified that the north core branch also encloses the USB escape. The retained joint plan removes the three listed paths, routes all four USB connections, then restores joystick-X, haptic-enable and core. All seven paths must exist before the source can render. Three source phases replace exactly one path each; four later phases add USB. Hash and independent copper guards reject incomplete or collateral changes.

Uniform .25 mm USB trials fail to route both legs in the tested bounds, in either polarity order, with either one or two north core branches removed. They are rejected and never applied. These bounded searches do not prove global impossibility. Earlier trial receipts are retained for history; the final joint and wide searches are reproduced by the current joint planner.

Raspberry Pi's RP2040 hardware guide, release2/build2026-08-20 §2.4.1 p11, calls for27Ω near the chip, about90Ω differential routing and uninterrupted ground beneath the tracks, despite the12Mbps full-speed rate. Connectivity and a copper-length difference do not establish those conditions. The present bottom paths cannot be qualified by simply projecting onto inner1 GND through the intervening inner2 power copper. Next: coupled escape/termination placement, explicit real ground reference and transition returns, impedance extraction using a chosen manufacturable stack, then core/control tradeoff acceptance. The JLC reference JLC04161H-7628 lists .21040 mm outer dielectric, .035 mm outer copper and1.065 mm core for its1.6 mm stack; this is a reviewed option, not an order/price/impedance commitment. See `electrical-review.json`.

![Actual native copper](../dist/controller-usb-joint/controller-usb-layers.png)

Reproduce:

```sh
SWITCH_PYTHON=/workspace/switch-python/bin/python bash scripts/verify_controller_usb_joint.sh
# Regenerate the main plan against its hash-pinned predecessor:
/workspace/switch-python/bin/python scripts/plan_controller_usb_joint_escape.py dist/hub-local-bulk
# Rejected wider alternative, written to a separate receipt:
USB_CANDIDATE_WIDTH_MM=.25 /workspace/switch-python/bin/python scripts/plan_controller_usb_joint_escape.py dist/hub-local-bulk
```

Canonical root/build/registry remain verified1.0.17. Goal ACTIVE. Battery/protection/charging/PD/AON startup, qualified SYS5V source, exact CM4/RK compatibility, usable SSD, panel bridge/bias/backlight, mechanical and fabrication closure also remain. No user input currently blocks independent work. No order/payment/merge/site/registry publication.

Sources: [Raspberry Pi RP2040 hardware design](https://datasheets.raspberrypi.com/rp2040/hardware-design-with-rp2040.pdf), §2.4.1; [JLCPCB official impedance stackups](https://jlcpcb.com/impedance).
