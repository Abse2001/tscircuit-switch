"""Unmodified nominal TI reference+logic models; not full PD/eFuse qualification."""
from pathlib import Path
import hashlib,json,os,subprocess,sys,tempfile
import numpy as np
R=Path(__file__).resolve().parents[1];E=R/'evidence/usb-pd/logic-load-margin';P=R/'evidence/usb-pd/bias-backup'
model=Path(os.environ.get('AUP_MODEL_PATH','/workspace/task-private/pd-recovery/SN74AUP1G04.cir'))
ref=Path(os.environ.get('TLV431_MODEL_PATH','/workspace/task-private/spice-models/TLV431_TINA/TLV431.LIB'))
assert hashlib.sha256(model.read_bytes()).hexdigest()=='17bcff64c73c3d0df92e234296f6fe5b45c937a29c812feed8e08d4abbdaab22'
assert hashlib.sha256(ref.read_bytes()).hexdigest()=='c09dc591e17dd1631c15d08d5451edf1ca3ec45ba94d002b6bdb8417023958d0'
raw=(R/'dist/pd-logic-load-margin/pcb.circuit.json').read_bytes();j=json.loads(raw);sha=hashlib.sha256(raw).hexdigest()
cs={c['source_component_id']:c for c in j if c['type']=='source_component'};ns={n['source_net_id']:n['name']for n in j if n['type']=='source_net'}
ports={}
for p in j:
 if p['type']!='source_port':continue
 nets={ns[n]for t in j if t['type']=='source_trace'and p['source_port_id']in t.get('connected_source_port_ids',[])for n in t.get('connected_source_net_ids',[])}
 if nets:assert len(nets)==1;ports[(cs[p['source_component_id']]['name'],p['pin_number'])]=next(iter(nets))
parts={c['name']:c for c in cs.values()}
def pin(r,n):
 net=ports[(r,n)];return '0'if net=='GND'else net
