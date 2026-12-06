"""Native AON overview and physical-width top-layer endpoint details."""
from pathlib import Path
import sys,json,hashlib
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon as Patch,Circle
from shapely.geometry import Polygon,LineString,box,Point
from local_routing_context import pad_shape
R=Path(__file__).resolve().parents[1];D=R/'dist/aon-global-trunk';E=R/'evidence/power/aon-global-trunk';raw=(D/'circuit.json').read_bytes();sha=hashlib.sha256(raw).hexdigest();j=json.loads(raw);v=json.loads((D/'trunk-verification.json').read_text());assert v['input_sha256']==sha
ns={q['source_net_id']:q['name']for q in j if q['type']=='source_net'};st={q['source_trace_id']:q for q in j if q['type']=='source_trace'}
def net(t):return ns[t['source_trace_id']]if t['source_trace_id']in ns else next(ns[n]for n in st[t['source_trace_id']]['connected_source_net_ids'])
main=set(json.loads((D/'ground-islands.json').read_text())['groups'][0]['pour_ids']);fig=plt.figure(figsize=(16,9));gs=fig.add_gridspec(2,2,width_ratios=[2.3,1]);axes=[fig.add_subplot(gs[:,0]),fig.add_subplot(gs[0,1]),fig.add_subplot(gs[1,1])];limits=[(-119,119,-49,49),(-4,14,38,47),(-25,-13,-46,-37)]
for k,(ax,lim)in enumerate(zip(axes,limits)):
 clip=box(lim[0],lim[2],lim[1],lim[3]);bd=next(q for q in j if q['type']=='pcb_board');outline=[(q['x'],q['y'])for q in bd['outline']];ax.add_patch(Patch(outline,facecolor='#f5f5f2',edgecolor='black',linewidth=.8,zorder=0))
 if k:
  for p in j:
   if p['type']=='pcb_copper_pour'and p['layer']=='inner1'and p['pcb_copper_pour_id']in main:
    s=p['brep_shape'];g=Polygon([(q['x'],q['y'])for q in s['outer_ring']['vertices']], [[(q['x'],q['y'])for q in h['vertices']]for h in s.get('inner_rings',[])]).intersection(clip)
    for h in g.geoms if hasattr(g,'geoms')else[g]:
     if h.is_empty or h.geom_type!='Polygon':continue
     ax.add_patch(Patch(list(h.exterior.coords),facecolor='#c4dfbe',edgecolor='none',zorder=1))
     for hole in h.interiors:ax.add_patch(Patch(list(hole.coords),facecolor='white',edgecolor='none',zorder=1.1))
 for p in j:
  if p['type']=='pcb_hole':ax.add_patch(Circle((p['x'],p['y']),p['hole_diameter']/2,facecolor='white',edgecolor='#555555',linewidth=.5,zorder=4))
  if p['type']=='pcb_via'and(k or p.get('pcb_trace_id','').startswith('aon_global_ground_')):
   if clip.intersects(Point(p['x'],p['y']).buffer(p['outer_diameter']/2)):
    ax.add_patch(Circle((p['x'],p['y']),p['outer_diameter']/2,facecolor='#9b42b5'if p.get('pcb_trace_id','').startswith('aon_global_ground_')else'#87959a',edgecolor='black',linewidth=.4,zorder=6));ax.add_patch(Circle((p['x'],p['y']),p['hole_diameter']/2,facecolor='white',edgecolor='none',zorder=7))
  if p['type']in ['pcb_smtpad','pcb_plated_hole']and ('top'in p.get('layers',[])or p.get('layer')=='top'):
   g=pad_shape(p)
   if not g.intersects(clip):continue
   for h in g.geoms if hasattr(g,'geoms')else[g]:
    if h.geom_type=='Polygon':ax.add_patch(Patch(list(h.exterior.coords),facecolor='#a6adb1',edgecolor='none',alpha=.6,zorder=2))
 for t in j:
  if t['type']!='pcb_trace':continue
  n=net(t);isnew=t['pcb_trace_id']=='aon_global_trunk_0';isaon=n=='AON_3V3'
  if k==0 and not isaon:continue
  color='#e97619'if isnew else'#2466b5'if isaon else'#8f999e'
  for a,b in zip(t['route'],t['route'][1:]):
   if a['route_type']!=b['route_type']or a['route_type']!='wire'or a['layer']!=b['layer']or a['layer']!='top'or(a['x'],a['y'])==(b['x'],b['y']):continue
   line=LineString([(a['x'],a['y']),(b['x'],b['y'])]);shape=line.buffer(max(a['width'],b['width'])/2)
   if not shape.intersects(clip):continue
   if k==0:ax.plot([a['x'],b['x']],[a['y'],b['y']],color=color,lw=2 if isnew else 1.2,zorder=5)
   else:ax.add_patch(Patch(list(shape.exterior.coords),facecolor=color,edgecolor='none',alpha=1 if isaon else .35,zorder=5 if isaon else 3))
 ax.set_xlim(lim[:2]);ax.set_ylim(lim[2:]);ax.set_aspect('equal');ax.grid(alpha=.15);ax.set_xlabel('x (mm)');ax.set_ylabel('y (mm)')
axes[0].set_title('Carrier overview — orange trunk centreline highlighted');axes[1].set_title('PD tree entry at R1903.1');axes[2].set_title('MCU tree entry at C934.1')
fig.suptitle('21 AON pads joined passively — source, startup and load budget remain unqualified',fontsize=15);fig.text(.5,.025,'Trunk has no vias; three new GND stitches restore continuity. All 551 prior tracks and 604 original vias preserved. Endpoint zooms use native maximum widths; green is connected adjacent inner1 GND.',ha='center',fontsize=10);fig.tight_layout(rect=(0,.06,1,.94));fig.savefig(E/'native-trunk.png',dpi=160);fig.savefig(E/'native-trunk.svg');p=E/'native-trunk.svg';p.write_text('\n'.join(s.rstrip()for s in p.read_text().splitlines())+'\n');(E/'plot-source.json').write_text(json.dumps({'input_sha256':sha,'source':'dist/aon-global-trunk/circuit.json','order_ready':False},indent=2)+'\n')
