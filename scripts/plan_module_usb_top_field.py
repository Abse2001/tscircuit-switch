"""Unapplied top coupled-corridor refinement around real signal-via antipads."""
from pathlib import Path
import json,math
from shapely.geometry import Point,LineString
from shapely.strtree import STRtree
from local_routing_context import Context
from local_copper_router import solve
from paired_corridor_router import solve as corridor
R=Path(__file__).resolve().parents[1];E=R/'evidence/controller/module-usb-fields';SHA='9ac59c6cbcd39cd9ce2f4a53f026550cd5a085a5c0e56fb1dc40d027734c938a';c=Context(R/'dist/module-usb-return-initial/circuit.json',SHA);seed=json.loads((R/'evidence/controller/module-usb-pair/paired-geometry-plan.json').read_text());ctrl=next(q for q in json.loads((R/'evidence/controller/module-usb-return/control-plan.json').read_text())['paths']if q['net']=='PD_SCL');tids=['module_usb_pair_USB_HOST_N_0','module_usb_pair_USB_HOST_P_0','saved_phase_null_51_1'];c.objects=[o for o in c.objects if o['net']!='GND_REFERENCE_RESERVATION'and not any(o['id'].startswith(t+':')for t in tids)]
c.emit(ctrl['prefix'],'PD_SCL','preserved-PD_SCL-prefix');c.emit(ctrl['suffix'],'PD_SCL','preserved-PD_SCL-suffix');prefix={}
for path in seed['paths']:
 r=path['route'];s=path['net'][-1];index=next(i for i,q in enumerate(r)if q['route_type']=='via'and abs(q['x']+20.4)<1e-7);prefix[s]=r[:index+3];c.emit(prefix[s],path['net'],'preserved-'+path['net'])
physical=list(c.objects);projected=[]
for o in physical:
 if o['net']=='GND'or'inner1'not in o['layers']:continue
 projected.append({**o,'id':'inner1-antipad-shadow:'+o['id'],'kind':'wire','layers':{'top'},'g':o['g'].buffer(.23)})
# All physical vias are slightly enlarged for maximum-width outer drill clearance.
for o in physical:
 if o['kind']=='via':o['g']=o['g'].buffer(.005)
 if o['kind']=='wire':o['g']=o['g'].buffer(.006)
start=(-19,14.2);end=(-12.15,9)
center=corridor(physical+projected,'PAIR_CORRIDOR',(*start,'top'),(*end,'top'),['top'],0,width=.65,bounds=(-21,7,-9,16.5),step=.05)
center=[{'route_type':'wire','x':-19.6,'y':13.6,'layer':'top','width':.65}]+center+[{'route_type':'wire','x':-13.6,'y':9,'layer':'top','width':.65}]
paths=[]
def w(xy,width=.25):return {'route_type':'wire','x':xy[0],'y':xy[1],'layer':'top','width':width}
for net,s,sign,pin in [('USB_HOST_N','N',1,7),('USB_HOST_P','P',-1,8)]:
 line=LineString([(q['x'],q['y'])for q in center]).offset_curve(sign*.2,join_style='round',quad_segs=8);assert line.geom_type=='LineString';r=prefix[s]+[w(q)for q in line.coords];r += [w((r[-1]['x'],r[-1]['y']),.1),w(c.ports[('U50',pin)][:2],.1)];paths.append({'replaces_track':'module_usb_pair_'+net+'_0','net':net,'route':r});c.emit(r,net,'new-'+net)
fail=[]
for p in paths:
 obs=[o for o in c.objects if o['net']!=p['net']];tree=STRtree([o['g']for o in obs])
 for i,(a,b)in enumerate(zip(p['route'],p['route'][1:])):
  if a['route_type']!=b['route_type']or a['route_type']!='wire'or a['layer']!=b['layer']or(a['x'],a['y'])==(b['x'],b['y']):continue
  g=LineString([(a['x'],a['y']),(b['x'],b['y'])]).buffer(max(a['width'],b['width'])/2)
  for z in tree.query(g.buffer(.14)):
   o=obs[int(z)]
   if a['layer']in o['layers']and g.distance(o['g'])<.12-1e-7:fail.append({'track':p['replaces_track'],'segment':i,'obstacle':o['id'],'gap_mm':g.distance(o['g'])})
# Make room for the repaired top reference before restoring PD SCL.
rf={'USB_HOST_N','USB_HOST_P','HUB_UPSTREAM_N','HUB_UPSTREAM_P','CTRL_USB_N','CTRL_USB_P','CTRL_SWITCH_USB_N','CTRL_SWITCH_USB_P','AUDIO_USB_N','AUDIO_USB_P','USB_PORT3_N','USB_PORT3_P','AUDIO_XTI','AUDIO_XTO','HUB_XTAL1','HUB_XTAL2','CTRL_XIN','CTRL_XOUT','CTRL_XTAL_OUT'}
for t in c.j:
 if t['type']=='pcb_trace'and c.trace_nets[t['pcb_trace_id']]in rf and t['pcb_trace_id']not in tids:
  paths.append({'reservation_only':True,'net':c.trace_nets[t['pcb_trace_id']],'route':t['route']})
for path in paths:
 for a,b in zip(path['route'],path['route'][1:]):
  if a['route_type']==b['route_type']=='wire'and a['layer']==b['layer']and a['layer']in ['top','bottom']and(a['x'],a['y'])!=(b['x'],b['y']):c.objects.append({'kind':'wire','id':'RF-ground-shadow','net':'GND_REFERENCE_RESERVATION','layers':{'inner1'if a['layer']=='top'else'inner2'},'g':LineString([(a['x'],a['y']),(b['x'],b['y'])]).buffer(max(a['width'],b['width'])/2+.23)})
paths=[p for p in paths if not p.get('reservation_only')];a,b=ctrl['entry'],ctrl['exit'];restored=[]
if not fail:
 try:
  r=solve(c.objects,'PD_SCL',(a['x'],a['y'],'inner1'),(b['x'],b['y'],'inner1'),['inner1'],0,width=.1,bounds=(-16,6,-8,15.5),step=.05);restored=[{'replaces_track':'saved_phase_null_51_1','net':'PD_SCL','route':ctrl['prefix']+r[1:-1]+ctrl['suffix'],'replacement_patch':r}]
 except Exception as e:fail.append({'restore_PD_SCL':str(e)})
out={'status':'UNAPPLIED_TOP_FIELD_GEOMETRY_REQUIRES_NATIVE_AND_ALL_REFERENCE_CHECKS','baseline_sha256':SHA,'center_route':center,'paths':paths,'restored_paths':restored,'failures':fail,'old_signal_vias_or_GND_returns_moved':False,'bottom_fields_changed':False,'carrier_changed':False};(E/'top-field-plan.json').write_text(json.dumps(out,indent=2)+'\n');print('TOP_FIELD',len(paths),'RESTORED',len(restored),'FAILURES',fail)
