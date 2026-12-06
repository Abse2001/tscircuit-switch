# Logic-current margin correction — isolated fixture

The earlier bias studies used an unqualified 100 µA allowance for non-rail
inverter input current. TI's unmodified nominal SN74AUP1G04 model draws about
274 µA in a separate stiff-1.4 V smoke test with A=0.4 V and a 100k output
load. This is enough to invalidate the earlier load assumption as a conservative
screen. Increasing that allowance to 500 µA makes the old 14k-feedback EN
lower bound **1.215882 V**, below the 1.223 V rising bound used for the eFuse.
The earlier studies remain diagnostic history, not qualified input protection.

`studies/pd-logic-load-margin.tsx` is the replacement candidate:

- Five parallel 9.4k feed branches replace three; four new exact C25900 resistors.
- R1985 changes 1k to exact C25900 4.7k, raising total primary feedback14k to17.7k.
- The backup shunt, independent OVLO divider and 100Ω/100nF logic filter remain.
- All inherited logical pin/net memberships are exact. Only R1985's inherited
  component/value/mesh/footprint may change, plus fixture board height40 to50mm.
- The net name `INPUT_BIAS_1V41_REVIEW` is historical; nominal bias is now~1.4595V.

Current native PCB SHA256:
`40e9ee0041c088c725dd999de7f710d41b9b9f2a9aacdf581f064d4134e2b6d9`.
**31 parts / 75 pads**, zero native schematic/PCB errors, passing typecheck,
all 31 actual supplier meshes loaded from six assets. Schematic, PCB and plot
were inspected. This is an unrouted isolated fixture, **not installed on the
carrier**. Carrier remains547 tracks/574 vias/280 findings; no known-good
carrier copper, component, connection or CAD record changed.

## Conditional DC screen

The new 500 µA non-rail logic allowance is an engineering hypothesis, **not a
manufacturer current guarantee** at this supply/input voltage. The check uses
500.9µA including rail static allowance, ±1.65% basic resistor bounds (catalog
TCR hypothesis), inherited reference/Iref/error allowances, 4.1–22V input,
10µA PD off-leakage and an extra10µA backup off-leakage hypothesis.

| Conditional quantity | Bounds |
| --- | ---: |
| Primary bias | 1.411361–1.524440V |
| Logic supply | 1.358975–1.522877V |
| EN high | 1.258975–1.422877V |
| Primary shunt cathode current | 0.314835–11.089810mA |
| One bias-feed resistor dissipation | up to22.925725mW |

The EN minimum has35.975mV margin over1.223V in this screen. Input logic
margins and20µA output-load row also pass. Resistor rating/temperature derating,
reference loop stability and the assumed current/leakage envelopes still need
qualification. These figures do not establish transient or fault-state bounds.
The initial31-part/14k-feedback source and native output are frozen here as
`initial31-source.tsx.txt` and `initial31-pcb.circuit.json.gz`; they are rejected
under the expanded current allowance.

## Unmodified vendor-model experiments

Nine cases combine TI's **unmodified nominal** reference and inverter models.
The logic model is generic behavioral Rev2.0,2019, expected typical25°C behavior:
[SCEM692](https://www.ti.com/lit/zip/scem692), ZIP SHA256
`998ea17336e4afd8b4605bb1d6567222dacd4f09bf5defae25e91232a5a46926`,
model SHA256`17bcff64c73c3d0df92e234296f6fe5b45c937a29c812feed8e08d4abbdaab22`.
Native U200 pin4Y/pin2A/pin5VCC/pin3GND are mapped explicitly to modelY/A/VCC/AGND.
The [TLV431 model and shared-ngspice setup](../bias-backup/README.md) are inherited;
matching `xtradev.cm` is additionally loaded for the PSpice VSWITCH conversion.
Vendor source/binaries stay private; only our template decks/results are committed.

| Nominal case | Observed result |
| --- | ---: |
| 4.1V /1ms startup, stable PD assertion | EN minimum1.431739V |
| 20V fast startup, stable PD assertion | EN minimum1.434346V |
| Normal asserted logic load | ~262–263µA |
| 20V switching, logic-current transient peak | 852µA |
| Primary opens at20V, backup installed | logic supply peak2.484297V |
| Primary opens at22V, altered reference/R/C | logic supply peak2.597736V |
| 4.1V /100ms startup | modeled EN pulse0.511034V |

The 500µA allowance applies to the normal steady DC screen. Transient currents
exceed it in the nominal model; filtering is simulated, not PVT/hardware
qualified. PD gate current/timing and eFuse EN leakage remain behavioral
hypotheses; **no complete STUSB4500/eFuse/power-path model is present**.
No convergence warnings were detected. The100ms ramp's PD pulse occurs before
valid logic supply and cannot prove enable operation; the additional1ms/4.1V
case exercises normal enable. Short/reference-removal and input-removal cases
cross the EN threshold region during power-down; they are reported rather
than treated as valid asserted steady operation.

The model's own power-down switch thresholds are assumptions. The0.511V
startup pulse and other sub0.8V behavior cannot establish real fail-closed
operation. The [datasheet](https://www.ti.com/lit/ds/symlink/sn74aup1g04.pdf)
operating range begins0.8V and its ΔIoff row covers only0–0.2V. **0.2–0.8V
partial-supply behavior remains unqualified.** Reproducing a model's assumed
switch behavior is not independent verification of the silicon.

[Full results](spice-review.json), [conditional native-graph/DC proof](dc-review.json),
[actual mesh loads](placed-meshes.json) and [plot](logic-waveforms.png) accompany
the source. Plots use≤2000samples/case; numeric peaks use full-resolution data.

## Reproduction and next gates

```sh
node --import tsx scripts/build_pd_logic_load_margin.tsx
NODE_USE_ENV_PROXY=1 node scripts/verify_pd_logic_load_margin_cad.mjs
npm run check
# Download TI model packages separately, verify hashes, set AUP_MODEL_PATH,
# TLV431_MODEL_PATH and NGSPICE_CODEMODELS as needed. Python needs numpy/matplotlib.
/workspace/switch-python/bin/python scripts/simulate_pd_logic_load_margin.py
python3 scripts/analyze_pd_logic_load_margin.py
MPLCONFIGDIR=/tmp/switch-matplotlib /workspace/switch-python/bin/python scripts/plot_pd_logic_load_margin.py
```

Next resolve actual partial-power/enable gating, backup/primary leakage and
stability, reference-feedback faults, OVLO/empty-battery recovery, input
clamps/discharge/current/inrush/thermal and actual downstream loads before
compact routing/integration. Nominal~0.538A ILM is neither pre-contract100mA
protection nor a whole-system allocation. Both-module compatibility/mating/boot,
global rails, USB SI and panel/folded-ribbon mechanics remain open. Carrier CAD
stays295 previously loaded meshes; exactJ30/U62 remain missing.

Goal ACTIVE. Not order-ready. No order/payment/merge/site/registry release;
nothing currently needed from the user for independent work.
