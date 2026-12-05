"""Render actual before/after local routing; never substitutes for design checks."""
import json,hashlib,math,collections,os
os.environ.setdefault("MPLCONFIGDIR","/tmp/switch-matplotlib")
os.environ.setdefault("XDG_CACHE_HOME","/tmp/switch-font-cache")
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle,Circle,Polygon
from matplotlib.transforms import Affine2D
R=Path(__file__).resolve().parents[1];d=R/'dist/oscillator-cluster-rework';files=[R/'dist/manufacturer-cad-repair/circuit.json',d/'circuit.json'];colors={'CTRL_XIN':'#d55e00','CTRL_XOUT':'#cc79a7','CTRL_XTAL_OUT':'#e69f00','CTRL_RUN':'#0072b2','CTRL_BTN_PLUS_N':'#009e73','CTRL_BTN_MINUS_N':'#009e73'};metrics=[]
fig,axs=plt.subplots(2,2,figsize=(12,10),sharex=True,sharey=True)
for col,path in enumerate(files):
 raw=path.read_bytes();j=json.loads(raw);ns={x['source_net_id']:x['name'] for x in j if x['type']=='source_net'};cs={x['source_component_id']:x['name'] for x in j if x['type']=='source_component'};st={x['source_trace_id']:x for x in j if x['type']=='source_trace'};netlength=collections.defaultdict(float);netvias=collections.defaultdict(int);trace_nets={}
 for t in j:
  if t['type']!='pcb_trace':continue
  s=t.get('source_trace_id');n=ns.get(s) or next((ns[n] for n in st.get(s,{}).get('connected_source_net_ids',[])),None);trace_nets[t['pcb_trace_id']]=n
  for u,v in zip(t['route'],t['route'][1:]):
   if u['route_type']==v['route_type']=='wire' and u['layer']==v['layer']:netlength[n]+=math.hypot(u['x']-v['x'],u['y']-v['y'])
  netvias[n]+=sum(v['route_type']=='via' for v in t['route'])
 for row,layer in enumerate(['top','bottom']):
  ax=axs[row,col];ax.set_facecolor('#fafafa')
  for x in j:
   if x['type']=='pcb_courtyard_outline' and x['layer']==layer:ax.add_patch(Polygon([(p['x'],p['y']) for p in x['outline']],closed=True,fill=False,edgecolor='#c8c8c8',linestyle=':',linewidth=.6))
   if x['type']=='pcb_smtpad' and x['layer']==layer and x['shape']=='rect':
    p=Rectangle((x['x']-x['width']/2,x['y']-x['height']/2),x['width'],x['height'],facecolor='#b8b8b8',edgecolor='#666',linewidth=.3);p.set_transform(Affine2D().rotate_deg_around(x['x'],x['y'],x.get('ccw_rotation',0))+ax.transData);ax.add_patch(p)
  for t in j:
   if t['type']!='pcb_trace':continue
   n=trace_nets[t['pcb_trace_id']];r=t['route']
   for u,v in zip(r,r[1:]):
    if u['route_type']==v['route_type']=='wire' and u['layer']==v['layer']==layer:ax.plot([u['x'],v['x']],[u['y'],v['y']],color=colors.get(n,'#bfbfbf'),linewidth=1.1 if n in colors else .45,zorder=4 if n in colors else 2)
  for v in j:
   if v['type']=='pcb_via':
    n=trace_nets.get(v.get('pcb_trace_id'),'GND');ax.add_patch(Circle((v['x'],v['y']),v['outer_diameter']/2,facecolor='white',edgecolor=colors.get(n,'#555'),linewidth=.65,zorder=5));ax.add_patch(Circle((v['x'],v['y']),v['hole_diameter']/2,facecolor='#eee',edgecolor='none',zorder=6))
  for c in j:
   if c['type']=='pcb_component' and c['layer']==layer and cs.get(c['source_component_id']) in ['C602','C608','R602','Y60']:
    ax.text(c['center']['x'],c['center']['y']-.22,cs[c['source_component_id']],fontsize=7,ha='center',color='#222',zorder=10,bbox={'facecolor':'white','edgecolor':'none','alpha':.8,'pad':.3})
  ax.set_title(('Previous checked candidate' if col==0 else 'Clock rework candidate')+' / '+layer,fontsize=11);ax.set_xlim(-5,6);ax.set_ylim(-29,-19.7);ax.set_aspect('equal');ax.grid(alpha=.15);ax.set_xlabel('x (mm)');ax.set_ylabel('y (mm)')
 metrics.append({'input_sha256':hashlib.sha256(raw).hexdigest(),'clock_nets':{n:{'wire_length_mm':netlength[n],'full_stack_vias':netvias[n]} for n in ['CTRL_XIN','CTRL_XOUT','CTRL_XTAL_OUT']}})
handles=[plt.Line2D([0],[0],color=c,label=n) for n,c in colors.items() if n!='CTRL_BTN_MINUS_N'];fig.legend(handles=handles,loc='lower center',ncol=3,fontsize=8,bbox_to_anchor=(.5,.035));fig.suptitle('MCU oscillator routing review',fontsize=15);fig.text(.5,.012,'Actual native PCB geometry; connectivity review does not qualify oscillator operation or enclosure fit.',ha='center',fontsize=8);fig.tight_layout(rect=(0,.09,1,.96));fig.savefig(d/'local-clock-routing.png',dpi=170);plt.close(fig)
report={'comparison':metrics,'load_capacitors_pf':[15,15],'ideal_series_load_pf':7.5,'crystal_nominal_load_pf':10,'remaining_nominal_parasitic_budget_pf':2.5,'parasitics_bounded':False,'startup_drive_margin_frequency_temperature_tested':False,'clock_operation_accepted':False,'hardware_accepted':False};(d/'clock-layout-review.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report))

def pin_distances(rows):
 cs={x['source_component_id']:x['name'] for x in rows if x['type']=='source_component'}
 sp={x['source_port_id']:(cs.get(x['source_component_id']),x.get('pin_number')) for x in rows if x['type']=='source_port'}
 pts={sp[x['source_port_id']]:(x['x'],x['y']) for x in rows if x['type']=='pcb_port'}
 return {label:math.dist(pts[a],pts[b]) for label,a,b in [('C602_from_U60_pin22',('U60',22),('C602',1)),('C608_from_U60_pin23',('U60',23),('C608',1))]}
decoupling={'metric':'Straight-line pin-to-capacitor distances only; power routes remain unfinished','before_mm':pin_distances(json.loads(files[0].read_bytes())),'after_mm':pin_distances(json.loads(files[1].read_bytes())),'power_loop_qualified':False}
(d/'decoupling-placement-review.json').write_text(json.dumps(decoupling,indent=2)+'\n')
