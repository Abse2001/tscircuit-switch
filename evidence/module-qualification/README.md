# GPIO reference and shared-supply qualification in progress

Later read-only [exact connector and current-contract audit](connector-fit/README.md) checks both module connector footprints, flags the upstream CAD substitutions and documents the unqualified module 5 V contact-current budget. Its carrier input is the newer 498-track checkpoint; the historical static GPIO screen below remains pinned to its original input.

This static screen is pinned to commit6509c7c,465tracks/472vias/446findings. The later USB/audio checkpoint retains its exact BOM and pin-net assignments. The review changes no copper and is included with that substantial routing checkpoint.

Run `python3 scripts/screen_module_gpio_supply.py`. The script verifies the actual series59kohm SD-limit network and exact module balls, hashes all three archived manufacturer PDFs and emits `gpio-supply-screen.json`. The four added MICROSD physical-graph reports in `dist/module-3v3` prove the pre-existing current-limit, midpoint, output-power and enable connections; they introduce no new routing.

Rockchip RK3566 Rev1.5 Table3-2 permits VCCIO6 in3.3V mode. The CM4 specified3.3V±2.5% window lies inside that static bank range. Actual RK output tolerance, ripple/sequence, IO-mode initialization, loads and boot behavior remain unqualified. Module J1.58→AF1/GPIO4_B4/I2C2_SDA_M1 and J1.56→AD1/GPIO4_B5/I2C2_SCL_M1; both external1.8kohm pullups use VCCIO6. CM4 numbering alone does not establish RK Linux pinmux configuration.

The current Linux binding exposes `vccio6-supply` for `rockchip,rk3568-pmu-io-voltage-domain`. The receipt records the freshly retrieved upstream schema URL/hash. This requires the actual module3.3V regulator phandle and matching bootloader settings; no guessed DTS/overlay is deployed. Exact-module BSP/firmware is not present in the carrier inputs.

TI SLVS841G§8.5.1 equations1–3 with assumed±1%59kohm give approximately396.6–502.2mA current-limit endpoints. These are conditional formula results, not measured protection guarantees. The difference from the CM4 aggregate600mA rating is unallocated headroom, not a proved budget: GPIO-bank current, mux, pullups, inrush, fault overshoot, contacts, thermal drift and regulator tolerance remain to close. Each CM4 output contact is separately limited to300mA; equal sharing is unverified. No resistor, source or enable change is justified by these partial calculations alone.

Continue whole-rail/module voltage/sequence/current/boot review, local bypass improvements and remaining route clusters. Board-only and hardware acceptance stay separate; not order-ready. No order/payment/merge/site/registry publication.
