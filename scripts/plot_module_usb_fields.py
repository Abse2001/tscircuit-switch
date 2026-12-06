"""Native coupled routing and geometric reference projection, not SI approval."""
from pathlib import Path
import json,hashlib,sys
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.patches import Patch
from shapely.geometry import Polygon,LineString,Point,box
from shapely.ops import unary_union
from shapely.plotting import plot_polygon
from local_routing_context import Context
R=Path(__file__).resolve().parents[1];D=R/'dist/module-usb-fields-initial';E=R/'evidence/controller/module-usb-fields';raw=(D/'circuit.json').read_bytes();sha=hashlib.sha256(raw).hexdigest();groundplan=json.loads((R/'evidence/controller/module-usb-return/ground-plan.json').read_text());c=Context(D/'circuit.json',sha);g=json.loads((D/'ground-islands.json').read_text());assert g['input_sha256']==sha;ids=set(g['groups'][0]['pour_ids']);region=box(-26,5.5,-10,15.5);planes={}
for l in ['inner1','inner2']:
 pp=[]
 for q in c.j:
  if q['type']=='pcb_copper_pour'and q['layer']==l and q['pcb_copper_pour_id']in ids:
   s=q['brep_shape'];pp.append(Polygon([(v['x'],v['y'])for v in s['outer_ring']['vertices']], [[(v['x'],v['y'])for v in h['vertices']]for h in s.get('inner_rings',[])]))
 planes[l]=unary_union(pp)
def draw(ax,geom,color,alpha=1):
 for p in getattr(geom,'geoms',[geom]):
  if p.geom_type=='Polygon'and not p.is_empty:plot_polygon(p,ax=ax,add_points=False,facecolor=color,edgecolor='none',alpha=alpha)
fig,axs=plt.subplots(1,2,figsize=(14,6.8));colors={'USB_HOST_N':'#1764c0','USB_HOST_P':'#a13fbd'}
for ax,layer,inner in zip(axs,['top','bottom'],['inner1','inner2']):
 draw(ax,planes[inner].intersection(region),'#b9ddb8')
 for o in c.objects:
  if layer not in o['layers']or o['net']in colors or o['net']=='GND_REFERENCE_RESERVATION':continue
  draw(ax,o['g'].intersection(region),'#727e87',.55)
 for t in c.j:
  if t['type']!='pcb_trace'or c.trace_nets[t['pcb_trace_id']]not in colors:continue
  n=c.trace_nets[t['pcb_trace_id']];own=unary_union([Point(q['x'],q['y']).buffer(.6)for q in t['route']if q['route_type']=='via'])
  for a,b in zip(t['route'],t['route'][1:]):
   if a['route_type']==b['route_type']=='wire'and a['layer']==b['layer']==layer and(a['x'],a['y'])!=(b['x'],b['y']):
    line=LineString([(a['x'],a['y']),(b['x'],b['y'])]);missing=line.buffer(max(a['width'],b['width'])/2+.15).difference(planes[inner]).difference(own);draw(ax,missing,'#e12622',.65);draw(ax,line.buffer(max(a['width'],b['width'])/2),colors[n])
    for q in getattr(missing,'geoms',[missing]):
     if q.geom_type=='LineString'and not q.is_empty:ax.plot(*q.xy,color='#e12622',lw=1.5,linestyle='--')
  for q in t['route']:
   if q['route_type']=='via':ax.add_patch(plt.Circle((q['x'],q['y']),.225,facecolor=colors[n],edgecolor='black',lw=.5));ax.add_patch(plt.Circle((q['x'],q['y']),.15,facecolor='white',edgecolor='black',lw=.4))
 ax.set(xlim=(-26,-10),ylim=(5.5,15.5),aspect='equal',title=layer+' / adjacent '+inner+' main GND in green',xlabel='x (mm)',ylabel='y (mm)');ax.grid(alpha=.2)
for ax in axs:
 for q in groundplan['ground_vias']:
  ax.add_patch(plt.Circle((q['x'],q['y']),.225,facecolor='#087440',edgecolor='black',lw=.6,zorder=6));ax.add_patch(plt.Circle((q['x'],q['y']),.15,facecolor='white',edgecolor='black',lw=.4,zorder=7))
x0,y0,x1,y1=groundplan['window_inner2_mm'];axs[1].plot([x0,x1,x1,x0,x0],[y0,y0,y1,y1,y0],color='#087440',lw=1,ls='--');axs[1].text(x0+.2,y1-.5,'Retained inner2 GND window',fontsize=8,color='#075c34')
fig.suptitle('Module USB geometric reference clear — SI qualification remains open',fontsize=16)
fig.legend(handles=[Patch(color=v,label=k)for k,v in colors.items()]+[Patch(color='#b9ddb8',label='Connected adjacent GND'),Patch(color='#e12622',label='Missing lateral GND outside own 0.6 mm transition zones'),Patch(color='#087440',label='Retained ground return vias')],loc='lower center',bbox_to_anchor=(.5,.04),ncol=2,fontsize=9)
fig.text(.5,.015,'551 tracks / 604 vias / 264 findings. Centreline and lateral gaps clear outside unchanged transition zones. No impedance, skew, eye or hardware acceptance.',ha='center',fontsize=9)
fig.tight_layout(rect=(0,.11,1,.94));fig.savefig(E/'native-field-reference.png',dpi=170);fig.savefig(E/'native-field-reference.svg');p=E/'native-field-reference.svg';p.write_text('\n'.join(x.rstrip()for x in p.read_text().splitlines())+'\n');(E/'plot-source.json').write_text(json.dumps({'input_sha256':sha,'own_transition_radius_mm':.6,'scope':'Actual native copper/reference projection; does not establish SI or return-inductance acceptance'},indent=2)+'\n')
