# Hub-to-codec routing milestone — reference and hardware remain unqualified

Editable source: `studies/audio-upstream-channel.tsx` with `CHANNEL_PULLUP=1`. Native output: `dist/audio-upstream-pullup/circuit.json`, SHA256 **48cc32cb0437f71a8000173095c7076096ede2973a1068e73eec7eda5ba1d07f**. **544 tracks / 555 full-stack 0.45 mm pad, 0.30 mm drill vias / 280 unresolved findings**. Parent `a98c438` was 541/552/290. Root/registry version remains 1.0.17; this is an engineering study, not a new registry/site release or an order-ready board.

## Result and bounded rework

The new tracks connect U10.6→R700.1 (`USB_PORT3_N`), U10.7→R701.1 (`USB_PORT3_P`), and the existing R702.2 D+ pullup into R701.1. Physical graphs verify all two N pads and all three P pads in their respective groups. Existing 33 Ω series resistors, 1.5 kΩ pullup, codec-side pair, parts, positions, pin/net assignments, board geometry, CAD and rule settings are unchanged. This does not establish USB enumeration, audio operation, upstream host functionality, or electrical compatibility of the two modules.

The corridor and both fanouts were reserved together before restoring four crossing tracks:

| Old track | Net | Old→new vias | Width |
|---|---|---:|---:|
| `hub_3v3_16` | HUB_3V3 | 2→0 | 0.30 mm |
| `hub_3v3_18` | HUB_3V3 | 2→0 | 0.20 mm |
| `saved_phase_null_16_4` | USB_PORT4_OVERCURRENT_N | 3→2 | 0.10 mm |
| `saved_phase_null_0_4` | HUB_STRAP_48 | 2→2 | 0.10 mm |

Their exact endpoint coordinates and net bindings remain unchanged. **All 537 other old tracks retain identical geometry and binding**, ignoring only regenerated pour-contact annotations. All original parts, pads, poses, source records, CAD and board records are exact. All saved/native trace widths are at least 0.10 mm. No clearance rule was reduced.

The paired routes each have four signal vias: top→bottom→top→bottom→top. Coupled portions use nominal 0.30 mm width / 0.15 mm gap; actual minimum N/P wire-copper distance is 0.15 mm on each used signal layer. Recorded wire centrelines are **54.796068 / 54.939642 mm**, skew **0.143574 mm**. Continuous centreline chains have no self-crossing. These measurements are geometry, not propagation delay, eye margin or USB compliance. The D+ pullup branch is **10.332145 mm**, 0.20 mm, top-only; its stub behavior still needs channel qualification. No tuning loop was added.

The paired corridor router uses virtual 1.35 mm fields to reserve room for two actual 0.45/0.30 mm vias at 0.90 mm pitch. A source guard prohibits virtual fields from becoming native vias. Intermediate field centres are (0.2,0.2) and (14.8,-4.0) mm. Actual native via dimensions are checked independently.

## Checks and exact limits

Native and independent hard routing/placement errors: **zero**. Typecheck passed. All **188 selected nets / 984 pads** pass independent connectivity; all **346 GND pads and 72 CTRL_3V3 pads** remain connected. Physical graphs retain HUB_3V3 31/31 pads, overcurrent 3/3 and strap 2/2. The seven prior SYS_5V local trees and two AON_3V3 local trees retain their exact pad partitions; their missing global sources/trunks remain open. Earlier checked controller USB and audio-clock reference reports are identical except input hash.

Minimum drilled-via edge to foreign inner wire is **0.200 mm**; to inner pour **0.272953509 mm**. PTH review and fabrication acceptance remain separate. Display connector and dual-module reserved/conflicting-pin audits pass without changes. Actual CAD loading again verified **295 placed meshes, zero failed loads**; exact **J30 and U62 models remain missing**. Folded display ribbons, module connector mating/cavity and enclosure fit remain unaccepted.

