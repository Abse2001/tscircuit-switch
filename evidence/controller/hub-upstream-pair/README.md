# Hub upstream USB pair and ground windows

The hub upstream port was physically unrouted. This milestone connects
U10.58→U50.2 (N) and U10.59→U50.1 (P), while replacing eight specific old tracks
and retaining the other539 exactly. The switch is the actual TS3USB221ERSER /
C129313; its port1 pin map was checked against
[TI SCDS263E](https://www.ti.com/lit/ds/symlink/ts3usb221e.pdf). U50 common-port
pins7/8 to the module remain a separate unrouted link. This is not a complete
working USB host channel or electrical/module-compatibility acceptance.

Current engineering source: `studies/hub-upstream-ground.tsx`, with
`GROUND_REPAIR=1 CHANNEL_PULLUP=1`. Native `dist/hub-upstream-pair/circuit.json`
SHA256 **ba861c4e6d656f874004866e86ae852cec77a6ce1324fd4ac400c373d11952ea**.
Root/registry release remains1.0.17; this is a Git engineering checkpoint.

| Measurement | Previous verified carrier | Current engineering carrier |
| --- | ---: | ---: |
| Tracks | 547 | 549 |
| Full-stack0.45pad/0.30drill vias | 574 | 591 |
| Unresolved port findings | 280 | 272 |
| Selected nets / physical ports passing | 188 /984 | 190 /988 |
| Main GND pads connected | 346 | 346 |
| Main control-supply pads connected | 72 | 72 |

## Exact scope and actual-plane checks

The five supply replacements are `hub_3v3_11`, `hub_3v3_18`,
`hub_bypass_supply_5`, `module_3v3_8`, `hub_3v3_8`. The three control replacements
are `saved_phase_null_16_5` (USB_PORT4_POWER_EN), `saved_phase_null_51_1` (PD_SCL),
and `saved_phase_null_0_14` (HUB_RBIAS). The control paths keep their old
prefixes/suffixes outside the documented crossing spans. All original
components, pads, poses, logical records, CAD and board remain exact, with
only two additional GND via primitives/ports. No component or model is moved.

One deliberate topology change: the U10 lower supply feed `hub_3v3_18` now
joins the existing HUB_3V3 tree at C101.1 instead of the northern bus point.
Its original source pad remains; independent geometry proves the complete
HUB_3V3 port partition is identical. The other seven replacement endpoints
remain exact. All unlisted old barrels remain in place. This avoids forcing
another supply crossing through the upstream USB ground corridor.

Two inner2 GND windows replace control-supply copper beneath the new pair:
[-14,11]→[1,25.6]mm and[-19.5,8]→[-14,13.3]mm. Explicit GND pours are required;
cutting the supply windows alone did not fill them. Two full-stack return
stitches at(-2.4,21.6) and(-18.8,11.3)mm actually join both inner main-GND planes.
Their full annuli are checked geometrically. The original control supply stays
connected; no heavy rail/charging/PD input-protection study is enabled.

The final [milestone verification](../../../dist/hub-upstream-pair/milestone-verification.json)
proves zero native/independent hard errors, all190 selected nets/988 ports,
all346 GND/72 control-supply pads, and unchanged old supply/control partitions.
Existing controller USB/audio clock, codec USB lateral-reference and hub clock
coverage do not regress. New-pair centreline GND projection passes outside
its own transition disks; wire width plus0.15mm lateral ground coverage passes
outside diagnostic0.6mm signal-via zones. These exclusions are geometric
review conventions, **not** qualified RF-return or SI limits.

The new pair uses0.25mm coupled wires/0.15mm gap and narrow0.1mm endpoint escapes.
Actual trace lengths are29.909347mm N and26.941651mm P, difference2.967696mm.
Each leg has four signal vias. Virtual1.35mm routing fields are only planning
reservations; every physical native via remains0.45/0.30mm. There is no accepted
90Ω calculation, full channel skew budget, eye, return-inductance, enumeration
or hardware result. HUB_RBIAS analog layout/USB switch power sequencing also
need electrical review; preserving a net does not qualify its performance.

[Actual four-layer plot](native-four-layers.png) and SVG were inspected.
All original CAD records/assets are exact, so this milestone does not claim
a new model load. Carrier count remains295 previously loaded meshes; exact
J30 and U62 models, folded display ribbons and full assembly fit remain open.

## Fabrication findings remain open

[JLCPCB's capability table](https://jlcpcb.com/capabilities/pcb-capabilities),
checked2026-12-06, supports the retained via diameter increment0.15mm over the
hole. It lists0.2mm via-hole-to-track clearance, including a separate inner-layer
row. The existing inner drill and plane/drill checks pass. A new
[outer drill-to-track screen](../../../dist/hub-upstream-pair/outer-via-drill-clearance.json)
finds **42 geometrically identical baseline gaps below0.2mm**, minimum nearby
0.190670mm; this routing adds or changes none. They must be repaired before
fabrication acceptance. The screen covers finite outer wire spans; pads,
planes, NPTHs, other PTH rules and fabrication tolerances remain separate.

The plan checker also retains one unchanged baseline result just inside its
conservative annulus spacing allowance; it is recorded explicitly. The shared
rail analyzer now skips coincident different-width via markers, which have no
finite segment, while still rejecting finite variable-width spans. Native
and independent checks retain their original board tolerances. Current
warnings include67 trace-style,422 isolated-pour and one courtyard warning;
these are not a manufacturing acceptance certificate.

## Rejected stages and reproduction

The first native replay kept the old PD_SCL path and was rejected for two
collisions; the PD phase is now replayed explicitly, and all eight replacements
must match the plan. A DRC-clean initial candidate failed actual reference
checks because it ran over the supply plane. Empty supply windows and an
initial filled-window stage also failed reference checks. Their compressed
native outputs/reports are retained here as diagnostics, not accepted boards.
The current planner reserves wider reference space and revalidates cached
control segments before reusing them. Only fully restored plans can render.

```sh
# Existing pinned npm environment; Python Shapely2.2.0 / Matplotlib3.11.2 used.
# Planner is read-only; frozen baselines and patch decisions accompany this folder.
/workspace/switch-python/bin/python scripts/plan_hub_upstream_pair.py
/workspace/switch-python/bin/python scripts/plan_hub_upstream_ground.py
SWITCH_PYTHON=/workspace/switch-python/bin/python bash scripts/verify_hub_upstream_pair.sh
MPLCONFIGDIR=/tmp/switch-matplotlib XDG_CACHE_HOME=/tmp/switch-font-cache /workspace/switch-python/bin/python scripts/plot_hub_upstream_pair.py
```

The ground planner reconstructs its frozen unfilled reference privately from
the committed gzip, verifying the hash; it does not depend on the current
output being that earlier stage. No supplier raw payload, token or session
state is included. The checkpoint manifest is a Git file inventory, not a
registry publication receipt.

Next repair the42 existing outer drill clearances, continue module-to-switch
USB routing and channel qualification, and close real power startup/global
rails, both-module mating/boot and selected panel/bridge/ribbon mechanics.
Board-only acceptance and later hardware acceptance remain separate. Goal
ACTIVE; **not order-ready**. Nothing currently needed from the user for
independent work. No order/payment/merge/site/registry release.
