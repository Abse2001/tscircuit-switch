"""Plot actual native tuning spans, fixed copper and connected adjacent GND."""
from pathlib import Path
import json,hashlib
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon as Patch,Circle
from shapely.geometry import LineString
R=Path(__file__).resolve().parents[1];D=R/'dist/usb-length-tuning';E=R/'evidence/controller/usb-length-tuning';raw=(D/'circuit.json').read_bytes();sha=hashlib.sha256(raw).hexdigest();j=json.loads(raw);old=json.loads((R/'dist/module-usb-fields-initial/circuit.json').read_text());gr=json.loads((D/'ground-islands.json').read_text());assert gr['input_sha256']==sha;main=set(gr['groups'][0]['pour_ids']);plan=json.loads((E/'routing-plan.json').read_text());fig,axes=plt.subplots(1,3,figsize=(17,7));panels=[('Module top','top',(-18,-14.8,12.2,14.5)),('Module bottom','bottom',(-23.1,-19.8,10.9,13.5)),('Hub bottom','bottom',(-9.2,-5.9,15.1,18.4))]
for ax,(title,layer,limits)in zip(axes,panels):
 adjacent='inner1'if layer=='top'else'inner2'
 for p in j:
  if p['type']=='pcb_copper_pour'and p['layer']==adjacent and p['pcb_copper_pour_id']in main:
   s=p['brep_shape'];ax.add_patch(Patch([(v['x'],v['y'])for v in s['outer_ring']['vertices']],facecolor='#b9dcb4',edgecolor='none',zorder=0))
   for h in s.get('inner_rings',[]):ax.add_patch(Patch([(v['x'],v['y'])for v in h['vertices']],facecolor='white',edgecolor='none',zorder=1))
 for rows,isold in [(j,False),(old,True)]:
  for t in rows:
   if t['type']!='pcb_trace':continue
   tid=t['pcb_trace_id'];special=tid.startswith(('module_usb_pair_','hub_upstream_pair_'));p=tid.endswith('_P_0')and special
   if isold and not p:continue
   color='#bd4bd0'if p else '#1966b3'if special else '#89949a';alpha=1 if special else .4
   for a,b in zip(t['route'],t['route'][1:]):
    if a['route_type']==b['route_type']=='wire'and a['layer']==b['layer']==layer:
     if isold:ax.plot([a['x'],b['x']],[a['y'],b['y']],color='#555555',linewidth=1.2,alpha=.6,linestyle='--',zorder=5)
     elif (a['x'],a['y'])!=(b['x'],b['y']):
      shape=LineString([(a['x'],a['y']),(b['x'],b['y'])]).buffer(max(a['width'],b['width'])/2)
      ax.add_patch(Patch(list(shape.exterior.coords),facecolor=color,edgecolor='none',alpha=alpha,zorder=4 if special else 2))
 for p in j:
  if p['type']=='pcb_via':ax.add_patch(Circle((p['x'],p['y']),p['outer_diameter']/2,facecolor='#73858c',edgecolor='black',linewidth=.4,zorder=5));ax.add_patch(Circle((p['x'],p['y']),p['hole_diameter']/2,facecolor='white',edgecolor='none',zorder=6))
 for q in plan['paths']:
  for bay in q.get('bays',[q]):
   if bay['layer']==layer:
    x,y=zip(*bay['bay_xy']);ax.scatter(x,y,s=5,color='#8e219e',zorder=7)
 ax.set_xlim(limits[:2]);ax.set_ylim(limits[2:]);ax.set_aspect('equal');ax.grid(alpha=.18);ax.set_xlabel('x (mm)');ax.set_ylabel('y (mm)');ax.set_title(title+' / adjacent '+adjacent+' GND')
fig.suptitle('Native PCB wire-length tuning — channel timing and SI remain unqualified',fontsize=17)
fig.text(.5,.025,'Purple: new P leg; blue: retained N leg; dashed grey: prior P path; green: connected adjacent GND. All vias fixed.',ha='center',fontsize=11)
fig.tight_layout(rect=(0,.07,1,.94));fig.savefig(E/'native-tuning.png',dpi=160);fig.savefig(E/'native-tuning.svg');svg=E/'native-tuning.svg';svg.write_text('\n'.join(line.rstrip()for line in svg.read_text().splitlines())+'\n');(E/'plot-source.json').write_text(json.dumps({'input_sha256':sha,'native_source':str(D.relative_to(R)/'circuit.json'),'order_ready':False},indent=2)+'\n')
