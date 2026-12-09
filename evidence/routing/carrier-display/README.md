# Carrier MIPI DSI panel, touch and SWD pads: routed (2026-12-09)

Panel: Formike KWH070KQ40-F07 (7", 1024×600 IPS, 4-lane MIPI DSI). J120, a 30-pin 0.5 mm FPC connector (JLC C2856808), is fed straight from the module's DSI1. The design is in `scripts/display_panel_netlist.py`, the placement in `scripts/place_display_panel.py` and the routing plan in `scripts/plan_carrier_panel.py` plus `scripts/dsi_pairs.py`.

## Result

| | |
| --- | --- |
| Routed build | `dist/carrier-display/circuit.json`, SHA256 `22a659c5541f316c78f21f473934e0ebc6817df1558df7706ff066b25f4ee827` |
| Copper | 755 tracks, 922 vias |
| Hard errors | 0 |
| Unresolved port findings | 79: 43 nets that have only one pin (list in `HANDOFF.md`) |
| Planning baseline | `dist/carrier-display-parts` (parts only), SHA256 `f8e6946985b5db7feaa5867636c7dbcbb3762a91304de49a8802be6fc9fd3e24` |
| Plan | `routing-plan.json`: 149 paths and 11 re-laid tracks, 0 failures |
| Checks | `scripts/check_carrier_display.sh` passes (list below) |
| TSX project | `board/`, built to `dist/board`; `scripts/check_board_parity.py` passes against the routed build |
| Order status | **Not order-ready**: the board has no power input path yet (see `HANDOFF.md`) |

Since the first panel build this also routes the touch connector J121 (CTP_SDA/SCL on the module's I2C1, CTP_INT on GPIO27, CTP_RESET on GPIO22), the power MCU's SWD test pads (TP971–TP975), the haptic output test pads, the hub attach pull-up R2325, and the GND, CTRL_3V3 and HAPTIC_3V3 joins that work needed.

Build:

```bash
GROUND_REPAIR=1 CHANNEL_PULLUP=1 DISPLAY_STAGE=parts OUT=dist/carrier-display-parts npx tsx scripts/build_carrier_display.tsx
```

```bash
python3 scripts/plan_carrier_panel.py
```

```bash
GROUND_REPAIR=1 CHANNEL_PULLUP=1 npx tsx scripts/build_carrier_display.tsx
```

```bash
bash scripts/check_carrier_display.sh
```

Planning reads `dist/carrier-display-parts`. It replays `route-cache.json` (git-ignored) where it can; without the cache a full search takes several hours.

## What `check_carrier_display.sh` covers

- No GND or CTRL_3V3 islands.
- Each DSI conductor, panel rail, panel control line and re-laid slow line is one connected island.
- SYS_5V's open islands (U15/U222, U110, U20, U21 feeds) are exactly the same as in `dist/carrier-hdmi`. They predate the panel.
- Vias: all 922 are 0.30/0.45 mm.
- Inner-layer via clearance: at least 0.20 mm.
- Outer drill-to-track: 0 new findings (minimum 0.200 mm).
- Plane drills: at least 0.273 mm.
- `check_routing_candidate.mjs` runs.

## DSI lanes

Pairs are 0.15/0.15 mm and run on bottom and inner2. Each lane has 4 layer changes.

| Lane | P (mm) | N (mm) | P−N (mm) |
| --- | --- | --- | --- |
| D0 | 121.926 | 122.131 | −0.205 |
| D1 | 116.673 | 117.157 | −0.484 |
| CLK | 117.734 | 118.217 | −0.483 |
| D2 | 117.967 | 118.449 | −0.482 |
| D3 | 117.742 | 118.141 | −0.399 |

Notes on the lanes:
- **D0 vs CLK:** D0 is 4.2 mm longer than CLK, about 28 ps. That is far under one UI at the panel's lane rate, but the D-PHY skew budget has not been formally checked.
- **D3:** ends on top at J120 through a column reserved between J120 and L231. A serpentine (`MEANDER` in `dsi_pairs.py`) brings it to CLK's length; without it D3 was 47 mm short.
- **D3 and the bias cluster:** a fence (`D3_CLUSTER`) keeps D3 off the top layer over the bias/backlight parts.
- **Pin crossover:** D0, D1, CLK and D2 swap P and N sides at J120 (`crossover_at_J120` in the plan's report), to match J120's pin order. D3 does not.

## Re-laid tracks

The panel corridor crosses eleven existing tracks, which are re-laid under their own ids:

| Track | Old (mm) | New (mm) |
| --- | --- | --- |
| NVME_REFCLK_P / _N | 71.594 / 70.531 | unchanged (layer change replayed) |
| HDMI_DDC_SDA | 55.8 | 58.2 |
| HDMI_DDC_SCL | 55.1 | 93.1 |
| CTRL_BTN_HOME_N | 103.3 | 102.0 |
| PD_SDA | 94.2 | 97.9 |
| CTRL_BTN_DPAD_UP_N | 94.9 | 99.6 |
| CTRL_BTN_MINUS_N | 120.8 | 139.7 |
| PCIE_PERST_N | 58.0 | 56.3 |
| POWER_BUTTON_N | 129.2 | 127.9 |
| CTRL_BTN_DPAD_LEFT_N | 106.6 | 107.5 |

All of these are slow lines (I2C, buttons, reset). Exceptions and special cases:
- **DPAD_LEFT:** starts with a hand-laid stub in the PCIe RF spacing margin. Its via at (−22.3, −12.75) clears the refclk lines by 0.157 mm.
- **DDC_SCL:** is exempt from D3's spacing margin in a 1.6 × 0.5 mm box, and its last 2.2 mm into J2 is laid by hand. It is 0.1 mm wide.
- **POWER_BUTTON_N:** its inner1 hop keeps 1.2 mm off inner1 tracks. A narrower gap closed an inner1 pour pocket.
- **HDMI_PORT_CEC:** no longer gets an RF spacing margin (it is a ~400 bit/s line). Without that margin, J2.49 (backlight PWM) has a way out.

## Placement (top side only)

**Bias stage (TPS65105, U231 at (12, −41.5), rotated 180°).** The stage follows the order of U231's north pin row: VIN, SW, AVDD.
- L230's VIN pad sits over pins 3–4 and its SW pad over pins 5–6.
- D230 is to the west, with its cathode (AVDD) furthest west.
- So VIN, SW and AVDD reach their pins on top without crossing. No via can go north of the pin row, because the DSI band runs under it.

**West of U231.**
- The VCOM_SET divider (R2317, R2318, C2327) sits in a pocket over pins 10–12, under the AVDD feed.
- The FBP divider (R2315, R2316) is on U231's west edge.

**Backlight boost (TPS61165 U233, L231, D232).** These moved east of J120, to around (47, −41), beside the SYS_5V source. The area there was empty. LED_A and LED_K run back to J120 under the connector.

**C602.** The MCU decoupling cap was flipped to the top earlier.

**Y60 and C609 ground.** Their ground was a top-pour sliver, and the panel's slow lines now cross it. Each gets its own ground drop instead.

**U60.22's CTRL_3V3 via.** It keeps the outer-drill-repair position (y −22.1275); the plain replay would have moved it.

## Parts (all JLCPCB)

There are 40 parts: 29 Basic and 11 Extended. The Extended parts are:

| Part | JLC number |
| --- | --- |
| FPC connector | C2856808 |
| TPS65105 | C181658 |
| TPS2051B | C24593 |
| TPS61165 | C58756 |
| BAT54S | C8592 |
| 4.7 µH inductor | C78804 |
| 22 µH inductor | C83454 |
| 348k resistor | C25780 |
| 499k resistor | C25793 |
| 205k resistor | C26997 |
| 1.1 Ω resistor | C2930139 |

Vias use the cheapest JLC rule: 0.30 mm drill, 0.45 mm pad, none in pads.

## Open items (before an order)

- **Panel VDD:** the datasheet's pin table labels pins 28/29 "VDD(1.8V)", but its electrical table gives 3.0–3.6 V. 3.3 V is used. Confirm with Formike.
- **Mechanics:** FPC pin-1 orientation and contact face, and the tail fold, need checking against a sample.
- **Straps:** U/D low and L/R high set the scan direction; confirm on the first panel. STBYB is tied high.
- **Backlight:** 182 mA set by 200 mV / 1.1 Ω (the panel spec is 180 mA, 8.4–10.2 V). The TPS61165's thermal margin at this load has not been rechecked.
- **VGH headroom:** VGH is 17.8 V from the doubler with about 1 V of headroom. Check it under load.
- **Touch:** J121 is wired (I2C1, INT, RESET, 3.3 V), but its pin order against this panel's CTP tail has not been checked on a sample.
- **Signal integrity:** impedance, loss and reference crossings of the DSI lanes are unreviewed. So is the skew budget.
- **Linux:** the panel driver and timings are not verified.
- **Remaining findings:** the 79 port findings are 43 one-pin nets (unused hub ports, battery and charger control, stick inputs and others), not panel nets.
