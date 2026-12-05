# Module, SSD and peripheral contact routing

Development source: `studies/contact-rails.tsx`. Native output: `dist/contact-rails/circuit.json`, SHA256 `a4dacaec71bc99c8880cb5c3dc24b2eb45093b78909e023d18f252b8652544f8`. This is an additive geometry checkpoint, **not order-ready**. Canonical root/build and registry remain verified 1.0.17; the isolated boost alternatives remain separate and disabled.

The candidate adds **17 tracks / four full-stack 0.45 mm pad / 0.30 mm drill vias** to the retained haptic-supply baseline. New total: **376 tracks / 401 vias / 563 unresolved port findings**, down from 605. Independent selected-net checks pass for **161 nets / 874 ports**. The 21 new physical contacts/bypass ports belong to four pre-existing logical nets:

| Net | Physical ports | Added tracks | Added vias | Scope |
|---|---:|---:|---:|---|
| MODULE_5V | 6 | 5 | 0 | J1 pins 77, 79, 81, 83, 85, 87 only |
| NVME_3V3 | 9 | 8 | 0 | Existing J30 supply contacts only |
| HP_3V3 | 4 | 3 | 2 | Existing U73 output, U72 supply and two capacitors |
| USB_PORT1_VBUS | 2 | 1 | 2 | Existing U20 output to C210 |

The unfinished USB_PORT2_VBUS path to C211 was not applied. All old tracks/vias, components, pads, source ports/net assignments and CAD records are exactly preserved. In particular the controller USB, MCU/core/clock, haptic controls and CM4 NC/conflicting-pin decisions do not change. No regulator, new feed, connector or enable was added. Bonding existing power contacts does not prove official-CM4/Abse-module compatibility or qualify an SSD, amplifier or USB load.

All **344 GND**, **72 CTRL_3V3**, **seven CTRL_SYS_5V** and **18 HAPTIC_3V3** pads remain in their respective connected copper components. New contact networks independently pass Shapely swept-copper/pad/barrel connectivity. Independent native hard routing/placement geometry errors: **zero**. Retained warnings: nine trace-style, 159 isolated-pour and one missing-courtyard warning. The native unrouted-board preflight remains; this is not complete fabrication output. Inner via-drill to other-net wire clearance stays at least **0.200 mm**, and drill to other-net inner-pour clearance at least **0.2729535 mm**. PTH and complete fabrication acceptance remain separate.

All **292 available actual carrier meshes** load with finite vertices/indices; exact J30 and U62 DYD models remain missing. No component or CAD position changed and no library geometry was substituted. Manufacturer LCD/Bourns geometry and the existing offline supplier bundle are retained. Folded display cables, bezel/touch opening, STEP round-trip and complete enclosure fit are still unqualified.

## Electrical limits of the new copper

The DC script uses exact authored segment widths/lengths and full 1.6 mm barrels, ignores beneficial pad/plane spreading, and reports the longest shortest-resistance terminal pair. This is a conservative interconnect screen, not an actual source/injection/load or thermal model. The feed position is not yet qualified. Currents below are hypotheses, not accepted maximum demands.

| Net | Hypothetical current | Nominal / thin-hot pair resistance | Conditional nominal / stress drop |
|---|---:|---:|---:|
| MODULE_5V | 3 A | 2.299 / 4.265 mΩ | 6.896 / 12.794 mV |
| NVME_3V3 | 2 A | 26.596 / 49.181 mΩ | 53.193 / 98.362 mV |
| HP_3V3 | 0.2 A | 20.193 / 36.638 mΩ | 4.039 / 7.328 mV |
| USB_PORT1_VBUS | 0.5 A | 25.559 / 47.140 mΩ | 12.779 / 23.570 mV |

The SSD bank especially needs a qualified regulator/feed position, possibly wider or distributed feeds, and an exact device's startup/peak/current and voltage budget. These contact links do not make NVMe usable yet. HP_3V3 already has U73/TLV75533PDBVR in the source; input/startup, DBV thermal capacity, TPA6138A2 supply demand and bypass/return placement remain open. USB output links here connect existing capacitors; they do not add missing loads/connectors or qualify inrush, decoupling, current limiting or VBUS drop. Complete battery/charger/AON/SYS5V/MODULE5V source architecture and both isolated boost studies remain unaccepted.

![Actual generated top and bottom contact copper](../dist/contact-rails/contact-rails.png)

## Controller USB trials — no copper applied

The original MCU USB_N escape has no bounded route at either 0.15 mm or the retained 0.10 mm minimum, with zero or two vias in the tested top/bottom search. An existing CTRL_HAPTIC_ENABLE via/local escape traps the pads. Four candidate haptic-via reworks were rejected for real copper clearance or lack of a reachable top escape. A 0.025 mm sampled local grid found only 27 clearance-valid via sites, all in the original small pocket. This is **not** a proof of global routing impossibility. A wider rework of interfering button/control inner tracks or controller placement may work. No tested haptic rework, pin swap, blind via, enable change or clearance relaxation was applied.

`evidence/controller/usb-pair/rejected-local-trials.json` records the bounded failures and clearances; `scripts/review_controller_usb_escapes.py dist/haptic-supply` reproduces the review. Raspberry Pi's [RP2040 hardware guidance](https://datasheets.raspberrypi.com/rp2040/hardware-design-with-rp2040.pdf) and TI's [TS3USB221E layout/pin guidance](https://www.ti.com/lit/ds/symlink/ts3usb221e.pdf) were consulted. TI confirms common D–/D+ pins 7/8; actual pair impedance, skew, transitions, reference-plane continuity and hardware USB operation remain unqualified. Do not copy the RP reference's two-layer trace dimensions into this four-layer board without the actual stack.

## Reproduction and next work

```bash
SWITCH_PYTHON=/workspace/switch-python/bin/python bash scripts/verify_contact_rails.sh
```

The entire script completed successfully. This runs typecheck, native replay/build, independent DRC, selected connectivity, ground/rail-island checks, both inner drill gates, actual CAD loads, the DC screen, bounded preservation proof, retained display-connector verification, plot generation and the legacy default haptic diagnostic regression. Paths and rejected pending clusters are retained in `evidence/power/contact-rails/paths.json`. `analyze_haptic_supply_islands.py` now accepts optional net/output arguments while keeping its original defaults.

Next: review the unfinished U20 output/bypass and the controller USB escape with broader but bounded control-track rework; qualify local bypass/return/thermal behavior; choose the actual SSD and regulated 3.3 V feed; resolve boost regulation/protection and independent protected startup. Continue panel/dual-module/fabrication/mechanical acceptance. No registry/site publication, order, payment or merge.
