"""Unmodified TI REF3312 nominal model; not a BQ25798 or full-power simulation."""
from pathlib import Path
import hashlib,json,subprocess,sys,tempfile,os
import numpy as np
R=Path(__file__).resolve().parents[1];E=R/'evidence/power/charger-series-reference';D=R/'dist/charger-series-reference';model=Path(os.environ.get('REF3312_MODEL_PATH','/workspace/task-private/charger-series-reference/model/REF3312.LIB'))
provenance=json.loads((E/'model-provenance.json').read_text());assert hashlib.sha256(model.read_bytes()).hexdigest()==next(q['sha256']for q in provenance['files']if q['name']=='REF3312.LIB')
raw=(D/'pcb.circuit.json').read_bytes();j=json.loads(raw);sha=hashlib.sha256(raw).hexdigest();parts={q['name']:q for q in j if q['type']=='source_component'};assert parts['U2040']['manufacturer_part_number']=='REF3312AIDBZR'
cs={q['source_component_id']:q['name']for q in j if q['type']=='source_component'};ns={q['source_net_id']:q['name']for q in j if q['type']=='source_net'};pn={}
for p in [q for q in j if q['type']=='source_port']:
 names={ns[n]for q in j if q['type']=='source_trace'and p['source_port_id']in q.get('connected_source_port_ids',[])for n in q.get('connected_source_net_ids',[])};assert len(names)==1;pn[(cs[p['source_component_id']],p['pin_number'])]=next(iter(names))
