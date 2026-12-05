"""Saved native hub region against a geometric candidate, not applied copper."""
import os,json
from pathlib import Path
os.environ.setdefault('MPLCONFIGDIR','/tmp/switch-matplotlib');os.environ.setdefault('XDG_CACHE_HOME','/tmp/switch-font-cache')
import matplotlib;matplotlib.use('Agg')
import matplotlib.pyplot as plt
from shapely.geometry import box
from local_routing_context import Context
R=Path(__file__).resolve().parents[1];D=R/'evidence/controller/audio-upstream'
c=Context(R/'dist/audio-usb-pair/circuit.json','6087fb2334b9a8676f9646f2f052072fcf49bba213ceffc22bcb38a9f0edbd8b');original=list(c.objects)
p=json.loads((D/'supply-rework-probe.json').read_text())['candidate'];assert p
c.objects=[o for o in original if not o['id'].startswith('hub_3v3_18:')];c.emit(p['route'],'HUB_3V3','candidate-supply')
for q in p['reserved_USB_breakouts']:c.emit(q['route'],q['net'],'candidate-USB')
fig,axs=plt.subplots(2,2,figsize=(12,17),layout='constrained');vp=box(-6,12,3.5,26.8)
for col,obs in enumerate([original,c.objects]):
 for row,l in enumerate(['top','bottom']):
  ax=axs[row,col]
  for o in obs:
   if l not in o['layers']or not o['g'].intersects(vp):continue
   special=o['id'].startswith(('hub_3v3_18:', 'candidate-supply'))
   color='#d98c00'if special else'#1464b4'if o['net']=='USB_PORT3_N'else'#be2331'if o['net']=='USB_PORT3_P'else'#bcbcbc'
   def fill(g):
    if g.geom_type=='Polygon':ax.fill(*g.exterior.xy,color=color,alpha=.9,zorder=4 if special or o['id'].startswith('candidate-USB')else 1)
    elif hasattr(g,'geoms'):
     for q in g.geoms:fill(q)
   fill(o['g'].intersection(vp))
  for pin in [6,7]:
   q=c.ports['U10',pin]
   if l=='top':ax.text(*q[:2],f'U10.{pin}',fontsize=8,bbox={'facecolor':'white','edgecolor':'none','alpha':.85},zorder=10)
  ax.set(xlim=(-6,3.5),ylim=(12,26.8),title=('Saved native board'if col==0 else'Unapplied geometric candidate')+' — '+l,xlabel='x (mm)',ylabel='y (mm)');ax.set_aspect('equal');ax.grid(alpha=.2)
fig.suptitle('Hub USB breakout and single supply-trace rework feasibility',fontsize=15)
fig.supxlabel('Orange: HUB 3V3 track. Blue/red: USB N/P. Gray: immutable prior copper. Candidate has no native pour/DRC/impedance acceptance.',fontsize=10)
fig.savefig(D/'hub-breakout-candidate.png',dpi=130);fig.savefig(D/'hub-breakout-candidate.svg')
p=D/'hub-breakout-candidate.svg';p.write_text('\n'.join(s.rstrip()for s in p.read_text().splitlines())+'\n');plt.close(fig)
