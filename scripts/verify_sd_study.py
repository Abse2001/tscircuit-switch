"""Verify native SD candidate connectivity against exact module and manufacturer pin tables."""
from pathlib import Path
import json,hashlib,collections,math,gzip,sys
r=Path(__file__).resolve().parents[1];directory=r/(sys.argv[1] if len(sys.argv)>1 else 'dist/sd-study')
def extract(path):
 j=json.loads(gzip.decompress(path.read_bytes()) if path.suffix=='.gz' else path.read_bytes());cs={x['source_component_id']:x for x in j if x['type']=='source_component'};ps={x['source_port_id']:x for x in j if x['type']=='source_port'};ns={x['source_net_id']:x['name'] for x in j if x['type']=='source_net'};pn=collections.defaultdict(set)
 for t in j:
  if t['type']=='source_trace':
   for p in t.get('connected_source_port_ids',[]):pn[p].update(ns[n] for n in t.get('connected_source_net_ids',[]))
 names={(cs[p['source_component_id']]['name'],str(p['pin_number'])):pn[i] for i,p in ps.items() if p['source_component_id'] in cs}
 return j,cs,ps,names
j,cs,ps,nets=extract(directory/'circuit.json');old,ocs,ops,onets=extract(r/'evidence/sd/pre-sd-1.0.6.circuit.json.gz');module,mcs,mps,mnets=extract(r/'evidence/module-0.1.26.circuit.json')
for p in mps.values():
 if p['source_component_id'] in mcs and mcs[p['source_component_id']]['name']=='U1':mnets['U1',p['name']]=mnets['U1',str(p['pin_number'])]
mapping={57:('CLK','G38'),61:('DAT3','1F18'),62:('CMD','1E19'),63:('DAT0','1E20'),67:('DAT1','1F19'),69:('DAT2','1D20'),75:('PWR_ON','AR9')}
for pin,(signal,ball) in mapping.items():
 assert not onets['J1',str(pin)],('Old pin was not empty',pin)
 assert nets['J1',str(pin)]=={'MICROSD_'+signal}
 assert mnets['J1',str(pin)]==mnets['U1',ball]=={('SD_PWR_ON' if pin==75 else 'CM4_SD_'+signal)},(pin,signal,ball,mnets.get(('U1',ball)))
pcie={(c['component'],str(c['pin'])):c for c in json.loads((r/'evidence/pcie/control-net-changes.json').read_text())['changes']} if '--pcie-controls' in sys.argv else {}
for key,oldnets in onets.items():
 expected={'MICROSD_'+mapping[int(key[1])][0]} if key[0]=='J1' and int(key[1]) in mapping else oldnets
 if key in pcie:
  c=pcie[key];assert oldnets==set(c['old_nets']);expected=set(c['new_nets'])
 assert nets[key]==expected,(key,oldnets,nets[key])
for ref,pin in [('J1','76'),('J2','4'),('J2','6'),('J1','73')]:assert not nets[ref,pin],(ref,pin)
expected={('U140','1'):'MODULE_3V3',('U140','2'):'GND',('U140','3'):'MICROSD_PWR_ON',('U140','5'):'MICROSD_ILIM',('U140','6'):'MICROSD_VDD',('R1400','1'):'MICROSD_PWR_ON',('R1400','2'):'MODULE_3V3',('R1401','2'):'MICROSD_ILIM',('R1401','1'):'MICROSD_ILIM_MID',('R1402','2'):'MICROSD_ILIM_MID',('R1402','1'):'GND',('C1400','1'):'MODULE_3V3',('C1400','2'):'GND',('C1401','2'):'MICROSD_VDD',('C1401','1'):'GND'}
for key,net in expected.items():assert nets[key]=={net},(key,nets[key])
assert not nets['U140','4']
components={x['name']:x for x in cs.values()}
assert components['R1400']['resistance']==12000
assert components['R1401']['resistance']==47000
assert components['R1402']['resistance']==12000
assert math.isclose(components['C1400']['capacitance'],1e-7)
assert math.isclose(components['C1401']['capacitance'],1e-5)
# TI TPS255x equations use R in kOhm and I in mA. Include both 1% resistor tolerances.
resistance_kohm=59;imin=25230/(resistance_kohm*1.01)**1.016;imax=22980/(resistance_kohm*.99)**.94
assert imax<510 and imin>390
checks=json.loads((directory/'independent-checks.json').read_text());assert checks['input_sha256']==hashlib.sha256((directory/'circuit.json').read_bytes()).hexdigest()
errors=[e for e in checks['routing']+checks['placement'] if e['type'].endswith('_error') and e['type']!='pcb_port_not_connected_error']
report={'status':'PASS' if not errors else 'FAIL','candidate_sha256':checks['input_sha256'],'module_sha256':hashlib.sha256((r/'evidence/module-0.1.26.circuit.json').read_bytes()).hexdigest(),'added_components':6,'new_host_bindings':{str(k):{'signal':v[0],'rk_ball':v[1]} for k,v in mapping.items()},'existing_pin_nets_preserved_except_explicit_sd_and_pcie_bindings':True,'explicit_pcie_pin_net_changes':len(pcie),'reserved_and_sd_override_pins_unconnected':True,'switch':{'mpn':'TPS2553DBVR','jlcpcb':'C55266','current_limit_resistance_ohms':59000,'resistor_tolerance':.01,'current_limit_min_mA':imin,'current_limit_max_mA':imax,'fault_pin':'unconnected open-drain output','quick_output_discharge':False},'independent_clearance_errors':errors,'hardware_accepted':False,'remaining_qualification':['Native SD only available on CM4 Lite; RK bootloader/device tree must configure SDMMC0 and GPIO3_A4 power enable','CM4 3.3V rail budget includes this <=510mA limit plus all other carrier loads; both module supply pins required','RK809 SWOUT1 module 3.3V residual load budget remains unqualified','No fixed 3.3V data pull-ups added; verify module/internal CMD/DAT bias and cold boot','Card power-down discharge and minimum off time require measurement; TPS2553 lacks QOD','Card-detect mechanical switch is not connected to a CPU GPIO; polling/boot detection must be configured','SD ESD protection, controlled trace geometry and timing/length qualification remain open','Logical pin compatibility does not establish connector mating geometry or signal-integrity acceptance']}
(directory/'sd-verification.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report,indent=2));assert not errors
