# Current recovery state — 1.0.13 development

Goal ACTIVE: finish the four-layer tscircuit switch handheld carrier for official CM4 and exact abse RK3566 LPDDR4 module, ready for ordering. User asleep; continue engineering and public backups without waiting for auth. No purchases/orders/merges or paused CPU/RAM/MT8395 work. No subagents. Hardware is NOT order-ready.

## Current local board

1.0.13 integrates five accepted PD MCU control phases and VG12(7.1,42.8499), preserving all1,369 prior pads/nets/values and214 traces/228 vias. Main circuit SHA2567807b9d4101cf95278bfb1d18cddd64a1369d17b71711f732b505c83e50a4f49.49savedphases,136selectednets/702ports,224traces/254economyfullstackvias(.45/.30mm),all343GNDpadsconnected.883unconnected-portfindings+1preflight remain;97isolatedpourwarnings,2traceanglewarnings.294electricalparts,292supplierCADreferences,exactJ30/L15CADstillmissing. Nativecheck/geometry/roundtrip/additions/display/registry/DRC/ground/PD/controller/SD/PCIegatesallpass their limited scopes. Hardware NOTorder-ready.

Current source/helper snapshot frozen at studies/baselines/1.0.12; PD MCU study imports it. Canonical via geometry matches the accepted study; IDs differ because VG12 is now inside GroundNetwork. The prior study SHA remains historical. Typecheck requires NODE_OPTIONS=--max-old-space-size=4096 after adding full snapshots; default2GB attempt exhaustedheap,4GB passed.

## Publication and recovery

Public https://github.com/Abse2001/tscircuit-switch and https://tscircuit.com/abse/tscircuit-switch . Verified registry release1.0.12:1,095downloaded file hashes,local build,no cloud build; receipt publication-receipts/1.0.12.json. Buildade90a8f-f2d4-4cc4-82c6-c09e395cdbb2/released3323698-ab5f-43bb-abc7-0f0ccd271c98. Engineering Git backup6315fed28405cde4b705551ce295afd282041dab; power studies and receipt backed up at820898a998030fa54ce28d7778738c1e2b013e12.1.0.12 is immutable; its frozen manifest hash48f1e5f3dfffaeac9cff16f2c50b32f5478d80166fe5969b7568d221dfe30582. Later recovery metadata/studies are for the next release. Do not overwrite a verified release with changed bytes; bump version for next main revision.

Private tscircuit publisher session is outside repository, never print/commit credentials. Git CLI can fetch but not push; connected GitHub create_blob/tree/commit/update_ref tools work. Use expected_sha,never force. Exact historical routing evidence is archived in evidence ZIPs, manifests and immutable baseline gzip files. Older handoff is evidence/recovery/work-state-before-1.0.12.md; old paragraphs are historical, not current truth.

## Validated next candidate and power studies

Read evidence/usb-pd/next-work.json first. The five PD MCU control nets plus ground viaVG12(7.1,42.8499) pass:136nets/702ports,224traces/254vias,883unconnected findings,all343GNDpads connected. Exact1.0.12 geometry/nets and214traces/228vias preserved. CandidateSHA6791c73509e5cff53b8488b5fb1960f1d0c637bd47dc9d7a7b0256236564dbfb. The unstiched candidate is rejected for isolatingU90.12/.13. Promotion is now complete locally in1.0.13; study imports the frozen1.0.12 source. Exactoutputs archived in mcu-and-aon-studies.zip.

Isolated AON study now7components/23pads (TPS63031,C76854inductor,two10uF input,two10uF output,100nFVINA). Samsung manufacturer typical DCbias data prompted a secondinputcap. Six-component/13pad TLV431A startup reference study also passes pin/BOM/model-reference checks. Both remain unconnected to carrier. Finaloutputs in power-support-studies.zip; unzip this AFTER mcu-and-aon-studies.zip to obtain latestAONfixture. Typecheck passes. Coldstartanalysis identifies chargerILIM_HIZpulldown/SYS-fedMCUdeadlock; proposed reference's lowcurrenterror/stability/ADCloading,currentramp/fallback andCE sequencing remain unqualified. No functionalchargingclaim. NewC76854/C56765rawsupplierpayloads keptprivate;attributedconvertedexports and sourcehashes public. Direct modelcdn asset verification returnedHTTP403,so referencedactualOBJ/STEPavailability remains unresolved.

## Next engineering

Complete USB-C input protection/FET/current-limit/discharge, AON supply and MCU control routing, then charger/boost/display/high-speed interfaces. STUSB4500 default PDO includes20V; all raw-VBUS components must tolerate that. Accepted support routes only CC1/CC2 andREG1V2/REG2V7. Carrier bindings U97pin14RESET,pin15ALERT,pin16ATTACH,pin42SCL,pin43SDA now have checked saved routes. TPS63031DSKR C15516 candidate is1.8–5.5Vinput fixed3.3V; use only1S chargerSYS/protectedbattery,NEVER rawUSB. Hardware startup/UVLO/shipping-mode and actual inductor/cap DC-bias ratings still need work. DMP4015SPSQ-13 C384564 FET candidate is NOT drop-in:100k/22k gate divider only4.10V at5V,below guaranteed4.5V Rds point,plus largerQg/inrush review. Both attributed supplier imports are saved but unplaced.

Existing BQ25798 charger is an isolated development schematic with CEdisabled andILIM_HIZlow pending qualified input-limit circuit. Battery2pinJST-VH/bottomnotch andtopUSB-C present. Actualpack/protection/NTC/loadbudget/runtime unresolved. NoCM4reservedpins repurposed; J1.76,J2.4/.6 andSDoverrideJ1.73empty. OfficialeMMC CM4does not expose nativeSD; Lite supports currentSD slot. Exactmodule PCIe reset/CLKREQ are connected,but referenceclock/data/SSDpower unqualified. Crossvendor XYECONN/Hirose module fit unqualified despite200pinlongitudinalalignment.

Screen BuyDisplayER-TFT070-6 7inch1024x600RGB+capacitivetouch. SupplierParasolid preserved/tessellated34bodies581faces. NoverifiedfoldedFPC/matingreach orCTPstack. Displaybridge/bias/backlight/touch incomplete. ICN6211 andFG6223EUUD-W4 candidates showedzeroJLCstock. WiFi/BT notinstalled. LT9211candidate/Linuxunverified. Do notclaim module compatibility,RF,SI,thermal,mechanics ormanufacturing accepted.

## Source notices

Automatic approval review rejected public full rawJLCEDA payloads for newC15516/C384564; originals remain outside repository at ../reference-cache/jlc-library. Attributed converted board-specific exports accepted/public; sourceURLs/hashes in evidence/usb-pd/supplier-source-references.json. Do not republish rejected rawpayloads viaarchives/alternate tools. Full restrictedRockchipmanual likewiseprivate; publicsource-link notice only. SOURCING-NOTICES.md preserves attribution. No user approval needed for accepted alternative.

## In-progress independent audio work
Five codec regulator/bypass nets are being routed in studies/audio-decoupling.tsx against1.0.13, with0.2mm minimum trace width and default autorouter. PrimaryTI SLES230A pin/cap requirements reviewed; sourceURL/hash in evidence/audio/decoupling-review.json. No functional audio acceptance. See /tmp/switch-audio-route.log and dist/audio-decoupling for result.
