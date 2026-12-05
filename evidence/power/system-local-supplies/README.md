# Local SYS_5V bypass trees and ground restoration

Verified development: `studies/system-local-supplies.tsx`. Native: `dist/system-local-supplies/circuit.json`, SHA256 **abf6c2bd5aa15ed5be4c8a65a4a74dd99e7b92160c392a65050d1ca345e36865**. **516 tracks / 530 full-stack 0.45 mm pad, 0.30 mm drill vias / 334 unresolved port findings.** Parent 610d0f1 has 498 / 522 / 376. No old trace/via, part, pad, placement, value, pin-net assignment, CAD record or board rule changed.

Fourteen new local supply paths connect bypass capacitors and power pins into seven physically verified trees:

| Tree | Connected pads | New supply paths |
|---|---:|---:|
| U71 amplifier / C744–C747 | 7 | 6 |
| U15 hub regulator input / C150–C151 | 3 | 2 |
| U20 pin2 / C200 | 2 | 1 |
| U20 pin6 / C201 | 2 | 1 |
| U21 pin2 / C202 | 2 | 1 |
| U21 pin6 / C203 | 2 | 1 |
| U110 input and existing enable tie / C1100 | 3 | 2 |

**The seven trees are not a complete SYS_5V rail:** global trunks and a qualified source remain absent. This closes local connectivity only, not the power budget, capacitor effectiveness, startup/fault behavior, return-loop impedance or thermal design. Existing U110 enable topology is preserved; no new autonomous power behavior is accepted.

Amplifier paths use 0.45 mm width. A 0.50 mm path could not clear its neighboring 0.28 mm lands at 0.5 mm pitch with the existing 0.12 mm clearance. The 0.45 mm choice preserves the rule. Hub/controller input paths use 0.40 mm; the existing enable tie uses 0.15 mm; other supply paths use 0.50 mm. Two USB-switch bypass connections need two vias each; the other twelve supply paths stay on top. Bypass and PDN performance remain to qualify, including the two via-containing loops and the amplifier's 10.875 mm inter-pin detour. The wire-only screen's largest thin/hot resistance is 0.02190 Ω, excluding source, return, vias, contacts and capacitor impedance. Its 1 A comparison is not allocated consumption or a current rating.

## Rejected intermediate and repair

Initial native 512-track/526-via candidate SHA256 **391f01987f5aacca53d0ca2c2c059a604268901062cfb07cdceba6644093da41** had no native hard errors but increased port findings to 942. Independent physical analysis found only 341/346 GND pads on the main tree. It is frozen as `before-restoration.circuit.json.gz` and was not accepted.

The stranded regions were C201.2/C645.2, R740.2, U71.4 and U71.12. Four explicit 0.25 mm ground stitches, each with one full-stack via, restore all 346 GND pads. Controller 3.3 V stayed at 72/72 throughout. Ground routes were planned against the actual frozen feedback geometry and the main inner1 ground fill. The first 0.50 mm search and its rejected escapes are retained separately from the final 14-path plan. No saved good copper was removed to obtain these paths.

## Verification

Native build and TypeScript check passed. Independent routing/placement checks report zero hard errors, with **44 trace-style / 281 isolated-pour / 1 missing-courtyard warnings** remaining; full-board unrouted preflight also remains. All 184 previously selected nets / 975 pads pass. Every previous rail/control/clock physical graph remains connected. All 21 SYS_5V pads belong to the seven intended local trees, and every new endpoint pair is checked against those physical groups.

Actual drill-to-foreign-inner-wire and drill-to-inner-pour checks pass without rule changes. Original controller USB reference coverage does not worsen; audio-clock reference coverage remains exact and attached ground-via count does not decrease. Display connector and dual-module control guards pass. All **295 actual carrier supplier meshes load**, with exact J30/U62 still missing. New local routing introduces no component models. Native copper plots are generated separately for amplifier, hub, USB switch and controller regions; visual review is recorded in the checkpoint manifest.

Reproduce the full gate with:

```sh
SWITCH_PYTHON=/workspace/switch-python/bin/python bash scripts/verify_system_local_supplies.sh
```

Stages were run individually rather than repeating a redundant full build. The source plans can be regenerated with `plan_system_local_supplies.py` and `plan_system_local_ground.py`; the latter uses the frozen gzip feedback. `local_routing_context.py` reads geometry without importing diagnostic modules or rewriting old reports. The final checkpoint includes editable source, frozen plans/feedback, actual output and reports together.

Not order-ready. Continue the protected power tree, complete load/sequence/fault qualification for both modules, high-speed routing, exact missing CAD, display bridge and physical enclosure/ribbon fit. Canonical registry version/site remain unchanged. No order, payment or merge.
