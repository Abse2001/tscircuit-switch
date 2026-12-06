"""Actual native routing and its unqualified adjacent ground reference."""
from pathlib import Path
import os,json,sys
os.environ.setdefault('MPLCONFIGDIR','/tmp/switch-matplotlib');os.environ.setdefault('XDG_CACHE_HOME','/tmp/switch-font-cache')
import matplotlib;matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.path import Path as MP
from matplotlib.patches import PathPatch,Circle
from shapely.geometry import Polygon,LineString,box
from shapely.geometry.polygon import orient
from local_routing_context import pad_shape
R=Path(__file__).resolve().parents[1];D=R/(sys.argv[1]if len(sys.argv)>1 else'dist/audio-ground-corridors-six-repaired');j=json.loads((D/'circuit.json').read_text());ns={x['source_net_id']:x['name']for x in j if x['type']=='source_net'};vp=box(-7,-11,32,26)
reworked=set(json.loads((R/'evidence/controller/audio-reference-crossings/paths.json').read_text())['removed_tracks'])|{'upstream_ref_CTRL_feed_'+str(i)for i in range(3)}
if D.name=='audio-reference-margin':reworked={p['replaces_track']for p in json.loads((R/'evidence/controller/audio-reference-margin/barrel-relocation-plan.json').read_text())['paths']}
return_sites=json.loads((R/'evidence/controller/audio-transition-returns/plan.json').read_text())['ground_vias']if D.name=='audio-transition-returns'else[]
def color(t):return'#1565c0'if t.startswith('upstream_pair_USB_PORT3_N')else'#bf2860'if t.startswith('upstream_pair_USB_PORT3_P')else'#d68a00'if t in reworked else'#b9b9b9'
def fill(ax,g,c,z):
 if not g.intersects(vp):return
 g=g.intersection(vp)
 if g.is_empty:return
 if g.geom_type!='Polygon':
  if hasattr(g,'geoms'):
   for p in g.geoms:fill(ax,p,c,z)
  return
 g=orient(g,1);vertices=[];codes=[]
 for ring in [g.exterior,*g.interiors]:
  q=list(ring.coords);vertices+=q;codes+=[MP.MOVETO]+[MP.LINETO]*(len(q)-2)+[MP.CLOSEPOLY]
 ax.add_patch(PathPatch(MP(vertices,codes),facecolor=c,edgecolor='none',zorder=z))
fig,axs=plt.subplots(2,2,figsize=(16,16),layout='constrained')
for ax,layer in zip(axs.flat,['top','inner1','inner2','bottom']):
 for x in j:
  typ=x['type']
  if typ=='pcb_copper_pour'and x['layer']==layer:
   b=x['brep_shape'];fill(ax,Polygon([(q['x'],q['y'])for q in b['outer_ring']['vertices']], [[(q['x'],q['y'])for q in h['vertices']]for h in b.get('inner_rings',[])]),'#dcecd9'if ns.get(x.get('source_net_id'))=='GND'else'#ffe2be',0)
  elif typ in ['pcb_smtpad','pcb_plated_hole']and layer in x.get('layers',[x.get('layer')]):fill(ax,pad_shape(x),'#aaa',1)
  elif typ=='pcb_trace':
   tid=x['pcb_trace_id'];new=tid.startswith('upstream_pair_')
   for a,b in zip(x['route'],x['route'][1:]):
    if a['route_type']!=b['route_type']or a['route_type']!='wire'or a['layer']!=b['layer']or(a['x'],a['y'])==(b['x'],b['y']):continue
    line=LineString([(a['x'],a['y']),(b['x'],b['y'])])
    if a['layer']==layer:fill(ax,line.buffer(max(a['width'],b['width'])/2),color(tid),5 if new else 3 if tid in reworked else 2)
    elif new and((a['layer']=='top'and layer=='inner1')or(a['layer']=='bottom'and layer=='inner2'))and line.intersects(vp):ax.plot(*line.xy,'--',linewidth=.8,color=color(tid),zorder=7)
  elif typ=='pcb_via'and vp.covers(__import__('shapely').geometry.Point(x['x'],x['y'])):
   tid=x.get('pcb_trace_id','');via_color='#00845e'if any(abs(x['x']-v['x'])<1e-7 and abs(x['y']-v['y'])<1e-7 for v in return_sites)else color(tid);ax.add_patch(Circle((x['x'],x['y']),x['outer_diameter']/2,color=via_color,zorder=8));ax.add_patch(Circle((x['x'],x['y']),x['hole_diameter']/2,color='white',zorder=9))
 if layer=='top':
  for label,xy in [('U10 USB pins',(-4.4,19)),('R700/R701',(27.8,-4.6)),('R702',(24,-.5))]:ax.annotate(label,xy,xytext=(xy[0]-3,xy[1]+2),fontsize=9,arrowprops={'arrowstyle':'-','color':'black'},bbox={'facecolor':'white','alpha':.85,'edgecolor':'none'},zorder=15)
 ax.set(xlim=(-7,32),ylim=(-11,26),title=layer,xlabel='x (mm)',ylabel='y (mm)');ax.set_aspect('equal');ax.grid(alpha=.15)
fig.suptitle('Native hub-to-codec USB routing — ground reference remains unqualified',fontsize=17)
fig.supxlabel('Blue/pink: new USB N/P and D+ pullup. Orange: selected reworked tracks and supply feeds. Green pour: GND; dark green vias: new returns; pale orange: power. Dashed: adjacent signal projection.',fontsize=10)
fig.savefig(D/'upstream-usb-layers.png',dpi=140);fig.savefig(D/'upstream-usb-layers.svg');p=D/'upstream-usb-layers.svg';p.write_text('\n'.join(s.rstrip()for s in p.read_text().splitlines())+'\n');plt.close(fig)
