# Separate PD enable and overvoltage cutoff — isolated study

Source `studies/pd-independent-control.tsx`. Native PCB SHA256
`293617630683f32ebd3b3cec9ad44c80de68302f34fb444d30147a5ea3fc78c0`;
schematic `6347b2888b53a992788334da781a0a62bf95d82792b95a9e4b795ab437944aa5`.
**24 supplier parts / 60 pads**, zero native errors, passing typecheck and
all 24 actual meshes loaded from six supplier geometries. Schematic/PCB images
were inspected. This is an **unrouted, unqualified fixture**, not installed on
the carrier. Carrier remains c74ca56: 547 tracks / 574 vias / 280 findings.

The previous fixture shared OVLO with PD control. Here the exact TI
SN74AUP1G04DBVR/C2682121 inverter controls **EN**, leaving **OVLO** exclusively
connected to the eFuse and its independent raw-input divider. The source graph
checks that separation and the inverter's unconnected NC1. No generic UMW
part or TI/UMW datasheet substitution is used. Exact supplier imports include
the logic IC, 100 Ω filter resistor, Viking 1 MΩ and Yageo 57.6 kΩ precision
divider resistors; raw supplier payloads remain private.

The [TI logic datasheet](https://www.ti.com/lit/ds/symlink/sn74aup1g04.pdf),
§§7.3–7.5, supplies the low-voltage input/output limits and edge-rate condition.
The [eFuse datasheet](https://www.ti.com/lit/ds/symlink/tps25947.pdf) supplies
EN/OVLO threshold/leakage limits. The reference remains
[TLV431A](https://www.ti.com/lit/ds/symlink/tlv431a.pdf). Manufacturer land-pattern,
temperature/aging and all-state power qualifications remain open.

Three 9.4 kΩ input-bias branches feed the existing reference. The PD-input
pull-up is 4.7 kΩ || 10 kΩ. A 100 Ω series feed and local 100 nF bypass supply
the inverter; its 100 kΩ EN pull-down provides a defined load/power-off path.
The strengthened feed and pull-up were developed together so reducing edge
time does not starve reference cathode current. Independent OVLO uses
1 MΩ /57.6 kΩ, both catalogued 0.1%, 25 ppm/°C parts. This is not a selected
whole-carrier current or source-power allocation.

`analyze_pd_independent_control.py` verifies native pin-net connections, exact
MPNs/values, inherited reference/current/slew wiring and independent OVLO.
It propagates conservative intervals and 256 logic corner combinations. The
model adds 65°C × catalog TCR to resistor tolerance, retains unqualified
±10 mV reference and 10 µA PD off-leakage hypotheses, and adds an **unqualified
100 µA non-rail-input logic-current allowance**. That last allowance is not a
manufacturer guarantee at this operating point. Input/output DC bounds do
not establish behavior during supply ramps.

| Conditional result | Bound |
|---|---|
| Inverter supply | 1.35654–1.47078 V |
| Guaranteed-low-load VOH model at eFuse EN | ≥1.25654 V |
| EN source load | ≤15.070 µA, within the modeled 20 µA row |
| Low/high input margins | ≥74.790 /445.671 mV |
| Reference cathode current | 0.22697–6.66735 mA |
| Independent rising OVLO threshold | 21.51391–22.66767 V |
| Falling OVLO release threshold | 19.55900–20.69325 V |
| Conditional input rise rate at assumed 20 pF | 136.904 ns/V versus 200 ns/V limit |

The initial 21-part study passed DC but failed the assumed 20 pF edge-rate
screen slightly. Its source/native/report are frozen as intermediate evidence.
The current 24-part network passes that **conditional** screen. Actual total
input capacitance, rise/fall waveforms and behavior outside the guaranteed
logic-supply ranges still require checking. No edge-rate or startup acceptance
is claimed from a chosen capacitance allowance.

## Remaining work before integration

Bias-reference open/short fault containment is incomplete: do not assume the
logic supply stays safe if its reference fails. The reference/filter stability,
partial-power behavior, hard-reset/detach timing, current/inrush/SOA/thermal,
TVS/clamps, discharge and real downstream capacitance/load need qualification.
The falling OVLO range also means returning to 20 V after an overvoltage event
may not clear every corner; specify and verify input-reset recovery, including
empty-battery operation, instead of assuming automatic recovery.

The inherited nominal current-limit formula is ~0.538 A, **not a 100 mA USB
allowance or a sufficient whole-carrier power budget**. No heavy rail or
charging enable is installed. AON/startup and later full-load input-current
policies need an actual qualified design. Carrier CAD remains its previous
295 meshes, exact J30/U62 missing; these 24 fixture meshes do not change that
count. Folded display ribbons and module mating remain unverified.

Reproduce from repo root:

```sh
node --import tsx scripts/build_pd_independent_control.tsx
python3 scripts/analyze_pd_independent_control.py
NODE_USE_ENV_PROXY=1 node scripts/verify_pd_independent_control_cad.mjs
npm run check
```

Goal ACTIVE; nothing currently needed from the user for independent work.
No order/payment/merge/site or registry release. Not order-ready.
