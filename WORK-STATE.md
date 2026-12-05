# Current continuation state — 1.0.8

Keep working. Hardware is NOT ready to order. User is asleep and explicitly authorizes continued engineering and public backups despite lost sessions. No purchases, orders, merges, or resuming the paused CPU/RAM/MT8395 work.

Verified public release is 1.0.7: 310 files downloaded and SHA-256 checked, build_source local, no cloud build. Receipt: publication-receipts/1.0.7.json. GitHub main 9d93db06b5dc325e16c5cb9ea6b70dfa3c57151c contains full source, exact evidence (large module JSON losslessly gzipped), receipt and study scripts. Primary recovery: https://github.com/Abse2001/tscircuit-switch . Private credentials must never be committed.

Local 1.0.8 adds circuits/ground-network.tsx: three 0.2 mm-clearance pours, ten tented 0.45/0.30 mm full-stack stitching vias. Native replay exactly matches the independently checked ground candidate. All 334 ground pads share one physical component (independent Shapely polygon/barrel/via-annulus audit). 107 checked nets / 618 PCB ports; 178 traces / 197 vias; zero checked-port disconnections or clearance/placement errors. 982 unconnected-port findings and one preflight error remain, plus 74 isolated-copper and two trace-angle warnings. No full-board acceptance; antenna keep-outs, return paths and thermal design remain open. Existing signal routes split inner1 copper; it is not an unbroken plane.

Canonical source/circuit hashes and acceptance are in dist/registry-preparation.json, dist/native-build-inputs.json and dist/index. Original pad geometry, passive values, supplier IDs and all net assignments except the seven explicitly planned SD pins passed preservation checks. Ground manual-via virtual ports are separately recognized as native source_manually_placed_via records in component auditing.

Next controller routing study: scripts/prepare_controller_routing.py, scripts/route_controller.tsx, studies/controller-routing.tsx. 22 single-net default phases, all endpoint sets equal the saved older schematic. CTRL_RUN is excluded because historical U111.1 is absent from the reconstructed net; do not silently discard this missing reset-circuit endpoint. Candidate results are not accepted until independent checks, ground continuity and deterministic path replay pass. The six-net USB repair candidate connects terminals but creates clearance/via-in-pad errors and remains rejected. Do not promote it.

The registry preview now copies the current reconstructed SVG into dist/index/pcb.svg instead of selecting an older candidate image. Before a new upload, freeze/hash the source and dist, package_review.py, publish_prebuilt.py; successful downloaded-hash verification and local-build registration are required. See receipts; don't claim 1.0.8 public until confirmed.

Historical details below remain useful; newer state above supersedes counts/publication status.

# tscircuit switch — recovery state

Active work continues. Hardware is NOT ready to order.

Latest verified public board: https://tscircuit.com/abse/tscircuit-switch version 1.0.6. Its receipt is publication-receipts/1.0.6.json: 189 remotely downloaded files matched SHA-256; local build registered, no cloud build. GitHub checkpoint 0aae7ebeac8f12712307dd2ce4e6fdb611270d46 contains its source and exact evidence. The 11 MB CM4 PDF is on GitHub; registry upload omits it.

GitHub is the primary recovery source: https://github.com/Abse2001/tscircuit-switch . tscircuit CLI credentials are private and must never be committed. The GitHub connector can publish even if git CLI has no login. User authorizes continuing locally and backing up publicly if either service loses login. No purchases, orders, merges or restarting paused original CPU/RAM or MT8395 work.

Current local release 1.0.7 passed canonical native replay: 106 selected nets / 284 PCB ports, 178 traces and 187 full-stack 0.45/0.30 mm vias. Independent checks report zero selected unconnected ports and no clearance/placement errors; 1639 unconnected-port findings remain across the whole board, with two trace-angle warnings. Native errors are 1639 connectivity plus one remaining-connections autorouting error. This is NOT a complete-board DRC pass.

The six SD power components and seven explicitly changed J1 host-pin connections are now integrated in index.tsx via circuits/sd-power.tsx. Three default SD routing phases passed independent checks and were saved for deterministic replay. Current canonical verification: dist/index/acceptance.json and sd-verification.json. SD current limit is 396.59–502.17 mA with two 1% 47k+12k resistors. Actual supplier models cover 282 of 284 electrical components; the exact J30 and L15 models are still absent.

Original 46-net added routing study failed USB5/6 clearance and USB7 routing. The retained 40 nets passed full independent checks and are promoted; the failed study is preserved in dist/routing-study, not accepted. Six USB control nets remain open. Do not replay old study files on a newer main source without removing already-promoted phases. scripts/prepare_local_signal_study.py now numbers new phases after existing ones. SD routing is already in main; scripts/prepare_sd_routing.py / studies/sd-routing.tsx describe its historical candidate and should not be appended twice.

Before publishing, npm run check/build/verify/verify:additions/verify:display and npm run prepare:registry verify source fidelity. scripts/build.tsx saves exact source/dependency hashes in dist/native-build-inputs.json; registry packaging rejects stale source/build outputs. dist/index.js now bundles local supplier component dependencies, and the fully expanded primitive React tree is compared to source. The canonical independent checks passed after bundling and replay. scripts/publish_prebuilt.py implements bounded uploads with no cloud fallback and full remote hash verification; credentials are never in the repository. Publication is successful only when publication-receipts/1.0.7.json exists and confirms it.

Next: publish/back up all 1.0.7 source and evidence, then continue USB controls, display/power/SSD functional circuits and complete-board routing. Global SD 3.3 V and ground remain part of the larger unfinished power routing. Native SD only exists on CM4 Lite. SD ESD, bootloader/device-tree pin bias and power sequencing, RK 3.3 V residual capacity, cold boot, power cycling and signal integrity remain open. Manufacturer pin tables and current-limit evidence are archived in evidence/sd; see SD-STORAGE.md.

Actual supplier display Parasolid has been tessellated locally without omitted bodies. mechanical/ER-TFT070-6-supplier.obj and separate circuits/supplier-display-review.tsx are exact flat supplier geometry. It is not yet a verified folded cable assembly connected to the main board. CTP glass/tail is not confirmed in this model. No fabricated STEP accepted.

Major remaining work: display DSI-to-RGB bridge and power/backlight/touch, SD/SSD complete power and signal circuits, battery power/charging/boost/fuel/thermal system, carrier Wi-Fi/Bluetooth implementation, full connector mating/pin-number audit, full schematic and all-board routing, SI/thermal/manufacturing checks. Preserve unresolved battery runtime, capacity and cable fit. Most pads remain unrouted. Default autorouter phases are required; manual pcbpath is permitted if needed.
