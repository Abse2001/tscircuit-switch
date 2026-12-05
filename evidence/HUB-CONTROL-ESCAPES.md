# Remaining hub controls routed, with connected planes restored

The development carrier is `studies/hub-control-escape.tsx`, native `dist/hub-control-escape/circuit.json`, SHA256 **e77e41647b79cbe31c50716bfba84aad48ca7a3ec3538bb9aa1fb19a025fed19**. It has **498 tracks /522 full-stack 0.45 mm pad / 0.30 mm drill vias /376 unresolved findings**, versus485 / 490 / 400 in parent2c3e652. This is a verified bounded routing checkpoint, **not an order-ready board**. Root/build/registry remain verified1.0.17.

## Result and exact scope

The four previously unrouted controls now connect all 12 assigned pads: U10.39→R205.1→U21.4 (port6enable), U10.38→R215.1→U21.13 (port6fault), U10.36→R206.1→U21.7 (port7enable), U10.37→R216.1→U21.12 (port7fault). Existing100 kΩ enable pulldowns toGND and10 kΩ fault pullups toHUB3V3 are unchanged. Enable, fault timing, rail sequence, backpower and whole-hub/USB operation remain electrically unqualified; no default setting or source pin-net assignment changed.

Only two old traces are replaced: `saved_phase_null_0_1` HUB_STRAP_40 and `saved_phase_null_0_0` HUB_STRAP_45. Their old copper blocked the four pending escapes. **Every other old track/via, part/pad/pose/value, source pin/net, CAD and board/fabrication rule is exact**. The old two tracks include2 vias; the new work has15 tracks / 34 vias, giving net+13tracks/+32 vias. The two bootstrap nets retain their original endpoints and values.

All 184 selected nets / 975 ports pass; **all 346 GND and 72 CTRL3V3 pads** and every previously checked rail/control/clock graph connect. The final U21.4 branch joins an existing same-net via instead of ending directly at R205.1; independent physical graph checks confirm all three endpoints connect. A naming match alone is not used as proof.

| Net | Hub-to-resistor wire / vias | Switch-to-net wire / vias |
|---|---:|---:|
| USB_PORT6_OVERCURRENT_N | 51.583mm /4 | 30.493mm /2 |
| USB_PORT7_OVERCURRENT_N | 60.582mm /4 | 24.224mm /2 |
| USB_PORT7_POWER_EN | 61.619mm /4 | 17.692mm /2 |
| USB_PORT6_POWER_EN | 50.927mm /4 | 38.729mm /1 |

All these signal wires are0.10mm. Replacement strap40 is26.259mm/4vias; strap45 is28.447mm/2 vias. These are physical route measurements, not timing/EMI/impedance or startup acceptance. Long control routing and the return structure need consideration alongside the remaining high-speed routing. Original controllerUSB and audio clock reference coverage does not worsen; existing reference deficiencies remain open.

## Finding and repairing the pour disconnections

The first ten-path render had493 tracks / 517 vias, native SHA256 **8c78af7961b57b2ec62ffc9da64edf7acfe3abd417117c3becd5b851b870b847**. It stranded three ground pads (C215.2,R205.2,U21.5) and the three-pad CTRL3V3 group C644.1/U69.1/U69.5. Its994 findings/failedselected-net acceptance were **rejected** and frozen with graph reports.

Three short0.25mmGND stitches and a0.25mmCTRL3V3 bridge fromU69.5 restored those groups. The supply bridge is appended within the original phase74 while replaying its existing native routes exactly, so it cannot discard old feeds through later phase selection. An initial restoration render was stopped before output to correct the new bridge's source-trace binding to the actual U69.5 feed; only the corrected render was evaluated.

That first repair render (497tracks/521vias, SHA256 **5d4e214c52206b3f912a23a20ad8ac1748edb726c83763ff41dd912a50a71cde**) restored72 CTRL3V3 pads but separated another15-pad GND region. Its graph/native gzip were frozen and rejected. A fourth short0.25mmGND stitch fromC210.2 reconnects that region. **The final498/522native restores all346GND/72 CTRL3V3 pads.** No tolerance or check was waived.

