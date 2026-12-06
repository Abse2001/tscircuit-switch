"""Nominal vendor-reference SPICE experiments; not full power-path simulation.

TI's model stays outside the repository. Native resistor/feedback pin mapping is
used; logic/PD loads are explicit behavioral hypotheses, not vendor chip models.
"""
from pathlib import Path
import json,hashlib,os,subprocess,tempfile,sys
import numpy as np
R=Path(__file__).resolve().parents[1];D=R/'dist/pd-bias-backup';E=R/'evidence/usb-pd/bias-backup';E.mkdir(exist_ok=True)
model=Path(os.environ.get('TLV431_MODEL_PATH','/workspace/task-private/spice-models/TLV431_TINA/TLV431.LIB'))
assert hashlib.sha256(model.read_bytes()).hexdigest()=='c09dc591e17dd1631c15d08d5451edf1ca3ec45ba94d002b6bdb8417023958d0'
raw=(D/'pcb.circuit.json').read_bytes();sha=hashlib.sha256(raw).hexdigest();j=json.loads(raw)
cs={x['source_component_id']:x for x in j if x['type']=='source_component'};ns={x['source_net_id']:x['name']for x in j if x['type']=='source_net'};sp={x['source_port_id']:x for x in j if x['type']=='source_port'}
ports={}
for pid,p in sp.items():
 nets={ns[n]for t in j if t['type']=='source_trace'and pid in t.get('connected_source_port_ids',[])for n in t.get('connected_source_net_ids',[])}
 if nets:assert len(nets)==1;ports[(cs[p['source_component_id']]['name'],p['pin_number'])]=next(iter(nets))
