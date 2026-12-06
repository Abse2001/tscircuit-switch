# Module-to-hub USB channel review — no order acceptance

This read-only review uses the unchanged checkpoint `461e19a` native circuit, SHA256 **6393981b03abde5536a3b7930b9b6f2b6a56fa5326d5603700104783acc31eaa**. No carrier copper, component, pad, model, power, or enable logic changes are applied. The board remains 551 tracks / 604 vias / 264 unresolved port findings. Goal ACTIVE.

## Actual channel topology and length

The native source component is **TS3USB221ERSER**, not the TS3USB221A variant. Its port-1 path, when enabled with select low, is:

| Polarity | Module connector | Mux common | Mux port 1 | USB2517I-JZX upstream |
| --- | --- | --- | --- | --- |
| D− | J2.3 (absolute 103) | U50.7 | U50.2 | U10.58 |
| D+ | J2.5 (absolute 105) | U50.8 | U50.1 | U10.59 |

The audit checks actual source-net membership, native trace endpoint port IDs, same-coordinate wire/via transitions and matching native through-barrel records. This verifies the carrier's intended routing topology; it is not proof of module compatibility or physical mating. The mux remains default-disabled by its existing OE pull-up. Port 2 recovery has no routed destination.

| Carrier section | D− wire length (mm) | D+ wire length (mm) | D− minus D+ (mm) | Vias per leg |
| --- | ---: | ---: | ---: | ---: |
| Module to mux | 27.108782370 | 24.512358995 | 2.596423375 | 2 |
| Mux to hub | 29.909346513 | 26.941650795 | 2.967695718 | 4 |
| Combined | 57.018128883 | 51.454009790 | **5.564119093** | **6** |

The two mismatches add. Equal six-via counts add equal nominal 9.6 mm vertical distance per leg using the current 1.6 mm board thickness, and do not cancel the horizontal mismatch. That vertical number is not a via model or an accurate fabrication layer-centre length. These pad-centre measurements exclude module PCB routes, connector internals, mux/package internals and hub package. No delay-per-mm or full-channel skew acceptance is assigned. TI specifies load-dependent switching-path RC and separate skew characteristics; those are not interchangeable with a PCB length budget.

## Public calculator results and limits

Public parameters were refreshed on 2026-12-06. The standard 7628 outer-to-plane dielectric remains 0.2104 mm / Er4.4; 3313 is 0.0994 mm / Er4.1 and 1080 is 0.0764 mm / Er3.91. The live outer 1 oz/preferred 0.5 oz-base configuration supplies 1.6 mil conductor thickness, 0.5 mil base-to-top taper reduction and mask 1.0/0.6/1.0 mil, Er3.8. No order stackup is selected. See [parameter receipt](stackup-refresh/public-parameters.json).

The public JLC calculator now returned a correlated nominal **88.677255824 Ω** for the 0.25 mm base-width / 0.15 mm gap coated differential microstrip on 7628. This is the calculator's uniform-reference model, not extraction of this board. The query matches its model, request identifier and dedicated websocket channel. The server returns a different argument hash than the submitted JSON hash; that difference is recorded explicitly. Current public frontend accepts results by request identifier/model. Private raw transport payloads and ephemeral identifiers are not published. Earlier attempts included HTTP503 and overstrict hash-correlation rejections, and supplied no accepted calculation result. The initial `calculator-probe.json` is historical; use the case receipts below.

| Public stackup | Base width (mm) | Gap (mm) | Nominal model impedance (Ω) |
| --- | ---: | ---: | ---: |
| JLC04161H-1080 | 0.250 | 0.150 | 60.794 |
| JLC04161H-3313 | 0.250 | 0.150 | 68.649 |
| JLC04161H-7628 | 0.225 | 0.150 | 92.218 |
| JLC04161H-7628 | 0.250 | 0.150 | 88.677 |
| JLC04161H-7628 | 0.275 | 0.150 | 85.462 |

