# Remaining nets, batch 1: USB-C shield, USB-C VBUS sense, speakers

Source `studies/remaining-nets-batch1.tsx` (on top of `aon-short-trunk`), flags `GROUND_REPAIR=1 CHANNEL_PULLUP=1`. Native `dist/remaining-nets-batch1/circuit.json`. **565 tracks / 619 vias / 234 unresolved port findings** (was 264). Not order-ready.

![New copper](new-copper.png)

| Net | Pads | Route |
| --- | ---: | --- |
| USB_C_SHIELD | J90 EH1–EH4 | 0.5 mm, one bottom and two top links between the plated shell tabs, no vias |
| USB_C_INPUT_VBUS | J90 VBUS1/2, U90.VDD, C1900.1 | 0.4 mm, top, no vias (PD-controller VBUS sense/supply node only) |
| SPEAKER_R_P/N | U71 → J71 | 0.25 mm, top, 45/44 mm |
| SPEAKER_L_P/N | U71 → J70 | 0.25 mm, 130/131 mm, 2 vias each; P mostly top, N mostly bottom in the middle section |

**Existing copper changed:** one trace. `system_local_5v_5` (SYS_5V, U71.9→U71.13) wrapped round U71's right-side pins and sealed in OUTR_N. It was ripped up and rerouted between the same endpoints at the same 0.45 mm width, through two 0.3 mm vias via the bottom layer. All other 552 existing tracks and every existing barrel are exact.

**Ground:** new routes keep 0.45 mm off ground pads (except within 2.5 mm of their own endpoints), so the regenerated outer pour still reaches them. Two pads were still stranded (C745.2, J90.14) and got one stitch each to the inner1 main GND (`scripts/plan_ground_stitches.py`, frozen pre-stitch feedback in this folder). GND 346/346 connected.

**Pipeline note:** adding a *new* autorouting phase for these nets made this pinned core drop an unrelated existing trace (`audio_pair_AUDIO_USB_N_0`). The study therefore appends the paths to the existing last phase (127), which keeps every old trace.

**Checks** (`scripts/check_remaining_nets_batch1.sh` → `batch-verification.json`, PASS): each new net is one connected component. GND/CTRL/AON and all previously checked partitions are unchanged. Drill findings 0. Reference audits are no worse than baseline. Inner GND changes only at new copper. 295 meshes load. `npm run check` passes. Warnings: 73 style / 454 isolated pour / 1 courtyard.

**Limits:** speaker trace width is not a qualified current rating (the TPA2012D2 output is about 0.4 A rms into 8 Ω; 0.25 mm × 130 mm is about 0.26 Ω per leg at 35 µm). The left speaker legs are not routed as a tight pair. Shield-to-ground termination is not part of the schematic (the shield net only joins the four tabs).

## Reproduce
```sh
cd scripts && python plan_remaining_nets_batch1.py && cd ..
# ground: empty ground-plan.json -> build -> freeze before-ground-* -> (cd scripts && python plan_ground_stitches.py evidence/routing/remaining-nets-batch1) -> build
GROUND_REPAIR=1 CHANNEL_PULLUP=1 node --import tsx scripts/build_remaining_nets_batch1.tsx
SWITCH_PYTHON=python bash scripts/check_remaining_nets_batch1.sh
```
