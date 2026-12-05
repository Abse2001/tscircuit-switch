"""Export illustrative criteria and fault/load sensitivities; no electrical acceptance."""
import os,json
from pathlib import Path
os.environ.setdefault('MPLCONFIGDIR','/tmp/switch-matplotlib');os.environ.setdefault('XDG_CACHE_HOME','/tmp/switch-font-cache')
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
R=Path(__file__).resolve().parents[1];e=R/'evidence/power/fault-separated-boost';j=json.load(open(e/'separated-limits.json'))
fig,axs=plt.subplots(1,3,figsize=(16,5.8));a,b,c=axs
normal=next(x for x in j['normal_operation_cases']if x['assumed_load_A']==3 and x['assumed_total_series_path_ohm']==.015)
a.axvspan(4.75,5.25,color='#d8ead3',alpha=.8,label='Normal operation requirement')
a.plot([normal['minimum_V_with_allocated_ripple_and_droop'],normal['maximum_V_with_allocated_ripple_and_overshoot']],[0,0],lw=9,color='#246a9b',label='Conditional3A/15mΩ screen')
a.plot([5.5*.993,5.5*1.007],[1,1],lw=9,color='#d9822b',label='Hypothetical5.5V±0.7% trip')
a.axvline(5.8,color='#a65e14',ls='--',label='Hypothetical fault goal')
a.axvline(6,color='#a52a2a',ls=':',label='Known6V stress reference')
a.set(xlim=(4.6,6.1),ylim=(-.6,1.6),yticks=[0,1],yticklabels=['Normal screen','Fault-trip example'],xlabel='Voltage(V)',title='Operating and fault criteria are distinct')
a.legend(loc='lower left',fontsize=7)
t=np.linspace(0,35,400)
for current in [1,3,7,15]:b.plot(t,5.5*1.007+current*t*1e-6/100e-6,label=f'Net fault current{current}A')
b.axhline(5.8,color='#a65e14',ls='--');b.axhline(6,color='#a52a2a',ls=':');b.axvline(30,color='#555',ls='--',label='TPS3703delay benchmark*')
b.set(xlabel='Assumed total isolation delay(µs)',ylabel='Idealized peak voltage(V)',ylim=(5.3,7.5),title='100µF assumed; ESR/ESL/energy excluded');b.legend(fontsize=7)
aux=np.array([.25,.5,1,2]);c.bar(np.arange(4),3+aux,color='#557fa3');c.axhline(3,color='#a52a2a',ls='--',label='Old3A design hypothesis')
c.set(xticks=np.arange(4),xticklabels=['+0.25A','+0.5A','+1A','+2A'],ylabel='Total5V-current allocation(A)',xlabel='Assumed auxiliary current above module3A',title='Module allocation is not the whole board');c.legend(fontsize=7)
for ax in axs:ax.grid(alpha=.15)
fig.suptitle('Retuned boost: conditional requirements review, no protection or carrier integration',fontsize=13)
fig.text(.5,.02,'*30µs is specified at5% overdrive; it is not a guaranteed bound for an arbitrary ramp. Loads, capacitance, delays and fault goals are hypotheses. Absolute ratings are not operating targets.',ha='center',fontsize=8)
fig.tight_layout(rect=(0,.12,1,.93));fig.savefig(R/'dist/fault-separated-boost/separated-criteria.png',dpi=170);plt.close(fig)
