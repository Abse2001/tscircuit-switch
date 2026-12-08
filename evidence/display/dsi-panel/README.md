> **Superseded (8 Dec 2026):** the carrier now uses the Formike KWH070KQ40-F07 panel. Its circuit is in `scripts/display_panel_netlist.py` and the routed result is described in `evidence/routing/carrier-display/README.md`. The Focus LCDs notes below are kept for reference.

# Selected DSI panel: Focus LCDs E70GA-I-MW800-CB (7 December 2026)

Selected by the user's choice of option 2 ("go with 2, pick a DSI panel"). The module has no display connector; the panel plugs into the **carrier**, fed by the module's 4-lane DSI1 on the CM4 header (RK3566 module v0.1.31 pins 175-196: `MIPI_DSI_TX1_D0..D3`, `CLK`; DSI0 is not brought out). This replaces the RGB ER-TFT070-6 panel and removes the need for a DSI-to-RGB bridge and for the RGB panel's AVDD/VGH/VGL/VCOM rails.

| Item | Value (datasheet `E70GA-I-MW800-CB.pdf`, rev 1.0 2025-03-24) |
| --- | --- |
| Panel | 7.0" IPS, 1024×600, normally black, 800 cd/m² |
| Interface | 4-lane MIPI DSI; TFT ICs EK79007AD3 + EK73217BCGA |
| Touch | Capacitive, GT911, I2C (7-bit 0x5D or 0x14) |
| Outline | 164.90 × 100.00 × 7.975 ±0.2 mm (LCM + CTP), ~209 g |
| Supplies | VDD 1.8 V (1.71-1.89 V, 0.05 mA typ); VDD 3.3 V DC/DC input (2.7-5.8 V, 140 mA typ). The panel generates its own bias rails. |
| Backlight | 33 white LEDs, 3 series × 11 parallel; IF 330 mA typ, VF 8.1/9.0/9.6 V; needs a constant-current driver |
| TFT tail | 30 pins, 0.5 mm pitch; recommended Hirose FH12S-30S-0.5SH(55) |
| CTP tail | 8 pins, 1.0 mm pitch |
| Price/stock (DigiKey, 7 Dec 2026, not reserved) | $104.40 at 1 unit, 19 in stock, Active |

**TFT pins:**

| Pins | Signal |
| --- | --- |
| 1, 2 | LEDK |
| 3, 6, 8 | NC |
| 4, 5 | LEDA |
| 7 | VDD 1.8 V |
| 9 | VDD 3.3 V |
| 10 | U/D |
| 11 | L/R |
| 12 | RESET (active low) |
| 13 | STBYB |
| 14, 17, 20, 23, 26, 29, 30 | GND |
| 15 / 16 | D0N / D0P |
| 18 / 19 | D1N / D1P |
| 21 / 22 | CLKN / CLKP |
| 24 / 25 | D2N / D2P |
| 27 / 28 | D3N / D3P |

**CTP pins:**

| Pin | Signal |
| --- | --- |
| 1, 8 | GND |
| 2 | NC |
| 3 | VDD |
| 4 | SCL |
| 5 | SDA |
| 6 | INT |
| 7 | RST |

**Carrier connectors (JLCPCB search receipts in this folder, 7 Dec 2026):**

| Tail | Part | JLC number | Stock |
| --- | --- | --- | --- |
| TFT | Hirose FH12-30S-0.5SH(55): 30 pins, 0.5 mm, bottom contact, 2 mm | C506793 | 3758 |
| CTP | Hirose FH12-8S-1SH(55): 8 pins, 1.0 mm, bottom contact, 2 mm | C596711 | 1383 |

**Linux:**
- Mainline `drivers/gpu/drm/panel/panel-feiyang-fy07024di26a30d.c` (compatible `feiyang,fy07024di26a30d`) drives a 1024×600 4-lane EK79007 panel. It uses supplies `dvdd` and `avdd`, a `reset` GPIO, RGB888 burst video, and the EK79007 init table 0x80-0x86.
- Raspberry Pi kernels build the same driver. The RK3566 uses the Rockchip DSI host.
- This panel's timings, init values and power-up delays have **not** been verified against that driver. A device-tree overlay per module is still to be written.
- Touch uses the mainline `goodix` driver.

**Open:**
- The panel is 7.975 mm deep, against 5.1 mm for the RGB assembly, so the enclosure needs about +2.9 mm.
- The two tails exit at x ≈ 44 mm (TFT, 0.5 mm pitch) and ≈ 38 mm (CTP) from the left edge, then fold behind the panel. Fold direction, contact face, reach and stiffener orientation need a mechanical check before the connectors are placed.
- The backlight current changes from 135-180 mA (RGB panel) to 330 mA, so the TPS61165 study's sense resistor and thermal margins must be redone.
- One 800-nit, DigiKey-only part at about $104 has no second source.

Outline drawing page: `E70GA-I-MW800-CB-outline.png`. SHA-256:

| SHA-256 | File |
| --- | --- |
| `4eff08b5d8be939535255db27d4ba8c5a9a5012b5d7798d4f07d66f6cd69d7fc` | `E70GA-I-MW800-CB.pdf` (from focuslcds.com/wp-content/uploads/Specs/) |
| `7b2127f010d4b228f53c2c804e2beb9aa2ddd99f76d2223955fd960d458ed325` | `E70GA-I-MW800-CB-outline.png` |