## Solver evaluation and reproducibility

Individual local escapes could not simply be combined: greedy0.15mm fanout trials collided. A catalog of16 alternatives per pin and backtracking found a mutually clear six-pin0.10mm escape set in35 states, using0.12001mm planning wire clearance and0.601mm new-via centre spacing. Only the two documented strap routes are removed. An exploratory HUB_RBIAS removal was unsuccessful and never applied.

The installed unmodified core0.0.2502 native fanout preset was also evaluated with4mm boundary padding and bottom/inner1/inner2 layers. It reported **0 of 6 U10 escapes**. Its483-track / 488-via native output is a rejected diagnostic, not a carrier. Async solver errors did not cause render to throw, demonstrating why actual routing output/checks must be inspected. This is a bounded result for that configuration, not a general solver incapability claim.

An isolated extension `local_copper_router_via_endpoints.py` allows planned, physically clear full-stack endpoint vias to select routing layers. It consistently retargets the saved via segments. The original router is unchanged. Its opposite-layer fence test rejects a zero-via shortcut and requires an actual0.45/0.30via to cross; carrier through-via spans and all actual geometry are separately checked. Frozen nine-path and complete tree-connection plans retain failed searches rather than overwriting them with success claims.

Full reproduction of the final carrier:

```sh
SWITCH_PYTHON=/workspace/switch-python/bin/python bash scripts/verify_hub_control_escapes.sh
```

Typecheck/native/check stages passed separately; a redundant full wrapper rebuild was not run. Frozen feedback prevents a circular dependency on the final output. Search timing limits make raw failure elapsed times non-reproducible; the build replays the saved geometric plans, then independently checks them. The source, complete plans, both rejected pour states, solver diagnostics, graph/DRC/scope results and final outputs remain together.

## Checks and practical limits

Independent routing and placement hard errors0. Selected net check184/975passes. All old geometry outside the two replacements matches; every CAD record is exact. **295 actual supplier meshes load**,0 failures; exactJ30APCI0146-P001A andU62TLV75533PDYDR models remain missing. True supplier panel geometry is retained; touch assembly/folded cables/STEP/mating/bezel/cavity are still unaccepted.

Drilled-via edge to foreign inner wire≥0.200mm; to inner pour≥0.272953509mm. PTH checks are separate. Original controllerUSB coverage does not worsen; the clock's geometric coverage is unchanged, with the expected additional attachedGNDvias allowed in its report. No oscillator or USB signal-integrity acceptance follows from those geometric comparisons. Inspected actual four-layer plot and local fanout plot; the final four-layer legend wording was clarified only.

Warnings remain:44 trace-style,278 isolated-pour,1 missing courtyard, plus the full-board unrouted preflight. The 376 remaining findings are not waived.

The [current JLCPCB capabilities](https://jlcpcb.com/capabilities/pcb-capabilities), checked 2026-12-05, support the retained0.30/0.45via dimensions: their preferred via diameter increment is0.15mm. Their listed small-via surcharge conditions do not describe this size; this is not a price quotation. The0.10mm signal width applies to the working 1 oz assumption, not a 2 oz stack. Via rules must not be confused with separate plated-component-hole annular-ring and clearance rules. Exact stack/impedance/finished geometry/CAM/DFM and all fabrication checks still need closure; fabrication acceptance remains false.

## Remaining work

Protected battery/PD/charger/AON and qualified5V/NVME/display rails, whole-carrier current/thermal allocation, exact dual-module electrical/mating/boot/storage support, USB/PCIe/HDMI/display high-speed routes, real panel/touch/cables/enclosure and final fabrication closure remain. CM4NC76/104/106 and conflicting pin93 restrictions are preserved. Board-only prototype-order acceptance remains separate from later physical hardware tests. No order/payment/merge/site/registry publication occurred.

The GameBoy reference page was located, but its source/native file download returned403; its actual copper/component counts and whether it is the intended dual-RP2350 reference remain unverified. Do not treat page descriptions as an independent source/copper audit. This reference work does not block continuing the Switch carrier. Goal ACTIVE; no user input currently required.
