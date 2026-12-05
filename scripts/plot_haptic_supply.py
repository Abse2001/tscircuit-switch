"""Plot actual native core copper and ground fills for review, not power certification."""
import os,json,sys
from pathlib import Path
os.environ.setdefault('MPLCONFIGDIR','/tmp/switch-matplotlib');os.environ.setdefault('XDG_CACHE_HOME','/tmp/switch-font-cache')
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon as PatchPolygon,Circle,PathPatch
from matplotlib.path import Path as MplPath
from shapely.geometry import Polygon,LineString
from shapely.geometry.polygon import orient
R=Path(__file__).resolve().parents[1];d=R/(sys.argv[1] if len(sys.argv)>1 else 'dist/haptic-supply');j=json.load(open(d/'circuit.json'));ns={x['source_net_id']:x['name'] for x in j if x['type']=='source_net'};st={x['source_trace_id']:x for x in j if x['type']=='source_trace'};cs={x['source_component_id']:x['name'] for x in j if x['type']=='source_component'}
def net(t):
 s=t.get('source_trace_id');return ns.get(s) or next(iter([ns[n] for n in st.get(s,{}).get('connected_source_net_ids',[])]),None)
tn={t['pcb_trace_id']:net(t) for t in j if t['type']=='pcb_trace'}
def fill(ax,p,color,z):
 p=orient(p,1);vertices=[];codes=[]
 for ring in [p.exterior,*p.interiors]:
  r=list(ring.coords);vertices+=r;codes+=[MplPath.MOVETO]+[MplPath.LINETO]*(len(r)-2)+[MplPath.CLOSEPOLY]
 ax.add_patch(PathPatch(MplPath(vertices,codes),facecolor=color,edgecolor='none',zorder=z))
fig,axs=plt.subplots(2,2,figsize=(12,11),sharex=True,sharey=True)
axs=axs.flatten()
for ax,layer in zip(axs,['top','inner1','inner2','bottom']):
 for x in j:
  if x['type']=='pcb_copper_pour' and x['layer']==layer and ns.get(x.get('source_net_id')) in ['GND','CTRL_3V3']:
   b=x['brep_shape'];fill(ax,Polygon([(p['x'],p['y']) for p in b['outer_ring']['vertices']], [[(p['x'],p['y']) for p in h['vertices']] for h in b.get('inner_rings',[])]),'#e3f0e2' if ns[x['source_net_id']]=='GND' else '#ffe8d1',0)
  elif x['type']=='pcb_smtpad' and x['layer']==layer and x['shape']=='rect':ax.add_patch(PatchPolygon([(x['x']-x['width']/2,x['y']-x['height']/2),(x['x']+x['width']/2,x['y']-x['height']/2),(x['x']+x['width']/2,x['y']+x['height']/2),(x['x']-x['width']/2,x['y']+x['height']/2)],facecolor='#bfbfbf',edgecolor='#777',linewidth=.3,zorder=2))
 for x in j:
  if x['type']=='pcb_smtpad' and x['layer']==layer and x['shape']=='polygon':ax.add_patch(PatchPolygon([(p['x'],p['y']) for p in x['points']],facecolor='#bfbfbf',edgecolor='#777',linewidth=.3,zorder=2))
 for t in j:
  if t['type']!='pcb_trace':continue
  core=tn[t['pcb_trace_id']] in ['HAPTIC_3V3','GND']
  for a,b in zip(t['route'],t['route'][1:]):
   if a['route_type']==b['route_type']=='wire' and a['layer']==b['layer']==layer and (a['x'],a['y'])!=(b['x'],b['y']):fill(ax,LineString([(a['x'],a['y']),(b['x'],b['y'])]).buffer(max(a['width'],b['width'])/2),('#438e4c' if tn[t['pcb_trace_id']]=='GND' else '#bf8b15' if tn[t['pcb_trace_id']]=='CTRL_SYS_5V' else '#d55e00') if core else '#8b4bb3' if tn[t['pcb_trace_id']]=='CTRL_CORE_1V1' else '#2485b2' if tn[t['pcb_trace_id']]=='CTRL_BTN_CAPTURE_N' else '#c8c8c8',4 if core else 1)
 for v in j:
  if v['type']=='pcb_via':
   n=tn.get(v.get('pcb_trace_id'),ns.get(v.get('source_net_id')));color='#d55e00' if n=='CTRL_3V3' else '#438e4c' if n=='GND' else '#aaa';ax.add_patch(Circle((v['x'],v['y']),v['outer_diameter']/2,facecolor=color,edgecolor='none',zorder=5));ax.add_patch(Circle((v['x'],v['y']),v['hole_diameter']/2,facecolor='white',edgecolor='none',zorder=6))
 if layer in ['top','bottom']:
  for p in j:
   if p['type']=='pcb_component' and cs.get(p['source_component_id']) in ['U64','U65','U66','U67','U68','U69','C642'] and p['layer']==layer:
    ax.text(p['center']['x'],p['center']['y'],cs[p['source_component_id']],ha='center',fontsize=8,zorder=10,bbox={'facecolor':'white','edgecolor':'none','alpha':.85,'pad':.4})
 ax.set_xlim(11,40);ax.set_ylim(2,26);ax.set_aspect('equal');ax.set_title(layer);ax.set_xlabel('x (mm)');ax.grid(alpha=.12)
axs[0].set_xlabel('');axs[1].set_xlabel('');axs[0].set_ylabel('y (mm)');fig.suptitle('Haptic supply candidate — actual generated copper',fontsize=14);fig.text(.5,.03,'Dark orange: haptic tracks. Pale orange: existing controller plane. Green: ground. Load, startup and hardware unqualified.',ha='center',fontsize=8);fig.tight_layout(rect=(0,.15,1,.94),h_pad=3.5);fig.savefig(d/'haptic-supply-layers.png',dpi=180);plt.close(fig)
