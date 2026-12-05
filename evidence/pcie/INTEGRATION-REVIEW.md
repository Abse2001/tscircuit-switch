# PCIe interface review — not hardware acceptance

Exact graph checks: `python3 scripts/audit_pcie_interface.py`; output `dist/pcie-interface-review.json`. Module input is the preserved public RK3566 release 0.1.26, SHA256 6f8fee300fea33b9c559b555e1edd67e28abf0248dfb34e9e97abe47419008f0. Original module is unchanged.

The RK module connects global102 CLKREQ to ball1B13 (GPIO1_B0 / PCIE20_CLKREQn_M2), and global109 reset to B26 (GPIO1_B2 / PCIE20_PERSTn_M2). VCCIO1 ball1D13 is actually connected to VCC_3V3; R42 provides a 10k pull-up from CLKREQ to that rail. This resolves the schematic bank-voltage question, not firmware mux/direction or power-sequencing qualification.

Global110/112 connect directly to RK balls1K19/1K20. The Rockchip hardware guide v1.1, page89/Table2-37, says the clock is bidirectional and defaults to output for a peripheral. Do not treat it as input-only or install an unnecessary clock source based on that assumption. Unlike the CM4, no series AC clock capacitors exist in the exact module graph. CM4 datasheet section2.3 explicitly identifies on-module clock and transmit coupling. A common carrier clock bias/termination design still requires qualification for both modules.

RK transmit ballsAA37/AA38 reach global122/124 through module C145/C146, each100nF. Receive ballsAB37/AB38 reach global116/118 directly. SSD transmit coupling belongs at the SSD driving source. Do not add a second transmit capacitor pair without reviewing the complete link.

## Connector mapping

| Function at host | CM4 global pin | Carrier J2 pin | M-key J30 pin |
|---|---:|---:|---:|
| RX+ |116|16|43|
| RX− |118|18|41|
| TX+ |122|22|49|
| TX− |124|24|47|
| CLKREQ# |102|2|52|
| PERST# |109|9|50|
| REFCLK+ |110|10|55|
| REFCLK− |112|12|53|

The four data mappings already share logical nets. The four control/clock mappings do not yet join; both endpoints are explicitly reported as unfinished. Do not infer data polarity/direction from PET/PER names alone: supplier card-side names differ from host socket symbols.

Cross-check: Nabu Casa's published CM4 Yellow PCIe schematic at commit c3d51b80e40ea01e34ef65c7d0aecc16a37980d4 has J12 at(114.3,91.44), rotation0. Local pins49/47 at(-25.4,33.02/30.48) join PCIe.TX+/TX− labels at y58.42/60.96. Pins43/41 at(-25.4,27.94/25.4) join PCIe.RX+/RX− at y63.5/66.04. All are horizontal wires x71.12–88.9. Thus the existing carrier's four data mappings agree with that actual CM4-to-M.2 implementation. This reference does not qualify our PCB or choose an SSD.

Sources:
- [Official CM4 datasheet](https://datasheets.raspberrypi.com/cm4/cm4-datasheet.pdf), section2.3; exact local copy in evidence/cm4.
- [Rockchip-authored hardware guide, mirrored PDF](https://dl.xkwy2018.com/downloads/RK3568/RK356X/Hardware/Rockchip_RK3566_Hardware_Design_Guide_V1.1_EN.pdf), page89; reference SHA256 in sources.json; the restricted full guide is excluded from public artifacts.
- [Advantech manufacturer SSD pinout](https://advdownload.advantech.com/productfile/Downloadfile2/1-25XY0FI/Advantech%20SQFlash_PCIe%20M.2%202280_920-DS_v1.8_20230405.pdf), pages12–13, control/clock/power pins. This 2280 device is a reference, not the selected 2230 SSD.
- [Nabu Casa CM4 PCIe schematic](https://github.com/NabuCasa/yellow/blob/c3d51b80e40ea01e34ef65c7d0aecc16a37980d4/PCIe.kicad_sch), used only to check numerical pin mapping; no geometry or circuit design copied.

Remaining: shared clock electrical architecture, 3.3V SSD regulator/inrush/decoupling/reset sequencing, firmware, differential geometry and return paths, connector CAD/mating, exact SSD selection and mechanical retention. RK guide data target85Ω±10% and CM4 target90Ω overlap; use a qualified selected stackup, not the generic0.1mm default trace. RK reference clock target100Ω±10% requires its own review. CM4 recommends intra-pair matching better than0.1mm. No routed PCIe link is accepted yet. PEDET is a card-type indication, not a generic power enable. No dedicated CM4 PCIe wake pin is available, so suspend/wake policy remains open. Reserved CM4 pins remain untouched.
