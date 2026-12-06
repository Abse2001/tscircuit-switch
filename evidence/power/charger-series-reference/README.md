# Series-reference charger startup study — not installed

The carrier remains checkpoint `015719d`: 551 tracks / 604 vias / 264 unresolved port findings, native SHA256 **4e3fa9959d523a8a80e58b17eaeee4364f7614ff13c2fc5da7d3b0da0a94067b**. No carrier source, routing, charging, enable, module pin or model changes are applied. This is a separate, unrouted seven-part fixture, not a complete charger or accepted cold-start solution.

The previous `studies/charger-startup-limit.tsx` uses a lightly biased TLV431A whose accuracy was specified at a different cathode-current condition. This alternative uses **TI REF3312AIDBZR / C183104**, a series reference with no shunt minimum-bias requirement. Its native DBZ graph is IN1→`CHG_REGN_BOUNDARY`, OUT2→1.25 V reference, GND3→GND. It is supplied from charger REGN, never raw USB VBUS. Supplier identity and pin map are verified independently against TI's current datasheet. No assembly stock, price or reservation is claimed.

## Editable fixture and actual geometry

`studies/charger-series-reference.tsx` uses the genuine supplier import, four existing supplier resistor models and two existing 1 µF C15849 capacitors. The divider retains `(1k + 1k) || 47k` above the ILIM node and 10k below. Input and output each have nominal 1 µF. Effective capacitance under bias/temperature/aging remains unqualified; the reference's specified output-capacitance range is 0.1–10 µF.

Native PCB SHA256 **ee54a14129355b5c88d81f32145f2af9d7dc5fe08bd2e967aacc40355c30d28b**; schematic SHA256 **36080f8e8cd5a27b7f3a707553782a37655ff7b694f6a6bf3e0fe92bed76695c**. Both build with seven components and zero native errors; PCB has 15 conductive pads. Typecheck passes. All seven placed meshes actually load, using three distinct supplier assets, with zero failures. This does not increase the carrier's 295 loaded meshes or resolve its missing exact J30/U62 models. STEP references are not a completed STEP/assembly-fit conversion.

See [native schematic](../../../dist/charger-series-reference/schematic.png), [native fixture placement](../../../dist/charger-series-reference/pcb.png), [mesh proof](placed-meshes.json) and [native graph/DC screen](dc-and-graph-review.json). Placement is a review fixture, not a compact power layout. Raw supplier payload and TI simulation packages stay outside the repository; converted import and source/hash receipts are included.

## Conditional DC result

The native-derived divider has top equivalent 1918.367347 Ω, ILIM Thevenin resistance 1609.589041 Ω and nominal **1.048801370 V** output. Its nominal divider current is about 104.88 µA; REF33's full-temperature maximum quiescent-current specification is 8.5 µA. Available charger REGN current for this branch is not established by subtracting those values from an assumed regulator rating.

| Screen | Corners | Calculated ILIM minimum | Calculated ILIM maximum |
| --- | ---: | ---: | ---: |
| 25°C static allowance | 64 | 1.041194234 V | 1.056341454 V |
| Full-temperature conditional allowance | 64 | 1.036019494 V | 1.061549621 V |

Both lie within the **nominal** 1–1.08 V bootstrap-control window described for BQ25798. They are not a guaranteed complete hardware window. The second screen uses the entire 165°C span ×30 ppm/°C as a conservative box-drift allowance, not an assumed local temperature slope. It adds initial accuracy, a line/load allowance and all ±1% resistor / ±1.5 µA pin-loading corners.

Limits matter: the REF33 full-temperature line/load rows are typical, while their maximum bounds used here are specified at25°C. BQ's ±1.5 µA leakage test is at4 V, not specifically at1.05 V. Resistor TCR/aging, actual ADC error and sample aperture, minimum-setting current accuracy and complete input load are not established. REGN4.6–5.2 V is an envelope from two datasheet test cases, not a universal operating guarantee. The report records these conditions explicitly. A nominal 100 mA programmed minimum is not a guarantee of 100 mA total connector consumption, and does not authorize a whole-system power budget.

## Unmodified vendor model: nine solved cases, two not accepted