The 0.225/0.275 mm cases are exploratory width sensitivity, not a fabrication tolerance guarantee. Different stackups are alternatives, not accepted substitutes. Public model mask/taper parameters still differ from the static guide defaults. Calculator results do not qualify finite GND windows, coplanar copper, unequal escapes, actual tapers, drilled transitions, package loading, eye opening or operation with either module.

## Wider ground sensitivity and bounded routing probe

The prior module-pair result remains valid at its stated diagnostic convention: zero missing lateral reference outside own 0.6 mm zones for a 0.15 mm margin beyond maximum copper half-width. A larger margin is not automatically satisfied. At 0.4 mm, missing per-segment swept areas are N 3.199338 / P 2.048350 mm²; at 0.75 mm they are N 19.476534 / P 13.976688 mm². These are additive per-segment diagnostics, not union areas or electromagnetic results. The hub section also retains tiny pre-existing gaps at 0.15 mm (N 0.017069 / P 0.019108 mm²). All measurements, including areas without any transition exclusions, are in [channel audit](channel-audit.json). No exclusion zones were enlarged.

A shortest-path connector escape probe, holding the existing N via fixed, finds only **0.268811981 mm** reduction (2.382175658 to 2.113363677 mm). Its 0.15 mm lateral screen remains clear. This small change alone cannot resolve the combined mismatch, so it is retained as unapplied evidence rather than replacing the validated carrier. It requires native build, minimum-width continuity, maximum-width clearances, reference preservation and all existing independent checks before any adoption. No new native candidate is claimed.

## Next engineering work

Use 7628/0.25/0.15 as a nominal study basis while obtaining a controlled-impedance manufacturing agreement and checking the real bounded fields. Reduce the combined mismatch through joint module and hub escape/corridor work, preserving ground returns and completed copper; avoid gratuitous length meanders before package/module contributions and an electrical budget are established. Qualify actual width transitions and all six via transitions per leg. Continue host/recovery enable and BSP work, startup/protection/charging/global rails, both-module current/boot/mating checks, RGB bridge/display power and folded-cable/enclosure acceptance, missing exact J30/U62 CAD and complete DFM/hardware checks. Nothing currently requires a user decision.

## Reproduction

From the repository root, with Shapely and websocket-client in the selected Python environment:

```sh
/workspace/switch-python/bin/python scripts/audit_module_hub_channel.py
/workspace/switch-python/bin/python scripts/probe_module_usb_shorter_escape.py
/workspace/switch-python/bin/python scripts/capture_jlc_stackup.py evidence/controller/usb-channel-review/stackup-refresh
/workspace/switch-python/bin/python scripts/probe_module_usb_impedance.py JLC04161H-7628 .25
```

Refresh/calculator commands are read-only public requests and intentionally update dated receipts. Network failures retain null impedance; no account, quote or order is used. Native build/typecheck is not repeated for this review because carrier source and geometry are unchanged. Audit and planner scripts were executed; Python syntax and diff checks pass.

Primary sources checked on 2026-12-06:

- [TI TS3USB221E SCDS263E](https://www.ti.com/lit/ds/symlink/ts3usb221e.pdf), pin table, truth table, timing sections and layout sections 7.4.1–7.4.2: the exact mux requires matched paths, short routing and continuous references; nominal model bandwidth alone does not qualify the assembled channel.
- [Microchip USB2517 hardware checklist DS00004211A](https://ww1.microchip.com/downloads/en/DeviceDoc/USB2517-Hardware-Design-Checklist-00004211.pdf), upstream pins and hardware checks.
- [Microchip/SMSC AN15.17](https://ww1.microchip.com/downloads/aemDocuments/documents/OTH/ApplicationNotes/ApplicationNotes/en562810.pdf), nominal 90 Ω and stackup-dependent dimensions, symmetry, reference extent, separation and short package escapes. Its example is a different two-layer board; its dimensions are not copied as a rule for this carrier.
- [JLC stackup](https://jlcpcb.com/impedance), [calculator](https://jlcpcb.com/pcb-impedance-calculator) and current public frontend model/configuration behavior.

Publication receipts and root version remain 1.0.17. This engineering review is not registry verification, a site release, manufacture approval or hardware acceptance. No order, payment or merge.
