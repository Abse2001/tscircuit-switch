# Additive USB transition return checkpoint — goal ACTIVE

Current source `studies/audio-transition-returns.tsx`, with
`GROUND_REPAIR=1 CHANNEL_PULLUP=1`; native
`dist/audio-transition-returns/circuit.json`, SHA256
`af41f22f079d2ff669e2639a6dcae289601350752f866f579335f9f760d2f155`.
Parent is 72dfd61, native `fd00443059e12ffc1c8f71aa37ce668c2bf0765c86c8ce9e886d7f8fc8aeed94`.
Root/registry remains 1.0.17. Not an order, site or registry release.

Adds four tented full-stack **0.45 mm pad / 0.30 mm drill** GND vias:

| New return | Position, mm |
|---|---|
| R1 | 15.49417719, -5.19652415 |
| R2 | -1.26830641, -0.36589078 |
| R3 | 0.66830641, 1.01589078 |
| R4 | 26.85, -3.05 |

All four annuli fully contact actual main GND on both inner layers. Actual
nearest two-plane-attached return distances, in source route-node order:

| Signal | Route node | Before mm | After mm |
|---|---|---|---|
| N | 3 | 1.3153 | 0.6519 |
| N | 11 | 1.7796 | 1.7627 |
| N | 20 | 1.7029 | 0.6519 |
| N | 43 | 1.6082 | 1.6082 |
| P | 3 | 0.6708 | 0.6708 |
| P | 12 | 2.2356 | 1.0607 |
| P | 28 | 1.7678 | 1.1236 |
| P | 46 | 0.6501 | 0.6501 |

These are geometric measurements, not an SI criterion. The bounded search
does not claim a global optimum. In particular two N transitions still have
relatively remote returns. Signal-via antipads, spreading/return inductance,
coplanar effects, stackup impedance, eye, enumeration and audio operation remain
unqualified. The prior zero centreline/extra lateral-margin gaps outside the
diagnostic 0.6 mm signal-via zones are preserved; the radius is not a USB limit.

**547 tracks / 574 vias / 280 unresolved findings**. Native and independent
geometry checks pass, all 188 selected nets/984 pads, 346 GND pads and 72 CTRL
supply pads connect. All **547 prior tracks**, all **570 prior barrels**, and
all original parts/pads/poses/logical/CAD/board records are exact, apart from
regenerated pour annotations. Four native pseudo via-components and 16 pseudo
ports are added; no BOM part or CAD model is added to the carrier. Existing
SYS_5V seven trees/AON two trees and affected hub/control nets retain exact pad
partitions. Old USB/audio-clock reference metrics do not worsen. Drill-to-foreign
inner wire/pour minima remain 0.200 / 0.272953509 mm, with no rule reduction.

Warnings: 65 style, **415 isolated-pour** (416 before), one courtyard, 280 port
findings. Physical floating GND groups decrease 265→264; CTRL groups stay 26.
Floating copper is not accepted manufacturing output. Carrier CAD remains the
preceding 295 loaded meshes, exact J30/U62 missing. No new carrier CAD load or
display folded-ribbon acceptance is claimed.

## Reproduce and continue

With pinned npm dependencies and Python Shapely:

```sh
SWITCH_PYTHON=/path/to/python-with-shapely bash scripts/verify_audio_transition_returns.sh
```

The wrapper's stages passed separately. The final typecheck also includes the
separate recovered input-eFuse CAD fixture. No redundant full-wrapper rerun.
`plan_audio_transition_returns.py` uses actual main-pour polygons and every
existing physical obstacle. Native attachment and distance proof are recorded
in `milestone-verification.json`; the four-layer plot highlights the four new
returns in dark green. Distance alone never sets acceptance.

The [input-eFuse recovery](../../usb-pd/input-efuse/README.md) restores an exact
supplier part and actual mesh in a separate one-part CAD fixture. It does not
connect raw USB power or enable charging. Continue with its autonomous
enable/OVLO/current/inrush/transient circuit and the missing global supplies,
plus full USB, both-module, display and mechanical qualification. No user input
is needed for the independent work. Not order-ready.
