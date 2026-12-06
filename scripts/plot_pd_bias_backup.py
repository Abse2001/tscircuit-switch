"""Export the sampled nominal reference experiment; peaks use full-resolution data."""
from pathlib import Path
import json
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
R=Path(__file__).resolve().parents[1];E=R/'evidence/usb-pd/bias-backup'
j=json.loads((E/'sampled-waveforms.json').read_text());report=json.loads((E/'spice-review.json').read_text());metrics={c['name']:c for c in report['cases']}
fig,axs=plt.subplots(2,2,figsize=(12,7),layout='constrained')
groups=[('Primary reference opened at 5 ms',['primary_open_20V','primary_open_without_backup']),('Contained fault: nominal and stressed',['primary_open_20V','primary_open_22V_stressed']),('Fast input ramp: filter comparison',['start_20V_1us','diagnostic_no_filter_resistor']),('Low input, slow ramp',['start_4p1V_100ms'])]
labels={'primary_open_20V':'Backup installed','primary_open_without_backup':'Negative control: backup omitted','primary_open_22V_stressed':'22 V, altered reference/R/C','start_20V_1us':'100 Ω filter (current study)','diagnostic_no_filter_resistor':'Filter bypassed (diagnostic only)','start_4p1V_100ms':'4.1 V / 100 ms ramp'}
for ax,(title,names) in zip(axs.flat,groups):
 for name in names:
  a=np.array(j['traces'][name]);ax.plot(a[:,0]*1000,a[:,3],label=f"{labels[name]}\npeak {metrics[name]['max_logic_VCC_V']:.4f} V",linewidth=1.3)
 ax.set(title=title,xlabel='Time (ms)',ylabel='Logic supply (V)');ax.grid(alpha=.25);ax.legend(fontsize=8,loc='best')
axs[0,0].axhline(3.6,color='red',ls='--',lw=.8,label='Logic operating ceiling')
axs[0,0].text(7,4.4,'3.6 V operating ceiling',color='red',fontsize=8)
axs[0,1].set_xlim(4.9,8.3);axs[1,0].set_xlim(0,.5)
fig.suptitle('Backup bias clamp — nominal vendor-reference SPICE experiments',fontsize=14)
fig.supxlabel('Plots sampled to ≤2000 points/case; peaks measured before sampling. Behavioral PD/logic loads; no full power-path or hardware acceptance.',fontsize=9)
fig.savefig(E/'reference-waveforms.png',dpi=170);fig.savefig(E/'reference-waveforms.svg')

p=E/"reference-waveforms.svg"
p.write_text("\n".join(line.rstrip() for line in p.read_text().splitlines())+"\n")
