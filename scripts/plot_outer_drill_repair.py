"""Export true-scale before/after clearance measurements and two local views."""
from pathlib import Path
import json,math
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle,Polygon as PatchPolygon
from shapely.geometry import LineString
R=Path(__file__).resolve().parents[1];B=R/'dist/hub-upstream-pair';D=R/'dist/outer-drill-repair';E=R/'evidence/routing/outer-drill-repair'
a=json.loads((B/'circuit.json').read_text());b=json.loads((D/'circuit.json').read_text());p=json.loads((E/'plan.json').read_text());f=json.loads((B/'outer-via-drill-clearance.json').read_text());before={t['pcb_trace_id']:t['route']for t in a if t['type']=='pcb_trace'};after={t['pcb_trace_id']:t['route']for t in b if t['type']=='pcb_trace'}
data=[]
for i,q in enumerate(f['findings']):
 xy=q['via_xy_mm'];m=next((m for m in p['moves']if m['net']==q['via_net']and math.dist(m['from_xy_mm'],xy)<1e-7),None);new=m['to_xy_mm']if m else xy;r=after[q['wire_track']];u,v=r[q['wire_segment']:q['wire_segment']+2];gap=LineString([(u['x'],u['y']),(v['x'],v['y'])]).distance(__import__('shapely').geometry.Point(new))-max(u['width'],v['width'])/2-.15
 data.append({'pair':i+1,**q,'new_via_xy_mm':new,'after_drill_edge_to_wire_copper_mm':gap})
assert all(q['after_drill_edge_to_wire_copper_mm']>=.2-1e-7 for q in data)
(E/'clearance-pairs.json').write_text(json.dumps({'baseline_sha256':p['baseline_sha256'],'input_sha256':json.loads((D/'native-build.json').read_text())['input_sha256'],'pairs':data},indent=2)+'\n')
fig=plt.figure(figsize=(11,8),layout='constrained');gs=fig.add_gridspec(2,2);ax=fig.add_subplot(gs[0,:]);idx=[q['pair']for q in data]
ax.plot(idx,[q['drill_edge_to_wire_copper_mm']*1000 for q in data],'o',ms=4,label='Before (42 findings)',color='#d87616');ax.plot(idx,[q['after_drill_edge_to_wire_copper_mm']*1000 for q in data],'o',ms=4,label='After (same 42 pairs)',color='#1676cc');ax.axhline(200,color='#ad2020',ls='--',lw=1,label='Published0.2 mm requirement')
ax.set(xlabel='Original finding index',ylabel='Drill edge to track copper (µm)',title='All original findings cleared in the native geometry');ax.legend(fontsize=9);ax.grid(alpha=.2)
def drawtrace(ax,route,origin,color,alpha):
 for u,v in zip(route,route[1:]):
  if u['route_type']==v['route_type']=='wire'and u['layer']==v['layer']and(u['x'],u['y'])!=(v['x'],v['y']):
   g=LineString([(u['x']-origin[0],u['y']-origin[1]),(v['x']-origin[0],v['y']-origin[1])]).buffer(max(u['width'],v['width'])/2)
   ax.add_patch(PatchPolygon(list(g.exterior.coords),facecolor=color,edgecolor='none',alpha=alpha))
for col,(title,net,xy,tid)in enumerate([('Largest via move:17.5 µm','CTRL_BTN_ZR_N',[-4.326753482403049,-21.97922011575],'saved_phase_null_5_15'),('Packed via retained; supply wire moved','CTRL_IMU_SDA',[2.4242457664418637,-19.36066402190533],'local_ctrl_3v3_6')]):
 ax=fig.add_subplot(gs[1,col]);drawtrace(ax,before[tid],xy,'#d87616',.45);drawtrace(ax,after[tid],xy,'#1676cc',.55)
 m=next((m for m in p['moves']if m['net']==net and math.dist(m['from_xy_mm'],xy)<1e-7),None);new=m['to_xy_mm']if m else xy;delta=(new[0]-xy[0],new[1]-xy[1])
 ax.add_patch(Circle((0,0),.225,fill=False,color='#555',ls='--',lw=1));ax.add_patch(Circle(delta,.225,facecolor='#3d995a',alpha=.55));ax.add_patch(Circle(delta,.15,facecolor='white',edgecolor='black',lw=.8));ax.add_patch(Circle(delta,.35,fill=False,color='#ad2020',ls=':',lw=1))
 ax.set(xlim=(-.75,.75),ylim=(-.75,.75),aspect='equal',xlabel='X relative to original via (mm)',ylabel='Y relative to original via (mm)',title=title);ax.grid(alpha=.18)
fig.suptitle('Outer drill clearance repair — 32 via moves and two wire reliefs',fontsize=14)
fig.supxlabel('True physical scale. Orange old / blue new wire; green via copper / white drill; dotted red0.2mm drill-clearance boundary. Not full DFM or hardware acceptance.',fontsize=8)
fig.savefig(E/'clearance-repair.png',dpi=180);fig.savefig(E/'clearance-repair.svg');s=E/'clearance-repair.svg';s.write_text('\n'.join(x.rstrip()for x in s.read_text().splitlines())+'\n')