assert len(parts)==31 and parts['R2001']['resistance']==100000
for n,net in {2:'PD_SINK_GATE_N_BOUNDARY',3:'GND',4:'INPUT_CONTROL_EN',5:'INPUT_LOGIC_VCC'}.items():assert ports[('U200',n)]==net
case_names=['start_4p1V_1ms','start_5V_1ms','start_20V_1us','start_4p1V_100ms','primary_open_20V','primary_open_22V_stressed','input_removed_20V','backup_open_20V','primary_short_20V']
results=[];traces={};decks={}
for name in case_names:
 template_name='start_5V_1ms'if name=='start_4p1V_1ms'else name
 s=(P/(template_name+'.cir.template')).read_text()
 if name=='start_4p1V_1ms':s=s.replace('0.001 5)', '0.001 4.1)')
 s=s.replace('.include @TLV431_MODEL_PATH@','.include @TLV431_MODEL_PATH@\n.include @AUP_MODEL_PATH@')
 s='\n'.join(line for line in s.splitlines() if not line.startswith('BLOGIC'))+'\n'
 s='\n'.join(' '.join(line.split()[:3])+f' {parts["R1985"]["resistance"]}' if line.startswith('R1985 ') else line for line in s.splitlines())+'\n'
 extras=[]
 for r in ['R2030','R2031','R2032','R2033']:
  value=parts[r]['resistance']*(.9835 if name=='primary_open_22V_stressed'else 1)
  extras.append(f'{r} {pin(r,1)} {pin(r,2)} {value}')
 extras += [f'VLOGSUP logic_model_vcc {pin("U200",5)} 0',f'XLOG {pin("U200",4)} {pin("U200",2)} logic_model_vcc 0 SN74AUP1G04',f'REN {pin("R2001",1)} {pin("R2001",2)} {parts["R2001"]["resistance"]}',f'BEN {pin("U200",4)} 0 I={{.1u*min(max(v({pin("U200",4)})/1.1,0),1)}}']
 s=s.replace('.control','\n'.join(extras)+'\n.control').replace('v(PD_SINK_GATE_N_BOUNDARY)\n','v(PD_SINK_GATE_N_BOUNDARY) v(INPUT_CONTROL_EN) i(VLOGSUP)\n')
 (E/(name+'.cir.template')).write_text(s);decks[name]=hashlib.sha256(s.encode()).hexdigest()
 with tempfile.TemporaryDirectory(prefix='logic-'+name+'-',dir='/workspace/task-private/spice-runs')as td:
  td=Path(td);deck=td/'run.cir';wave=td/'wave.txt'
  deck.write_text(s.replace('@TLV431_MODEL_PATH@',str(ref)).replace('@AUP_MODEL_PATH@',str(model)).replace('@WAVE_OUTPUT_PATH@',str(wave)))
  run=subprocess.run([sys.executable,str(R/'scripts/run_ngspice_shared.py'),str(deck)],capture_output=True,text=True,timeout=60)
  log=(run.stdout+run.stderr).replace(str(td),'@RUN_DIR@');(E/(name+'-simulation.txt')).write_text(log)
  assert run.returncode==0 and wave.exists(),name+' failed; inspect log'
  x=np.loadtxt(wave,skiprows=1);assert x.shape[1]==7 and np.isfinite(x).all()
  # Reference start/short/removal has unspecified partial logic supply. Report
  # these intervals separately, without converting modeled output into a guarantee.
  valid=x[:,3]>=1.1;active=valid&(x[:,4]<.45)&(x[:,0]>.0031)&(x[:,0]<.0079)
  off=valid&(x[:,4]>.9)&(x[:,0]>.0082)
  normal_steady=(x[:,0]>.0032)&(x[:,0]<.0049)&(x[:,3]>=1.1)&(x[:,3]<=1.95)
  r={'name':name,'points':len(x),'max_logic_VCC_V':float(x[:,3].max()),'max_EN_V':float(x[:,5].max()),'max_logic_model_supply_A':float((-x[:,6]).max()),'stable_active_EN_min_V':float(x[active,5].min())if active.any()else None,'released_EN_max_V':float(x[off,5].max())if off.any()else None,'normal_steady_model_supply_max_A':float((-x[normal_steady,6]).max())if normal_steady.any()else None,'supply_below_0p8V_EN_peak_V':float(x[x[:,3]<.8,5].max())if (x[:,3]<.8).any()else None,'partial_supply_output_accepted':False,'convergence_warning':any(k in log.lower()for k in ['timestep too small','singular matrix','gmin stepping','source stepping'])}
  assert not r['convergence_warning'],name
  if name not in ['primary_short_20V','input_removed_20V']and r['stable_active_EN_min_V']is not None:assert r['stable_active_EN_min_V']>1.223,(name,r)
  if r['released_EN_max_V']is not None:assert r['released_EN_max_V']<.45,(name,r)
  results.append(r);traces[name]=x[np.unique(np.linspace(0,len(x)-1,min(2000,len(x))).astype(int))].tolist();print(json.dumps(r),flush=True)
report={'status':'NOMINAL_REFERENCE_AND_LOGIC_MODELS_ONLY_NO_FULL_POWER_ACCEPTANCE','input_sha256':sha,'unmodified_logic_model_sha256':hashlib.sha256(model.read_bytes()).hexdigest(),'logic_model_url':'https://www.ti.com/lit/zip/scem692','logic_model_zip_sha256':'998ea17336e4afd8b4605bb1d6567222dacd4f09bf5defae25e91232a5a46926','unmodified_reference_model_sha256':hashlib.sha256(ref.read_bytes()).hexdigest(),'source_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'decks':decks,'cases':results,'models_nominal_not_PVT':True,'PD_and_eFuse_behavioral_hypotheses_remain':True,'partial_power_hardware_stability_accepted':False,'carrier_installed':False,'order_ready':False,'goal_status':'ACTIVE'}
(E/'spice-review.json').write_text(json.dumps(report,indent=2)+'\n');(E/'sampled-waveforms.json').write_text(json.dumps({'input_sha256':sha,'columns':['time_s','raw_V','bias_V','logic_VCC_V','PD_gate_V','EN_V','logic_supply_probe_A'],'traces':traces},separators=(',',':'))+'\n')