TI's 2011 REF3312 version1.0 model is kept unmodified and hash-verified. It predates the current2026 datasheet. It is not a BQ25798 converter, ADC, REGN regulator or process-corner model. Eleven cases include supply ramps, 0.1/1/10 µF output capacitance, positive/negative assumed pin leakage, nominal model temperatures and input removal.

Nine cases solve without the monitored convergence warnings; their settled modeled ILIM values remain between1 and1.08 V. Two cases are explicitly **not accepted**:

- `slow_5p2V`: transient aborts at about4.574 ms, before the requested150 ms stop, with a timestep failure at a model-internal node.
- `branch_limited_1mA_5V`: reaches40 ms but reports gmin stepping. In that unaccepted trace the input remains around1.8 V and ILIM stays far below1 V; the hypothetical1 mA branch does not demonstrate startup. A small settled current is not sufficient evidence of a small startup-current requirement.

[Numeric model results](spice-review.json), [sampled waveforms](reference-waveforms.png) and all own netlist templates/logs preserve those outcomes. No model was tuned to force a pass. Successful cases also use ideal boundary sources: the fast input and input-removal ampere-scale capacitor-current spikes are artifacts of ideal imposed voltage ramps and the lumped capacitors, not predictions of real REGN current. The solved1 ms case draws about15.49 mA transiently at that ideal boundary versus about108.6 µA settled. Actual gate-drive reserve, REGN ramp/current limit, capacitor charging and reverse discharge still need qualification.

## Fault and integration gates

The settled ideal-reference fault screen is **not fail-safe**. Bottom-divider open, a top-divider short or reference IN-to-OUT failure can raise ILIM above the bootstrap window; some reference-high cases also leave its specified regulation-voltage range. Other opens/shorts yield expected HiZ or retain the nominal ADC bin. These calculations are not actual charger fault tests. Do not connect this fixture to the carrier as an accepted current limiter.

Next qualify ADC/startup margins and an independent source-current/protection policy, reference and resistor faults, controlled enable/fallback behavior for detach/reset/watchdog, current transitions after a verified contract, and the real REGN/AON/system load budget. Keep CE charging disabled and heavy loads off until that architecture is qualified. The original default-disabled charger study remains unchanged. Both-module boot/current/mating, global rails, USB electrical timing, RGB bridge/panel power/folded-ribbon mechanics, missing exact CAD and complete routing/DFM remain open. Nothing currently requires a user decision; independent engineering can continue.

## Reproduction

```sh
# Fetches anonymous supplier data, stores raw payload privately, emits converted import.
NODE_USE_ENV_PROXY=1 node scripts/import_charger_series_reference.mjs
node --import tsx scripts/build_charger_series_reference.tsx
npm run check
NODE_USE_ENV_PROXY=1 node scripts/verify_charger_series_reference_cad.mjs
# Obtain TI SBOM230 separately; verify hashes from model-provenance.json.
# REF3312_MODEL_PATH may point to its unmodified REF3312.LIB.
/workspace/switch-python/bin/python scripts/simulate_charger_series_reference.py
python3 scripts/analyze_charger_series_reference.py
MPLCONFIGDIR=/tmp/switch-matplotlib XDG_CACHE_HOME=/tmp/switch-font-cache /workspace/switch-python/bin/python scripts/plot_charger_series_reference.py
```

Simulation requires the existing libngspice/XSPICE setup described in `scripts/run_ngspice_shared.py`; NumPy/Matplotlib are needed for waveforms. Convergence failures remain recorded, not converted into accepted cases. Re-import deliberately refreshes supplier data and must be reviewed if hashes or geometry differ.

Primary sources checked2026-12-06: [TI REF33 SBOS392I](https://www.ti.com/lit/ds/symlink/ref33.pdf), [TI BQ25798 SLUSDV2C](https://www.ti.com/lit/ds/symlink/bq25798.pdf), [LCSC C183104 identity](https://www.lcsc.com/product-detail/Voltage-Reference_Texas-Instruments-REF3312AIDBZR_C183104.html), and the anonymous EasyEDA component response. Primary PDFs are hash-pinned in `primary-sources.json`; the current reference electrical table was visually inspected to distinguish typical from maximum columns.

Goal ACTIVE. Not order-ready. Root/publication receipts remain1.0.17; no site/registry release, order, payment or merge.
