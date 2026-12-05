# tscircuit switch — recovery state

Active work continues. Hardware is NOT ready to order.

Latest verified public board: https://tscircuit.com/abse/tscircuit-switch version 1.0.6. Its receipt is publication-receipts/1.0.6.json: 189 remotely downloaded files matched SHA-256; local build registered, no cloud build. GitHub checkpoint 0aae7ebeac8f12712307dd2ce4e6fdb611270d46 contains its source and exact evidence. The 11 MB CM4 PDF is on GitHub; registry upload omits it.

GitHub is the primary recovery source: https://github.com/Abse2001/tscircuit-switch . tscircuit CLI credentials are private and must never be committed. The GitHub connector can publish even if git CLI has no login. User authorizes continuing locally and backing up publicly if either service loses login. No purchases, orders, merges or restarting paused original CPU/RAM or MT8395 work.

Accepted routing checkpoint: 56 selected nets, 95 traces, 76 full-stack 0.45/0.30 mm vias. Independent selected-net checks pass but 1868 port connectivity findings remain. All 276 available electrical CAD model assignments restored; J30 C841645 and L15 C2041716 have no exact model in the retrieved supplier library. Do not invent them.

In progress: studies/local-signal-routing.tsx adds 46 nets across 12 default autorouting phases. Completed phases are saved under dist/routing-study/checkpoints. Run python3 scripts/prepare_local_signal_study.py before node --import tsx scripts/route_local_signal_study.tsx to resume saved phases. Validate with node scripts/check_routing_candidate.mjs dist/routing-study then python3 scripts/validate_routing_candidate.py dist/routing-study evidence/routing-study-plan.json before any promotion. Preserve original clearance/via gates.

Next engineering: connect existing microSD J140 to verified module SDMMC0 pins and add a TPS2553DBVR C55266 current-limited 3.3 V power switch. Its supplier footprint and model are imported. TI pin table confirms IN1/GND2/EN3/FAULT4/ILIM5/OUT6. SD bus is exposed only on official CM4 Lite; eMMC CM4 needs eMMC/SSD/USB storage. RK pin 75 is GPIO3_A4 with existing module 10k pull-up. Native SD GPIO bank is RK809 LDO5 VCCIO_SD. Keep SD_VDD_OVERRIDE pin 73 unconnected and preserve reserved pins 76,104,106. Native SD design needs verified power budget, boot pin pulls and Linux configuration; do not assume support merely from matching labels.

Actual supplier display Parasolid has been tessellated locally without omitted bodies. mechanical/ER-TFT070-6-supplier.obj and separate circuits/supplier-display-review.tsx are exact flat supplier geometry. It is not yet a verified folded cable assembly connected to the main board. CTP glass/tail is not confirmed in this model. No fabricated STEP accepted.

Major remaining work: display DSI-to-RGB bridge and power/backlight/touch, SD/SSD complete power and signal circuits, battery power/charging/boost/fuel/thermal system, carrier Wi-Fi/Bluetooth implementation, full connector mating/pin-number audit, full schematic and all-board routing, SI/thermal/manufacturing checks. Preserve unresolved battery runtime, capacity and cable fit. Most pads remain unrouted. Default autorouter phases are required; manual pcbpath is permitted if needed.
