# Selected display envelope and opening review

The selected ER-TFT070-6 capacitive assembly remains unchanged. This is a **2D tolerance screen**, not an accepted enclosure, folded cable assembly or STEP conversion. Carrier remains the accepted 482-track/484-via/412-finding checkpoint at `ffbbdf3`. No board, pad, route, component, enable, CAD placement or canonical registry artifact changes.

## Actual sources and geometry

Inspected supplier display datasheet **page 8**, Nov-30-2024 capacitive assembly drawing, and the separate ER-TPC070-6 touch drawing. Hashes are in `dist/display-envelope-audit/audit.json`. The assembly drawing specifies 164.86 ±0.30 × 99.96 ±0.30 mm, **5.1 ±0.2 mm with capacitive touch**. The older separate touch drawing says 1.5 ±0.1 mm touch thickness, 71.5 ±0.5 mm tail and labels its touch coordinates 800×480; the newer complete assembly says 71.3 ±0.5 mm tail and LCD 1024×600. Those coordinates do not establish the actual controller configuration of an ordered panel. Exact ordered revision/configuration remains open.

Re-parsed all OBJ vertices and all **34 body groups** from the retained real supplier mesh and matched its SHA256. Its rigid body is approximately 164.86 × 99.96 × 3.20 mm, plus the 0.30 mm back layer, and its flat-tail assembly spans y≈−95.53…49.93 mm. Its rigid XY datum is offset −0.05 mm in each axis from the drawing-centred convention. Its total thickness is **3.5 mm**, consistent with the bare panel, rather than the 5.1 mm capacitive assembly. Therefore the true mesh is useful, but does **not** prove the touch overlay, touch cable, folded assembly, enclosure collision or viewing aperture. Historical `mechanical/display-fit-review.json` also predates the J120 relocation and actual mesh import; use the new current-carrier audit for this screen. It is retained as historical evidence rather than overwritten.

## Outer height constraint

The current PCB is 236×96×1.6 mm; the outer target is approximately 242×102 mm. Panel overhang of the PCB is permissible in principle. The maximum drawn panel height is **100.26 mm**, leaving just **0.87 mm per side** within 102 mm, before side walls and assembly clearance. A deliberately illustrative 1.0 mm wall and 0.25 mm clearance on each side needs **102.76 mm** outer height. With 1.2 mm walls it needs 103.16 mm; 1.5 mm walls need 103.76 mm. These assumptions are not selected manufacturing rules, and they do not prove that 102 mm is impossible. Structural support, fabrication process, edge tolerances, glass retention, controls and bend pocket still need a design. The older 240×108 proposal is not silently substituted for the user's approximate outer target.

## Viewing/touch opening

The old nominal 155.2×87.0 mm opening centred at (−1.6028,+2.27) has insufficient worst-case margin for the drawn visible/active regions. Relative to independent drawing dimension extremes, its left/bottom/right/top margins are **−0.1672/−0.5600/−0.6128/−0.2600 mm**. This is a conservative dimensional interval screen: independent W/H ±0.30, edge offsets ±0.30, touch width/height ±0.20; it does not assume beneficial correlations.

Union of LCD active area and touch visible/active area at those extremes is 155.98×87.82 mm centred at (−1.38,+2.12). Adding **assumed** ±0.25 mm assembly registration and ±0.10 mm opening-edge error yields a **156.68×88.52 mm** opening at that centre. This opening study preserves a concealed panel border while exposing the drawn view/touch region under those explicit assumptions. It is not a released bezel: optical stack, opening depth/chamfer, actual registration method, glass support and manufacturing tolerances still need verification. No enclosure geometry or carrier placement was changed.

## Both ribbon paths

The audit reads the actual native carrier locations: **J120 (7.05,−30.60), bottom**, and **J121 (71.57,−4.00), top**. The old mechanical review's J120 (−1.45,−22) is obsolete. Planar distances from provisional drawing tail roots to the component origins are **21.1621 mm RGB** and **45.98 mm touch**. These are component-origin screens, not insertion-plane distances. Using the common minimum drawn extensions 45.0/70.8 mm and reserving maximum contact lengths 3.8/5.3 mm leaves arithmetic differences of 20.0379/19.52 mm. **Neither difference is verified usable slack or proof of reach.** Tail extension is a drawing projection, not necessarily usable flex arclength; J121 root X remains a provisional drawing interpretation.

The LCD drawing explicitly labels a bending area near the root, and the touch tail includes a rigid controller/stiffener island. Arbitrary uniform bending would be invalid. J120's retained C19273957 drawing identifies an upper-contact connector (`上接`, H=2.0); its placement on the bottom changes the world contact face. Both actual connector meshes are present, but slot/contact insertion planes, fold direction, pin-1 mapping, conductor face, stiffness, bend radius and height must be proved together before moving either connector again. Neither the flat supplier model nor these planar distances proves any of that. The previous failed STEP surface-area roundtrip remains unaccepted.

## Reproduction and remaining work

Run:

```sh
MPLCONFIGDIR=/tmp/switch-mpl XDG_CACHE_HOME=/tmp/switch-cache \
  /workspace/switch-python/bin/python scripts/audit_display_envelope.py
```

Outputs: `dist/display-envelope-audit/audit.json` and inspected `envelope.png`. Input hashes pin the accepted carrier, both drawings, original Parasolid and actual OBJ. Re-run matched JSON byte-for-byte; OBJ bounds agree with prior conversion metadata within 0.0001 mm. Native carrier hash remains exact. A full electrical build is unnecessary because this study does not edit source or copper.

Next mechanical work: define a true 5.1 mm capacitive assembly envelope with explicitly provisional touch representation; establish actual supplier insertion planes and two physically plausible ribbon routes with permitted bend zones; check module, battery, controls and thermal space; resolve outer-height support/wall design. Board electrical/power/routing blockers and the two exact missing component models remain separate. No user decision currently blocks independent work. No publication/order/payment/merge occurred.