Warnings remain: **57 trace style, 350 isolated-pour, one missing courtyard**, plus native unrouted preflight and 280 findings. Physical floating GND groups rise **242→254**; CTRL groups change **31→29**. Floating copper cleanup is unfinished.

### The new pair's ground reference is not qualified

The current inner2 region is largely CTRL_3V3 power copper. The native N/P bottom wire projections lack adjacent main GND over **36.533 / 36.071 mm**. Outside diagnostic 0.6 mm via zones, **33.886 / 33.113 mm** remain without main GND. Top projections also have **1.567 / 1.527 mm** of gaps outside those zones. The zone radius is a reporting choice, not a permissible USB return gap. No power-plane return model or decoupling path is accepted as a substitute. There is no 90 Ω, return-inductance, delay, SI, eye or hardware acceptance.

The [inspected four-layer native plot](../../../dist/audio-upstream-pullup/upstream-usb-layers.png) shows these deficiencies: dashed signal projections cross pale-orange power copper on inner2 and inherited signal gaps on inner1. The previous local codec GND patch remains present.

Two reference-aware alternatives were retained as **unapplied, unsuccessful bounded searches**: one additionally frees inner2 `HUB_STRAP_47` (`saved_phase_null_0_10`); the other also frees inner1 `CTRL_HAPTIC_RIGHT_SDA` (`saved_phase_null_12_8`) and `CTRL_IMU_SCL` (`saved_phase_null_13_2`). No full corridor was found with the projected ground margin, including a four-field trial. This is not a proof of impossibility. Those three tracks are **unchanged** in the native milestone. Next, try preserving the checked pair while relocating these inner-layer crossings, then add bounded inner2 GND corridors, local return stitches and any necessary CTRL_3V3 feeds. Regenerate and prove both planes' connectivity, old partitions and reference coverage before treating the channel as qualified. More routing without reference closure is not manufacturing acceptance.

## Recovery and reproduction

An initial native integration candidate, SHA256 `6c24108020ea9fdb06cda3c1e6b04893a93547e579ccf53bf9ff485a19cfdcc4`, was rejected: 534 tracks / 551 vias / 298 findings and seven hard missing-pad errors. The first wrapper replayed only the original hub track prefix and omitted nine later bypass/bulk tracks. Its gzip/report are frozen here. Corrected replay includes all **37 HUB_3V3 phase tracks**, retaining those nine exactly. The corrected intermediate paired stage is `dist/audio-upstream-channel`, SHA256 `82a318d4a7decfd9fd622086e13b8934682c79056ac99cb315f137ca3b6208c4`, 543/555/282. The final stage adds only the pullup branch. Rejected output was never promoted as checked geometry.

Run from the repository root with the existing dependencies and Shapely/matplotlib environment:

```sh
# Planning replay; leaves native files untouched until the build.
/workspace/switch-python/bin/python scripts/plan_audio_upstream_channel.py
/workspace/switch-python/bin/python scripts/plan_audio_pullup_branch.py
# Full verification of final native routing; stages passed separately in this task.
SWITCH_PYTHON=/workspace/switch-python/bin/python bash scripts/verify_audio_upstream_channel.sh
# Optional intermediate stage without the pullup.
CHANNEL_PULLUP=0 node --import tsx scripts/build_audio_upstream_channel.tsx
# Optional failed reference-aware searches, saved separately.
CHANNEL_REFERENCE_AWARE=1 /workspace/switch-python/bin/python scripts/plan_audio_upstream_channel.py
CHANNEL_REFERENCE_AWARE=1 CHANNEL_REFERENCE_EXTRA_CONTROLS=1 /workspace/switch-python/bin/python scripts/plan_audio_upstream_channel.py
```

The full wrapper was not redundantly rerun after its stages passed. `milestone-verification.json` records the limited acceptance, not full-board readiness. No order, payment, merge, new repository, registry release or progress-site publication. Goal remains ACTIVE; no user input needed for the next independent engineering work.
