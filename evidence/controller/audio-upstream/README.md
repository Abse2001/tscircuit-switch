# Hub-to-codec USB continuation — no new copper applied

Saved native development remains local commit `a98c438`: `dist/audio-usb-pair/circuit.json`, SHA256 `6087fb2334b9a8676f9646f2f052072fcf49bba213ceffc22bcb38a9f0edbd8b`, **541 tracks / 552 vias / 290 unresolved findings**. The hub-to-series-resistor connection is still incomplete. These are bounded geometric probes, not a fabricated-channel or native-board acceptance.

## Breakout result

`USB_PORT3_N/P` leave U10.6/7 at (-4.4125,19.25/18.75). Their destinations are R700.1/R701.1; the D+ pullup R702.2 also needs a branch. The existing codec-side pair, series values, parts, and all saved native copper are unchanged.

- Ten greedy width/order probes: 0.30/0.25/0.20/0.15/0.10 mm, both orders. Either leg can escape alone, but no complete pair was found after reserving its nearest escape.
- 576 alternative first-site probes: 0.20/0.15/0.10 mm, both orders, first 96 valid sites per case on a 0.1 mm grid within ±4 mm, with 0.05 mm wire search. No pair found in that bounded search. This is not a proof of impossibility or an exhaustive search of the board.
- Nine diagnostic obstacle-removal cases identify **`hub_3v3_18`**, a HUB_3V3 supply track under the QFP body, as a useful rework candidate. Omitting only that track from the planning obstacles permits both 0.30 mm signal escapes. Omitting `hub_bypass_supply_6` alone does not. No track was removed from any saved board or editable source.

## Unapplied supply candidate

`supply-rework-probe.json` retains the original track's first 16 route nodes exactly, including its original first through-via and initial bottom section. It replaces only the subsequent route suffix in the geometric candidate, keeping **0.20 mm width and two total 0.45/0.30 through-vias**. The second via moves near the same terminal splice. Both signal breakouts are reserved during its search; each uses one via. The earlier full-track replacement trial is retained separately as an unselected diagnostic.

The independent candidate screen checks 14 nonzero wire segments and three newly proposed vias against immutable prior copper, each other and existing checked signal-reference reservations. It does **not** include regenerated pours. No native rendering, GND or HUB_3V3 physical partition proof, PDN acceptance, differential coupling, whole-channel skew, impedance, or USB operation is claimed. The long USB trunk and reference corridor must be planned jointly before this supply candidate is eligible for application. A pair of independent fanouts is not a complete USB pair.

[Saved versus candidate plot](hub-breakout-candidate.png) shows top and bottom, orange supply and blue/red USB. This plot was inspected; the right column is explicitly unapplied geometry. It shows the supply's bottom detour and the two breakout sites, not accepted reference planes.

## Baseline and CAD integrity

All **669 prior checkpoint file hashes** matched before the handoff update. The intentional `HANDOFF.md` update is the only prior manifest path now allowed to differ. Native/source/model files remain byte-identical; the existing checked CAD report still records **295 actually loaded placed meshes, zero failed loads, exact J30/U62 models missing**. Upstream RK connector CAD substitutions and display folded-tail fit remain separate open issues. No new native build or mesh-load run is claimed for these unchanged files.

## Reproduce

Run from the repository root with a Python environment containing Shapely and matplotlib:

```sh
/workspace/switch-python/bin/python scripts/probe_audio_upstream_escapes.py
/workspace/switch-python/bin/python scripts/probe_audio_joint_breakout.py
/workspace/switch-python/bin/python scripts/probe_audio_supply_wall.py
/workspace/switch-python/bin/python scripts/probe_audio_supply_rework.py
/workspace/switch-python/bin/python scripts/plot_audio_upstream_probe.py
/workspace/switch-python/bin/python scripts/verify_audio_upstream_probe.py
```

The 576-site probe takes several minutes. These scripts never write native circuit files or source-routing inputs. Check `probe-integrity.json` for the limited pass scope. [Current public stackup data and calculator discrepancy](../../fabrication/usb-stackup/README.md) is saved alongside the routing investigation. No order, payment, merge, registry/site publication, or small remote release. Goal remains ACTIVE; nothing needed from the user.
