# Checked MCU core power candidate — goal ACTIVE

Current development source: `studies/mcu-core-power.tsx`; output: `dist/mcu-core-power/circuit.json`. **259 traces / 311 .45/.30 mm full-stack vias / 779 unresolved port findings**. All 154 selected nets / 755 ports, 343 physical GND pads and the 0.20 mm drill-to-inner-wire gate pass. Exactly five 0.25 mm power tracks and three vias complete the RP2040 1.1 V core net; all earlier copper, parts, pin nets and CAD records stay exact.

Routing-only DC scenarios give 12.15 mV and 17.17 mV drop at 100 mA to DVDD23, within the explicitly allocated 22 mV screen budget. These are calculations, not measured power qualification. Upstream 3.3 V, startup and thermal/transient behavior remain unfinished. The existing 293 actual CAD mesh proofs are inherited through exact unchanged records; J30 CAD and folded panel/touch fit remain open. **The carrier is not order-ready.**

See [evidence/MCU-CORE-POWER-CANDIDATE.md](evidence/MCU-CORE-POWER-CANDIDATE.md) for source, reports, actual copper image, rejected ground-isolation diagnostic, assumptions and reproduction. Canonical source/build and registry remain verified 1.0.17; no new registry/site publication or ordering is part of this development checkpoint.

---

# Checked clock-cluster candidate — goal ACTIVE

Current development source: `studies/oscillator-cluster-rework.tsx`, output: `dist/oscillator-cluster-rework/circuit.json`. **254 traces / 308 .45/.30 mm full-stack vias / 791 unresolved port findings**, 153 selected nets / 749 ports pass, and all 343 GND pads remain connected. Independent DRC and the separate 0.20 mm drill-to-inner-wire gate pass.

Both missing clock output nets are routed; XIN copper falls from 12.21 to 7.62 mm. Ten pads move with four parts; the affected local reset and PLUS/MINUS escapes are explicitly checked, and all other copper remains exact. All 293 available actual CAD meshes load, with the four moved meshes verified by rigid transforms. J30 CAD, oscillator operation and power/mechanical qualification remain open. **The carrier is not order-ready.**

See [evidence/CLOCK-CLUSTER-CANDIDATE.md](evidence/CLOCK-CLUSTER-CANDIDATE.md) for scope, checks, routing image, failed diagnostics and reproduction. Canonical source/build and the registry remain at verified 1.0.17; these are durable development studies in the same repository, with no new publication or ordering.

---

# Development continuation after 1.0.17 — goal ACTIVE

Checked source: `studies/manufacturer-cad-repair.tsx`; final output: `dist/manufacturer-cad-repair/circuit.json`. **251 traces / 304 .45/.30 mm full-stack vias / 801 unresolved port findings**, all 343 GND pads connected, 151 selected nets / 744 ports pass. Three bounded inherited-via adjustments remove five sub-0.20 mm drill-to-inner-wire findings. J120 relocation permits both stick-click escapes while preserving prior copper, pin nets and all real parts except the explicit rigid header translation.

Actual CAD loads: **293**, zero failures. The exact Bourns L15 manufacturer model is added; only J30 remains missing. Actual J120/J121 transforms are checked. Folded cable fit, full touch assembly and hardware readiness remain unqualified. Source, rejected diagnostics, hash-bound reports and reproduction steps: [evidence/CONTINUATION-CANDIDATE.md](evidence/CONTINUATION-CANDIDATE.md).

Canonical `index.tsx`, published `dist/index`, registry version and publication receipt remain at verified 1.0.17. This is a checked development candidate saved in the existing repository, not a new registry release. No orders, payments, merges or progress-site changes were made.

---

# Active successor checkpoint — 1.0.17

This task continues the tscircuit Switch carrier, not the AM3354, Pixel Dash or G350 projects. Hardware is not order-ready. No orders, purchases, merges or progress-site publication are authorized.

## Recovered source and reconstruction

GitHub 64ba4b29bec9c050758c557ec470c0d049c06e35 was restored at `/workspace/tscircuit-switch`; fb6533b added the previous task's handoff. All 721 original manifest entries matched. All 713 registry 1.0.14 files were independently downloaded and SHA256-matched to GitHub; its release reports local build 7068bd07-ad43-4d52-9ac5-3b2bcd6c47fa. Original canonical SHA256: 987774e0af4d30655024db065cf71d7ab5f957847c8574e50bd2619ce0b29b5b.

The lost 1.0.15/1.0.16 geometry was not recovered. This is new reconstruction from 1.0.14, deliberately numbered 1.0.17. Eight nets were added: AON_FAULT_N, CTRL_RUN, HAPTIC_DRIVER_ENABLE, USB_PORT5_OVERCURRENT_N, USB_PORT5_POWER_EN, HDMI_DDC_SCL, HDMI_DDC_SDA and HDMI_HPD. It has 249 traces / 297 full-stack .45/.30 mm vias, 149 selected nets / 740 ports and 807 unresolved port findings plus the remaining-connectivity preflight error. All 343 ground pads remain physically joined. All 233 baseline traces, 259 vias, 1,369 conductive pads, pin/net identities and board rules are preserved.

