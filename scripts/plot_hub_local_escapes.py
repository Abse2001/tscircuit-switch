"""Plot checked local candidates only; not a complete or accepted PCB."""
import os,json,sys,contextlib,io
from pathlib import Path
os.environ.setdefault('MPLCONFIGDIR','/tmp/switch-matplotlib');os.environ.setdefault('XDG_CACHE_HOME','/tmp/switch-font-cache')
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon as Patch,Circle
with contextlib.redirect_stdout(io.StringIO()):import analyze_ground_islands as a
from shapely.geometry import LineString
r=a.r;p=json.load(open(r/'evidence/power/hub-control-escape/catalog-narrow-escapes.json'));assert p['winner']
ns=a.ns;st={x['source_trace_id']:x for x in a.j if x['type']=='source_trace'};removed=set(p['removed_parent_tracks'])
fig,ax=plt.subplots(figsize=(9,9));fig.subplots_adjust(bottom=.12,top=.92,left=.10,right=.96)
def fill(g,color,z=1):
 if g.is_empty:return
 if hasattr(g,'geoms'):
  for part in g.geoms:fill(part,color,z)
 elif hasattr(g,'exterior'):ax.add_patch(Patch(list(g.exterior.coords),facecolor=color,edgecolor='none',zorder=z))
for x in a.j:
 if x['type']=='pcb_smtpad'and x['layer']=='top':fill(a.pad_shape(x),'#c0c0c0',2)
 elif x['type']=='pcb_trace':
  for u,v in zip(x['route'],x['route'][1:]):
   if u['route_type']==v['route_type']=='wire'and u['layer']==v['layer']=='top':fill(LineString([(u['x'],u['y']),(v['x'],v['y'])]).buffer(max(u['width'],v['width'])/2),'#f5b1b1'if x['pcb_trace_id']in removed else'#c8c8c8',1)
 elif x['type']=='pcb_via':ax.add_patch(Circle((x['x'],x['y']),x['outer_diameter']/2,fc='#ccc',ec='none',zorder=2))
for i,x in enumerate(p['winner']['escapes']):
 color=plt.cm.tab10(i);route=x['route']
 for u,v in zip(route,route[1:]):
  if u['route_type']==v['route_type']=='wire'and u['layer']==v['layer']=='top':fill(LineString([(u['x'],u['y']),(v['x'],v['y'])]).buffer(max(u['width'],v['width'])/2),color,4)
 v=next(v for v in route if v['route_type']=='via');ax.add_patch(Circle((v['x'],v['y']),.225,fc=color,ec='none',zorder=5));ax.add_patch(Circle((v['x'],v['y']),.15,fc='white',ec='none',zorder=6));ax.plot([],[],color=color,label={36:'36: Port7 enable',37:'37: Port7 fault',38:'38: Port6 fault',39:'39: Port6 enable',40:'40: Strap40',45:'45: Strap45'}[x['pin']])
 q=route[0];ax.text(q['x']-.7,q['y'],str(x['pin']),fontsize=8,ha='right',va='center')
ax.set(xlim=(2.8,10),ylim=(13.5,22),xlabel='x / mm',ylabel='y / mm',title='Joint local escape candidates — full routes and native PCB not accepted');ax.set_aspect('equal');ax.grid(alpha=.15);ax.legend(loc='upper right',fontsize=8);fig.text(.02,.02,'Gray: existing copper/pads. Pale red: two proposed strap replacements. Colored: 0.10 mm candidates; 0.45/0.30 mm vias.',fontsize=8)
d=r/'dist/hub-control-escape-study';d.mkdir(exist_ok=True);fig.savefig(d/'local-escapes.png',dpi=180);plt.close(fig)
