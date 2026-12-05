# Codec USB pair: checked local geometry, impedance still open

Editable source: `studies/audio-usb-pair.tsx`. Native: `dist/audio-usb-pair/circuit.json`, SHA256 **6087fb2334b9a8676f9646f2f052072fcf49bba213ceffc22bcb38a9f0edbd8b**. **541 tracks / 552 vias / 290 unresolved findings**, compared with 3177068 at 539 / 546 / 298. This small engineering checkpoint is held locally for the next larger routing push; no registry or site release.

Two local signal paths connect R700.2→U70.3 (D−) and R701.2→U70.4 (D+). All old routed tracks/vias, component pads/positions/values/pin assignments and CAD records remain exact. Two explicit tented GND vias are the only new source-layer pseudo-components; their eight layer ports are checked separately from the unchanged BOM and pinout. No component, termination, supply enable or firmware changes.

The [PCM2912A datasheet](https://www.ti.com/lit/ds/symlink/pcm2912a.pdf), SLES230A, specifies full-speed USB and gives 22–33 Ω series resistors in its application circuit. Existing R700/R701 are 33 Ω and remain unchanged. The hub-to-resistor USB_PORT3_N/P paths are still unfinished: this does not complete a USB port or establish enumeration/audio operation.

## Geometry and reference

The direct top route is blocked by existing codec power copper, especially the C705 VBUS feed/via. Initial 72-candidate and expanded 240-candidate trials are retained; none of those failed plans was installed. Final joint geometry keeps that power copper intact and uses **top→bottom→top** on both signal legs, with **two 0.45/0.30 mm through vias per leg**. The via-field centre spacing is 1.0 mm. A 0.30 mm width / 0.15 mm edge gap defines the 2.1 mm straight coupled section; the source/destination fanouts spread to the existing pads and through-via fields.

Recorded wire lengths are **6.951606 mm D− / 7.432254 mm D+**, difference **0.480648 mm**. After subtracting only the actual same-layer endpoint-pad areas, lengths are 5.843773 / 6.324993 mm, difference 0.481220 mm. The provisional 1 mm local-skew screen is an engineering trial constraint, not a USB specification or complete-channel timing bound. No artificial exact length match is claimed. An unapplied centreline-only tuning trial was retained but rejected because pad overlap can shortcut a nominal detour; the final fanout is simple and no extra tuning loop is installed. Nonadjacent same-leg copper overlap is independently checked.

The original inner2 copper beneath this corridor was CTRL_3V3, not main GND. The source study clips only the two overlapping manual CTRL pours around nominal bounds **[26.9, -10.2, 30.0, -4.1] mm**, using overlapping strips to preserve power continuity outside the local cutout. It adds a local GND pour and two tented return vias at (27.3,-5.2) and (27.6,-7.1). Both actual plated annuli contact the main inner1 and inner2 GND networks.

Native geometry removes **28.546189 mm²** of CTRL_3V3 and adds **10.981913 mm²** of inner2 GND. Copper-union differences outside the explicit **[26.39,-10.71,30.51,-3.59] mm** scope are numerical zero (below 1e-5 mm²). These plane changes are intentional; routed copper is preserved. All **72 controller-supply pads** remain connected. No power-network performance acceptance is inferred from continuity.

The actual straight coupled strip, with an additional **0.15 mm lateral margin**, is wholly covered by connected inner2 GND. This is a two-dimensional projection check, not a field-solver result. Raw top/bottom wire projections include approximately 0.85–0.96 mm per layer without main GND around signal-via antipads. Outside diagnostic 0.6 mm via-transition zones, every checked wire projection has main GND underneath. The 0.6 mm zone is a reporting choice, not an allowed USB reference-gap limit; the raw values remain in `pair-reference-review.json`. Via transitions, return inductance, fringing fields, terminations, delay and eye quality remain unqualified.

One retained projected-reference trial used a round-ended buffer that extended the straight-section margin longitudinally into the signal vias' own antipads. That measurement was corrected to the intended lateral rectangular strip before native acceptance. The final analysis separately reports the full wire projections and via-transition gaps rather than concealing them or changing any copper-clearance rule.

## Checks and fabrication limits

Native build and TypeScript check pass. Independent routing/placement reports no hard errors, with **45 trace-style / 344 isolated-pour / 1 missing-courtyard warnings**, 290 port findings and full-board unrouted preflight still open. Physical graph checks preserve all previous partitions, including the two AON and seven SYS_5V local trees. All 346 ground pads and **186 selected nets / 979 pads** pass; the two added signal nets each connect both pads. Controller USB reference does not worsen; audio clock coverage remains exact. Drill-to-foreign-inner-wire minimum remains 0.200 mm and drill-to-inner-pour remains 0.272953509 mm.

The read-only routing context now reserves adjacent-layer reference shadows for AUDIO_USB_N/P as well as the previously checked USB/clock nets. Its geometry check proves that no old reservation is lost and that the new signal segments are covered, so later bounded routing must avoid these reference areas. This changes planning obstacles, not accepted old copper.

The overlapping power-pour fragments increase per-pour warning counts; the independent CTRL physical floating-group count remains 31. GND floating geometric groups rise from 237 to 242, so floating-copper/fabrication cleanup remains open. No warning is converted into manufacturing acceptance. All 295 actual placed supplier meshes load, with exact J30/U62 still missing. Top, inner2 and bottom copper plots were visually inspected.

`primary-review.json` records the current [JLCPCB calculator guide](https://jlcpcb.com/help/article/user-guide-to-the-jlcpcb-impedance-calculator), including its plated-copper, soldermask and trapezoidal-width assumptions. Nominal copper thickness alone is insufficient for that model. **No exact stackup calculation, 90 Ω result, controlled-impedance order selection or fabrication quote is claimed for this 0.30/0.15 mm pair.** The old fabrication profile remains a working target. Qualify the actual economical 1.6 mm four-layer stack and full channel before claiming USB compliance.

Reproduce:

```sh
SWITCH_PYTHON=/workspace/switch-python/bin/python bash scripts/verify_audio_usb_pair.sh
```

Stages were run separately; a redundant complete-wrapper run was not repeated. `plan_audio_usb_pair.py` regenerates the guarded joint candidate; `analyze_audio_usb_pair.py` checks actual native copper/reference/pad-exit lengths; `verify_audio_usb_pair.py` proves the exact scope and previous physical partitions. The named plot is `dist/audio-usb-pair/audio-usb-reference-layers.png`.

Not order-ready. Complete the upstream pair and qualify USB/stackup, protected power and global trunks, both module interfaces/boot/storage, missing exact CAD and real display/enclosure/ribbon fit. No order, payment, merge or new publication.
