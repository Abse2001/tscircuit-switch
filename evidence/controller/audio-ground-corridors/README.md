# USB ground corridor checkpoint — goal ACTIVE

Current engineering source: `studies/audio-ground-corridors.tsx`, with
`GROUND_REPAIR=1 CHANNEL_PULLUP=1`. Current native output:
`dist/audio-ground-corridors-six-repaired/circuit.json`, SHA256
`517c42c38af7f0268e8da69a5e2b5d1b316cb49df913ac3bbdd6f5ebeb353773`.
Root/registry remains 1.0.17. This is not an order or publication release.

The checked result has **547 tracks, 570 full-stack 0.45/0.30 mm vias and
280 unresolved port findings**. Typecheck, native and independent geometry
checks passed; all 188 selected nets/984 pads, 346 GND pads and 72 CTRL_3V3
pads connect. The final editable source was rebuilt after type corrections
and reproduced the same native hash. The wrapper's stages were run separately;
the complete wrapper was not repeated redundantly.

Six old inner crossings were reworked, retaining their original endpoints,
net bindings and every pre-existing drilled barrel: HUB_STRAP_47,
CTRL_HAPTIC_RIGHT_SDA/SCL, CTRL_IMU_SCL/SDA/INTERRUPT. All other 538 old tracks,
including the USB pair and pullup, preserve their geometry and binding apart
from regenerated pour-contact annotations. All original parts, pads, poses,
logical records, CAD and board records remain exact. Five explicit GND vias
introduce only native pseudo via/port records, not new BOM parts. Eight control
vias, five GND stitches and two supply-feed vias account for all 15 added holes.

Two bounded inner2 GND regions replace portions of the local CTRL supply
pour. Three 0.25 mm CTRL feeds reconnect affected supply islands. The last two
feeds use existing full-stack supply barrels on the bottom layer; the rejected
C610 top-layer loop is not installed. Native pour unions are compared against
the six-crossing predecessor within the two rectangular patch bounds expanded
by 0.51 mm, feed wire buffers of 0.4 mm, and feed-via disks of 0.6 mm. Outside
that explicit scope the union delta is numerical zero. The guard checks every
old supply tree and every reworked control net; the seven SYS_5V and two AON
trees retain their pad partitions and remain globally incomplete supplies.

Both USB leg centrelines now project onto connected adjacent main GND on top
and bottom outside the **diagnostic** 0.6 mm signal-via zones. All five return
annuli attach fully to main GND on both inner layers. However, the N leg still
has 0.14632 mm² top and 0.38933 mm² bottom missing GND within an extra 0.15 mm
lateral measurement margin. Neither that margin nor the diagnostic radius is
a USB specification. Via antipads, return inductance, coplanar effects, 90 Ω
impedance, eye performance, enumeration and audio operation are unqualified.
Prior controller USB reference metrics improve; audio-clock metrics do not
worsen. Do not call this USB acceptance.

Actual CAD loading again passes **295 meshes, zero failures**; exact J30 and
U62 models remain missing. The display assembly, folded ribbons and connector
mating are not mechanically accepted. Minimum drill-to-foreign inner wire is
0.200 mm and drill-to-foreign inner pour is 0.272953509 mm. Native warnings
remain: 65 style, 414 isolated-pour, one courtyard, and 280 port findings.
Floating copper cleanup, global power, protected startup, module electrical
and mating qualification, high-speed interfaces and mechanics are still open.

## Reproduce

Install the pinned npm dependencies and Python Shapely, then run from repo root:

```sh
SWITCH_PYTHON=/path/to/python-with-shapely bash scripts/verify_audio_ground_corridors.sh
```

The saved six-crossing native predecessor is hash-checked. To recreate it from
the editable crossing source, run
`CHANNEL_PULLUP=1 node --import tsx scripts/build_audio_reference_crossings.tsx`.
Historical three/four stages use `REF_CROSSING_STAGE=3/4` and their frozen plans.
The planners save exact selected routes; a repeated path search is not required
to build the board. The final checks and four-layer plot are in the current
native directory, especially `milestone-verification.json` and
`upstream-usb-layers.png`. The checkpoint manifest hashes the files committed
with this study; it does not describe a registry release.

## Rejected and intermediate evidence

The corrected six-crossing predecessor alone has 544/563/282 and isolates one
CTRL pad. The first corridor version has 545/568/282 and isolates six CTRL pads.
Neither is accepted. The final three feeds restore all 72 supply pads while
retaining all 346 ground pads and return the findings to 280.

Older four-crossing corridor trials and their repaired variants are historical
prototypes. A top C610 feed restored supply but isolated three GND pads, making
native findings jump to 873 because its net root lay in a small ground island.
It was rejected; the complete CTRL phase replay experiment gave the same
physical result and is not installed. An initial six-crossing plan also touched
a retained SCL via: the corrected planner reserves all retained prefixes,
suffixes and barrels before planning the final two crossings. Frozen rejected
JSON/source snapshots preserve these facts without presenting them as success.

Next: address the remaining lateral reference defects and transition fields,
then continue viable routing clusters and the global supply/startup work.
Preserve these new adjacent-layer shadows in future routing searches; the
general Context helper does not yet reserve this new pair automatically.
