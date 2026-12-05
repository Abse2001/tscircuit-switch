"""Compare all 200 pins against the downloaded manufacturer pin table.
This is a source comparison, not a substitute for electrical qualification.
"""
from pathlib import Path
import json,re,csv,hashlib,sys
r=Path(__file__).resolve().parents[1]
text=Path(sys.argv[1]).read_text();pdf=Path(sys.argv[2])
section=text.split('4. Pinout',1)[1]
rows={}
for line in section.splitlines():
 m=re.match(r'^\s+(\d{1,3})\s+(\S+)(?:\s+\((?:Input|Output)\))?\s{2,}(.*)$',line)
 if not m:continue
 n=int(m[1])
 if 1<=n<=200 and n not in rows: rows[n]={'signal':m[2],'first_line_description':m[3]}
assert set(rows)==set(range(1,201)),sorted(set(range(1,201))-rows.keys())
src=json.loads((r/'evidence/module-interface-extract.json').read_text());module=src['module_0.1.26'];carrier=src['carrier']
# Re-extract carrier from current published output so the comparison is not tied to stale pin names.
from audit_module_interface import extract
carrier=extract(r/'dist/index/circuit.json')
for n,row in rows.items():
 row.update(pin=n,rk_module_nets=module['pins'][str(n)]['nets'],carrier_nets=carrier['pins'][n]['nets'])
reserved=[n for n,v in rows.items() if v['signal']=='Reserved']
assert reserved==[76,104,106]
assert all(not rows[n]['rk_module_nets'] and not rows[n]['carrier_nets'] for n in reserved)
assert rows[78]['carrier_nets']==rows[84]['carrier_nets']==rows[86]['carrier_nets']==['MODULE_3V3']
report={'manufacturer_source':'https://datasheets.raspberrypi.com/cm4/cm4-datasheet.pdf','manufacturer_pdf_sha256':hashlib.sha256(pdf.read_bytes()).hexdigest(),'module_input_sha256':module['sha256'],'carrier_input_sha256':carrier['sha256'],'pin_count':len(rows),'reserved_pins':reserved,'reserved_pins_unconnected':True,'gpio_vref_connected_to_module_3v3':True,'electrical_compatibility_accepted':False,'pins':list(rows.values()),'remaining_findings':[
'CM4 SD pins are available only on Lite variants. An eMMC CM4 cannot use this native microSD connection as an additional storage bus.',
'Carrier pin 75 connects MICROSD_PWR_ON to the TPS2553 enable and 12 kohm default-on pull-up. Full power budget, power cycling and boot qualification remain open.' if rows[75]['carrier_nets']==['MICROSD_PWR_ON'] else 'Carrier pin 75 SD_PWR_ON is unconnected; SD power switching remains open.',
'CM4 PCIe clock and host TX have onboard AC coupling. RK module clock architecture and coupling still require separate verification; do not add blanket series capacitors.',
'CM4 GLOBAL_EN has an internal 100 kohm pull-up to 5 V. Carrier control must tolerate it and only pull low; RK EN_3V3 thresholds and sequencing remain to be qualified.',
'CM4 RUN_PG requires a 220 ohm series resistor when externally driven low. Verify carrier reset control implementation.',
'CM4 3.3 V and 1.8 V outputs are limited to 300 mA per pin / 600 mA per rail; audit carrier load and back-power paths.',
'Logical pin comparison does not qualify cross-manufacturer connector mating, physical pin mapping or Linux drivers.'
]}
(r/'evidence/cm4-official-pin-comparison.json').write_text(json.dumps(report,indent=2)+'\n')
with (r/'dist/cm4-official-pin-comparison.csv').open('w') as f:
 w=csv.writer(f);w.writerow(['pin','official_cm4_signal','rk_module_nets','carrier_nets'])
 for n,row in rows.items():w.writerow([n,row['signal'],';'.join(row['rk_module_nets']),';'.join(row['carrier_nets'])])
print(json.dumps({k:v for k,v in report.items() if k!='pins'},indent=2))
