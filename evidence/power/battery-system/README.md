# Battery system (carrier-power layer)

Single-cell Li-ion power for the whole board, charged from the USB-C port. Top-side parts only, in the strip
south-west of the module (x -96.5 .. -22.5, y -47.3 .. -31.7), beside the cable notch.

```
USB-C VBUS (5-20 V) ──► U300 BQ25798 buck-boost charger / power path ──► BAT_SYS (3.5-4.2 V)
                              │ BAT pins                                      │
   J98 JST PH 2.0 (+ SP301/SP302 solder pads) ── pack + ──────────────────────┘
        pack - ── Q300 AON7544 (reverse-polarity FET in the return) ── GND
   U304 MAX17048 fuel gauge on the pack node (I2C)
BAT_SYS ──► U301 TPS61288 boost, 5.2 V ──► U302 TPS22965 ──► SYS_5V   (audio, display, USB, hub ...)
        │                              └─► U305 TPS22965 ──► MODULE_5V (CM5 connector J1.77-87)
        └─► U303 TLV75533 ──► AON_3V3 (power MCU, always on)
```

| Block | Part (JLC) | Notes |
|---|---|---|
| Charger | U300 BQ25798RQMR (C2876593), L300 2.2 µH APH1040 (C5349609) | 1S, 750 kHz (PROG 4.7 k). Input limit 1.9 A by ILIM_HIZ (100 k / 100 k from REGN). Default charge current 1 A, raise over I2C. D+ tied to D-. No input FETs (ACDRV grounded), no ship FET (SDRV 1 nF). TS: 5.1 k / 30 k + 10 k NTC TH300 on the board (solder the pack's NTC there instead if it has one). STAT drives LED D300. |
| Battery input | J98 JST PH 2.0 mm 2-pin (C53055418), SP301 (+) / SP302 (-) 2.5 mm solder pads, Q300 AON7544 (C315567) | **Pin 1 = +, pin 2 = -** (the usual PH pack wiring, but packs differ: check with a meter before plugging in). A reversed pack leaves Q300 off. PH contacts are rated 2 A: for a pack that will be loaded harder, solder its leads to SP301/SP302. |
| Fuel gauge | U304 MAX17048G+T10 (C2682616) | I2C 0x36, Linux `max17040_battery` driver. |
| 5 V boost | U301 TPS61288 (C7498841), L301 2.2 µH (C5349609), 8 × 22 µF | VOUT = 0.6 V × (1 + 100 k / (15 k ‖ 100 k)) = 5.20 V. |
| Load switches | U302, U305 TPS22965 (C122837) | CT 10 nF. ON (and the boost's EN) = PACK_BUS_EN: 100 k pull-up to AON_3V3 (on by default), the power MCU (U97.25) can pull it low to switch the 5 V rails off. |
| Always-on 3.3 V | U303 TLV75533PDBVR (C404027) | From BAT_SYS. |

I2C: the charger (0x6B) and the gauge (0x36) sit on the module's I2C1 (GPIO2/3, J1.58/56), the bus the touch panel
uses (CTP_SDA / CTP_SCL), so Linux reads charge state, current and percentage directly.

## Files

- `scripts/power_netlist.py` → `netlist.json` (parts, nets, JLC numbers); `scripts/import_power_parts.mjs` (footprints)
- `scripts/build_power_fixture.tsx` → `footprints.json`; `scripts/power_layout.py` → `placement.json`
- `scripts/plan_carrier_power.py` + `plan_carrier_power_jobs.py` → `routing-plan.json` (checked copper)
- `studies/carrier-power.tsx` (the layer), `scripts/build_carrier_power.tsx` → `dist/carrier-power/`

J98 keeps its name and nets (LIPO_1S_POS_ISOLATED / LIPO_1S_NEG_ISOLATED) with a new footprint, and every new part is
appended after the existing ones, so the ids the saved routing phases rely on do not move.

## Copper

- Charger and boost power stages are laid by hand: short necks out of the QFN pads, then 0.7-1.2 mm traces.
- Battery + and BAT_SYS each run as a 2 mm bottom-layer trunk with 4-6 vias at each end.
- Battery - returns through Q300 on a 1 mm top trace; Q300's source drops into the inner1 ground plane.
- SYS_5V, MODULE_5V and VBUS are searched across the board (0.6-1.0 mm, doubled vias on the 5 V rails).

## To check before relying on it

- Pack polarity on the PH plug (see above).
- Charge current (default 1 A) and the input limit suit a 10 Ah pack and a 5 V / 2 A source; both are register
  settings on top of the hardware limit.
- The STUSB4500 on the port is unprogrammed: whatever voltage it negotiates (5-20 V) the charger accepts.
- Switching the board off needs power-MCU firmware to drive PACK_BUS_EN low; without it the rails are always on.
- A Linux driver for the BQ25798 (`bq25798` is not in every kernel; `bq2579x` patches exist) is not confirmed.
