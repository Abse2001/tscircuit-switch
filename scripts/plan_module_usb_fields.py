"""Joint field/corridor refinement; two explicit barrel moves, no new layers or parts."""
from pathlib import Path
import json,math
from shapely.geometry import Point,LineString
from shapely.strtree import STRtree
from local_routing_context import Context
from local_copper_router import solve
R=Path(__file__).resolve().parents[1];E=R/'evidence/controller/module-usb-fields';p=json.loads((E/'top-field-plan.json').read_text());assert len(p['paths'])==2 and len(p['restored_paths'])==1 and not p['failures'];c=Context(R/'dist/module-usb-return-initial/circuit.json',p['baseline_sha256']);old={q['pcb_trace_id']:q for q in c.j if q['type']=='pcb_trace'};ids=[q['replaces_track']for q in p['paths']+p['restored_paths']]+['saved_phase_null_67_0'];c.objects=[o for o in c.objects if o['net']!='GND_REFERENCE_RESERVATION'and not any(o['id'].startswith(t+':')for t in ids)];h=old['saved_phase_null_67_0']['route'];clean=lambda r:[{k:v for k,v in q.items()if k not in ['start_pcb_port_id','end_pcb_port_id','copper_pour_id','is_inside_copper_pour']}for q in r];h=clean(h)
vi=next(i for i,q in enumerate(h)if q['route_type']=='via'and math.dist((q['x'],q['y']),(-22.665,7.873))<1e-7);entry=12;end=next(i for i in range(vi+1,len(h))if h[i]['route_type']=='wire'and abs(h[i]['y']+1.4849055289177802)<1e-7);assert h[entry]['layer']=='inner1'and h[entry]['x']==-21.16008434360346;hpref=h[:entry+1];hsuf=h[end:];c.emit(hpref,'HDMI_HPD','HPD-preserved-prefix');c.emit(hsuf,'HDMI_HPD','HPD-preserved-suffix');new_h=(-22.45,6.8);new_n=(-24,7.85)
for net,xy in [('HDMI_HPD',new_h),('USB_HOST_N',new_n)]:c.objects.append({'kind':'via','id':'planned-'+net,'net':net,'layers':{'top','inner1','inner2','bottom'},'g':Point(xy).buffer(.230)})
# Strict physical rules, including the0.2mm outer drill requirement.
for o in c.objects:
 o['actual_g']=Point(new_h if o['net']=='HDMI_HPD'else new_n).buffer(.225)if o['id'].startswith('planned-')else o['g']
 if o['kind']=='wire':o['g']=o['g'].buffer(.006)
 elif o['kind']=='via'and not o['id'].startswith('planned-'):o['g']=o['g'].buffer(.005)
for q in p['restored_paths']:c.emit(q['route'],q['net'],'new-PD-SCL')
def w(xy,layer='top',width=.1):return {'route_type':'wire','x':xy[0],'y':xy[1],'layer':layer,'width':width}
def v(xy,f,t):return {'route_type':'via','x':xy[0],'y':xy[1],'from_layer':f,'to_layer':t,'via_diameter':.45,'via_hole_diameter':.3}
# P keeps its signal field; make the port-width upper envelope leave horizontally.
pp=next(q for q in p['paths']if q['net']=='USB_HOST_P');r=pp['route'];k=next(i for i,q in enumerate(r)if q['route_type']=='via');way=(-24.3,6.5);esc=solve(c.objects,'USB_HOST_P',(*way,'top'),(r[k]['x'],r[k]['y'],'top'),['top'],0,width=.1,bounds=(-26,6,-22.5,8),step=.025);pr=[w(c.ports[('J2',5)][:2])]+esc+r[k:];c.emit(pr,'USB_HOST_P','new-module-P')
# N moves0.2mm left while retaining the existing bottom corridor and top field.
pn=next(q for q in p['paths']if q['net']=='USB_HOST_N');r=[dict(v)for v in pn['route']];bottom_fan_lift=0
for q in r:
 if q['route_type']=='wire'and q.get('layer')=='bottom'and abs(q['y']-7.6)<1e-7 and q['x']< -23.4:q['y']=7.7;bottom_fan_lift+=1
