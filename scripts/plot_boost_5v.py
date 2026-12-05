"""Plot analytical hypotheses and voltage/current budgets, not measured performance."""
import os,json,math
from pathlib import Path
os.environ.setdefault('MPLCONFIGDIR','/tmp/switch-matplotlib');os.environ.setdefault('XDG_CACHE_HOME','/tmp/switch-font-cache')
import numpy as np,matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
R=Path(__file__).resolve().parents[1];j=json.load(open(R/'evidence/power/boost-5v/electrical-screen.json'));c=j['loop_screen']['worst_phase_case'];f=np.logspace(1,6,4000);s=2j*np.pi*f;vo=j['nominal_output_V'];D=1-c['Vin_V']/vo;ro=vo/c['output_A'];co=c['Cout_effective_F'];rc=j['loop_screen']['RC_ohm']*c['Rc_factor'];cc=j['loop_screen']['Cc_F']*c['Cc_factor'];wp=2/(ro*co);wr=ro*(1-D)**2/c['L_effective_H'];Z=(1+s*rc*cc)/(s*cc);G=c['assumed_Kcomp_A_per_V']*ro*(1-D)/2*(1+s*c['ESR_ohm']*co)*(1-s/wr)/(1+s/wp)*c['assumed_gm_S']*Z*.6/vo
fig,axs=plt.subplots(2,2,figsize=(12,8.8));ax=axs[0,0];ax.semilogx(f,20*np.log10(abs(G)),color='#256e91');ax.axhline(0,color='#777',lw=.7);ax.axvline(c['crossover_Hz'],color='#d88b23',ls='--',lw=.8);ax.set(title='Worst phase-margin case: assumed CCM loop',ylabel='Gain (dB)',xlim=(10,1e6));ax.grid(alpha=.2)
ax=axs[1,0];ax.semilogx(f,np.unwrap(np.angle(G))*180/np.pi,color='#256e91');ax.axhline(-135,color='#777',lw=.7,ls='--');ax.set(xlabel='Frequency (Hz)',ylabel='Phase (degrees)',xlim=(10,1e6));ax.grid(alpha=.2)
for ax in axs[:,0]:ax.axvspan(44000,1e6,color='#777',alpha=.08)
axs[1,0].text(.03,.08,f"512 assumed corners; minimum PM {j['loop_screen']['minimum_phase_margin_deg']:.1f}°\nGain margin, PFM/SOO and switching parasitics unqualified",transform=axs[1,0].transAxes,fontsize=8)
ax=axs[0,1];vmin=j['feedback_screen']['output_low_V'];vmax=j['feedback_screen']['output_high_V'];rrs=[.0,.02,.03,.045,.05]
for y,r in enumerate(rrs):
 lo=vmin-3*r-.025-.05;hi=vmax+.025+.025;col='#a94236' if lo<4.75 else '#438a57';ax.plot([lo,hi],[y,y],lw=3,color=col);ax.plot([lo,hi],[y,y],'o',ms=4,color=col)
ax.axvline(4.75,color='#777',ls='--');ax.axvline(5.25,color='#777',ls='--');ax.set_yticks(range(len(rrs)),[f'{r*1000:.0f} mΩ' for r in rrs]);ax.set(title='Conditional 3 A module-voltage envelope',xlabel='Voltage (V)',ylabel='Total path resistance',xlim=(4.6,5.3));ax.grid(alpha=.2);ax.text(.02,.05,'Ripple ±25mV, droop50mV, overshoot25mV assumed',transform=ax.transAxes,fontsize=8)
ax=axs[1,1];points=[next(p for p in j['current_screen'] if p['Vin_V']==3 and p['output_A']==i and p['assumed_efficiency']==.85) for i in [1,3,4]];x=np.arange(3);ax.bar(x,[p['input_average_A'] for p in points],color=['#256e91','#256e91','#aaa'],label='Input average');ax.plot(x,[p['inductor_peak_A'] for p in points],'o-',color='#d88b23',label='Inductor peak');ax.axhline(2,color='#a94236',ls='--',lw=.9,label='Screened5035 cable rating');ax.set_xticks(x,['1A','3A design hypothesis','4A stress only']);ax.set(title='Input burden at 3 V and assumed 85% efficiency',ylabel='Current (A)',xlabel='Assumed 5 V output load');ax.grid(axis='y',alpha=.2);ax.legend(fontsize=7,loc='upper left')
fig.suptitle('Isolated 5 V boost study — analytical screens only',fontsize=14);fig.tight_layout(rect=(0,.05,1,.96),h_pad=2);fig.text(.5,.015,'No carrier integration, approved pack, true output disconnect, validated transient response or hardware acceptance.',ha='center',fontsize=8);fig.savefig(R/'dist/boost-5v/electrical-screens.png',dpi=180);plt.close(fig)
