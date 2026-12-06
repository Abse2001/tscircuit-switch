# Module USB return repair — lateral via-field gaps remain

Current engineering source `studies/module-usb-return.tsx`, flags `GROUND_REPAIR=1 CHANNEL_PULLUP=1`. Native `dist/module-usb-return-initial/circuit.json` SHA256 **9ac59c6cbcd39cd9ce2f4a53f026550cd5a085a5c0e56fb1dc40d027734c938a**. **551 tracks / 604 full-stack0.45/0.30mm vias / 264 unresolved port findings**. [Actual native reference layout](native-return-reference.png) was visually inspected. This advances the frozen551/596/264 candidate in `dist/module-usb-pair-initial`; that input and the older outer-drill base remain intact. Root package and publication receipts remain1.0.17; no new registry verification, site or registry release.

## What changed and what passed

The native assessment first identified three control traces interrupting adjacent ground: PD_RESET (`saved_phase_null_48_1`), PD_SCL (`saved_phase_null_51_1`), HDMI_DDC_SCL (`saved_phase_null_65_0`). Only bounded spans of these three tracks are replaced. Their original prefixes/suffixes, all548 other tracks, all596 original via geometries/bindings/settings, all parts/pads/poses/logical assignments and CAD records are preserved. PD_RESET and HDMI_DDC_SCL each add two full-stack vias; PD_SCL finds an inner1 detour without additional vias.

A nominal inner2 GND window at[-24.8,5.7,-19.2,15.5]mm replaces only the intersecting CTRL_3V3 pour pieces, with0.27295mm source cutout gap. Native inset/holes are included in all measurements; the source outline is not assumed to be solid copper. Four GND returns at(-24,8.6),(-23.8,6.25),(-20.4,14.85),(-20.4,12.35)mm attach through the stack. Each actual annulus has **zero area outside connected main GND on both inner1 and inner2**. This is more than checking a GND tag; it is still not an RF-inductance qualification.

Native hard errors and independently rerun hard errors are zero. Typecheck passed. 192 selected nets/992 ports pass,346 GND pads and72 control-supply pads connect. Original global supply and relevant control port partitions match. Existing controller/audio/hub USB and clock reference geometry does not worsen. Outer, inner and plane/drill screens have zero findings. All **295 actual available meshes load**, zero failures, with every prior CAD record and pose exact. Exact J30/U62 models and actual panel/folded-ribbon assembly fit remain open.

## Measured improvement and remaining rejection

Using unchanged conventions:

| Metric | Previous candidate | This candidate |
| --- | ---: | ---: |
| Top centreline gap outside own0.45mm transition zones |4.470785mm|0mm|
| Bottom centreline gap outside own0.45mm transition zones |13.984259mm|0mm|
| N missing lateral GND area outside own0.6mm zones |7.313412mm²|0mm²|
| P missing lateral GND area outside own0.6mm zones |9.920144mm²|1.238391mm²|
| Nearest attached main-GND return distance at four signal vias |2.446–6.627mm|0.700–0.800mm|

Lateral projection includes0.15mm beyond the trace copper edge. Total missing lateral area falls about92.8%. No exclusion radius was enlarged. `assessment.json` retains the pinned before case; `native-assessment.json` lists every remaining physical obstruction in the actual output. P-leg gaps remain around hub upstream N/P signal-via antipads, the HDMI_HPD via and the other module-leg connector via. **Full lateral reference, transition behavior, 90ohm stackup, full-channel skew/eye/enumeration and hardware acceptance remain unqualified.** Do not treat centreline coverage alone as accepted USB.

The signal pair itself is unchanged: N25.707684059/P23.353108519mm, difference2.354575540mm excluding vertical propagation. Its core endpoint-width behavior and conservative min-width continuity/max-width clearance checks are retained from the previous candidate. Return planners reserve actual RF traces on adjacent layers, adding0.08mm for the difference between0.20mm ground-pour clearance and0.12mm routing clearance. Native pours and all old reference checks then validate the result independently.

Warnings remain68 trace style,436 isolated pour and one courtyard; the isolated-pour count rises from424 and is not accepted manufacturing output. Full Gerber/PTH/NPTH/annular/tolerance/stackup/thermal checks, input/charging/global power, both-module electrical/boot/mating acceptance, host/recovery enable/BSP, exact J30/U62 CAD and selected RGB display/bridge/power/mechanics remain open. The mux stays safely default-disabled. Goal ACTIVE, not order-ready, nothing currently needed from the user.

## Reproduction

From the repository root, with pinned npm dependencies and Shapely installed:

```sh
/workspace/switch-python/bin/python scripts/assess_module_usb_returns.py
/workspace/switch-python/bin/python scripts/plan_module_usb_return_controls.py
/workspace/switch-python/bin/python scripts/plan_module_usb_return_stitches.py
npm run check
GROUND_REPAIR=1 CHANNEL_PULLUP=1 node --import tsx scripts/build_module_usb_return.tsx
SWITCH_PYTHON=/workspace/switch-python/bin/python bash scripts/check_module_usb_return.sh
MPLCONFIGDIR=/tmp/switch-matplotlib XDG_CACHE_HOME=/tmp/switch-font-cache /workspace/switch-python/bin/python scripts/plot_module_usb_return.py
```

`return-verification.json` checks exact scope, old/new connectivity, all old reference metrics, four full native return annuli and both unchanged gap conventions. Its explicit status requires the remaining lateral gap to stay visible. `analyze_module_usb_connectivity.py` now accepts an optional directory; its previous default behavior is unchanged.

Next assess coupled-corridor and connector-field changes against the remaining P-leg signal antipads, together with any necessary bounded control rework. Preserve the completed control connections, all existing supply partitions and RF coverage, and rerun native checks before promotion. Isolated pour cleanup and full fabrication/SI qualification remain separate required work. No order, payment, merge, site or registry publication.
