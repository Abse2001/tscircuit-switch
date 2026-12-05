# Three USB output power branches routed

Current development source: `studies/usb-remaining-branches.tsx`. Native `dist/usb-remaining-branches/circuit.json`, SHA256 **44cb4d75469c1c6207504dbee2d826167122c82fd40b0c46caa7b6a6c51d5e60**. Bounded geometry checkpoint only; not order-ready.

Adds **3 tracks / 6 full-stack 0.45-pad / 0.30-drill vias** to ffbbdf3: **485 tracks /490 vias /400 unresolved findings**, down from412. All old482tracks/484vias, source parts/pins/net assignments, pad geometry, placement, values, enables, CAD and board/fabrication rules are exact. Pours recalculate. Independent selected-net check: **180nets /963ports pass**. All346GND,72CTRL3V3,7controller5V,18haptic and every previously checked rail/control/clock graph stay connected. No ground repair required.

| Branch | Actual endpoints | Width | Wire length | Routing |
|---|---|---:|---:|---|
| USB_PORT4_VBUS | U20.10 → C213.1 | 0.40mm | 39.564mm | top + inner2, 2 vias |
| USB_PORT5_VBUS | U21.15 → C214.1 | 0.40mm | 42.956mm | top + bottom, 2 vias |
| USB_PORT6_VBUS | U21.14 → C215.1 | 0.40mm | 35.431mm | top + bottom, 2 vias |

Top-only and outer-layer attempts failed for port4 at tested bounds; four-layer search found its inner2 route. Other branches succeeded with outer layers. Recorded failures are bounded search results, not global impossibility claims. `mixed-layer-plan.json` preserves the original five-path search, but **only its first three supply paths are applied**. `paths.json` is the guarded accepted plan. `plan_usb_remaining_branches.py` deterministically replays/validates the frozen three branches against the exact parent and actual endpoints; `search_usb_remaining_branches.py` preserves the bounded search procedure and writes a separate non-promoted result. Re-run of saved planning leaves the applied plan byte-identical.

## Verification

Typecheck, native build, independent routing/placement checks, selected-net checks, all prior rail graphs, exact additive copper/source/pad/CAD scope, inner via-drill checks, power-plane drill checks, actual supplier mesh loading, display-connector and dual-module-control audits pass. Checks ran in stages, not a duplicate full wrapper build. Full reproduction wrapper:

```sh
SWITCH_PYTHON=/workspace/switch-python/bin/python bash scripts/verify_usb_remaining_branches.sh
```

Minimum drilled-via edge to foreign inner wire0.200mm; to inner pour0.272953509mm. **295 actual supplier meshes load**, exact J30APCI0146-P001A and U62TLV75533PDYDR still missing. All CAD records exact. Existing controller USB adjacent-main-ground coverage does not worsen; audio clock reference report is identical except native input hash. This preserves existing deficiencies rather than declaring signal integrity qualified. Native hard errors0. Independent warnings:30trace-style,246isolated-pour,1missing courtyard. Full-board unrouted preflight remains.

Inspected `dist/usb-remaining-branches/usb-remaining-layers.png`, actual pads/rotations, wires/vias and pour holes. The final plot only changes legend wording from the inspected version. Wire-only conditional screen includes nominal outer35µm/inner15.2µm and thin/hot outer25µm/inner12µm,20µm width loss,85°C. At an illustrative0.5A, drop is55.1/92.4mV(port4),26.4/48.9mV(port5),21.8/40.4mV(port6). These exclude barrel/contact/source/return/capacitor/dynamic effects, and are **not** accepted load budgets or guaranteed stackup. In particular, the long inner2 port4 branch has materially greater partial resistance.

Remote capacitors do not complete local bypass/inrush/PDN/transient/thermal/protection acceptance. [TI TPS20xxB Rev.Q](https://www.ti.com/lit/gpn/TPS2054B), sections9.2.1.2.1/9.4, supports local input bypass and application-specific output transient capacitance review. It lists500mA continuous operation separately from the much higher current-limit range; do not treat500mA as a fault ceiling or inferred load. Shared input paths/package heating and complete SYS5V source/budget remain open. No USB port functionality is established just by connecting a capacitor.

## Rejected work retained honestly

The first local-capacitor proposal was erroneous: an inventory counted only source_trace-referenced tracks and missed old tracks that directly referenced source_net IDs. All proposed capacitor routes already existed. Native phase-selection validation rejected the attempt; its aborted build also emitted a pour error. This is not a short finding against the accepted carrier. `evidence/power/audio-local/STATUS.md`, rejected gzip and log retain the evidence; unused implementation scaffolds removed. The subsequent inventory and planner resolve **both** ID types and assert each proposed net has no existing routes.

The original five-path search found AUDIO_USB_N top-only and AUDIO_USB_P with2vias. Reversing the order foundPtop-only but failedNtop-only in the tested bounds. Those signal candidates are **deferred, never rendered/promoted**: no pair impedance, coupling, return-path, transition, skew or USB functionality acceptance. Both remain physically unrouted in this checkpoint. A coordinated escape/placement/return design is needed rather than counting independent path success as an accepted USB pair.

## Handoff

Power source/protection, exact dual-module mating/electrical/boot/storage, remaining hub control escapes, high-speed pairs, display/touch/ribbons/enclosure and fabrication closure still remain. Existing default-disabled unqualified circuits stay unchanged. Root/build/registry remain verified1.0.17. This small local routing increment is held with6ea2013(power) and9b4aa9e(display) for the next substantial routing milestone push, honoring the user's preference. No new repo, site/registry publication, merge, order or payment. No user input currently blocks independent work; goal ACTIVE.
