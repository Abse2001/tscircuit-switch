"""Plot conditional energy arithmetic; not battery selection or runtime proof."""
from pathlib import Path
import json
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np

R = Path(__file__).resolve().parents[1]
D = R/'evidence/power/system-budget'
data = json.loads((D/'budget.json').read_text())
p = np.linspace(2, 16, 400)
fig, ax = plt.subplots(figsize=(9, 5.5), layout='constrained')
for eta in [.8, .9, .95]:
    ax.plot(p, 37*eta/p, label=f'Assumed energy efficiency {eta:.0%}')
for h in [6, 8]:
    ax.axhline(h, color='gray', linestyle=':', linewidth=1)
    ax.text(15.8, h+.15, f'{h} h target', ha='right', color='dimgray')
ax.axvline(7, color='black', linestyle='--', linewidth=1)
ax.scatter([7], [37*.9/7], color='black', zorder=4)
ax.annotate('CM4 typical operating example alone\n7 W; no peripherals or display',
            xy=(7, 37*.9/7), xytext=(8.2, 10.4),
            arrowprops={'arrowstyle':'->'}, fontsize=9)
ax.set(xlabel='Assumed average output power (W)', ylabel='Conditional runtime (hours)',
       title='10 Ah × 3.7 V = 37 Wh nominal: energy sensitivity',
       xlim=(2,16), ylim=(0,19))
ax.grid(alpha=.2)
ax.legend(loc='upper right', fontsize=8)
fig.supxlabel('Illustrative assumptions only: no selected pack, measured load, aging, cutoff or thermal acceptance.', fontsize=9)
fig.savefig(D/'energy-sensitivity.png', dpi=170)
fig.savefig(D/'energy-sensitivity.svg')
svg = D/'energy-sensitivity.svg'
svg.write_text('\n'.join(line.rstrip() for line in svg.read_text().splitlines())+'\n')
print('Wrote energy-sensitivity.png and .svg')
