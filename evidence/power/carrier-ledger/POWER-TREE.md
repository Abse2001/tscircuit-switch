# Carrier power topology — current audit, not a qualified budget

Input is the verified482-track/484-via carrier atffbbdf3, native SHA256`ce519b6fb57a7d844fc315e541d5659c3950225c8a68b8992f36a57876ab766e`. Run `python3 scripts/audit_carrier_power_ledger.py`. The audit verifies24named rails and13functional chip/inductor paths using exact part numbers and source pin-net endpoints. Unknown loads remain null, never zero. Wiring continuity does not establish a source or useful load capacity.

```mermaid
flowchart TD
  B["J98 isolated battery boundary"] -.-> P["Protected pack / charger SYS path: missing"]
  USB["J90 raw USB-C / PD boundary"] -.-> P
  USB -.-> A["Autonomous AON source: study only"]
  P -.-> A
  A -.-> AR["AON_3V3: source missing on carrier"]
  P -.-> BOOST["5 V boost: isolated study only"]
  BOOST -.-> ISO["Isolation / fault / valid-power path: missing"]
  ISO -.-> M["MODULE_5V: source missing"]
  ISO -.-> S["SYS_5V: source missing"]
  ISO -.-> N["NVMe 3.3 V regulator: missing"]
  M --> MOD["CM4 or exact RK module"]
  MOD --> MR["MODULE_3V3: module84/86"]
  MR --> SD["U140 SD power and U50 USB mux / GPIO reference"]
  S --> H["U15 + L15 hub buck"]
  S --> C["U110 controller power switch"]
  C --> CL["U62 controller LDO / U66 haptic LDO"]
  S --> US["U20/U21 seven USB power channels"]
  US --> AU["Port3: codec + U73 headphone LDO"]
  S --> SP["U71 speaker amplifier"]
  ISO -.-> LCD["RGB bridge / panel bias / LED driver: missing"]
```

Solid links are checked logical component paths; they do not mean a working or qualified power system. Dotted links are unintegrated requirements/studies. The battery's isolated negative terminal must not be silently shorted to system ground to make a diagram appear complete.

Nine required source functions remain absent in the current carrier topology: module5V, SYS5V, AON3V3, NVMe3V3, panelDVDD/AVDD/VGH/VGL and LEDdrive. NVMe3V3 currently joins nine socket contacts, with no regulator or bypass on that net. The exact display bridge and LED-return/current-control topology must still be designed; a missing function is not a zero load.

The [CM4 datasheet](https://datasheets.raspberrypi.com/cm4/cm4-datasheet.pdf)'s typical1.4A figure excludes its external3V3/1V8load contribution. A chosen module-input envelope that already includes those loads must not have them added again.3A is an engineering allocation used by the earlier boost study, not a manufacturer maximum and not the whole-carrier budget. The scenario table adds explicit hypothetical auxiliary loads; it does not establish peak/boot/inrush bounds or converter efficiency.

USB switch/regulator output ratings are capacities, not expected draw or exact fault ceilings. Multiple supply pins of a single chip must not be counted as separate full-chip loads. The actual pack/PCM/wiring/VH/charger path, NVMe device, radios, RGB bridge/backlight, speakers/headphones and haptics require complete allocations, operating policies and thermal checks. The previously screened5035pack's2A cable remains insufficient for the old15W/low-battery case.

The separate retuned boost study is described in `evidence/SEPARATED-POWER-CRITERIA.md`. No source, enable or copper change is applied to the carrier. Not order-ready; goal ACTIVE.
