# Autonomous input enable/bias study — not installed

Source `studies/pd-input-enable.tsx`. Native PCB SHA256
`31772e17b6edef908c2528b7bd16a7018ebd3c7ad95b30813c7bd7b7647db6bb`;
schematic SHA256 `99dff64baddc430106b1fa7f657b3bcb1af133072183b60a32929541bc0f103e`.
The fixture has **17 supplier parts / 43 pads**, with zero native errors in
both modes and a passing typecheck. It is **unrouted**, generously spaced and
not an accepted compact power layout. Carrier source/copper is unchanged at
c74ca56: 547 tracks / 574 vias / 280 findings. Root/registry stays 1.0.17.

The [TI eFuse datasheet](https://www.ti.com/lit/ds/symlink/tps25947.pdf),
Tables 5-1/6.5 and §7.3.3, permits active-low control through OVLO. The
[ST controller](https://www.st.com/resource/en/datasheet/stusb4500.pdf),
Table1, provides active-low VBUS_EN_SNK. A separate
[TLV431A](https://www.ti.com/lit/ds/symlink/tlv431a.pdf) bias avoids requiring
an already-running charger/MCU. This connects no new power path on the carrier.

Four 4.7 kΩ resistors form two series input-bias branches in parallel. The
reference divider is 12 kΩ +1 kΩ +1 kΩ above 100 kΩ, nominally 1.4136 V before
reference-input-current contribution. EN receives a further 10 kΩ/100 kΩ
divider; OVLO pulls toward bias through 4.7 kΩ and is the isolated PD-control
boundary. The lower EN fraction is deliberate: on a quasistatic bias ramp,
OVLO must already inhibit before EN can assert, and EN must disable before
OVLO releases on the falling ramp. No arbitrary reference shunt capacitor is
added. The eFuse's variant-specific symbol correctly shows AUXOFF/FLT_N.

`analyze_pd_input_enable.py` checks the actual native graph, MPNs and values,
then evaluates **262,144 conditional corners**. The model uses 1% resistors,
4.1–22 V raw input, a **hypothetical** 0–10 µA ST off-leakage envelope, and an
**unqualified ±10 mV reference allowance** plus a 0–0.9 µA reference-input
current hypothesis. These allowances are not manufacturer guarantees.

| Conditional result | Range |
|---|---|
| Bias | 1.37036–1.46983 V |
| Regulated EN | 1.24258–1.33952 V |
| Released-control OVLO | 1.32241–1.47031 V |
| Reference cathode current, asserted and released PD cases | 0.21081–4.40955 mA |
| Individual bias-resistor dissipation | ≤22.866 mW |
| Minimum rising bias sequencing margin | 27.023 mV |
| Minimum falling bias sequencing margin | 16.535 mV |

The result passes only these conditional DC inequalities. It does not qualify
dynamic startup/brownout, pin leakage, low-current reference accuracy, loop
stability, resistor thermal derating, reverse-polarity bias behavior, slew/SOA,
load transients or a USB current budget. Nominal ILM formula gives 0.53774 A;
that is **not** the available pre-contract USB current. Nominal 10 nF slew is
0.2 V/ms, not a worst-case inrush guarantee. Real downstream capacitance/load
and startup current still require bounds. Heavy loads/charging must remain off
until an independently qualified policy permits them.

**This topology loses independent eFuse OVLO when PD holds its OVLO pin low.**
Do not integrate it as complete protection. Next evaluate a qualified low-voltage
inverter driving EN, leaving OVLO for a separate divider/monitor; TI's
[SN74AUP1G04](https://www.ti.com/product/SN74AUP1G04) is a candidate to examine,
not a selected/imported component. Its actual low-voltage thresholds, output
headroom, decoupling/reference stability, power-down behavior and supplier
identity must pass. Alternatively design an independent fault gate. Complete
transient clamps, discharge, input-current policy and layout before integration.

All **17 actual fixture meshes** load with finite, valid geometry from five
supplier assets. The newly bundled TLV431 OBJ is hash-pinned; no placeholder is
counted. Carrier count remains its previous 295 loaded meshes, exact J30/U62
missing. The schematic and unrouted PCB images were inspected; schematic
padding was corrected to retain the left boundary label. Mechanical fit and
land patterns are not accepted by mesh loading.

The original 16-part divider exceeded its modeled 1.5 V ceiling slightly and
is frozen as rejected evidence. A subsequent 16.27 kΩ-divider stage passed a
narrower allowance; its source/report/output are preserved as intermediate.
The current 14 kΩ divider provides more upper-voltage margin with the larger
reference allowance. Neither historical output is the current fixture.

Reproduce from repo root:

```sh
node --import tsx scripts/build_pd_input_enable.tsx
python-with-shapely scripts/analyze_pd_input_enable.py
NODE_USE_ENV_PROXY=1 node scripts/verify_pd_input_enable_cad.mjs
npm run check
```

Goal ACTIVE. No user input is needed for independent development. No order,
payment, merge, site/registry publication, carrier power or charging enable.
