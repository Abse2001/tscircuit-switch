# PCB USB wire-length tuning — electrical qualification remains open

Source `studies/usb-length-tuning.tsx`, flags `GROUND_REPAIR=1 CHANNEL_PULLUP=1`. Native output `dist/usb-length-tuning/circuit.json` SHA256 **4e3fa9959d523a8a80e58b17eaeee4364f7614ff13c2fc5da7d3b0da0a94067b**. 551 tracks / 604 full-stack 0.45 mm pad, 0.30 mm drill vias / 264 unresolved port findings. Root package/publication receipts stay 1.0.17. This checkpoint is not an order-ready carrier, registry verification or hardware acceptance.

## Exact scope

Two P-leg spans change relative to frozen `dist/module-usb-fields-initial/circuit.json` (6393981b03abde5536a3b7930b9b6f2b6a56fa5326d5603700104783acc31eaa):

- `module_usb_pair_USB_HOST_P_0`: one small tuning section on top and one on bottom, each adding 1.298211687 mm.
- `hub_upstream_pair_HUB_UPSTREAM_P_0`: one bottom tuning section adding 2.967695718 mm.

All 549 other tracks retain exact copper and bindings. All 604 barrels retain exact geometry, layers, dimensions and bindings. Every original part, pad, component pose, logic connection, CAD record and board setting remains exact. Connected main GND on both inner layers has zero symmetric-difference area relative to the prior candidate. All four module return annuli remain fully contained in main GND on both inner planes. Outer pours regenerate around changed outer-layer tracks; they are not claimed unchanged.

The planner rejected full-size module tuning sections that hit copper or lacked the wider reference margin. Two smaller sections fit. Final search evaluated 1914 module and 5866 hub profiles, finding compatible module sections and a clear hub section. Every new section has 0.25 mm native width, 0.2 mm chamfers, a 1.0 mm run and a continuous connected adjacent ground strip extending 0.4 mm beyond its copper half-width. Module height is 0.883420419 mm per section; hub height is 1.718162434 mm. No reference transition exclusion is enlarged. The parallel tuning legs have nominal 0.35 mm edge gap; their coupling and effective electrical delay need extraction. Chamfered corners and clearance are geometric results, not SI approval.

## Measured PCB wire lengths

| Section | D− (mm) | D+ before (mm) | D+ after (mm) | Nominal wire mismatch after (mm) |
| --- | ---: | ---: | ---: | ---: |
| Module connector to U50 | 27.108782370 | 24.512358995 | 27.108782370 | 0.000000000 |
| U50 to hub | 29.909346513 | 26.941650795 | 29.909346513 | 0.000000000 |
| Combined carrier wire | 57.018128883 | 51.454009790 | 57.018128883 | 0.000000000 |

The combined pad-centre wire mismatch changes from 5.564119093 mm to zero within numerical precision. Both legs retain six top-to-bottom signal vias. This is nominal **PCB wire-length balance**, not full-channel timing. Module PCB, mating connector and device/package internals, real via propagation, local coupling, tapers and fabrication variation are excluded. The public 88.677 Ω result for the uniform 7628 straight pair does not describe these tuning sections or the entire real channel. A future extracted result can require revising the tuning; retain the previous native baseline.

[Actual native geometry plot](native-tuning.png) uses maximum endpoint-width copper envelopes in physical coordinates, actual via annuli/drills and connected adjacent GND polygons. Grey dashed lines show the previous P centreline. [Native verification report](../../../dist/usb-length-tuning/tuning-verification.json) binds checks to the output hash. The source plan is an unapplied planner snapshot; this native output is the separately built and checked candidate.

## Validation and remaining findings

Typecheck, native build and independent hard-geometry checks pass. All 192 selected nets / 992 ports pass; 346 GND pads and 72 CTRL supply pads connect. Minimum-width module USB continuity passes. Supply/control partitions are preserved. Outer, inner and plane drill screens remain zero. Previous USB/audio/clock lateral-reference diagnostics do not worsen; module legs retain zero missing area at the historical 0.15 mm margin outside own 0.6 mm zones. Hub's tiny pre-existing lateral residuals remain; no accepted field extraction is claimed. All three new tuning sections separately pass the wider 0.4 mm reference strip check without transition exclusions. Actual inner main planes are unchanged.

All 295 available meshes actually load, with zero failed loads. Exact J30 LOTES APCI0146-P001A and U62 TLV75533PDYDR CAD remain missing. Capacitive panel assembly geometry and folded ribbon/insertion/bezel/enclosure fit remain unverified.

Warnings are 69 trace-style, 440 isolated-pour and one missing-courtyard warning, versus 70/437/1 previously. The three additional isolated-pour warnings are not accepted fabrication output; global pour cleanup remains necessary. There are still 264 unresolved port findings. Board-only selected-net checks are separate from hardware acceptance. The shared acceptance reporter now records its native input hash, improving stale-report detection.

## Reproduction

From repository root, with the project's pinned Node dependencies and Python with Shapely:

```sh
/workspace/switch-python/bin/python scripts/plan_usb_length_tuning.py
npm run check
GROUND_REPAIR=1 CHANNEL_PULLUP=1 node --import tsx scripts/build_usb_length_tuning.tsx
SWITCH_PYTHON=/workspace/switch-python/bin/python bash scripts/check_usb_length_tuning.sh
MPLCONFIGDIR=/tmp/switch-matplotlib XDG_CACHE_HOME=/tmp/switch-font-cache /workspace/switch-python/bin/python scripts/plot_usb_length_tuning.py
```

The full check script's constituent commands were run in independent groups, with dependencies respected; native rebuild is unnecessary when replaying only reports or plots. The native build, mesh loading, connectivity, drill/reference/supply/partition checks and final structural verifier bind to the same output. Source-plan replay is checked for identical hashes. No calculator/network request is needed for these geometry checks.

## Next work

Qualify electrical timing and impedance of the whole module/mux/hub path, including these tuning sections' self-coupling and all six via transitions per leg. Establish module/package contributions and compare actual eye/enumeration behavior for both modules. Complete host/recovery/BSP and enable logic; the mux remains default-disabled and recovery port 2 is not routed to a destination. Continue input startup/protection, charging/global rails, both-module current/boot/mating acceptance, actual RGB display bridge/power and mechanical assembly, missing exact CAD, remaining routing and full DFM/pour cleanup. No current user decision blocks engineering work. Goal ACTIVE; no order, payment, merge, site or registry publication.
