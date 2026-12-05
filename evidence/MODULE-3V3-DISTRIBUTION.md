# Shared module-output 3.3 V distribution

Candidate source: `studies/module-3v3.tsx`. Parent is the verified local USB-reference board `2fd6e67`, native SHA256 `7d25b1ebf70f165b0aaaa5502bc8563d55743e75a61ec3d91839f93959164a0d`. Canonical root/build/registry remain verified1.0.17. Board-only and hardware acceptance remain separate; this increment does not establish order readiness.

**Verified geometry result:**465tracks/472vias/446findings;173selected nets/940ports,346GND and all9MODULE_3V3pads connect. All previous copper/parts/source/CAD exact. Native and independent hard geometry errors0.19style/214isolated-pour/1courtyard warning plus unrouted preflight remain. The wrapper stages passed separately (typecheck, native build, full checker suite), avoiding a duplicate native build. Final native SHA256 `1e9947d9813900e95ed9e5e440e2094ec45a5bc1676fc1f0d1f6957e5038a429`.

## Concrete blocker and change

The parent assigns nine MODULE_3V3 pads but has no wire/via copper on this net. Independent polygon connectivity finds nine isolated pad groups. Both module-output contacts J1.84/86, the GPIO-reference contact J1.78, U50 USB-mux supply/bypass/default-disable pullup, and the native SD-switch supply/bypass/default-enable pullup therefore require physical routing.

The candidate adds nine supply tracks and a local mux ground stitch. J1.84 escapes1.67mm at.25mm to a common trunk tap, J1.86 joins the output contact locally, and J1.78 joins via a2.13mm/.25mm branch. The44.389mm SD-switch feed uses.40mm; the42.904mm mux-bypass feed uses.30mm. Each long feed has two.45/.30mm full-stack vias. The SD input capacitor has a2.843mm/.25mm/two-via branch; this is not accepted HF bypass performance. A.40mm bypass trial also required two vias. Local placement/return/PDN improvement remains open. No BOM, footprint, component pose, source pin-net assignment, enable, existing track or via is intentionally changed. Pours recalculate at unchanged design clearances.

The initial native candidate connects all nine supply pads, but isolates U50.5 ground. Its independent ground graph has345/346 pads; the checker also emits many main-ground findings due to the isolated anchor. That candidate is rejected and retained as `before-ground.circuit.json.gz`, hash-pinned by its ground report. The repair adds one.25mm track and one.45/.30mm stitch from U50.5 into actual main inner1 ground. `plan_module_3v3_ground.py` reads the frozen feedback, never the later live board. No design rule is waived.

## Dual-module control boundary

`audit_dual_module_controls.py` walks logical connectivity from the actual carrier and exact decompressed RK0.1.26 artifact SHA256 `6f8fee300fea33b9c559b555e1edd67e28abf0248dfb34e9e97abe47419008f0`. This is a frozen reference, not a claim about the latest module release. It checks the real component pins and resistances:

- RK J1.93 reaches EMMC_CLK through R37,1kohm. Carrier pin93 has only its connector pad, with no pullup or ground switch. A common CM4 recovery-ground switch cannot be assumed suitable for the RK module.
- RK J1.99 reaches SY8113BADC EN and R30,100kohm to VCC5V0_SYS. The carrier currently has no driver on that net. Its OPEN_DRAIN name does not implement shutdown.
- RK VCCIO6 on J1.78 includes U1.1L4/1L5, C130/C138 and1.8kohm GPIO2/3 pullups. Carrier pin78 is tied to module-output84/86. Actual SoC bank voltage/direction/sequence still require qualification.
- NC76/104/106 remain clear on both boards. Carrier88/90/92/100 are unassigned; no shared reset or power-good circuit is claimed.

The archived official manufacturer pin review is `evidence/cm4-official-pin-comparison.json`, sourced from <https://datasheets.raspberrypi.com/cm4/cm4-datasheet.pdf>. Existing source evidence is distinct from current functional qualification. Full current budgets must include the RK bank, mux, SD load/inrush and module loads; two module output pads do not establish current sharing or an accepted aggregate budget. The mux is actual TS3USB221ERSER; operating and backpower behavior need review against <https://www.ti.com/product/TS3USB221E> and both modules.

## Evidence and reproduction

Run `SWITCH_PYTHON=/workspace/switch-python/bin/python bash scripts/verify_module_3v3.sh`. The suite includes typecheck/native replay, independent DRC, selected-net checks, exact old/new wire-via and source/BOM/pose/CAD scope, all old ground/rail graphs, inner-drill clearances,295 real-mesh loads, display-connector audit, actual connected USB-reference comparison, and the dual-module control guards. Inspect final `bounded-verification.json` and `verification.txt` for the actual result; the presence of this document alone is not a pass.

`module-3v3-wire-screen.json` reports conditional partial-wire resistance with explicit nominal/thin-hot copper assumptions.100mA/300mA are arbitrary comparisons, not allocated rail loads. No source/contact/barrel/ground/dynamic/parallel-path/thermal effects or supply-tolerance margins are accepted. The long branches alone at300mA give nominal16.4/21.1mV and thin-hot30.3/39.8mV respectively, excluding the shared escape and all other impedance. No measured power improvement is claimed.

Still open: full module voltage/function/sequence/mating compatibility; protected battery/PD/charger/AON/qualified5V source; SD/SSD usability; display bridge/bias/backlight and true folded ribbons/cavity fit; controlled USB/reference/fanout and PDN; remaining routing, floating copper and manufacturing closure. No order/payment/merge/site/registry publication.
