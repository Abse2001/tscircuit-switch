# ER-TFT070-6 backlight driver: isolated default-off study

Editable source: `studies/panel-backlight.tsx`. Native: `dist/panel-backlight/circuit.json`, SHA256 **94c80440a1432667de8bd6aba1c38ae7616e41801a79b7c3a128b6d0500ffb5e**. Eight actual supplier parts, zero tracks/vias/native errors. PCB and schematic SVGs were rendered and visually inspected. Placement is spread for review; there is no accepted switching-loop PCB layout. The accepted 498-track carrier remains byte-identical. No panel placeholder, raw USB-C connection, upstream battery connection or MCU enable was installed.

## Concrete topology

| Reference | Exact part / supplier | Function |
|---|---|---|
| U196 | TPS61165DBVR / C58756 | Boost LED current controller, SOT-23-6 |
| L196 | SWPA6045S220MT / C83454 | 22 µH nominal; bias/temperature behavior unqualified |
| D196 | PANJIT SS16-PEC / C263359 | 60 V Schottky candidate; transient/thermal checks pending |
| C1960/C1961 | Murata GRM31CR71H475KA12L / C77096 | 4.7 µF nominal, 50 V, input/output; effective capacitance pending |
| C1962 | TCC0603X7R224K500CT / C344195 | 220 nF compensation candidate |
| R1960 | Yageo RC0603FR-071R5L / C245932 | Actual 1.5 Ω ±1% current-sense part |
| R1961 | 0402WGF1003TCE / C25741 | 100 kΩ CTRL pull-down; no MCU driver |

U196 SOT-23 pins: 1 VIN to protected-5 V boundary; 2 CTRL pulled down; 3 SW to inductor/diode anode; 4 GND; 5 COMP through C1962 to GND; 6 FB to the LED_K boundary and R1960. Diode cathode feeds the LED_A boundary and output capacitor. **LED_K is not GND:** its return passes through R1960. Boundary labels are not physical connector mating or verified ribbon paths.

The exact selected panel datasheet p10 lists three LEDs in series, nine parallel groups, **135 mA typical / 180 mA maximum total**, and forward voltage 9–10.2 V at 180 mA. A 1.5 Ω nominal resistor sets 133.33 mA at the driver's nominal 200 mV reference. Do not multiply the current by nine. Uniform branch current is not established by dividing total current by nine.

The primary [TI SLVS790E datasheet](https://www.ti.com/lit/ds/symlink/tps61165.pdf) is hash-receipted in `source.json`. Its SOT-23 pin table, recommended conditions, electrical table and operating sections were checked. VREF is 196–204 mV; the switching current-limit minimum is 0.96 A under the specified conditions, and SW open-LED trip is 37–39 V. Use the electrical-table minimum 37 V when assessing operating headroom, despite the application text calling 38 V a minimum. The 3 V operating minimum must not be replaced with its lower UVLO threshold. This study instead specifies a future protected 4.75–5.25 V input boundary; that source does not exist on the carrier yet.

## What the calculations establish

`review.json` records 24 sense corners using ±1% resistance, a catalog ±200 ppm/°C sensitivity and assumed local resistor temperatures -40/25/125°C. Conditional current is **126.84–140.18 mA**, and maximum resistor dissipation is **28.60 mW**. These are reference/resistance arithmetic, not complete guaranteed LED-current bounds: feedback-bias maximum, self-heating, actual resistor derating and PWM accuracy remain unqualified. The nominal 100 mW part rating is not accepted as temperature-independent capacity.

Sixty-four boost corners use assumed protected-input 4.75/5.25 V, panel 9/10.2 V, diode drop 0.3/0.7 V, efficiency 75/90%, effective inductance 12.32/26.4 µH and switching frequency 1/1.5 MHz. Maximum calculated peak inductor current is **0.520 A**, below the specified 0.96 A switch-limit minimum in this conditional calculation, and idealized duty stays below 90%. The effective-inductance low endpoint assumes -20% tolerance and a further 30% bias reduction, not a verified Sunlord bias curve. Efficiency is an assumption rather than a loss model. These results do not qualify startup, discontinuous operation, stability, EMI, transient behavior or actual available output current.

## Fault and integration gates still open

CTRL low stops switching after the required shutdown interval, but **does not isolate the output**: input still reaches the LED array through L196/D196. TI explicitly requires LED forward voltage above maximum input for dark shutdown. The panel's 9 V minimum is specified at 180 mA; it is not a proof of darkness at low leakage current, temperature or a shorted-LED fault. Upstream load isolation, fault behavior and control sequencing remain to design.

Open-LED protection monitors SW and FB over switching cycles and then latches the converter off until CTRL is toggled. The 37–39 V SW threshold protects the driver; it does not establish a safe fault voltage for this roughly 10 V panel, ribbon or connector. A 50 V capacitor or 60 V diode rating alone is not panel protection or an overshoot qualification. Output short circuit also has the direct input/inductor/diode path. The independent input protection and required panel-fault voltage/current bounds remain open before carrier integration.

Effective input/output capacitance, including bias/temperature/tolerance and open-LED stress, must be checked against the driver's requirements. COMP=220 nF follows the application example but does not establish closed-loop stability for the chosen components and parallel LED panel. Actual Sunlord/PANJIT/Yageo/Murata primary curves, heat near the panel/battery, PWM startup/mode selection, IO-off behavior and tight switching-loop placement/routing remain unqualified. No simulator was run; ngspice was unavailable in this environment. No new user decision is needed to continue independent qualification/routing work.

## Verification and recovery

```sh
NODE_USE_ENV_PROXY=1 node scripts/import_backlight_parts.mjs
npx tsx scripts/build_panel_backlight.tsx
python3 scripts/recover_auxiliary_supplier_models.py dist/panel-backlight/circuit.json evidence/display/backlight-driver/supplier-geometry.json 'Isolated eight-part backlight study; not connected to carrier'
node scripts/verify_panel_backlight_cad.mjs
python3 scripts/verify_panel_backlight.py
npx tsc --noEmit
```

These stages passed individually. All **8 placed meshes / 7 distinct actual supplier geometries** loaded with finite vertices and valid triangle arrays; none is a bounding-box substitute. Six geometries were reused from the durable bundle, one actual sense-resistor model was recovered. Its supplier response was gzip-compressed; initial UTF-8 decoding failed, then explicit gzip decoding recovered the actual OBJ and the placed-load check passed. The generic recovery script now handles compressed new responses without changing existing mesh files. Raw supplier payloads remain outside the repository; only attributed conversions and public meshes are saved. Carrier mesh count remains 295 with exact J30/U62 missing.

The study is **not integrated, routed, hardware-accepted or order-ready**. Canonical registry files/site remain unchanged. Keep the goal active; close fault/part qualification and continue the next carrier route clusters before a substantial push.
