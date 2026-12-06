"""Four-layer actual native copper plot; standalone engineering artifact."""
from pathlib import Path
import sys,json
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.path import Path as MPath
from matplotlib.patches import PathPatch,Circle
from shapely.geometry import Polygon,box
from shapely.geometry.polygon import orient
from local_routing_context import Context
R=Path(__file__).resolve().parents[1];D=R/'dist/hub-upstream-pair';E=R/'evidence/controller/hub-upstream-pair';raw=json.loads((D/'native-build.json').read_text());c=Context(D/'circuit.json',raw['input_sha256']);ns={n['source_net_id']:n['name']for n in c.j if n['type']=='source_net'}
fig,axs=plt.subplots(1,4,figsize=(14,4.6),layout='constrained');extent=box(-22,6,4,28)
def draw(ax,g,color,alpha=1):
 if g.is_empty:return
 if g.geom_type=='MultiPolygon':
  for q in g.geoms:draw(ax,q,color,alpha)
  return
 if g.geom_type!='Polygon':return
 g=orient(g,sign=1);paths=[]
 for ring in [g.exterior,*g.interiors]:
  xy=list(ring.coords);paths.append(MPath(xy,[MPath.MOVETO]+[MPath.LINETO]*(len(xy)-2)+[MPath.CLOSEPOLY]))
 ax.add_patch(PathPatch(MPath.make_compound_path(*paths),facecolor=color,edgecolor='none',alpha=alpha))
for layer,ax in zip(['top','inner1','inner2','bottom'],axs):
 for p in c.j:
  if p['type']!='pcb_copper_pour'or p['layer']!=layer:continue
  s=p['brep_shape'];g=Polygon([(v['x'],v['y'])for v in s['outer_ring']['vertices']], [[(v['x'],v['y'])for v in h['vertices']]for h in s.get('inner_rings',[])]).intersection(extent)
  net=ns.get(p.get('source_net_id'));draw(ax,g,'#70af70'if net=='GND'else'#f7b45e',.55)
 for o in c.objects:
  if layer not in o['layers']or not o['g'].intersects(extent)or'reservation'in o['id']:continue
  color={'HUB_UPSTREAM_N':'#d62728','HUB_UPSTREAM_P':'#1676cc','HUB_XTAL1':'#7b29a7','HUB_XTAL2':'#7b29a7'}.get(o['net'],'#727272')
  draw(ax,o['g'].intersection(extent),color,.95 if o['net']in ['HUB_UPSTREAM_N','HUB_UPSTREAM_P']else .6)
 for v in c.j:
  if v['type']=='pcb_via'and extent.contains(__import__('shapely').geometry.Point(v['x'],v['y'])):ax.add_patch(Circle((v['x'],v['y']),v['hole_diameter']/2,color='white'))
 ax.set(xlim=(-22,4),ylim=(6,28),title=layer,xlabel='X (mm)',aspect='equal');ax.grid(alpha=.13)
axs[0].set_ylabel('Y (mm)')
fig.suptitle(f"Hub upstream pair — {raw['tracks']} tracks / {raw['vias']} vias / {raw['port_findings']} unresolved findings",fontsize=14)
fig.supxlabel('Red N / blue P; purple hub clock; green GND / orange other pours. Actual polygons and drills; no impedance, SI or hardware acceptance.',fontsize=9)
fig.savefig(E/'native-four-layers.png',dpi=190);fig.savefig(E/'native-four-layers.svg');p=E/'native-four-layers.svg';p.write_text('\n'.join(line.rstrip()for line in p.read_text().splitlines())+'\n')
