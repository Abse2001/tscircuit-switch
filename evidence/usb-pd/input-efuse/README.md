# Exact input eFuse import and CAD fixture

Restored **TPS259470ARPWR / C3662799** from the public supplier library. Raw
payload stays private; the attributed converted component, receipt and true
supplier OBJ are retained. `verify_pd_input_efuse_cad.tsx` builds a single-part
CAD fixture and loads the actual mesh: **1,727 vertices / 3,500 triangles**.
This does not add a part or mesh to the carrier's 295-mesh count. Exact J30/U62
are still missing. No operating power circuit is claimed by the fixture.

The [TI Rev C datasheet](https://www.ti.com/lit/ds/symlink/tps25947.pdf),
Tables 4/5-1, identifies the 470A as adjustable OVLO, active current limiting
and auto-retry. Pin3 is **AUXOFF**, pin4 **FLT**. The generic library's PG/PGTH
aliases do not define this variant. The script checks all ten pin functions.
TI specifies 2.7–23 V operation and 28 V input absolute maximum; those are
different limits. Integrated back-to-back FETs block reverse current. These
features do not establish safe transient, inrush, thermal or fault behavior on
this carrier. No stock/price claim is made.

Next: design the autonomous STUSB4500-controlled enable/OVLO network and its
detach/reset behavior, current limit, slew, transient clamps/discharge and
downstream capacitance; then check the manufacturer land pattern and build a
compact isolated power-path fixture. The [ST controller datasheet](https://www.st.com/resource/en/datasheet/stusb4500.pdf)
describes VBUS_EN_SNK as active low; a direct connection to an active-high
enable requires deliberate logic design. POWER_OK alone must not establish
live input availability. No new charging or raw-VBUS connection is installed.

Reproduce with `NODE_USE_ENV_PROXY=1 node --import tsx scripts/verify_pd_input_efuse_cad.tsx`.
The asset is hash-pinned in `placed-mesh.json`; its mechanical alignment and
manufacturer footprint dimensions remain unaccepted. This is a recovered
engineering input for the next power circuit, not an approved selection.
