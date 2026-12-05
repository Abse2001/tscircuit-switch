# Whole-carrier power and runtime budget: incomplete

This screen preserves the accepted carrier (498 tracks / 522 vias / 376 findings) unchanged. Run `python3 scripts/screen_system_power_budget.py`; optional plot uses `python3 scripts/plot_system_energy_budget.py` in an environment with NumPy and Matplotlib. The script pins the carrier and official CM4 datasheet hashes, checks LDO versus switching-converter current arithmetic, propagates missing loads and rejects duplicate unknown leaves. No unknown mode total becomes zero or a complete estimate. See `budget.json` and `energy-sensitivity.svg`.

The current 24-rail/13-functional-path topology was also re-audited with `python3 scripts/audit_carrier_power_ledger.py dist/hub-control-escape/circuit.json`; `topology.json` retains all nine missing source functions. The old ledger output is preserved. No full board reroute/build is required for this read-only arithmetic change.

Ten mode budgets cover CM4 and RK3566 boot, idle, gaming, charging while running, and suspend. All remain **incomplete**. Needed load profiles include module base/peak/inrush, module-derived peripheral supplies, hub/radios, controller/haptics, audio, NVMe, RGB bridge/panel bias, backlight and the AON/PD/charger system. Each chip's multiple supply pins must be grouped as one actual load; switches and regulator capacities must not be substituted for consumption. Charging while running needs a separate input-power/charger allocation and source-transition model, not just a battery discharge sum. The RK module profile is unknown; no CM4 consumption value is assigned to it.

The [official CM4 datasheet](https://datasheets.raspberrypi.com/cm4/cm4-datasheet.pdf), §§5.3–5.4, gives typical idle 0.4 A and operating 1.4 A, dependent on software/workload. Its external 3.3 V and 1.8 V output loads are excluded. These are illustrative typical cases, not measured gaming averages, boot peaks or minimum draw. For a module-input envelope already including external loads, those loads must not be added again.

| Conditional CM4 example | Added SD 3.3 V current | Partial 5 V module current | Ideal mean per positive contact |
|---|---:|---:|---:|
| Typical operating module only | 0 A | 1.400 A | 0.233 A |
| Plus hypothetical SD load | 0.400 A | 1.693 A | 0.282 A |
| Plus conditional SD limit upper endpoint | 0.502 A | 1.768 A | 0.295 A |

The last two rows assume 90% internal conversion efficiency and omit other module-output loads. The 0.502 A is the earlier resistor/formula current-limit screen, **not expected SD consumption**. None is a complete or accepted operating point. The third case leaves only about 0.032 A below the six-contact nominal balanced sum, without qualification of actual sharing, temperature, tolerance, peaks or the remaining loads. An illustrative distribution of one 30 mΩ and five 90 mΩ contacts carries 0.675 A in the lowest-resistance contact at 1.8 A total. This is a sensitivity example, not a guaranteed resistance distribution; the manufacturer specifies a maximum, not a minimum or matching bound. The [connector review](../../module-qualification/connector-fit/README.md) records the exact part identities and unresolved cross-brand mating.

## Energy implications

Using the development assumption of a 10 Ah, nominal 3.7 V pack gives 37 Wh before conversion/cutoff/aging effects. At assumed 90% energy efficiency:

| Illustrative output load | Conditional runtime | Conditional capacity for 6 h | Conditional capacity for 8 h |
|---|---:|---:|---:|
| CM4 typical operating alone, 7 W | 4.76 h | 12.61 Ah | 16.82 Ah |
| Same plus assumed 2 W auxiliaries | 3.70 h | 16.22 Ah | 21.62 Ah |
| Same plus assumed 4 W auxiliaries | 3.03 h | 19.82 Ah | 26.43 Ah |
| Same plus assumed 6 W auxiliaries | 2.56 h | 23.42 Ah | 31.23 Ah |

These do not prove a hard lower runtime bound, establish a battery requirement, or select a larger pack: software/workload may draw less or more, and actual battery dimensions, discharge curve, wiring, PCM, cell temperature and cutoff are unqualified. They show why 6–8 hours at the typical operating example cannot be promised from a 10 Ah pack before measuring or justifying the full average load. The target pack capacity remains 10 Ah or more; no cell-count, chemistry or enclosure change is applied. A 2S pack's Ah is not energy-equivalent to 1S, and would require a different qualified charger/power design.

The next engineering decisions should use a populated load profile, explicit brightness/audio/radio/USB operating policy, supply-loss and low-battery current model, and mechanical energy envelope. Independent SD power could remove part of the module-output load but requires IO sequencing/back-power qualification; this audit does not silently install it. Existing unqualified power circuits remain disabled. Not order-ready; board-only order acceptance and later hardware tests remain separate.

## Selected panel: actual source contribution

The exact [ER-TFT070-6 datasheet](https://www.buydisplay.com/download/manual/ER-TFT070-6_Datasheet.pdf), page 10, was visually inspected and hash-pinned. Its backlight is **three LEDs in series in nine parallel groups**. The stated 135 mA typical / 180 mA maximum is total backlight current, not 180 mA per group. Forward voltage at 180 mA is 9 / 9.6 / 10.2 V min/typ/max, giving a 1.836 W voltage/current table endpoint. DVDD normal current is 15 mA typical / 25 mA maximum, with 3.0–3.6 V operation; the 3.6 V ×25 mA endpoint is 0.090 W. This does not bound all display power: AVDD/VGH/VGL load currents, touch, RGB bridge and conversion losses remain unqualified. The VCOM row still has a contradictory 3.4 V minimum versus 3.2 V typical; no voltage is selected from it.

At hypothetical LED-driver 85% and DVDD-regulator 90% efficiency those two table endpoints alone contribute 2.26 W input. This is a conditional design screen, not an accepted simultaneous complete-system maximum. LED_K needs the selected driver's regulated current-return path; silently grounding it would bypass a low-side sense/current sink. A candidate single-channel TPS61165DBVR/C58756 is catalogued by [TI](https://www.ti.com/product/TPS61165) and [JLCPCB](https://jlcpcb.com/partdetail/TPS61165DBVR/C58756), but has not been installed or selected: its 38 V open-LED protection, actual 3 V minimum input, shutdown feed-through, external diode/capacitor requirements and panel-fault limits need detailed qualification. The 1.2 A switch limit is not LED output current or a guaranteed available 1.2 A output. No driver circuit is accepted by this budget.
