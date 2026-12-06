# Outer drill clearance repair

Native carrier SHA256 `70dd660a036fb033ce55cc48ecf9d6e1fa9fc05767c6501cbf3ff1640b4d829b` in `dist/outer-drill-repair/circuit.json`. Source `studies/outer-drill-repair.tsx`, with `GROUND_REPAIR=1 CHANNEL_PULLUP=1`. This supersedes the hub-upstream engineering candidate; root/registry remains 1.0.17. No site or registry release.

The targeted outer-layer drill-to-track audit falls from **42 findings to zero** against the 0.2 mm rule. Nearby minimum is 0.19999999999882442 mm, the floating-point representation of 0.2 mm. The 42 original pairs now measure about 0.205–0.211 mm. [Measured plot](clearance-repair.png) was visually inspected; [paired values](clearance-pairs.json) retain each original pair. This closes a targeted geometry screen, not full fabrication or tolerance acceptance.

32 via sites move at most 0.017500018 mm. Two packed sites keep the via fixed and relieve neighboring HUB_3V3 / CTRL_3V3 wire vertices by at most 0.009283482 / 0.010316022 mm. 34 tracks change; the other 515 tracks retain exact copper and bindings. One manually placed GND primitive and its four PCB ports follow its displacement. All 591 via dimensions (0.45 mm pad / 0.30 mm drill), layers and tenting are retained. Supplier parts, pads, component poses, logical connections, board and CAD records are unchanged.

Native and independent hard-error checks pass. Counts remain **549 tracks / 591 vias / 272 unresolved port findings**; 190 selected nets / 988 ports pass, 346 GND pads and 72 control-supply pads connect. All 13 audited supply/control/USB port partitions are preserved. Inner drill and plane/drill checks pass. Typecheck passed. Remaining warnings: 67 trace style, 422 isolated pour, one missing courtyard.

USB, audio, hub clock and RP2040 clock reference geometry is checked against the prior native board. Moving one CTRL_SWITCH_USB_N signal via changes its intentional own-antipad projection: segment 5 unreferenced centerline changes from 0.8475992298813545 to 0.8477863437053127 mm, and segment 10 uncovered swept area changes from 0.04619995900666907 to 0.04620218217435316 mm². The verifier reports both changes. Coverage outside the original 0.45 mm signal-transition convention is not worse; that convention was not enlarged. Existing audio/USB and upstream hub pair lateral coverage outside their original 0.6 mm diagnostic zones remains clear. These geometric checks do not establish impedance, skew, return inductance, eye margin or hardware operation.

## Reproduction

From the repository root, with pinned npm dependencies and Python Shapely installed:

```sh
/workspace/switch-python/bin/python scripts/plan_outer_drill_repair.py
SWITCH_PYTHON=/workspace/switch-python/bin/python bash scripts/verify_outer_drill_repair.sh
MPLCONFIGDIR=/tmp/switch-matplotlib XDG_CACHE_HOME=/tmp/switch-font-cache /workspace/switch-python/bin/python scripts/plot_outer_drill_repair.py
```

`plan.json` records all exact transformations. `via-only-plan.json` retains the first 32-move stage and its two blocked sites. `check_outer_drill_proposal.py` makes a private synthetic proposal used only for planning; `proposed-outer-via-drill-clearance.json` is that synthetic audit (SHA256 `1b50a91d6f0fe5a7e54afd96963d0ab58bab615b391466d4b0ab963ad0d72638`), not a native build. Final acceptance uses the native SHA above and `dist/outer-drill-repair/milestone-verification.json`. The shared outer-drill checker now accepts an optional baseline directory; its default remains unchanged for older reproductions.

## Remaining work

The goal remains ACTIVE and the carrier is not order-ready. Module-to-U50 common USB pins 7/8 still need routing and full channel qualification. Global supplies, startup/input protection, charging, both-module electrical/boot/mating compatibility, stackup and manufacturing export checks remain open. 295 meshes previously loaded; CAD records are preserved but meshes were not reloaded in this milestone. Exact J30/U62 models and the selected ER-TFT070-6 capacitive assembly, folded ribbons, bezel/cavity fit and RGB bridge/power qualification remain unresolved. Board-only verification and later hardware acceptance remain separate. No order, payment, merge or publication is authorized by these results. Nothing currently needed from the user.
