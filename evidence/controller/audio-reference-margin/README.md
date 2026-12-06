# USB lateral reference geometry checkpoint — goal ACTIVE

Source: `studies/audio-reference-margin.tsx`, with
`GROUND_REPAIR=1 CHANNEL_PULLUP=1`. Native:
`dist/audio-reference-margin/circuit.json`, SHA256
`fd00443059e12ffc1c8f71aa37ce668c2bf0765c86c8ce9e886d7f8fc8aeed94`.
Parent is the checked 057c0ec ground-corridor milestone, native SHA256
`517c42c38af7f0268e8da69a5e2b5d1b316cb49df913ac3bbdd6f5ebeb353773`.
Root/registry remains 1.0.17. No site/registry publication or order.

The five measured lateral gaps were traced to six actual non-ground barrels.
This source deliberately relocates those six holes and their immediately
coincident wire vertices, keeping all other vertices, endpoints, widths and
bindings unchanged. These are explicit reworks, not a claim that every old
hole remains in place. The other 564 barrels and 541 tracks remain exact;
all USB pair/pullup geometry and all component/pad/logical/CAD/board records
remain exact. All full-stack vias stay 0.45 mm pad / 0.30 mm drill.

| Track/net | Original barrel mm | New barrel mm |
|---|---|---|
| HUB_STRAP_40 | 0.99, -1.00 | 1.44, -0.45 |
| USB_PORT4_OVERCURRENT_N | -3.15, 19.6875 | -3.15, 20.5875 |
| HUB_3V3 bulk feed | -1.15, 14.400024 | -0.95, 14.850024 |
| HUB_STRAP_17 | -2.95191536, 12.34808464 | -2.80191536, 12.19808464 |
| USB_PORT4_POWER_EN | -2.47893389, 12.79951978 | -2.37893389, 12.64951978 |
| HUB_STRAP_31 | -2.245, 3.88 | -1.945, 3.88 |

Native and independent checks pass at **547 tracks / 570 vias / 280 findings**.
All **188 selected nets / 984 pads**, **346 GND pads** and **72 CTRL supply pads**
connect. The affected six nets are connected; existing seven SYS_5V and two
AON local trees retain exact pad partitions and remain globally incomplete.
No previous controller USB/audio-clock reference metric worsens. Minimum
drill-to-foreign inner wire/pour stays 0.200 / 0.272953509 mm. Typecheck passes.
Native ground/power pour union changes are confined to the explicit old/new
hole disks and changed wire sweeps; outside that scope the delta is numerical
zero. The actual four-layer plot was inspected.

The previously missing extra 0.15 mm lateral ground margin is now **zero mm²**
on both outer layers for both legs outside the diagnostic 0.6 mm signal-via
zones. Both centrelines also retain zero gaps outside those zones. All five
existing return annuli still fully contact main GND on both inner layers.
These dimensions are diagnostic choices, not USB requirements. The signal
via antipads remain. This is **not** impedance, return-inductance, eye,
enumeration, audio operation or hardware acceptance. The unchanged CAD records
refer to the preceding actual 295-mesh load check; a new mesh load is not
claimed. Exact J30/U62 geometry and folded display-ribbon fit remain open.

Warnings remain: 65 trace style, **416 isolated pours** (414 before), one
courtyard and 280 unresolved port findings. Physical floating GND groups
increase **263→265**; CTRL floating groups remain 26. All pad-bearing ground
groups stay connected. Floating copper cleanup remains open; extra fragments
are not accepted manufacturing copper. No clearance rule is relaxed.

## Reproduce

From the repository root, with pinned npm dependencies and Python Shapely:

```sh
SWITCH_PYTHON=/path/to/python-with-shapely bash scripts/verify_audio_reference_margin.sh
```

The wrapper's stages passed separately; it was not redundantly repeated.
`locate_audio_reference_gaps.py` attributes the parent gaps to actual metal.
`plan_audio_reference_margin.py` reproduces the same saved plan hash after the
shared Context helper's reference protection update. It only proposes routes;
the build source replays the complete prior phases with six bounded changes.
The shared helper now reserves the completed USB_PORT3 pair/reference on both
adjacent inner layers for future routing searches. The current verification
report, connectivity reports and plot are in the native output directory.

## Continue

Review the signal-via transition fields and nearer return stitches; obtain a
validated stackup/impedance result and address remaining old reference gaps.
Then continue the missing global power/startup circuits, high-speed clusters,
module electrical/mating/boot qualification, display bridge/bias/ribbons and
complete mechanics. The remaining findings include single-port unfinished
interfaces and power boundaries: route counts alone cannot close them. Nothing
is needed from the user for the current independent work. Not order-ready.