def pin(ref,n):return '0'if pn[(ref,n)]=='GND'else pn[(ref,n)]
cases=[('fast_4p6V',4.6,1e-6,1e-6,0,25,False),('nominal_5V',5,.001,1e-6,0,25,False),('slow_5p2V',5.2,.1,1e-6,0,25,False),('low_Cout_5V',5,.001,.1e-6,0,25,False),('high_Cout_5V',5,.001,10e-6,0,25,False),('leak_sink_5V',5,.001,1e-6,1.5e-6,25,False),('leak_source_5V',5,.001,1e-6,-1.5e-6,25,False),('temp_minus40_5V',5,.001,1e-6,0,-40,False),('temp125_5V',5,.001,1e-6,0,125,False),('input_removed_5V',5,.001,1e-6,0,25,True),('branch_limited_1mA_5V',5,.001,1e-6,0,25,False)]
results=[];sampled={};decks={}
for name,voltage,ramp,cout,leak,temp,removed in cases:
 stop=.15 if ramp==.1 else .04;step=stop/10000
 supply=f'PWL(0 0 {ramp} {voltage}'+(f' 0.02 {voltage} 0.020001 0)'if removed else')')
 lines=['REF3312 nominal isolated startup', '.include @REF3312_MODEL_PATH@',f'.temp {temp}',f'VREG {pin("U2040",1)} 0 {supply}',f'XREF {pin("U2040",1)} {pin("U2040",2)} {pin("U2040",3)} REF3312']
 if name=='branch_limited_1mA_5V':
  lines[3:4]=[f'VSET target 0 {supply}', 'BREG reg_source 0 I={-limit((v(target)-v(reg_source))/10,-1m,1m)}',f'VREG {pin("U2040",1)} reg_source 0']
 for ref in ['R2041','R2042','R2043','R2044']:lines.append(f'{ref} {pin(ref,1)} {pin(ref,2)} {parts[ref]["resistance"]}')
 for ref in ['C2040','C2041']:lines.append(f'{ref} {pin(ref,1)} {pin(ref,2)} {cout if ref=="C2041"else parts[ref]["capacitance"]}')
 lines += [f'IPIN {pin("R2044",1)} 0 {leak}', '.control','set wr_singlescale','set wr_vecnames',f'tran {step} {stop}',f'wrdata @WAVE_OUTPUT_PATH@ v({pin("U2040",1)}) v({pin("U2040",2)}) v({pin("R2044",1)}) i(VREG)','.endc','.end']
 template='\n'.join(lines)+'\n';(E/(name+'.cir.template')).write_text(template);decks[name]=hashlib.sha256(template.encode()).hexdigest()
 with tempfile.TemporaryDirectory(prefix='ref3312-',dir='/workspace/task-private')as td:
  td=Path(td);wave=td/'wave.txt';deck=td/'run.cir';deck.write_text(template.replace('@REF3312_MODEL_PATH@',str(model)).replace('@WAVE_OUTPUT_PATH@',str(wave)))
  run=subprocess.run([sys.executable,str(R/'scripts/run_ngspice_shared.py'),str(deck)],capture_output=True,text=True,timeout=60);log='\n'.join(line.rstrip()for line in (run.stdout+run.stderr).replace(str(td),'@RUN_DIR@').replace(str(model),'@REF3312_MODEL_PATH@').splitlines())+'\n';(E/(name+'-simulation.txt')).write_text(log);assert run.returncode==0 and wave.exists(),name
  x=np.loadtxt(wave,skiprows=1);assert x.shape[1]==5 and np.isfinite(x).all()
  bad=[k for k in ['timestep too small','singular matrix','gmin stepping','source stepping']if k in log.lower()]
  if bad:
   row={'name':name,'status':'MODEL_RUN_NOT_ACCEPTED_CONVERGENCE_FAILURE','warnings':bad,'points':len(x),'last_simulated_time_s':float(x[-1,0]),'requested_stop_s':stop,'last_available_input_V':float(x[-1,1]),'last_available_ILIM_V':float(x[-1,3]),'actual_charger_ADC_or_startup_accepted':False};results.append(row);sampled[name]=x[np.unique(np.linspace(0,len(x)-1,min(1000,len(x))).astype(int))].tolist();print(json.dumps(row),flush=True);continue
  settled=(x[:,0]>ramp+.01)&(x[:,0]<(.019 if removed else stop));valid_input=x[:,1]>=4.6;inwindow=(x[:,3]>1)&(x[:,3]<1.08)
  row={'name':name,'status':'NOMINAL_MODEL_SOLVED_NOT_HARDWARE_ACCEPTANCE','boundary_source':'hypothetical_1mA_limited_branch'if name=='branch_limited_1mA_5V'else'ideal_voltage_source_not_REGN_model','input_V':voltage,'ramp_s':ramp,'Cout_F':cout,'modeled_pin_leakage_A':leak,'model_temperature_C':temp,'points':len(x),'peak_ILIM_V':float(x[:,3].max()),'settled_ILIM_min_V':float(x[settled,3].min()),'settled_ILIM_max_V':float(x[settled,3].max()),'peak_reference_V':float(x[:,2].max()),'peak_model_input_A':float((-x[:,4]).max()),'steady_model_input_A':float((-x[settled,4]).max()),'peak_reverse_input_A':float(x[:,4].max()),'last_outside_window_time_while_input_at_least4p6V_s':float(x[valid_input&~inwindow,0].max())if (valid_input&~inwindow).any()else None,'input_removal':removed,'actual_charger_ADC_or_startup_accepted':False}
  assert row['settled_ILIM_min_V']>1 and row['settled_ILIM_max_V']<1.08,(name,row)
  results.append(row);sampled[name]=x[np.unique(np.linspace(0,len(x)-1,min(1000,len(x))).astype(int))].tolist();print(json.dumps(row),flush=True)
o={'status':'NOMINAL_REF3312_MODEL_ONLY_NOT_FULL_CHARGER_OR_PVT_ACCEPTANCE','input_sha256':sha,'model_sha256':hashlib.sha256(model.read_bytes()).hexdigest(),'vendor_model_date':'04MAR2011 version1.0; predates current2026 datasheet','unmodified_vendor_model':True,'decks':decks,'cases':results,'no_BQ25798_converter_or_ADC_model':True,'board_installed':False,'hardware_accepted':False,'order_ready':False,'goal_status':'ACTIVE'};(E/'spice-review.json').write_text(json.dumps(o,indent=2)+'\n');(E/'sampled-waveforms.json').write_text(json.dumps({'input_sha256':sha,'columns':['time_s','REGN_V','reference_V','ILIM_V','input_probe_A'],'traces':sampled},separators=(',',':'))+'\n')
