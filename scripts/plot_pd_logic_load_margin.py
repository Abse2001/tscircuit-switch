"""Standalone plots of sampled nominal vendor-model experiments."""
from pathlib import Path
import json
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
R=Path(__file__).resolve().parents[1];E=R/'evidence/usb-pd/logic-load-margin';j=json.loads((E/'sampled-waveforms.json').read_text());cases={c['name']:c for c in json.loads((E/'spice-review.json').read_text())['cases']}
fig,axs=plt.subplots(2,2,figsize=(12,7.5),layout='constrained')
def wave(name):return np.array(j['traces'][name])
a=wave('start_4p1V_1ms');ax=axs[0,0]
for col,label in [(3,'Logic supply'),(4,'PD gate (load hypothesis)'),(5,'eFuse EN (logic output)')]:ax.plot(a[:,0]*1000,a[:,col],label=label)
ax.set_title('4.1 V input: nominal startup and PD commands');ax.axhline(1.223,color='red',ls='--',lw=.8,label='EN rising bound used in DC screen')
a=wave('start_4p1V_100ms');ax=axs[0,1]
ax.plot(a[:,0]*1000,a[:,3],label='Logic supply');ax.plot(a[:,0]*1000,a[:,5],label='Modeled EN output')
ax.axhline(.8,color='gray',ls='--',lw=.8,label='Logic minimum operating supply');ax.set_title(f"Slow startup: EN peak {cases['start_4p1V_100ms']['max_EN_V']:.3f} V")
ax.text(2,1.03,'Partial-supply output remains unqualified',fontsize=8)
ax=axs[1,0]
for name,label in [('primary_open_20V','Primary opens at20 V'),('primary_open_22V_stressed','22 V, altered reference/R/C')]:
 a=wave(name);ax.plot(a[:,0]*1000,a[:,3],label=f"{label}: VCC peak {cases[name]['max_logic_VCC_V']:.3f} V")
ax.set_xlim(4.9,8.3);ax.set_title('Backup clamp with inverter model installed')
a=wave('start_20V_1us');ax=axs[1,1];ax.plot(a[:,0]*1000,-a[:,6]*1e6,label='Modeled logic supply current')
ax.axhline(500,color='gray',ls='--',lw=.8,label='New conditional steady allowance')
ax.set_title(f"Logic load: full-resolution peak {cases['start_20V_1us']['max_logic_model_supply_A']*1e6:.0f} µA")
ax.set_ylabel('Supply current (µA)')
for ax in axs.flat:
 ax.set_xlabel('Time (ms)');ax.grid(alpha=.2);ax.legend(fontsize=7,loc='best')
 if ax is not axs[1,1]:ax.set_ylabel('Voltage (V)')
fig.suptitle('Five-branch bias fixture — nominal TI reference and inverter models',fontsize=14)
fig.supxlabel('≤2000 plotted samples/case; peaks use full data. No complete PD/eFuse models, PVT, hardware stability or partial-power acceptance.',fontsize=9)
fig.savefig(E/'logic-waveforms.png',dpi=170);fig.savefig(E/'logic-waveforms.svg');p=E/'logic-waveforms.svg';p.write_text('\n'.join(s.rstrip()for s in p.read_text().splitlines())+'\n')
