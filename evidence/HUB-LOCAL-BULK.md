# Two local hub bulk capacitors

Verified native `dist/hub-local-bulk/circuit.json`, SHA256 `2e0fb978371ec4b5036c7ad42bed61c22e3eb9df1b1bcb3a8dc2cb2da6dd2374`: **443 tracks /449 full-stack .45/.30 mm vias /477 unresolved port findings**. Four tracks and four vias added to parent `7ed84cd`; all168 selected nets/923 ports and346 ground pads connect. All previous rail proofs pass. Complete `scripts/verify_hub_local_bulk.sh` exits0. Native and independent hard geometry errors: zero. Drill/wire clearance≥.200 mm; drill/inner-pour clearance≥.2729535 mm. Thirteen trace-style,180 isolated-pour and one missing-courtyard warning remain, plus native unrouted preflight. Floating-pour cleanup is still open.

**295 actual placed supplier meshes load with zero failures.** Both new parts each have878 vertices/1720 triangles; every vertex matches its expected rigid transform, with no new model AABB overlap above20 µm. All original CAD records remain exact. This is a component-mesh check, not complete assembly acceptance.

| Part | Supply branch | Local ground branch |
|---|---|---|
| C112 core bulk | 6.843 mm, .30 mm wide, two vias, directly to U10.24 | .667 mm, .30 mm wide, one stitch |
| C113 shared analog bulk | 1.847 mm, .40 mm wide, top-only to C100.1 | .700 mm, .30 mm wide, one stitch |

The layer plot was visually inspected. It shows the actual generated copper and retained planes.

![Actual hub bulk copper](../dist/hub-local-bulk/hub-bulk-layers.png)

Development source: `studies/hub-local-bulk.tsx`. The study adds C112 and C113, both Samsung CL10A105KB8NNNC / JLCPCB C15849, nominal 1 µF, 50 V, X5R, ±10%, 0603. The actual C610 supplier footprint and CAD are reused for the identical part; explicit 2.8 × 1.5 mm engineering courtyards are added. All existing parts, placements, logical pin assignments, tracks, vias and CAD records remain exact. Only four capacitor ports are added: pin1 HUB_3V3 and pin2 GND for each. Pours recalculate.

C112 at (1.05,10.55),270° is the local core-supply nominal 1 µF, in parallel with the existing C102 100 nF on HUB_3V3. Its supply branch goes directly to U10 pin24 with two vias. An earlier route through C102 was replaced before acceptance because it added another two series vias. C113 at (-7.6,20.95),180° provides shared analog nominal bulk near the left bypass group; its supply branch reaches C100 on the top layer. This does not put an independent bulk capacitor at every analog supply pin. Each new ground pad has a local stitch to the actual main inner1 GND component. The two-via core escape and the full supply/return impedance remain unqualified.

Microchip's USB2517 checklist recommends a local 1 µF plus 100 nF at the 3.3 V core supply pin24 and shared analog 1 µF bulk. These are nominal part additions, not a guarantee of installed effective capacitance or PDN performance. The separate internal 1.8 V output filter requirement must not be conflated with this 3.3 V bypass recommendation. Bias, temperature, tolerance, aging, ESR/ESL, startup, regulator stability and transient behavior still require qualification. No external 1.8 V load, enable change or qualified upstream SYS5V source is added.

`bulk-electrical-screen.json` records conditional branch resistances under nominal and thin/hot copper assumptions. Its arbitrary 100 mA comparison is not an accepted capacitor DC load or transient allocation. Source impedance, the complete ground return, parallel copper and capacitor ESR/ESL are excluded; 1.6 mm full-barrel resistance is charged conservatively. The analysis is not a high-frequency loop extraction.

The CAD check loads actual supplier meshes, compares every new vertex and triangle index with the identical C610 model under the expected rigid transform, and checks new mesh AABBs against other loaded component models at a 20 µm threshold. It also requires every old CAD record to remain exact. Missing exact J30 APCI0146-P001A and U62 TLV75533PDYDR models remain open. A generic SOT-23 or similar connector model is not accepted as a substitute. The true panel mesh remains; folded ribbons, mating/reach, STEP roundtrip, bezel/touch aperture and enclosure fit are separate and unaccepted.

Supplier catalog ratings are recorded in `evidence/power/hub-local-bulk/supplier-review.json`; stock, price and assembly availability are not committed. Samsung's public specification download was not retrievable during this check, so no unverified third-party DC-bias curve is promoted to a manufacturer limit.

Reproduce the complete verification with:

```sh
SWITCH_PYTHON=/workspace/switch-python/bin/python bash scripts/verify_hub_local_bulk.sh
```

For reconstruction, run `scripts/plan_hub_bulk_placement.py dist/hub-supply-bypass` with that Python, render the native placement stage with `HUB_BULK_STAGE=placement node --import tsx scripts/build_hub_local_bulk.tsx /tmp/switch-bulk-stage`, and run `scripts/plan_hub_bulk_paths.py /tmp/switch-bulk-stage`. The frozen placement-stage JSON and its SHA256 are retained under `evidence/power/hub-local-bulk`. Placement-only output is not an accepted routed board. The source hashes its predecessor and combines prior/new paths inside each affected routing phase to preserve known-good copper; the independent scope proof checks exact old copper, parts and logical assignments.

Canonical root/build/registry remain verified 1.0.17. Goal ACTIVE; not order-ready. Remaining work includes controller USB joint escapes and pair qualification, effective supply bypass/returns, protected battery/charging/PD/AON startup, exact CM4/RK pin-function/voltage/sequence compatibility, usable SSD/display bridge and bias/backlight, mechanics and fabrication checks. No order, payment, merge, site or registry publication.

Sources: [Microchip USB2517 design checklist](https://ww1.microchip.com/downloads/en/DeviceDoc/USB2517-Hardware-Design-Checklist-00004211.pdf), pages1–2; [JLCPCB C15849](https://jlcpcb.com/partdetail/C15849); [LCSC C15849](https://www.lcsc.com/product-detail/C15849.html).
