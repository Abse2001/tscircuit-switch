"""Conditional DC protection-window feasibility; never accepts fault response/hardware."""
from pathlib import Path
import json,hashlib,os
os.environ.setdefault("MPLCONFIGDIR","/tmp/switch-mpl-config")
os.environ.setdefault("XDG_CACHE_HOME","/tmp/switch-xdg-cache")
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
R=Path(__file__).resolve().parents[1]
p=R/'evidence/power/boost-5v/electrical-screen.json';raw=p.read_bytes();s=json.loads(raw)
assert s['hardware_accepted'] is False
# Scale both upper-divider resistors together, preserving their modeled tolerance,
# TCR mix and bias contribution. This is an optimistic continuous-value search,
# not an available resistor BOM or requalification of altered compensation.
reflo,refhi=s['feedback_screen']['Vref_range_V'];lo=s['feedback_screen']['output_low_V'];hi=s['feedback_screen']['output_high_V'];nom=s['nominal_output_V']
blo=lo-reflo;bhi=hi-refhi;current=3.;ripple=.025;droop=.05;overshoot=.025;vfloor=4.75;vceil=5.25
normal_peak=hi+ripple+overshoot
# Comparator ±e: normal_peak < T*(1-e), T*(1+e)+fault_rise <= vceil.
def region(e,reserve,path):
 upper_nominal_trip=(vceil-reserve)/(1+e)
 maximum_normal_peak=upper_nominal_trip*(1-e)
 scale_max=(maximum_normal_peak-ripple-overshoot-refhi)/bhi
 scale_min=(vfloor+current*path+ripple+droop-reflo)/blo
 max_path=(reflo+blo*scale_max-ripple-droop-vfloor)/current
 return {'monitor_accuracy_fraction':e,'assumed_voltage_rise_during_fault_response_V':reserve,'path_resistance_ohm':path,'allowed_boost_nominal_min_V':.6+(nom-.6)*scale_min,'allowed_boost_nominal_max_V':.6+(nom-.6)*scale_max,'continuous_divider_solution_exists':scale_min<=scale_max,'maximum_path_resistance_ohm_under_optimistic_continuous_retuning':max_path,'nominal_OV_trip_max_V':upper_nominal_trip}
fixed_accuracy_max=(vceil-normal_peak)/(vceil+normal_peak)
cases=[region(e,reserve,path) for e in [.001,.005,.007,.01] for reserve in [0.,.01,.025] for path in [.005,.01,.015,.02]]
base=region(.007,0.,.015)
assert fixed_accuracy_max<.001 and not base['continuous_divider_solution_exists']
# Independent direct inequality check at every feasible region midpoint, including
# worst comparator threshold endpoints. Tight boundaries are not rounded to pass.
for c in cases:
 if c['continuous_divider_solution_exists']:
  trialnom=(c['allowed_boost_nominal_min_V']+c['allowed_boost_nominal_max_V'])/2
  scale=(trialnom-.6)/(nom-.6);l=reflo+blo*scale;h=refhi+bhi*scale
  earliest=c['nominal_OV_trip_max_V']*(1-c['monitor_accuracy_fraction'])
  assert l-current*c['path_resistance_ohm']-ripple-droop>=vfloor-1e-12
  assert h+ripple+overshoot<=earliest+1e-12
  assert c['nominal_OV_trip_max_V']*(1+c['monitor_accuracy_fraction'])+c['assumed_voltage_rise_during_fault_response_V']<=vceil+1e-12
out={'status':'CONDITIONAL_PROTECTION_WINDOW_SCREEN_ONLY','electrical_screen_sha256':hashlib.sha256(raw).hexdigest(),'boost_native_sha256':s['input_sha256'],'retained_boost_nominal_V':nom,'retained_normal_peak_under_allocations_V':normal_peak,'maximum_symmetric_OV_threshold_error_fraction_at_retained_nominal_with_zero_fault_rise':fixed_accuracy_max,'TPS25983_screen':{'source':'https://www.ti.com/lit/ds/symlink/tps25983.pdf','revision':'SLVSHH5C May2026','OVLO_rising_threshold_min_typ_max_V':[1.1,1.21,1.25],'maximum_normal_input_peak_for_guaranteed_trip_by5_25V_ideal_divider_V':5.25*1.1/1.25,'intrinsic_OVLO_sufficient_for5V_module_window':False,'IN_OUT_Ron_max_ohm':.0045,'Ron_table_test_conditions':'VIN12V,IOUT2A,TJ-40..125C; not an established complete path rating at5V/3A','external_blocking_FET_required_for_OFF_reverse_blocking':True,'continuous_reverse_current_ideal_diode_behavior_claimed':False,'external_FET_Ron_included':False,'PG_is_precision5V_window_monitor':False,'current_limit_table_note':'RILIM300ohm gives4.36..5.66A under stated test conditions; not a3A hard ceiling','part_installed':False},'TPS3703_screen':{'source':'https://www.ti.com/lit/ds/symlink/tps3703.pdf','threshold_accuracy_fraction':.007,'note':'Accuracy benchmark only; no orderable threshold option, external-divider error, input protection or propagation response accepted','part_installed':False},'retuning_assumptions':['Both upper-divider resistors scale continuously; no available resistor BOM selected','Native reference/resistor/TCR/bias engineering assumptions are inherited, not established guarantees','Same load3A,25mV ripple,50mV droop,25mV normal overshoot allocations','Monitor error is symmetric; external divider errors excluded optimistically','Fault-rise reserve0/10/25mV is hypothetical; actual slope, cutoff latency and energy unknown','Steady conduction assumes no series voltage drop at light load for highest voltage','No UV sequence, inrush, reset, shutdown discharge, SOA or loop requalification'], 'retuning_cases':cases,'example_0_7pct_monitor_15mohm_path':base,'carrier_modified':False,'protection_parts_installed':False,'hardware_accepted':False}
(R/'evidence/power/boost-5v/protection-window.json').write_text(json.dumps(out,indent=2)+'\n')
fig,ax=plt.subplots(figsize=(8,5),layout='constrained');e=np.linspace(0,.012,200)
for reserve in [0.,.01,.025]:
 ax.plot(100*e,[1000*region(float(x),reserve,0)['maximum_path_resistance_ohm_under_optimistic_continuous_retuning'] for x in e],label=f'{reserve*1000:.0f} mV assumed fault-rise reserve')
ax.axvline(.7,color='black',ls=':',label='±0.7% accuracy benchmark');ax.axhline(15,color='grey',ls='--',label='15 mΩ example total path');ax.axhline(0,color='black',lw=.7);ax.set(xlabel='Assumed symmetric OV threshold error (%)',ylabel='Maximum total path resistance (mΩ)',title='Conditional boost retuning / protection tradeoff\nOptimistic continuous-divider screen; no hardware qualification',ylim=(-10,35));ax.grid(alpha=.25);ax.legend(fontsize=8)
fig.savefig(R/'dist/boost-5v/protection-window.png',dpi=170)
print(json.dumps({k:out[k] for k in ['retained_normal_peak_under_allocations_V','maximum_symmetric_OV_threshold_error_fraction_at_retained_nominal_with_zero_fault_rise','example_0_7pct_monitor_15mohm_path']},indent=2))
