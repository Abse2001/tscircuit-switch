"""Actual generated contact copper; layer overlay explicitly shown, not SI/thermal proof."""
from pathlib import Path
import json,os
os.environ.setdefault('MPLCONFIGDIR','/tmp/switch-mpl-config');os.environ.setdefault('XDG_CACHE_HOME','/tmp/switch-xdg-cache')
import matplotlib;matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon as PatchPolygon,Circle
from matplotlib.lines import Line2D
from shapely.geometry import LineString
R=Path(__file__).resolve().parents[1];d=R/'dist/hub-local-power';j=json.load(open(d/'circuit.json'));plan={'clusters':[{'net':'USB_PORT2_VBUS','paths':json.load(open(R/'evidence/power/usb-port2/paths.json'))['paths']},{'net':'HUB_BUCK_SW','paths':json.load(open(R/'evidence/power/usb-port2/hub-switch-path.json'))['paths']}]+[c for c in json.load(open(R/'evidence/power/hub-local-power/local-paths.json'))['clusters']if c['net']!='GND']};[c.update(pending=[])for c in plan['clusters']];ns={x['source_net_id']:x['name'] for x in j if x['type']=='source_net'};st={x['source_trace_id']:x for x in j if x['type']=='source_trace'};cs={x['source_component_id']:x['name'] for x in j if x['type']=='source_component'};sp={x['source_port_id']:(cs.get(x['source_component_id']),x.get('pin_number')) for x in j if x['type']=='source_port'};pp={sp[x['source_port_id']]:(x['x'],x['y']) for x in j if x['type']=='pcb_port'}
def net(t):
 sid=t.get('source_trace_id');return ns.get(sid) or next(iter([ns[n] for n in st.get(sid,{}).get('connected_source_net_ids',[])]),None)
fig,axs=plt.subplots(2,2,figsize=(13,9),layout='constrained')
for ax,c in zip(axs.flat,[x for x in plan['clusters'] if x['paths'] and not x['pending']]):
 pts=[(p['x'],p['y']) for path in c['paths'] for p in path['route']];xmin=min(p[0] for p in pts)-1.2;xmax=max(p[0] for p in pts)+1.2;ymin=min(p[1] for p in pts)-1.2;ymax=max(p[1] for p in pts)+1.2
 for t in j:
  if t['type']!='pcb_trace':continue
  chosen=net(t)==c['net']
  for a,b in zip(t['route'],t['route'][1:]):
   if a['route_type']!=b['route_type'] or a['route_type']!='wire' or a['layer']!=b['layer'] or a['layer'] not in ['top','bottom']:continue
   if not (min(a['x'],b['x'])<=xmax and max(a['x'],b['x'])>=xmin and min(a['y'],b['y'])<=ymax and max(a['y'],b['y'])>=ymin):continue
   g=LineString([(a['x'],a['y']),(b['x'],b['y'])]).buffer(max(a['width'],b['width'])/2)
   if g.is_empty:continue
   ax.add_patch(PatchPolygon(list(g.exterior.coords),facecolor=('#2171b5' if a['layer']=='top' else '#e68835') if chosen else '#d5d5d5',edgecolor='none',zorder=3 if chosen else 1,alpha=.8))
 for t in j:
  if t['type']=='pcb_trace' and net(t)==c['net']:
   for v in t['route']:
    if v['route_type']=='via':ax.add_patch(Circle((v['x'],v['y']),.225,facecolor='#555',zorder=4));ax.add_patch(Circle((v['x'],v['y']),.15,facecolor='white',zorder=5))
 terminals={tuple(p[k]) for p in c['paths'] for k in ['source','destination']}
 for ref,pin in terminals:
  x,y=pp[(ref,pin)];ax.plot(x,y,'o',color='#111',ms=2,zorder=6);ax.annotate(f'{ref}.{pin}',(x,y),xytext=(2,5),textcoords='offset points',fontsize=6,zorder=7)
 ax.set(xlim=(xmin,xmax),ylim=(ymin,ymax),aspect='equal',title=c['net'],xlabel='x (mm)',ylabel='y (mm)');ax.grid(alpha=.15)
fig.suptitle('Hub support routing — actual native copper, top and bottom overlaid',fontsize=13);fig.legend(handles=[Line2D([0],[0],color='#2171b5',lw=4,label='Top'),Line2D([0],[0],color='#e68835',lw=4,label='Bottom'),Line2D([0],[0],color='#d5d5d5',lw=4,label='Existing other nets')],loc='outside lower center',ncol=3);fig.savefig(d/'power-overview.png',dpi=180)
