# Selected RGB touchscreen integration

**Work in progress: the connectors are implemented; video, touch operation, display power and 3D cable fit are not accepted.**

## Implemented boundaries

- J120: HC-FPC-0.5-50P-CSH20, JLCPCB C19273957, 50 contacts at 0.5 mm, top contact, 0.3 mm cable, 2 mm height. Nominal signal lands are corrected from the library's 0.30 mm minimum to the manufacturer's 0.35 mm recommendation. Library import and original drawing are retained separately.
- J121: HC-FPC-0.5-10P-FHH10, JLCPCB C49166976, 10 contacts at 0.5 mm, dual contact, 0.3 mm cable, 1 mm closed height. Two extra pads on each connector are mechanical anchors and are not counted as cable contacts.
- J120 uses the selected RGB panel pin table: pins 12–19 B7–B0, 20–27 G7–G0, 28–35 R7–R0. Pins 45/49/50 stay NC. No RGB pin is connected directly to a DSI lane.
- J121 uses the FT5316 touch drawing: 1 GND, 2 SDA, 3 SCL, 4 RESET, 5 INT, 6 NC, 7/8 VDD, 9/10 GND. Supply specification is 2.8–3.3 V. CPU control, pull-ups, ESD, decoupling and firmware remain to be implemented and checked.
- The display phase only joins duplicated LED_A, LED_K, VCOM and touch-VDD contacts. These are local common-pin ties, not powered or functional display nets. All bridge and bias endpoints remain explicitly unfinished.

The JLCPCB catalog snapshots listed 2,646 display connectors at $0.1677 and 2,446 touch connectors at $0.0967 single-unit. These are retrieved catalog values, not a reserved quantity or live checkout guarantee. Links: [display](https://jlcpcb.com/partdetail/HongCheng-HC_FPC_0_5_50PCSH20/C19273957), [touch](https://jlcpcb.com/partdetail/HongCheng-HC_FPC_0_5_10PFHH10/C49166976).

## Video and power work

Both modules need a verified common path from their exported video interface to this RGB panel. A DSI-to-RGB bridge preserves the external HDMI connector and is the preferred architecture, pending part/driver qualification. Direct GPIO/DPI reuse has not been approved as compatible with both modules.

The ICN6211 (JLCPCB C246085, QFN48) is a promising single-chip candidate with a Linux DRM bridge driver, but the retrieved JLCPCB catalog reports zero stock. LT9211_U5 (C2909531, QFN64) also needs verified availability and RGB-mode driver configuration. Neither is installed or silently accepted. A TI SN65DSI83-Q1 plus LVDS receiver is another possible architecture, but costs more and needs a complete second-chip qualification. An LVDS bridge alone cannot drive this RGB panel.

Required LCD rails from the supplier: DVDD 3.3 V, AVDD approximately 9.6 V, VGH approximately 18 V, VGL approximately -6 V, plus VCOM. The VCOM table contradicts itself (minimum 3.4 V, typical 3.2 V, maximum 3.5 V); do not commit that setpoint until clarified. Backlight needs a regulated current driver, not a direct GPIO or a raw 3.3 V rail. The table specifies 135 mA typical / 180 mA maximum, with a roughly 9–10.2 V string voltage. Validate sequencing, reset, RGB timing/polarity and current limits before routing these sections.

## Original model and cable fit

The exact supplier CAD is `evidence/display/supplier-cad/ER-TFT070-6.x_t` (Parasolid text). The original ZIP and all source drawings are retained with hashes. The local parasolid-kit 0.4.1 importer with OCCT now produces a complete 34-body, 581-face mesh at 0.02 mm deflection. Assembly transforms are applied explicitly. The supplier file remains unchanged. Its 3.5 mm model thickness does not establish inclusion of the selected 5.1 mm capacitive-touch assembly. The earlier STEP export failed its surface-area roundtrip check; no STEP is accepted. Folded installation, touch tail and collision checks remain open. The 2D enclosure drawing is explicitly a design study, not a substitute supplier model.

The assembly drawing specifies 164.86 × 99.96 × 5.1 mm with capacitive touch. The PCB remains 236 × 96 mm; the current enclosure proposal is 240 × 108 mm. A 155.2 × 87 mm aperture is centered on the actual LCD active-area offset, rather than blindly on the glass, to cover most inactive border while retaining the full nominal image. Glass supports, adhesive, tolerance stack, corner masking and control clearances are unqualified.

The display tail extends 45.5 ±0.5 mm. The assembly drawing specifies a 71.3 ±0.5 mm touch tail, while the separate touch drawing gives 71.5 ±0.5 mm. Use the common guaranteed lower bound, 70.8 mm, until the supplier revision is confirmed. Do not treat those lengths as free routing length: contact insertion, stiffeners, controller island, allowed bend zones/radius and 3D separation consume part of the path.

The J120 bottom-layer and J121 top-layer positions are provisional. `mechanical/display-fit-review.json` records planar distance lower bounds only; these cannot establish cable reach. Verify pin-1, contact face, fold direction and cable collision against the real model before locking placement. The touch drawing also labels coordinates 800×480; Linux must use the controller's actual range and transform it to the LCD's 1024×600 image.

## Acceptance gates

1. Exact connector pad/net/NC checks and independent routing/placement checks for every changed layout.
2. Available JLCPCB bridge, bias and backlight parts, with datasheets and qualified footprints.
3. Exact CM4/RK3566 pin, voltage, power-sequence and Linux-driver review.
4. Real supplier CAD assembly, flex path, insertion and enclosure tolerance verification.
5. Complete routing, plane/impedance/return-path checks, prototype electrical and touch/display tests.
