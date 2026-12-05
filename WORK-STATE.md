# Current recovery state — validated 1.0.14 draft

Goal ACTIVE: finish the four-layer tscircuit switch carrier for official CM4 and the exact abse RK3566 LPDDR4 module. Hardware is NOT order-ready. User authorizes continuous engineering and public code/dist backups. No orders, purchases, merges, subagents, or paused CPU/RAM/MT8395 work.

## Active checkout and publication

Active engineering checkout: `/workspace/scratch/5964a7c816b6/tscircuit-switch-audio-next`, detached worktree initially at81308d825d6a14c9c25dfc61101ee4030a89cf62. Its node_modules symlinks to the original checkout. The original `/workspace/scratch/5964a7c816b6/tscircuit-switch` remains frozen1.0.13 while publisher session86254 runs; log `/tmp/switch-publish-113.log`. Do not modify original1.0.13 manifest/sources while publishing. GitHub currently has1.0.13 plus all audio studies. Version1.0.12 is the last verified registry release until the1.0.13 receipt confirms success.

Before publishing1.0.14, wait for the1.0.13 publisher to finish to avoid latest-release races. Copy its receipt into this checkout and update PUBLICATION.json from the confirmed result. Never overwrite a verified version with different bytes. Root publisher session credentials stay outside both repositories; never print/commit them. GitCLI can fetch, connected GitHub blob/tree/commit/update_ref tools can push with expected_sha. Preserve both checkouts and never hard-reset.

## Checked 1.0.14 board

Canonical SHA256:987774e0af4d30655024db065cf71d7ab5f957847c8574e50bd2619ce0b29b5b.55saved phases,141selected nets/716ports,233traces/259economy full-stack vias(.45mm pads/.30mm drills). All343GNDpads form one physical component.855unconnected-port findings+1preflight error remain;100isolated-pour warnings and2trace-angle warnings.294electrical components;292supplierCAD references, exactJ30/L15 CAD still missing.1,369conductive pads.

Passed:4GB-heap typecheck, native build, roundtrip/geometry, additions/display connectors, compiled/native registry preparation, independent clearance/placement, selected-net connectivity, physical ground, strict audio preservation and all PD/controller/SD/PCIe gates. Logs `/tmp/switch-check-114.log`, `/tmp/switch-build-114.log`, `/tmp/switch-verify-114.log`. `dist/index/audio-promotion-verification.json` confirms all trace copper and via geometry exactly match the accepted isolated candidate. This is scoped engineering validation, not electrical/manufacturing acceptance.

Five codec supply/bypass nets were added. Every local bypass is1.93–2.42mm long,0.2mm wide, top-only/no vias. Two manual shortcuts require four explicit AUDIO_DAC_R branch replacements; all220other prior traces and250other prior vias are preserved. Onlyfour old DAC-exclusive vias may change. A manual small detour avoidsVG6; newVG13(44,-21.8) restores five ground pads. Default router/phases retained elsewhere.

New `circuits/audio-routing.tsx` and `scripts/audio_rework_allowances.py`. The latter pins the exception payload hash and leaves historical checks strict by default. Run `verify_usb_pd_mcu.py dist/index --audio-rework`; controller with`--pcie-controls --usb-pd --audio-rework`; PCIe with`--usb-pd --audio-rework`; SD with`--pcie-controls`; audio with`--dac-rework`. Routing plan: `evidence/audio/rework-routing-plan.json`. Default strict rejection, bounded acceptance, and unrelated-trace-removal rejection were exercised. No clearance/timing/manufacturing threshold was weakened.

Prior1.0.13 source/helpers frozen under studies/baselines/1.0.13; audio studies import that frozen baseline. Generated historical snapshots have ts-nocheck to reduce duplicate typechecking; original source bytes remain in Git. Exact rejected and accepted audio outputs are losslessly archived with per-file hashes at evidence/audio/development-layouts.zip. Primary audio datasheet URL/hash and explicit rework evidence are under evidence/audio. Exact moduleJSON restored from its committed gzip for interface verification.

## Next engineering

Finish USB-C input FET/protection/discharge/current-limit and AON/charger startup sequencing. Existing seven-part TPS63031 AON and six-part TLV431 startup-reference studies remain isolated. Current BQ25798 development schematic has CEdisabled and ILIM_HIZlow; a SYS-fed MCU cannot release that startup deadlock. Low-current reference error, loading/stability, contract fallback and hardware sequencing are unresolved. See evidence/usb-pd/next-work.json, cold-start-review.json and power-support-studies.zip. Full raw new supplier payloads remain private; attributed converted component exports are public.

Main supply rails, USB/high-speed interfaces, display bridge/bias/backlight/touch, WiFi/BT, real battery/protection/temperature telemetry, firmware, thermal/EMI and enclosure/FPC fit remain incomplete. Selected screen remains BuyDisplay ER-TFT070-6 7inch1024x600 with capacitive touch; actual supplierParasolid is preserved/tessellated. No verified folded-cable/mating reach. ICN6211 stock remains unresolved/zero in indexed JLC listing. No WiFi/BT module installed.2pin bottom JST-VH and top USB-C are present; actual10Ah pack/current/runtime unqualified.

Official CM4Lite supports the native SD slot; eMMC CM4 does not expose nativeSD. Exact RK SD pins checked. PCIe reset/CLKREQ wired, but clock/data/SSD supply and Linux qualification remain open. CM4reserved pins stay empty. XYECONN/Hirose crossvendor connector fit remains unqualified despite matching longitudinal pin coordinates. Cheap4layer FR4/via/clearance gates remain unchanged. Earlier history and detailed component decisions remain in Git and evidence/recovery/work-state-before-1.0.12.md.
