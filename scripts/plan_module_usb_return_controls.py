"""Bounded three-control rework to free adjacent USB GND; unapplied until native checks."""
from pathlib import Path
import json,math
from shapely.geometry import LineString,Point,box
from local_routing_context import Context
from local_copper_router import solve
R=Path(__file__).resolve().parents[1];E=R/'evidence/controller/module-usb-return';E.mkdir(parents=True,exist_ok=True);SHA='b741f1aebbfde768c71368451308ceb73152c8b5ea4dbb1588619f54239c6548';c=Context(R/'dist/module-usb-pair-initial/circuit.json',SHA);tr={t['pcb_trace_id']:t for t in c.j if t['type']=='pcb_trace'}
spec=[('saved_phase_null_48_1','inner1',[-19,12.2,-16,15.6],(-23,10,-14,18)),('saved_phase_null_51_1','inner1',[-15,7.6,-9.7,14],(-18,4,-8,17)),('saved_phase_null_65_0','inner2',[-23,9.5,-21.5,15.8],(-25,8,-19,17))];patches=[]
def clean(r):return[{k:v for k,v in q.items()if k not in ['start_pcb_port_id','end_pcb_port_id','copper_pour_id','is_inside_copper_pour']}for q in r]
for tid,layer,rect,bounds in spec:
 r=clean(tr[tid]['route']);region=box(*rect);hits=[]
 for i,(a,b)in enumerate(zip(r,r[1:])):
  if a['route_type']!=b['route_type']or a['route_type']!='wire'or a['layer']!=b['layer']or a['layer']!=layer or(a['x'],a['y'])==(b['x'],b['y']):continue
  line=LineString([(a['x'],a['y']),(b['x'],b['y'])]);cut=line.intersection(region)
  if cut.is_empty or cut.length<1e-7:continue
  assert cut.geom_type=='LineString';xy=list(cut.coords);xy.sort(key=lambda q:line.project(Point(q)));hits.append((i,xy[0],xy[-1]))
 assert hits,tid;lo,entry,_=hits[0];hi,_,exit=hits[-1];a={**r[lo],'x':entry[0],'y':entry[1]};b={**r[hi+1],'x':exit[0],'y':exit[1]};prefix=r[:lo+1]+[a];suffix=[b]+r[hi+1:];patches.append({'replaces_track':tid,'net':c.trace_nets[tid],'lo':lo,'hi':hi,'entry':a,'exit':b,'prefix':prefix,'suffix':suffix,'bounds':bounds})
removed=[p['replaces_track']for p in patches];c.objects=[o for o in c.objects if o['net']!='GND_REFERENCE_RESERVATION'and not any(o['id'].startswith(t+':')for t in removed)]
for p in patches:c.emit(p['prefix'],p['net'],p['replaces_track']+':preserved-prefix');c.emit(p['suffix'],p['net'],p['replaces_track']+':preserved-suffix')
# Ground-pour clearance0.2 versus routing gap0.12 needs0.08 extra reservation.
rf={'USB_HOST_N','USB_HOST_P','HUB_UPSTREAM_N','HUB_UPSTREAM_P','CTRL_USB_N','CTRL_USB_P','CTRL_SWITCH_USB_N','CTRL_SWITCH_USB_P','AUDIO_USB_N','AUDIO_USB_P','USB_PORT3_N','USB_PORT3_P','AUDIO_XTI','AUDIO_XTO','HUB_XTAL1','HUB_XTAL2','CTRL_XIN','CTRL_XOUT','CTRL_XTAL_OUT'}
for tid,t in tr.items():
 if c.trace_nets[tid]not in rf:continue
 for a,b in zip(t['route'],t['route'][1:]):
  if a['route_type']==b['route_type']=='wire'and a['layer']==b['layer']and a['layer']in ['top','bottom']and(a['x'],a['y'])!=(b['x'],b['y']):c.objects.append({'kind':'wire','id':'RF-reference:'+tid,'net':'GND_REFERENCE_RESERVATION','layers':{'inner1'if a['layer']=='top'else'inner2'},'g':LineString([(a['x'],a['y']),(b['x'],b['y'])]).buffer(max(a['width'],b['width'])/2+.15+.08)})
# Screen new drills at the full0.2 mm outer rule too.
for o in c.objects:
 if o['kind']=='wire'and o['net']!='GND_REFERENCE_RESERVATION':o['g']=o['g'].buffer(.006)
 if o['kind']=='via':o['g']=o['g'].buffer(.005)
results=[];failures=[]
for p in patches:
 a,b=p['entry'],p['exit'];net=p['net'];tid=p['replaces_track']
 try:
  path=solve(c.objects,net,(a['x'],a['y'],a['layer']),(b['x'],b['y'],b['layer']),['inner1','inner2','top','bottom'],2,width=.1,bounds=p['bounds'],step=.05);c.emit(path,net,'new-'+tid);r=p['prefix']+path[1:-1]+p['suffix'];results.append({**p,'route':r,'replacement_patch':path});print('RESTORED',tid,len(path),flush=True)
 except Exception as e:failures.append({'track':tid,'error':str(e)});print('FAILED',tid,str(e),flush=True)
 out={'status':'UNAPPLIED_BOUNDED_CONTROL_REWORK_REQUIRES_FULL_NATIVE_REFERENCE_AND_PARTITION_CHECKS','baseline_sha256':SHA,'paths':results,'failures':failures,'proposed_GND_window_inner2_mm':[-24.8,5.7,-19.2,15.5],'CTRL_cutout_gap_mm':.27295,'RF_shadow_additional_ground_clearance_mm':.08,'old_CAD_parts_or_pad_poses_changed':False,'carrier_changed':False};(E/'control-plan.json').write_text(json.dumps(out,indent=2)+'\n')
