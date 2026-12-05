# Checked RP2040 core supply routing — goal ACTIVE

2026-12-05. Source `studies/mcu-core-power.tsx`; native output `dist/mcu-core-power/circuit.json`, SHA256 `d0e347dc5ff9a3f5e771a960fc3fad3e5e39208c46a35c33803ed1560f77d5bf`. This builds on the checked clock candidate at 8be3d4d. Canonical `index.tsx`, `dist/index` and the registry receipt still describe verified 1.0.17. This is not an order-ready board or a qualified power supply.

## Result and preservation

259 traces / 311 full-stack .45 mm pad, .30 mm drill vias. All 154 selected nets / 755 selected ports pass. 779 board port findings plus the retained preflight error remain. Independent routing/placement checks report no other errors. All 343 GND pads stay in one physical component, and the separate 0.20 mm drill-to-inner-wire audit has no findings.

Exactly five 0.25 mm tracks and three economy vias join the six CTRL_CORE_1V1 endpoints: RP2040 VREG_VOUT45, DVDD23/DVDD50, C608.1, C609.1 and C611.1. The local DVDD23-to-C608 path is 1.655 mm without vias; VREG_OUT-to-C611 is 3.232 mm without vias. One branch joins an existing new rail barrel on inner1, using its full-stack connection to the inner2 trunk rather than adding a duplicate barrel.

Every previous wire, via, pad, part, source pin/net connection and CAD record remains exact. No component, capacitor value, layer count, fabrication rule or power-enable logic changes. The 293 actual placed meshes verified at the clock checkpoint retain exactly the same CAD records; this is an inherited mesh proof with an exact-record guard, not a new claim based on URL presence. J30's exact model remains missing.

The first feed enclosed C609.pin2 GND. No legal via-only or straight return spur was found in that pocket. The accepted feed reserves its existing top-side ground exit instead, restoring all 343 ground connections without another GND via. Rejected geometry and diagnostic plans are kept under `evidence/controller/mcu-*rejected*`. They are not imported by the source.

## DC screen and limits

[RP2040 datasheet section 2.10](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf) specifies a 100 mA maximum normal regulator output and 1 µF capacitors close to VREG input/output. Its larger current-limit figures are not normal load ratings. Installed C611 stays 1 µF; [Samsung's exact series page](https://product.samsungsem.com/mlcc/CL10A105KB8NNN.do) identifies CL10A105KB8NNNC as 0603, 1 µF, ±10%, 50 V X5R. Effective capacitance, ESR and startup/transient stability still require qualification; VREG_IN/CTRL_3V3 routing is unfinished.

[JLCPCB's current impedance guide](https://jlcpcb.com/help/article/user-guide-to-the-jlcpcb-impedance-calculator) uses 15.2 µm for nominal 0.5 oz inner copper, rather than the simple 17.5 µm conversion. [Its copper guide](https://jlcpcb.com/help/article/jlcpcb-copper-weight) identifies 0.5 oz as the default inner weight; the actual order stackup and tolerances must still be confirmed.

The routing-only DC model nodes actual native wire centre lines and full-stack barrels. It ignores parallel-path benefit and charges the full 1.6 mm barrel resistance per layer transition. It excludes pad spreading, solder/contact resistance, regulator tolerance and AC/transient response. The scenarios are analysis assumptions, not guaranteed manufacturing minima:

| Scenario | Outer / inner / barrel copper | Width / temperature | Drop at DVDD23, 100 mA |
| --- | --- | --- | ---: |
| Nominal hot | 35 / 15.2 / 20 µm | 0.25 mm / 80°C | 12.149 mV |
| Thin copper stress | 25 / 12 / 18 µm | 0.23 mm / 85°C | 17.168 mV |

DVDD50 drop is 1.707 / 2.639 mV in those scenarios; the regulator-to-C611 connection is 0.786 / 1.216 mV. The declared routing allocation is 22 mV (2% of 1.1 V), a design-screen budget rather than a datasheet limit. Both scenarios pass it. This does not qualify the upstream rail, total controller load, regulator stability, thermal behavior or hardware startup.

## Reproduce and inspect

With pinned dependencies and Shapely:

```
SWITCH_PYTHON=/path/to/venv/bin/python scripts/verify_mcu_core_candidate.sh
```

Every constituent build and check command has been run on the final native input. TypeScript passes. `scripts/route_mcu_core_power.py dist/oscillator-cluster-rework` regenerates the saved routes with explicit 0.25 mm copper and a reserved C609 ground-exit corridor. The guard is a router obstacle preserving space for existing GND fill; it is not a new schematic connection or an extra pour. `scripts/local_copper_router.py` supports explicit width and keeps the stronger drill-to-inner-wire requirement.

Under `dist/mcu-core-power`, review `bounded-core-verification.json`, `acceptance.json`, `ground-islands.json`, `inner-via-clearance.json`, `core-dc-screen.json`, `independent-checks.json` and the actual copper/ground image `core-power-review.png`. There are three trace style warnings (two inherited, one long non-45-degree power segment), 122 isolated-pour warnings and one missing-courtyard warning. These remain visible and are not fabrication acceptance.

## Next work

Complete the controller 3.3 V/VREG input distribution and its full load/thermal budget. The RP2040 controller is supplied downstream of SYS5V; the independent always-on power MCU is STM32L072/U97. Do not fold RP2040's core-current allowance into the isolated AON study's illustrative 20 mA budget. Qualify the autonomous auxiliary supply, PD input switch/inrush and battery protection before enabling the unqualified charger/system branches. Preserve the live-attachment interlock: STUSB4500 POWER_OK alone can be stale after detach.

The other 779 port findings, differential interfaces, exact dual-module qualification, display bridge/bias/backlight, real panel/touch cable folding and battery/enclosure fit are still open. Stock, exact fabrication stackup, transient behavior and hardware acceptance are not certified here. No registry release, progress-site publication, order, payment or merge was made for this checkpoint.
