# Backup bias clamp: isolated engineering study

The primary shunt reference can fail open and expose the input-enable logic to
raw VBUS. This fixture adds a second independent TLV431AIDBZR, U201, with a
100k/100k feedback divider. Its nominal ~2.48 V clamp sits above the normal
~1.414 V bias. This develops voltage containment; it does not prove continued
operation or fail-closed behavior for every single fault.

The 27-part / 67-pad native PCB SHA256 is
`93217e862344726c34c8576d7e03e5bb7ddc4ff74aab16dd30a17111608a0067`.
All previous 24 source components, ports, nets, traces, PCB parts/pads, CAD and
board records remain exact. Native schematic/PCB have zero errors, TypeScript
passes, and all 27 actual supplier meshes load from six assets. Schematic and
PCB images were inspected. This fixture is unrouted and **not installed on the
carrier**; carrier remains 547 tracks / 574 vias / 280 unresolved findings.

## Conditional bounds and reference simulations

The additive graph/interval check gives a backup steady clamp bound of
2.370880–2.684266 V under the explicitly inherited resistor TCR/tolerance,
reference allowance and Iref assumptions. With an additional **unqualified**
10 µA backup off-leakage allowance, the primary's minimum cathode-current
estimate is 0.209487 mA. These assumptions need actual component qualification.

Thirteen SPICE cases cover input ramps, reference open/short faults, input
removal, a stressed backup reference/R/C case and a filter-bypass diagnostic.
The reference is TI's unmodified generic nominal 2009 TLV431 TINA model,
[SLVM088](https://www.ti.com/lit/zip/slvm088), SHA256
`c09dc591e17dd1631c15d08d5451edf1ca3ec45ba94d002b6bdb8417023958d0`.
It is **not** a TLV431A tolerance/temperature model. Native REF/C/A pins are
mapped to model A/K/Fdbk explicitly. No vendor model source is redistributed.

| Case | Logic-supply peak |
| --- | ---: |
| 20 V input, primary reference opens, backup installed | 2.475191 V |
| 22 V input, primary opens, altered reference/R/C | 2.589939 V |
| Negative control with backup omitted | 18.703417 V |
| 20 V fast input ramp, current 100 Ω filter | 1.404838 V |
| Same ramp with filter bypassed, diagnostic only | 1.538352 V |

The negative control exceeds the logic's operating range; it demonstrates the
rail problem in this idealized load model, not the voltage of a physically
damaged logic chip. The filter-bypass case shows oscillation in this model;
it is not the current design or hardware stability proof. Reference-short
and input-removal cases finish below 0.1 V. Primary/backup shorts impose the
same electrical short at the shared bias node. Backup-open removes only U201,
retaining its divider. No convergence warnings were detected in the cases.

[Plot](reference-waveforms.png) uses up to 2000 samples/case; reported peaks use
full-resolution results. [Machine-readable results](spice-review.json),
[graph/bound checks](verification.json), [actual mesh loads](placed-meshes.json)
and our `.cir.template` decks accompany the source. PD output behavior,
logic current, EN load and bias parasitics are explicit behavioral hypotheses;
there are no complete STUSB4500, SN74AUP1G04 or TPS25947 transient models here.
The stressed reference is an internal model-source override, not vendor PVT
coverage. No temperature sweep or device-lot stability acceptance is claimed.

## Reproduction

```sh
node --import tsx scripts/build_pd_bias_backup.tsx
NODE_USE_ENV_PROXY=1 node scripts/verify_pd_bias_backup_cad.mjs
npm run check
# Download SLVM088 separately; retain the exact unmodified model hash above.
# Shared ngspice 44.2 needs matching analog/table/spice2poly XSPICE code models.
# Set NGSPICE_CODEMODELS to that extracted directory, TLV431_MODEL_PATH to LIB.
/workspace/switch-python/bin/python scripts/simulate_pd_bias_backup.py
python3 scripts/verify_pd_bias_backup.py
MPLCONFIGDIR=/tmp/switch-matplotlib /workspace/switch-python/bin/python scripts/plot_pd_bias_backup.py
```

The shared-library harness loads the matching Debian 44.2 code models explicitly
because this cloud lacks the ngspice executable/spinit. The harmless missing
spinit warning is preserved in the simulation logs. Package URL/hash are in the
report; binaries and raw vendor model remain outside the repository. Python
simulation/plotting requires numpy/matplotlib. Scripts default to private
workspace paths and accept model/code-model environment overrides.

## Remaining integration gates

Backup off-leakage, temperature, bias/filter stability and feedback faults are
not qualified. At low raw input the backup may not maintain its nominal clamp
under load; no fault-operation guarantee follows. Partial logic supply at
0.2–0.8 V, actual enable and PD edges, empty-battery/hard-reset recovery,
OVLO hysteresis, input transients/TVS/discharge, inrush/SOA/thermal and the
whole-carrier current budget remain open. The inherited nominal ~0.538 A
limit is neither 100 mA pre-contract protection nor a whole-system allocation.

Carrier CAD remains the previously loaded 295 meshes; exact J30/U62 are still
missing. Both display ribbon folds, full panel fit, both module mating/boot,
global rails and USB signal integrity also remain open. Board-only checks and
hardware acceptance are separate. Goal ACTIVE; not order-ready. No user input
currently blocks independent work. No order/payment/merge/site/registry release.