Three new GND stitches are VGR1 (10.6,-18.1), VGR2 (-3.5,-23.6201), VGR3 (0.8,-23.8201). A new USB5 OC via was moved 0.01 mm to clear the current 0.20 mm inner-layer drill-to-wire rule; no baseline copper moved. Native geometry and scoped DRC/preservation reports under `dist/index` are authoritative. Saved-path replay inserts zero-length wire records; exact named-net nonzero segments and all vias are separately compared with zero geometric tolerance.

CTRL_BTN_LEFT_STICK_CLICK_N was rejected: automatic copper isolates U60 pin19 GND, and an attempted stitch overlapped the bottom J120 display lands. The right-stick click and USB6/7 enable/overcurrent nets remain deferred too. No rejected route is included in the canonical source. The historical 804-finding result was not reproduced or claimed.

## Actual CAD loading

The supplier OBJ downloads for 70 previously checked unique meshes match their historic hashes. The later STUSB4500 mesh was also downloaded and parsed. The pinned exporter loaded 292 actual placed component meshes across 71 unique assets with no load failures; J30 C841645 and L15 C2041716 remain absent. This is actual mesh/transform validation, not a count of URL references and not physical-fit acceptance.

The CDN currently returns HTTP 403 to cloud download clients. Original EasyEDA endpoints serve the identical meshes but lack browser CORS headers, so public component URLs were kept unchanged. Private offline GLBs were built using the verified task cache, with missing parts omitted and reported. Raw new supplier files, GLBs and credentials stay outside this repository and are excluded from publication. Scripts can regenerate them from the original supplier endpoints.

The real ER-TFT070-6 manufacturer Parasolid, original ZIP/PDFs, 34-body converted mesh and its hashes survived in Git. The flat-tail mesh loads through the actual exporter and has a separate private GLB without an invented board. Full capacitive-touch assembly thickness, folded cable paths to J120/J121, STEP roundtrip, connector mating and enclosure fit remain unqualified.

## Router and fabrication review

The dual-RP2350 reference base-board.tsx was re-fetched and hash-matched (b2b209f6bad053c869f8db82c380367945090b3bdfe6906093617236bb7f087d). It uses authored copper, layer-restricted buses and ground pours, with an older beta-pipeline9 setting. This carrier retains default phases and all existing rules. An isolated fanout-plus-completion capability probe passed with the pinned core; no carrier fanout change is accepted.

Current JLCPCB rigid capabilities were checked. .30/.45 mm through-vias satisfy the stated diameter differential; four layers and 1.6 mm FR-4 remain the cost baseline. A supplemental drill-to-inner-wire audit identifies five existing measurements below the supplier's 0.20 mm requirement, approximately 0.195–0.199 mm, in preserved baseline copper. These need a separately bounded rework before fabrication. Native DRC passing its original rules is not a complete fabrication pass. Inner1 also carries signals; no continuous reference plane or high-speed impedance qualification is claimed.

## Reproduction

Use pinned `npm ci`. Run `NODE_OPTIONS=--max-old-space-size=4096 npm run check`, `npm run build`, `npm run verify`, then `npm run prepare:registry`. Install Shapely in a Python virtual environment for physical-ground checks. `scripts/verify_current_checkpoint.sh` runs the scoped current gates, including strict original-copper preservation. Historical USB-PD MCU/audio checks require explicit `--reconstructed-controls` for exactly the eight-net extension; without it their original counts remain strict.

The immutable 1.0.14 input is preserved as a hashed gzip under `evidence/recovery` and frozen source under `studies/baselines/1.0.14`. New saved paths are in `circuits/reconstructed-control-routing.tsx`. Isolated candidate evidence is under `evidence/control-reconstruction`, `evidence/hdmi-reconstruction` and their dist folders; reports must be read with their input hashes.

## Remaining engineering

Qualify USB-C input FET/protection/discharge/current limits and PD policy; resolve BQ25798 CE/ILIM_HIZ cold-start deadlock with an actually qualified AON path. Do not use latched STUSB4500 POWER_OK2/3 alone as live-power qualification. Finish main rails, USB and high-speed data, display bridge/bias/backlight/touch, WiFi/Bluetooth, actual battery/protection/temperature telemetry, full schematic, firmware, thermal/EMI and enclosure/FPC fit.

Official CM4 reserved pins 76/104/106 stay empty; conflicting pin93 is not pulled up. Native SD supports CM4 Lite, not eMMC CM4. Exact RK module reference remains 0.1.26 with SHA256 6f8fee300fea33b9c559b555e1edd67e28abf0248dfb34e9e97abe47419008f0. HDMI control routing preserves the recorded mapping but does not qualify RK translator sequencing, powered-off behavior, HPD protection, HDMI 5 V, TMDS timing or mechanical mating.
