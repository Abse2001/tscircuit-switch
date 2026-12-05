# USB audio supply and crystal routing

Verified geometric checkpoint:482tracks/484full-stack.45/.30mm vias/412unresolved findings;17tracks/12vias added to6509c7c,34fewer findings. All177selected nets/957ports,346GND,72controller3V3 and all earlier supply/control graphs connect. All old465tracks/472vias, parts/pads/poses/values/pin-net/enable assignments and CAD are exact. Pours recalculate at unchanged rules. Canonical root/build/registry remain verified1.0.17. Not order-ready.

Current editable source is `studies/usb-audio-supply-clock.tsx`; native `dist/usb-audio-supply-clock/circuit.json` SHA256`ce519b6fb57a7d844fc315e541d5659c3950225c8a68b8992f36a57876ab766e`. Run `SWITCH_PYTHON=/workspace/switch-python/bin/python bash scripts/verify_usb_audio_supply_clock.sh`. At this checkpoint its typecheck/native/full-check stages ran separately, followed by the supplemental interface review and corrected plots, avoiding another successful native build. The exact scope, independent/native DRC, all rails/ground, drill gates, display audit,295real-mesh loads and both layer plots pass.24style/227isolated-pour/1courtyard warning and unrouted preflight remain; floating copper and PTH/manufacturing closure remain open.

## Supply and clock changes

Five USB_PORT3_VBUS branches connect U20.OUT3, C212, C705, codec U70.VBUS, headphone LDO U73.IN and C753. Major feeds are17.557/39.616/63.053mm at.40mm, each two-via; local codec1.942mm/.30mm and LDO-cap2.200mm/.30mm branches are top-only. These long inner-layer power feeds require actual current/thermal/PDN/regulator/input-bypass qualification; no improved power performance is claimed. The source SYS5V remains unqualified, with all startup/enable behavior unchanged.

Two USB_PORT7_VBUS branches connect U21.OUT3 to C216 and the already-routed STM32 VBUS-sense divider. The23.710mm cap feed uses.40mm/two vias; the98.867mm sense feed uses.20mm/top-only. The latter is a long digital sense route, not an accepted signal/noise/latency/firmware implementation.

Six.15mm top-only clock branches connect the existing PCM2912A XTI/XTO pins, exact ABLS2-6.000MHZ-D4Y-T crystal,1Mohm feedback resistor and two22pF load capacitors. Each cap branch is3.700mm; crystal-to-feedback branches6.099/6.378mm; codec-to-feedback branches2.641/2.637mm. All six have zero vias. Adjacent-main-GND projection audit finds2.331mm unsupported of25.156mm total clock centerlines. This is a reference deficiency diagnostic, not oscillator acceptance. Existing controller USB reference metrics do not worsen.

The thirteen-path supply/clock candidate initially strands13GND pads in four groups (333/346main). Its rejected native is compressed/hash-pinned with the measured ground graph. Four.25mm ground tracks/four stitches from U70.6, C212.2, U70.28(TEST0strap) and U70.25 to actual main inner1 restore346/346. The planner uses this frozen feedback, not the later live board. No clearance relaxation or old-copper removal occurs.

## Electrical boundary

Primary-source receipts cover TI PCM2912A, TLV755P and TPS2054B, ST STM32L072 and Abracon ABLS2. Abracon PDF was verified through web access; direct download returned403, so no local PDF hash is claimed. `interface-review.json` verifies exact parts, clock nets, TEST0/TEST1 and POWER straps, and actual PA10 divider topology.

TI's codec clock requirement is6MHz±500ppm with feedback and crystal-dependent loading. Abracon specifies18pF load and100ohm maximum ESR at6MHz. Two nominal22pF capacitors give11pF simple series load; assuming±5%, an additional effective6.45–7.55pF would be needed to reach18pF. This is not a measured parasitic value. Pin/board capacitance, motional parameters, ESR/drive, startup, load pulling, tolerance/stability/aging, temperature and audio/USB operation remain unqualified. No capacitor change is justified from this arithmetic alone.

Codec POWER is high from its internal VCCP rail, declaring500mA; TEST1high and TEST0low remain unchanged. Declaration is not a port current budget. TPS2054B500mA continuous rating is not a500mA fault ceiling; source and shared-package/fault limits remain to close. Headphone load, bypass/stability, inrush and upstream supply capacity need allocation and verification.

The existing sense receiver is U97 STM32L072CBT6 PA10/pin31(FTf), separate from RP2040U60.33kohm/82kohm with assumed±1% and4.75–5.25V gives3.367–3.765V at the sense node. ST's powered FTf range has conditions: internal pullup/pulldown must be disabled above VDD+.3V. Firmware, brownout/unpowered behavior, leakage/injection, transients and thresholds remain unaccepted. No5V-tolerance assumption is made for arbitrary MCU pins.

## Preserved and pending work

All295real supplier meshes still load,0failures; exact J30APCI0146-P001A and U62TLV75533PDYDR are still missing. True panel remains; STEP/folded ribbons/mating/bezel/touch/cavity remain unaccepted. No new model reference substitutes for a real model.

`evidence/module-qualification` now preserves the static VCCIO6/3V3/SD-limit review previously held locally, with exact module-reference/BOM guards and a hashed Linux IO-domain binding receipt. It is a partial electrical screen, not functional compatibility.

Port6/7enable/fault research is inactive in `evidence/power/usb-switch-cluster/STATUS.md`. The tested U10.39escape fails complete routing, including the bounded four-via trial. No partial control path is applied. A receipt-writing NameError after failure is documented and corrected; the search was not silently promoted. Its first seven supply paths are the frozen seed for this separate complete supply/clock plan. Successful planners reproduce identical semantic paths, and four ground plans reproduce byte-identically from frozen feedback.

Next: qualify/improve the long supplies and oscillator loop/reference, USB pair/fanout and hub control escapes; protected battery/PD/charger/AON/qualified5V; exact module current/voltage/function/sequence/mating/boot and SSD/storage; display bridge/bias/backlight and mechanical/fabrication closure. Board-only and hardware acceptance remain separate. No order/payment/merge/site/registry publication. No user input currently blocks independent work.