assert bottom_fan_lift==2
k=next(i for i,q in enumerate(r)if q['route_type']=='via');way=(-25.2,6.9);esc=solve(c.objects,'USB_HOST_N',(*way,'top'),(*new_n,'top'),['top'],0,width=.1,bounds=(-26,6,-22.5,8.95),step=.025);nr=[w(c.ports[('J2',3)][:2])]+esc+[v(new_n,'top','bottom'),w(new_n,'bottom',.25)]+r[k+2:];c.emit(nr,'USB_HOST_N','new-module-N')
paths=[{'replaces_track':pn['replaces_track'],'net':'USB_HOST_N','route':nr},{'replaces_track':pp['replaces_track'],'net':'USB_HOST_P','route':pr},*p['restored_paths']]
# Preserve old and new RF reference before restoring the hot-plug control tail.
rf={'USB_HOST_N','USB_HOST_P','HUB_UPSTREAM_N','HUB_UPSTREAM_P','CTRL_USB_N','CTRL_USB_P','CTRL_SWITCH_USB_N','CTRL_SWITCH_USB_P','AUDIO_USB_N','AUDIO_USB_P','USB_PORT3_N','USB_PORT3_P','AUDIO_XTI','AUDIO_XTO','HUB_XTAL1','HUB_XTAL2','CTRL_XIN','CTRL_XOUT','CTRL_XTAL_OUT'}
rfpaths=paths[:2]+[{'route':t['route']}for tid,t in old.items()if c.trace_nets[tid]in rf and tid not in ids]
for t in rfpaths:
 for a,b in zip(t['route'],t['route'][1:]):
  if a['route_type']==b['route_type']=='wire'and a['layer']==b['layer']and a['layer']in ['top','bottom']and(a['x'],a['y'])!=(b['x'],b['y']):c.objects.append({'kind':'wire','id':'RF-reference','net':'GND_REFERENCE_RESERVATION','layers':{'inner1'if a['layer']=='top'else'inner2'},'g':LineString([(a['x'],a['y']),(b['x'],b['y'])]).buffer(max(a['width'],b['width'])/2+.23)})
a=hpref[-1];b=hsuf[0];inner=solve(c.objects,'HDMI_HPD',(a['x'],a['y'],'inner1'),(*new_h,'inner1'),['inner1'],0,width=.1,bounds=(-23.5,5.5,-20,10),step=.025);top=solve(c.objects,'HDMI_HPD',(*new_h,'top'),(b['x'],b['y'],'top'),['top'],0,width=.1,bounds=(-25,-2,-20.5,8),step=.025);hr=hpref+inner[1:]+[v(new_h,'inner1','top')]+top+hsuf[1:];paths.append({'replaces_track':'saved_phase_null_67_0','net':'HDMI_HPD','route':hr,'preserved_prefix':hpref,'preserved_suffix':hsuf});c.emit(hr,'HDMI_HPD','new-HPD')
fail=[]
for path in paths:
 obs=[o for o in c.objects if o['net']not in [path['net'],'GND_REFERENCE_RESERVATION']];tree=STRtree([o['g']for o in obs])
 for i,(a,b)in enumerate(zip(path['route'],path['route'][1:])):
  if a['route_type']!=b['route_type']or a['route_type']!='wire'or a['layer']!=b['layer']or(a['x'],a['y'])==(b['x'],b['y']):continue
  width=max(a['width'],b['width'])
  if path['net']in ['USB_HOST_N','USB_HOST_P']and i in [0,len(path['route'])-2]:width=max(width,.25) # Native endpoint envelope only.
  q=LineString([(a['x'],a['y']),(b['x'],b['y'])]).buffer(width/2)
  for z in tree.query(q.buffer(.14)):
   o=obs[int(z)]
   need=.125 if o['kind']=='via'else .12
   actual=o.get('actual_g',o['g'])
   if a['layer']in o['layers']and q.distance(actual)<need-1e-7:fail.append({'trace':path['replaces_track'],'segment':i,'obstacle':o['id'],'gap_mm':q.distance(actual)})
 for a in path['route']:
  if a['route_type']!='via':continue
  q=Point(a['x'],a['y'])
  for z in tree.query(q.buffer(.65)):
   o=obs[int(z)];need=.375 if o['kind']=='via'else .375 if o['kind']=='pad'else .35
   actual=o.get('actual_g',o['g'])
   if q.distance(actual)<need-1e-7:fail.append({'trace':path['replaces_track'],'via_xy':[a['x'],a['y']],'obstacle':o['id'],'gap_to_copper_mm':q.distance(actual)})
out={'status':'UNAPPLIED_JOINT_FIELD_REPAIR_REQUIRES_NATIVE_FULL_REFERENCE_AND_ALL_OLD_CHECKS','baseline_sha256':c.sha,'paths':paths,'via_moves':[{'net':'USB_HOST_N','from':[-23.8,7.8500000000000005],'to':list(new_n)},{'net':'HDMI_HPD','from':[-22.665,7.873],'to':list(new_h)}],'failures':fail,'parts_pads_CAD_GND_window_and_return_vias_changed':False,'new_vias_added':0,'N_bottom_fan_vertices_lifted_mm':.1,'carrier_changed':False};(E/'field-plan.json').write_text(json.dumps(out,indent=2)+'\n');print('JOINT FIELD',len(paths),'FAILURES',fail)
