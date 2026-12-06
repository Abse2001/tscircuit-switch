"""Nominal model waveforms, with rejected solver cases explicitly identified."""
from pathlib import Path
import json,hashlib
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
R=Path(__file__).resolve().parents[1];E=R/'evidence/power/charger-series-reference';j=json.loads((E/'sampled-waveforms.json').read_text());r=json.loads((E/'spice-review.json').read_text());assert j['input_sha256']==r['input_sha256'];meta={q['name']:q for q in r['cases']};fig,axes=plt.subplots(2,1,figsize=(11,8),sharex=True)
for name in ['nominal_5V','high_Cout_5V','slow_5p2V','branch_limited_1mA_5V','input_removed_5V']:
 x=np.asarray(j['traces'][name]);bad=meta[name]['status']=='MODEL_RUN_NOT_ACCEPTED_CONVERGENCE_FAILURE';label=name+(' (solver case rejected)'if bad else'');style='--'if bad else'-'
 axes[0].plot(x[:,0]*1000,x[:,1],style,label=label);axes[1].plot(x[:,0]*1000,x[:,3],style,label=label)
axes[0].set_ylabel('Reference input boundary (V)');axes[0].legend(fontsize=8,loc='upper right');axes[1].axhspan(1,1.08,color='green',alpha=.12,label='Nominal control window');axes[1].axhline(1,color='grey',lw=.8);axes[1].axhline(1.08,color='grey',lw=.8);axes[1].set_ylabel('Modeled ILIM voltage (V)');axes[1].set_xlabel('Time (ms)')
for ax in axes:ax.grid(alpha=.2)
fig.suptitle('Isolated REF3312 study — no charger, REGN or full-startup acceptance',fontsize=14);fig.text(.5,.012,'Dashed solver cases are not accepted. Ideal-source current spikes are boundary artifacts; no real REGN current budget is proven.',ha='center',fontsize=9);fig.tight_layout(rect=(0,.04,1,.95));fig.savefig(E/'reference-waveforms.png',dpi=160);fig.savefig(E/'reference-waveforms.svg');p=E/'reference-waveforms.svg';p.write_text('\n'.join(s.rstrip()for s in p.read_text().splitlines())+'\n')
