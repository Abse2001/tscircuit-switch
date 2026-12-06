# Module USB candidate — return-path repair remains open

Native engineering candidate: `studies/module-usb-pair.tsx`, flags `GROUND_REPAIR=1 CHANNEL_PULLUP=1`, output `dist/module-usb-pair-initial/circuit.json`, SHA256 **b741f1aebbfde768c71368451308ceb73152c8b5ea4dbb1588619f54239c6548**. **551 tracks / 596 full-stack 0.45/0.30 mm vias / 264 unresolved port findings**. [Measured native layout and missing reference](native-pair-reference.png) was visually inspected. The prior outer-drill checkpoint remains intact in `dist/outer-drill-repair` (549/591/272). This candidate passes bounded connectivity/geometry/CAD checks but **fails the new USB reference requirement**; do not treat it as an accepted USB channel or manufacturing release. Root package and existing publication receipts are unchanged at 1.0.17; no registry verification, registry release or site update occurred.

## Scope and checks

Connects module J2.3/5 (absolute103/105) to switch U50.7/8 using a paired corridor: nominal0.25mm copper /0.15mm gap, two signal vias per leg. Only R501 moves, from(-13,10.5) to(-14,11.2)mm, and only its select track `saved_phase_null_41_0` is replaced. A new GND via at(-13.8,10.55)mm reconnects R501's displaced ground pad. It is a low-current DC connection, not a qualified USB return stitch; full annular attachment to the existing pour was not required or claimed. A minimum0.1mm same-net pad-to-annulus gap was screened to avoid placing this via in the SMT pad.

All548 other tracks retain exact copper/bindings. All591 original via geometries, layer spans and settings remain; supplier parts, logic, model assets and unlisted pads/poses remain exact. Native and independent hard errors: zero. 192 selected nets/992 ports pass; 346 GND pads and72 control-supply pads connect. Existing SYS_5V/AON_3V3/HUB_3V3/MODULE_3V3 and mux-control port partitions are preserved. Existing USB/audio/clock reference projection does not worsen. Outer, inner and plane/drill screens remain at zero findings. Typecheck passed. Remaining warnings:68 trace style,424 isolated pours, one courtyard.

Core reverses the new paths and emits0.25mm endpoint markers. Four finite endpoint span upper envelopes consequently use0.25mm instead of the planner's0.1mm; `scope-verification.json` lists each exact span. New-route clearance uses the maximum endpoint width, while `analyze_module_usb_connectivity.py` proves continuity with the minimum endpoint width and drilled holes removed. This bounds geometry without accepting a taper interpretation or fabrication export. The older uniform-width rail checker remains strict and rejects these variable-width spans; it was not weakened.

All **295 actual available meshes load**, zero failures. R501's289 vertices/590 triangles match the expected rigid translation; its actual model bounds overlap no other model bounds. Every unlisted CAD record remains exact. Exact **J30/APCI0146-P001A/C841645** and **U62/TLV75533PDYDR/C28642215** models remain missing. Folded LCD/touch ribbons, capacitive assembly/bezel/cavity fit and STEP round-trip remain unverified; loading the true panel mesh is not an assembly-fit qualification.

## Open USB and module qualification

The new routes measure N25.707684059mm / P23.353108519mm, difference2.354575540mm, excluding via vertical propagation. Outside the existing diagnostic0.45mm own-transition zones, **4.470785mm top and13.984259mm bottom** lack connected adjacent GND. The entire bottom segment lies outside the current inner2 GND windows. No90ohm stackup, full-channel skew/eye/return-inductance, enumeration or hardware acceptance exists. Do not add length matching before the return path and stackup are qualified.

`pin-control-contract.json` pins the exact RK module0.1.26 hash and archived CM4/RK manufacturer tables. Contact103 is D− (RK R38),105 is D+ (RK R37), agreeing with U50.7/8; matching functions alone do not establish electrical compatibility or Linux support. CM4 NC76/104/106 remain clear.

The safe default remains disabled: R50010kohm pulls active-low OE to MODULE_3V3, with no active enable driver. R501100kohm selects the hub branch when eventually enabled. Carrier ID101 is connector-only, reaching RK T37. RK VBUSDET/T38 is pulled to module VCC_3V3 via R46/10kohm, not sensing the carrier connector. Qualify host/recovery/attach/power sequencing and the real BSP before installing a shared ID strap or enable driver. Recovery still lacks a completed external connector implementation.

Next repair adjacent GND and transition returns while preserving all old supply/control partitions and RF coverage. Bounded PD_RESET/HDMI_HPD/PD_SCL/HDMI_DDC_SCL rework may be needed; record the actual new-route crossings before changing them. A lower connector via field may shorten the long N escape; assess it together with the return repair, not as an unqualified skew fix. Global power/startup/input protection, both-module electrical/boot/mating acceptance, actual display RGB bridge/power/mechanics and full fabrication exports remain open. Goal ACTIVE; not order-ready. Nothing currently needed from the user.

## Reproduction and rejected evidence

With pinned npm dependencies and Python Shapely installed:

```sh
python3 scripts/audit_module_usb_contract.py
/workspace/switch-python/bin/python scripts/plan_module_usb_pair.py
/workspace/switch-python/bin/python scripts/plan_module_usb_ground_stitch.py
npm run check
GROUND_REPAIR=1 CHANNEL_PULLUP=1 node --import tsx scripts/build_module_usb_pair.tsx
SWITCH_PYTHON=/workspace/switch-python/bin/python bash scripts/check_module_usb_initial.sh
MPLCONFIGDIR=/tmp/switch-matplotlib XDG_CACHE_HOME=/tmp/switch-font-cache /workspace/switch-python/bin/python scripts/plot_module_usb_pair.py
```

Ground planning reads the frozen unrepaired gzip and its hash-matched ground report; it never depends on reverting the checked output. `candidate-verification.json` explicitly requires further reference repair despite passing the bounded checks.

Archived searches are unapplied diagnostics, not proof of global impossibility: top/outer/four-via searches, several proposed control removals, uncoupled routes and virtual0.65mm corridors. The physical-only uncoupled routes are explicitly rejected in `physical-diagnostic-analysis.json`. Two-resistor relocation was abandoned; the successful candidate preserves R500 and its original supply/enable copper. Initial paired-fanout failures are retained. Native `da7a7c030281` was rejected for a moved-R501 pad/hub-via collision. `d85c4d6a4480` cleared that collision but left R501 ground isolated (345 main GND pads,857 findings). The final DC ground via restores346 pads and264 findings. Its geometry does not close the USB reference gaps.

No order, payment, merge, site or registry publication.
