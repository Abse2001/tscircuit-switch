# Native microSD integration

The carrier now has an explicit six-signal microSD connection and switched card power. This implements the schematic connections; a working boot/storage subsystem is not yet qualified. SD-card power and ground must be routed and checked as part of the complete board.

| Carrier connector pin | Card signal | RK3566 ball in exact module v0.1.26 |
|---|---|---|
| J1.57 | CLK | G38 |
| J1.61 | DAT3 | 1F18 |
| J1.62 | CMD | 1E19 |
| J1.63 | DAT0 | 1E20 |
| J1.67 | DAT1 | 1F19 |
| J1.69 | DAT2 | 1D20 |
| J1.75 | Switched card power enable | AR9 / GPIO3_A4 |

These are the official CM4 Lite interface pins. An official CM4 with eMMC does not expose native SD, so that module must use its eMMC, PCIe SSD or USB storage. The SSD connector remains in the carrier design; SSD power, PCIe integration and boot qualification are separate unfinished work.

The exact recovered module JSON is `evidence/module-0.1.26.circuit.json`, SHA-256 `6f8fee300fea33b9c559b555e1edd67e28abf0248dfb34e9e97abe47419008f0`. Rockchip's RK3566 datasheet V1.5 confirms the SDMMC0 alternate functions. The module connects VCCIO3 (ball 1F17) to RK809 LDO5, net VCCIO_SD. Firmware must configure that supply and SDMMC0 pins correctly. Pin 75 is a GPIO rather than the RK3566 native SDMMC0_PWREN ball, so its GPIO-controlled regulator definition matters.

U140 is a supplier-imported TPS2553DBVR (JLCPCB C55266). R1401 47 kΩ (C25792) plus R1402 12 kΩ (C25752) program the current limit; both are 1%. TI's worst-case formulas give 396.59–502.17 mA over resistor tolerance. R1400 12 kΩ makes power default on for boot, following the CM4 IO board's default-on topology. C1400 is 100 nF at IN; C1401 is 10 µF at the switched output. The switch is fed from MODULE_3V3, not an independently powered rail that could back-power module pins. Both CM4 3.3 V supply pins need their full load-sharing connection; total rail load must stay below 600 mA. RK module residual 3.3 V capacity remains to be budgeted.

FAULT is an unconnected open-drain diagnostic output; protection remains internal. TPS2553 uses constant-current protection and thermal shutdown, not a latch-off or quick-discharge function. Card power decay/off-time must be measured. No fixed 3.3 V CMD/DAT pull-ups were added because they would conflict with later 1.8 V signalling; the module's internal pulls and boot configuration need verification. SD_VDD_OVERRIDE remains unconnected, and reserved pins remain empty. Card-detect polling is still a firmware requirement; no unverified CPU GPIO was assigned to the socket switch.

The manufacturer PDFs, extraction text, exact imported part and verification report are preserved under `evidence/sd`, `imports/TPS2553DBVR.tsx` and `dist/sd-study`. Outstanding acceptance includes ESD, complete power/ground copper, SD trace return paths/timing, cold boot on each module, power cycling, actual SD-card peak load and connector mating geometry.

Sources: [CM4 datasheet](https://datasheets.raspberrypi.com/cm4/cm4-datasheet.pdf), [CM4 IO datasheet/schematics](https://datasheets.raspberrypi.com/cm4io/cm4io-datasheet.pdf), [TI TPS2553](https://www.ti.com/lit/gpn/tps2553), [Rockchip RK3566 V1.5 mirror](https://rockchip.fr/RK3566%20datasheet%20V1.5.pdf), [JLCPCB C55266](https://jlcpcb.com/partdetail/TexasInstruments-TPS2553DBVR/C55266).
