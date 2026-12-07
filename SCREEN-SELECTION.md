# Selected screen — 7 December 2026

The user chose a native **MIPI DSI** panel plugged into the carrier, with no bridge chip: **Focus LCDs E70GA-I-MW800-CB**.
- 7" IPS, 1024×600, 4-lane DSI (EK79007).
- GT911 capacitive touch.
- 3.3 V and 1.8 V logic supplies.
- 330 mA backlight.
- Hirose FH12 30-pin (0.5 mm) display connector and 8-pin (1.0 mm) touch connector, both stocked by JLCPCB.

See [evidence/display/dsi-panel/README.md](evidence/display/dsi-panel/README.md). The EastRising RGB selection below is superseded. Its J120 (50-pin RGB) and J121 (10-pin touch) are to be replaced on the carrier.

# Superseded: selected screen — 5 December 2026

The user selected **EastRising ER-TFT070-6, 7-inch 1024×600 RGB, with ER-TPC070-6 capacitive touch**. This supersedes the provisional 6.95-inch DSI panel and all previous screen alternatives.

[Supplier product](https://www.buydisplay.com/7-inch-50-pin-lcd-display-1024x600-optl-capacitive-touch-panel-rgb)

The live product page showed a $15.53 bare-panel price and a $7.69 capacitive-touch/controller/connector option ($23.22 combined before shipping/tax). No purchase was made. PCB connectors are separately sourced from JLCPCB.

The original supplier Parasolid file and ZIP are preserved in `evidence/display/supplier-cad/ER-TFT070-6.x_t` and `evidence/display/ER-TFT070-6.zip`, with SHA-256 hashes in `evidence/display/provenance.json`. The file has not been replaced with a generated panel model. CAD import/conversion and variant verification remain open.

The LCD requires a 50-pin 0.5 mm cable connector; capacitive touch uses a separate 10-pin 0.5 mm cable connector. J120 is provisionally on the PCB bottom; J121 is on the top to retain the touch ribbon pin order. Their exact supplier pin tables are saved; the prior schematic's DSI J120 is superseded, not reused.

See `DISPLAY-INTEGRATION.md` for electrical and mechanical qualification gates. The original model is not yet a verified assembled model, and the panel is not yet operational.