def node(net):return '0'if net=='GND'else net
def pin(ref,k):return node(ports[(ref,k)])
bias=pin('U199',2);vcc=pin('U200',5);gate=pin('U200',2);vin=pin('U198',5)
assert pin('U199',3)==pin('U201',3)=='0'and pin('U201',2)==bias
parts={x['name']:x for x in cs.values()};assert len(parts)==27
assert all(parts[r]['resistance']==100000 for r in ['R2020','R2021'])
assert pin('R2020',1)==bias and pin('R2020',2)==pin('R2021',1)==pin('U201',1)and pin('R2021',2)=='0'
selected=[x for x in parts if x.startswith('R')and x not in ['R1990','R2001','R2002','R2003']]
cases=[{'name':'start_5V_1ms','voltage':5,'ramp':.001}, {'name':'start_20V_1us','voltage':20,'ramp':1e-6}, {'name':'start_22V_1us','voltage':22,'ramp':1e-6}, {'name':'start_20V_10ms','voltage':20,'ramp':.010}, {'name':'primary_open_20V','voltage':20,'ramp':.001,'fault':'primary_open'}, {'name':'primary_open_without_backup','voltage':20,'ramp':.001,'fault':'primary_open','backup':False}, {'name':'primary_short_20V','voltage':20,'ramp':.001,'fault':'primary_short'}, {'name':'backup_open_20V','voltage':20,'ramp':.001,'fault':'backup_open'}, {'name':'backup_short_20V','voltage':20,'ramp':.001,'fault':'backup_short'}, {'name':'input_removed_20V','voltage':20,'ramp':.001,'remove':True}]
cases.extend([{'name':'primary_open_22V_stressed','voltage':22,'ramp':1e-6,'fault':'primary_open','backup_vref_override':1.275,'filter_cap_multiplier':.765,'override_resistors':{**{r:4700*.9835 for r in ['R1980','R1981','R1982','R1983','R2010','R2011']},'R2020':101650,'R2021':98350}}, {'name':'diagnostic_no_filter_resistor','voltage':20,'ramp':1e-6,'override_resistors':{'R2000':.001},'diagnostic_not_current_design':True}, {'name':'start_4p1V_100ms','voltage':4.1,'ramp':.100}])
results=[];traces={};decks={}
private=Path('/workspace/task-private/spice-runs');private.mkdir(exist_ok=True)
for case in cases:
 name=case['name'];backup=case.get('backup',True);fault=case.get('fault');duration=max(.012,case['ramp']+.010)
 with tempfile.TemporaryDirectory(prefix=name+'-',dir=private)as tmp:
  tmp=Path(tmp);out=tmp/'wave.txt';deck=tmp/'case.cir'
  waveform=f'PWL(0 0 {case["ramp"]} {case["voltage"]}'
  if case.get('remove'):waveform+=f' .006 {case["voltage"]} .006001 0'
  waveform+=')'
  lines=[f'Nominal TLV431 backup study {name}',f'.include {model}',f'VIN {vin} 0 {waveform}']
  for ref in selected:
   if not backup and ref in ['R2020','R2021']:continue
   lines.append(f'{ref} {pin(ref,1)} {pin(ref,2)} {case.get('override_resistors',{}).get(ref,parts[ref]['resistance'])}')
  # TI model order is A,K,Fdbk; native DBZ order is REF1,C2,A3.
  working='PWL(0 1 .005 1 .005001 0)'if fault=='primary_open'else'1'
  lines.extend([f'VWORK working 0 {working}',f'SPRIMARY {bias} primary_k working 0 isolation',f'XPRIMARY 0 primary_k {pin("U199",1)} TLV431','.model isolation SW(Ron=.001 Roff=1e12 Vt=.5 Vh=.05)'])
  if backup and fault!='backup_open':lines.append(f'XBACKUP 0 {bias} {pin("U201",1)} TLV431')
  if fault in ['primary_short','backup_short']:
   lines.extend(['VSHORT short_ctrl 0 PWL(0 0 .005 0 .005001 1)',f'SSHORT {bias} 0 short_ctrl 0 isolation'])
  # Loads are bounded engineering hypotheses. They do not model AUP partial
  # power behavior or ST output timing. PD asserts at 3ms and releases at 8ms.
  lines.extend([f'CLOCAL {vcc} 0 {parts['C2000']['capacitance']*case.get('filter_cap_multiplier',1)}', 'VPD pd_cmd 0 PWL(0 0 .003 0 .003001 1 .008 1 .008001 0)',f'BPD {gate} 0 I={{v(pd_cmd)>.5 ? max((v({gate})-.4),0) : max(v({gate}),0)*7.1u}}',f'BLOGIC {vcc} 0 I={{116u*min(max(v({vcc})/1.1,0),1)}}',f'CPAR {bias} 0 20p','.options reltol=1e-5 abstol=1e-10 vntol=1e-7','.control','set wr_singlescale','set wr_vecnames',f'tran 1u {duration} 0 1u',f'wrdata {out} v({vin}) v({bias}) v({vcc}) v({gate})','.endc','.end'])
  if 'backup_vref_override'in case:lines.insert(lines.index('.control')+1,'alter v.xbackup.v_v2 = '+str(case['backup_vref_override']))
  deck.write_text('\n'.join(lines)+'\n')
  run=subprocess.run([sys.executable,str(R/'scripts/run_ngspice_shared.py'),str(deck)],capture_output=True,text=True,timeout=60)
  if run.returncode or not out.exists():
   (E/(name+'-failed.log')).write_text(run.stdout+run.stderr);raise RuntimeError('SPICE failed '+name)
  data=np.loadtxt(out,skiprows=1);assert data.shape[1]==5 and np.isfinite(data).all()
  row={**case,'points':len(data),'max_bias_V':float(data[:,2].max()),'max_logic_VCC_V':float(data[:,3].max()),'steady_logic_VCC_V':float(data[-1,3]),'after_5ms_max_bias_V':float(data[data[:,0]>=.005,2].max()),'after_5ms_min_logic_VCC_V':float(data[data[:,0]>=.005,3].min()),'last_logic_VCC_V':float(data[-1,3]),'simulation_log_has_convergence_warning':any(s in run.stdout.lower()for s in ['timestep too small','singular matrix','gmin stepping','source stepping'])}
  results.append(row);traces[name]=data[np.unique(np.linspace(0,len(data)-1,min(2000,len(data))).astype(int))].tolist()
  # Public decks contain only our circuit/load choices and an external model
  # reference, never TI's copyrighted model text.
  text=deck.read_text().replace(str(model),'@TLV431_MODEL_PATH@').replace(str(out),'@WAVE_OUTPUT_PATH@')
  (E/(name+'.cir.template')).write_text(text);decks[name]=hashlib.sha256(text.encode()).hexdigest()
  (E/(name+'-simulation.txt')).write_text(run.stdout.replace(str(tmp),'@RUN_DIR@'))
  print(name,'max bias',row['max_bias_V'],'max logic',row['max_logic_VCC_V'],flush=True)
report={'status':'NOMINAL_VENDOR_REFERENCE_SIMULATION_ONLY_REVIEW_REQUIRED','input_sha256':sha,'vendor_model_url':'https://www.ti.com/lit/zip/slvm088','unmodified_model_sha256':hashlib.sha256(model.read_bytes()).hexdigest(),'model_family':'TLV431 generic nominal, 2009 TINA model, not TLV431A tolerance/temperature qualification','ngspice_library':'44.2 shared; matching analog/table/spice2poly code models loaded','code_model_package_url':'https://deb.debian.org/debian/pool/main/n/ngspice/ngspice_44.2+ds-1_amd64.deb','code_model_package_sha256':'4d76721dd91416055b1088cfc58626d4db47b91afda7c73258c0968ba6e4d24e','deck_sha256':decks,'cases':results,'behavioral_loads_not_vendor_models':['ST open-drain sink and leakage','logic ICC and EN-load approximation'],'complete_AUP_eFuse_PD_or_power_path_simulated':False,'reference_fault_transient_and_hardware_accepted':False,'carrier_installed':False,'order_ready':False,'goal_status':'ACTIVE'}
(E/'spice-review.json').write_text(json.dumps(report,indent=2)+'\n');(E/'sampled-waveforms.json').write_text(json.dumps({'input_sha256':sha,'columns':['time_s','raw_V','bias_V','logic_VCC_V','PD_gate_V'],'traces':traces},separators=(',',':'))+'\n')
