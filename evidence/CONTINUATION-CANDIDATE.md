# Checked development candidate after 1.0.17

Goal ACTIVE, 2026-12-05. Canonical `index.tsx`, `dist/index` and registry remain verified 1.0.17. This checked candidate is `studies/manufacturer-cad-repair.tsx`, with final native output `dist/manufacturer-cad-repair/circuit.json` SHA256 `efb1b8ea3b38a38c443f440730719129308401c8f3bf9c7d097d7675995dc9b2`. No registry release or progress-site publication is part of this checkpoint. It is not order-ready.

## Bounded changes

1. Move three inherited vias by at most 0.011181 mm, updating their attached route endpoints only. This resolves all five inherited drill-to-inner-wire gaps below 0.20 mm. All 1,369 pads, pin nets and other copper remain exact at this stage. `dist/fabrication-via-rework/bounded-rework-verification.json` proves the bounded change against hashed 1.0.17.
2. Move bottom J120 from (-1.45,-22) to (7.05,-30.6), retaining its part, orientation, contact numbering and every pin net. All 52 pads translate rigidly. Translate its LED_A/LED_K local ties and reroute only VCOM after the existing routing phases; this removes two VCOM vias. All other copper stays exact. The initial rigid VCOM translation collided with a control trace and via, and was rejected. `dist/display-connector-relocation/bounded-relocation-verification.json` records the accepted scope.
3. Add left and right stick-click routes, using 8 signal vias, plus one GND stitch at (-5.7201,-19.7) for C601. Move the new right-stick escape via to (-1.7,-20.4) to preserve the U60.pin19 ground path. The unmodified default escapes isolated C601.pin2 and U60.pin19; rejected snapshots and reasons remain under `evidence/control-escapes`. All earlier accepted copper remains exact relative to the relocated stage. Both control-scope verification reports prove this independently.
4. Add the actual Bourns SRN3015 family model for L15/SRN3015-2R2M. Manufacturer STEP: https://bourns.com/engineering/SRN3015/srn3015.stp, listed at https://bourns.com/resources/design-tools/engineering-files-list?folder=SRN3015. OCCT confirms one valid STEP root. The mesh preserves all 76 faces, has 18,028 triangles and measures 3 x 3 x 1.5 mm. Only CAD changes between the final two stages; full native circuit equality excluding L15 CAD is checked.

## Results

- 251 traces, 304 full-stack .45 mm pad / .30 mm drill vias.
- 151 selected nets / 744 selected PCB ports: none unresolved.
- 801 unresolved board port findings plus one retained preflight error. These remain genuine unfinished design work.
- Independent routing/placement checks: no additional errors. Two style warnings, 113 isolated-pour warnings and one missing-courtyard warning remain; no fabrication acceptance is implied.
- Physical ground analysis: all 343 GND pads in one connected component.
- Supplemental drill-to-inner-wire audit: zero pairs below 0.20 mm. Copper pours, PTH clearance, impedance and stackup performance require further qualification.
- Actual exporter loads 293 placed component meshes, zero failures. J30/APCI0146-P001A/C841645 remains the only missing exact model. A fresh supplier metadata query returned HTTP 403, so its previous verified missing-model status is unchanged; see `evidence/cad-recovery/j30-latest-query.json`. A similarly named connector, generic box or paid AI-generated library was not substituted.
- J120's actual mesh translation is verified vertex by vertex (+8.5,-8.6,0 mm), and J121's touch mesh is unchanged. L15 placed bounds are (22,29.75,0.8) to (25,32.75,2.3) mm.

J120's planar panel-tail distance lower bound improves from 27.98 to 21.1621 mm; this is NOT a folded/insertion cable fit. Full touch overlay/tail thickness, ribbon contact direction, fold radius, enclosure, and display bias/backlight/bridge remain unqualified. The 292 previous supplier meshes still use their original public URLs; their CDN/CORS issue is not fixed by this offline loading proof. A private GLB `/workspace/task-private/carrier-relocated-cad-review.glb` was regenerated from all 293 actual placed meshes. No session data or credentials are included in engineering files.

## Reproduce

With pinned Node dependencies and a Shapely-enabled Python environment:

```
SWITCH_PYTHON=/path/to/venv/bin/python scripts/verify_continuation_candidate.sh
```

The script builds four stages in dependency order, checks independent DRC, ground and supplemental clearance, then verifies every bounded change and supplier connector pin/pad table. CAD mesh loading needs the private hash-verified supplier cache; `scripts/audit_supplier_models.py` recreates historical supplier cache assets, with the STUSB4500 additional model handled as recorded in `evidence/cad-recovery/additional-model.json`. `node scripts/verify_relocated_cad.mjs --glb` also regenerates the private GLB. `scripts/import_bourns_inductor_mesh.py` can recreate L15 mesh from the manufacturer STEP downloaded to its documented private input path using cadquery-ocp-novtk; the exact resulting mesh is committed.

Every stage was built and its gates run in this task. TypeScript check passed. Rejected outputs are compressed diagnostic snapshots only, and are not imported by the accepted chain. The new reports contain their own input SHA256; the original published snapshot manifest remains a record of 1.0.17.

## Next engineering

See `evidence/controller/current-oscillator-layout-review.json`: inherited CTRL_XIN uses 12.2142 mm of wire and two vias. Complete MCU oscillator output/1.1 V decoupling and power distribution with oscillator loop and current checks; the remaining CTRL_XOUT/CTRL_XTAL_OUT nets must not be treated as ordinary long control routes. Qualify autonomous auxiliary startup and protection before enabling unqualified power branches. Continue display bridge/bias/backlight, USB differential and PCIe/NVMe routing with reference-plane/impedance review. Verify the exact RK3566 module and CM4 electrical/mechanical differences, then finish panel/touch ribbon and enclosure fit. The larger board acceptance gates remain open; do not order, pay or merge.

A later isolated single-resistor oscillator placement trial was rejected because C602 already occupies the proposed location; it is outside the checked candidate. Its source and compressed diagnostics remain under `studies/oscillator-output-placement.tsx` and `evidence/controller/oscillator-output-placement-rejected*`. Plan the complete local cluster before another placement trial.
