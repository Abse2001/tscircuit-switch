# Hub local power and second USB output routing

Current development source: `studies/hub-local-power.tsx`. Native output: `dist/hub-local-power/circuit.json`, SHA256 `de0807187e09f8d8bc66b487c02526366aa0280f6a8bb9225284d52e700078b3`. **382 tracks / 407 full-stack .45/.30 mm vias / 547 unresolved findings**. This adds six tracks and six vias to checkpoint `6aec6f1`, reducing findings by 16. All **165 selected nets / 882 physical ports** pass. This remains an engineering draft, **not order-ready**; canonical root/build and registry stay verified 1.0.17.

## Retained scope

- USB_PORT2_VBUS: .40 mm route, two through vias, existing U20 output pin14 to C211. A 3 mm search margin found a route without disturbing other copper; the previous tighter search failed. No USB load/connector, bulk capacitor or power source was added.
- HUB_BUCK_SW: **1.45 mm**, .50 mm wide, top only, U15 pin7 to L15 pin1. This closes the existing switch-node interconnect; it does not qualify the buck converter or its complete switching loop.
- HUB_1V8_CORE: relocated C107 to (3.60, 11.60) mm, rotation0°. The power pad's straight distance to U10 pin25 falls from **11.66 mm to 3.21 mm**. Actual .30 mm routing is **4.81 mm with two vias**; the top-only escape is blocked by existing power-enable/control copper. No old control wire was changed.
- HUB_1V8_PLL: relocated C108 to (-5.65, 23.55) mm, rotation180°. Its straight distance to U10 pin62 falls from **8.93 mm to 2.37 mm**; actual .30 mm top routing is **2.62 mm**, no supply vias.
- Two .30 mm local ground-return tracks and two through vias join the moved capacitors to the retained inner1 ground plane. Their planar lengths are .75 mm and .667 mm. The actual partial loop and plane return still need electrical review.

The placement search uses the actual immutable copper and native courtyards, not just component centers. Only C107 and C108 move. Their four pads undergo exact rigid transforms. All other components/pads, every logical source port/net, all prior tracks/vias and all other CAD records remain exact. Capacitor manufacturer/value and regulator enables are unchanged. CM4 NC76/104/106 and conflicting pin93 decisions are unchanged.

All **344 GND**, **72 CTRL_3V3**, **seven CTRL_SYS_5V**, **18 HAPTIC_3V3**, and all previously routed contact/bypass ports stay connected. The four newly completed non-ground nets each connect both intended ports. Independent hard geometry errors: **zero**. Retained warnings: ten trace-style, 164 isolated-pour and one missing courtyard; native unrouted-board preflight remains. Via-drill edge to other-net inner wire stays ≥**.200 mm**, and to other-net inner pours ≥**.2729535 mm**. PTH and whole-board fabrication acceptance are still separate.

## Manufacturer checks and remaining electrical work

TI's TPS62162 fixed3.3 V pin functions were checked against all nine source assignments, including grounded FB pin5, VOS pin6 to HUB_3V3, SW pin7 to the inductor, and exposed-pad ground. This is a pin-function check, not proof that the SYS5V source, supply/ground loop, magnetics, output capacitors, startup, load budget or thermal/transient behavior is qualified.

Microchip identifies U10 pin25 as VDD18 and pin62 as VDD18PLL, each requiring at least 1 µF ±20% and ESR below .1 Ω to ground. Each retained source domain contains only its hub pin and corresponding filter capacitor: **no external DC load or external 1.8 V source was added**. Both capacitors remain CL10A225KO8NNNC / C23630, 2.2 µF nominal. Nominal value alone does not establish effective capacitance/ESR over bias, temperature, frequency, aging and production variation. The core path's two signal vias and complete HF return/loop behavior need particular review; closer placement is not regulator-stability acceptance.

The conditional resistance screen charges full 1.6 mm barrels and reports nominal / thin-hot values. USB2 interconnect is **26.06 / 48.06 mΩ**; the compact buck switch wire **1.428 / 2.615 mΩ**. C107's supply plus local ground branch is **12.37 / 22.96 mΩ**, C108's **6.48 / 12.10 mΩ**. Ground-plane spreading and the hub's return are excluded. Comparison currents do not describe actual DC loads: the 1.8 V branches terminate in capacitors. Wire resistance is not capacitor ESR/ESL or a switching/PDN/stability/thermal model. Exact part/load, source regulation, fault and transient acceptance remain open.

![Actual local bypass copper and plane context](../dist/hub-local-power/hub-bypass-layers.png)

![Actual switch/output/filter routes](../dist/hub-local-power/power-overview.png)

## Actual CAD and reproduction

All **292 available actual meshes** load with finite vertices/indices. The two moved capacitor meshes retain their exact supplier geometry and metadata; every loaded vertex was compared with its expected rigid transform at a .00002 mm numerical tolerance, with unchanged index arrays. Exact J30 and U62 models remain missing; no substitute was introduced. Existing true LCD/Bourns geometry and offline supplier mesh bundle remain intact. This is not remote-viewer, folded-ribbon, bezel/touch, bottom cavity or enclosure-fit acceptance.

```bash
SWITCH_PYTHON=/workspace/switch-python/bin/python bash scripts/verify_hub_local_power.sh
```

The entire script finished successfully. This replays native source, typechecks, reruns independent geometry/connectivity and both drill gates, checks every old and new rail, actually loads CAD, verifies bounded scope and manufacturer pin/net functions, checks retained display connectors, and renders the plots. Sources and path/placement receipts are under `evidence/power/hub-local-power/` and `evidence/power/usb-port2/`.

To regenerate planning inputs without overwriting the retained checkpoint: run `plan_usb_port2_supply.py`, `plan_hub_switch.py`, and `plan_hub_bypass_placement.py` with `dist/contact-rails`; render a placement-only stage using `HUB_LOCAL_ROUTING_STAGE=placement node --import tsx scripts/build_hub_local_power.tsx /tmp/switch-hub-placement`; then run `plan_hub_local_paths.py /tmp/switch-hub-placement`. Native acceptance is still required after planning.

Next: continue hub clock/configuration and controller USB placement/routing review; qualify filter effective C/ESR and return loops, hub buck power, exact SSD/feed and module compatibility; resolve protected battery/PD/AON, boost regulation/protection and whole-device load budget. Complete RGB-panel bridge/bias/backlight and mechanical/fabrication acceptance. No registry/site publication, order, payment or merge.

Primary sources: [TI TPS6216x Rev E](https://www.ti.com/lit/ds/symlink/tps62162.pdf), [Microchip USB2517/USB2517I DS00001598C](https://ww1.microchip.com/downloads/aemDocuments/documents/UNG/ProductDocuments/DataSheets/USB2517-USB2517i-Data-Sheet-00001598C.pdf). Their hashes and byte counts are retained; document text was not republished.
