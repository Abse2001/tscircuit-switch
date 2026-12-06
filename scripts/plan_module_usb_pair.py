"""Unapplied paired geometry with one bounded pull-resistor move; no SI/native claim."""
from pathlib import Path
import json,math
from shapely.affinity import translate
from shapely.geometry import Point,LineString
from shapely.strtree import STRtree
from local_routing_context import Context
from local_copper_router import solve
from paired_corridor_router import solve as corridor
R=Path(__file__).resolve().parents[1];E=R/'evidence/controller/module-usb-pair';SHA='70dd660a036fb033ce55cc48ecf9d6e1fa9fc05767c6501cbf3ff1640b4d829b'
c=Context(R/'dist/outer-drill-repair/circuit.json',SHA);removed=['saved_phase_null_41_0'];moves={'R501':(-1,.7)};cs={x['source_component_id']:x['name']for x in c.j if x['type']=='source_component'};pcs={x['pcb_component_id']:cs.get(x.get('source_component_id'))for x in c.j if x['type']=='pcb_component'};padrefs={x.get('pcb_smtpad_id',x.get('pcb_plated_hole_id')):pcs.get(x.get('pcb_component_id'))for x in c.j if x['type']in ['pcb_smtpad','pcb_plated_hole']}
c.objects=[o for o in c.objects if not any(o['id'].startswith(t+':')for t in removed)]
for o in c.objects:
 if padrefs.get(o['id'])in moves:o['g']=translate(o['g'],*moves[padrefs[o['id']]])
 if o['kind']=='wire'and o['net']!='GND_REFERENCE_RESERVATION':o['g']=o['g'].buffer(.006)
 if o['kind']=='via':o['g']=o['g'].buffer(.005)
for key,p in list(c.ports.items()):
 if key[0]in moves:
  dx,dy=moves[key[0]];c.ports[key]=(p[0]+dx,p[1]+dy,p[2])
placement_failures=[]
for o in c.objects:
 if padrefs.get(o['id'])not in moves:continue
 for b in c.objects:
  if o is b or o['net']==b['net']or not o['layers']&b['layers']:continue
  need=.15 if b['kind']in ['pad','via']else .12
  if o['g'].distance(b['g'])<need-1e-8:placement_failures.append({'pad':o['id'],'obstacle':b['id'],'gap_mm':o['g'].distance(b['g'])})
assert not placement_failures,placement_failures
base=list(c.objects);B=(-23.8,7.4);A=(-20.4,13.6)
fields={s:{'connector':(B[0],B[1]+sign*.45),'top_field':(A[0],A[1]+sign*.45)}for s,sign in [('N',1),('P',-1)]}
for s,ff in fields.items():
 net='USB_HOST_'+s
 for kind,xy in ff.items():
  q=Point(xy)
  for o in c.objects:
   if o['net']==net:continue
   need=.376 if o['kind']=='via'else .37501 if o['kind']=='pad'else .35001
   assert q.distance(o['g'])>=need,(s,kind,'illegal via',o['id'],q.distance(o['g']))
print('FIELDS LEGAL',fields,flush=True)
for s,ff in fields.items():
 for name,xy in ff.items():c.objects.append({'kind':'via','id':'planned-'+s+'-'+name,'net':'USB_HOST_'+s,'layers':{'top','inner1','inner2','bottom'},'g':Point(xy).buffer(.230)})
# Pair turns around the switch, giving correct N/P order at both ends.
corridor_objects=[o for o in c.objects if not o['id'].startswith('planned-')]
bottom=corridor(corridor_objects,'PAIR_CORRIDOR',(-23.15,7.4,'bottom'),(-21.2,13.6,'bottom'),['bottom'],0,width=.65,bounds=(-25,6,-19,16),step=.05)
bottom.append({'route_type':'wire','x':-20.9,'y':13.6,'layer':'bottom','width':.65})
bottom.insert(0,{'route_type':'wire','x':B[0],'y':B[1],'layer':'bottom','width':.65})
top=corridor(corridor_objects,'PAIR_CORRIDOR',(-19.6,13.6,'top'),(-12.8,9,'top'),['top'],0,width=.65,bounds=(-22,5,-9,17),step=.05)
top.append({'route_type':'wire','x':-13.6,'y':9,'layer':'top','width':.65})
def w(xy,layer,width=.25):return {'route_type':'wire','x':xy[0],'y':xy[1],'layer':layer,'width':width}
def v(xy,f,t):return {'route_type':'via','x':xy[0],'y':xy[1],'from_layer':f,'to_layer':t,'via_diameter':.45,'via_hole_diameter':.3}
def offset(rr,sign,layer):
 g=LineString([(q['x'],q['y'])for q in rr]).offset_curve(sign*.2,join_style='round',quad_segs=8);assert g.geom_type=='LineString';return[w(xy,layer)for xy in g.coords]
paths=[]
for s,pin,dest,sign in [('N',3,7,1),('P',5,8,-1)]:
 net='USB_HOST_'+s;bf=fields[s]['connector'];af=fields[s]['top_field']
 r=solve(c.objects,net,c.ports[('J2',pin)],(*bf,'top'),['top'],0,width=.1,bounds=(-26,6,-22,9),step=.025)
 r += [v(bf,'top','bottom'),w(bf,'bottom')]+offset(bottom,sign,'bottom')+[w((A[0]-.3,af[1]),'bottom'),w(af,'bottom'),v(af,'bottom','top'),w(af,'top'),w((A[0]+.3,af[1]),'top')]+offset(top,sign,'top')
 # Coincident width marker preserves explicit pad-escape widths.
 r += [w((r[-1]['x'],r[-1]['y']),'top',.1),w(c.ports[('U50',dest)][:2],'top',.1)]
 paths.append({'net':net,'source':['J2',pin],'destination':['U50',dest],'route':r});c.emit(r,net,'module_pair_'+s)
failures=[]
for p in paths:
 obs=[o for o in c.objects if o['net']!=p['net']];tree=STRtree([o['g']for o in obs])
 for k,(a,b) in enumerate(zip(p['route'],p['route'][1:])):
  if a['route_type']!=b['route_type']or a['route_type']!='wire'or a['layer']!=b['layer']or(a['x'],a['y'])==(b['x'],b['y']):continue
  g=LineString([(a['x'],a['y']),(b['x'],b['y'])]).buffer(max(a['width'],b['width'])/2)
  for idx in tree.query(g.buffer(.14)):
   o=obs[int(idx)]
   if a['layer']in o['layers']and g.distance(o['g'])<.12-1e-7:failures.append({'net':p['net'],'segment':k,'obstacle':o['id'],'gap_mm':g.distance(o['g'])})
# Preserve both new and already checked outer USB return corridors while restoring controls.
for t in [*paths,*[{'net':c.trace_nets[t['pcb_trace_id']],'route':t['route']}for t in c.j if t['type']=='pcb_trace'and c.trace_nets[t['pcb_trace_id']]in ['HUB_UPSTREAM_N','HUB_UPSTREAM_P']]]:
 for a,b in zip(t['route'],t['route'][1:]):
  if a['route_type']==b['route_type']=='wire'and a['layer']==b['layer']and a['layer']in ['top','bottom']:
   c.objects.append({'kind':'wire','id':'pair-reference-reservation','net':'GND_REFERENCE_RESERVATION','layers':{'inner1'if a['layer']=='top'else'inner2'},'g':LineString([(a['x'],a['y']),(b['x'],b['y'])]).buffer(max(a['width'],b['width'])/2+.15)})
restored=[];restore_failures=[]
if not failures:
 for tid,src,dst,width,maxvias in [('saved_phase_null_41_0',('U50',9),('R501',1),.1,0)]:
  net=c.trace_nets[tid];assert c.port_nets[src]==c.port_nets[dst]=={net}
  try:
   r=solve(c.objects,net,c.ports[src],c.ports[dst],['top','bottom']if maxvias else['top'],maxvias,width=width,bounds=(-18,5,-9,15),step=.05)
   restored.append({'replaces_track':tid,'net':net,'source':list(src),'destination':list(dst),'route':r});c.emit(r,net,'restored-'+tid);print('RESTORED',tid,flush=True)
  except Exception as e:restore_failures.append({'track':tid,'error':str(e)});print('RESTORE FAILED',tid,str(e),flush=True)
result={'restored_paths':restored,'restoration_failures':restore_failures,'status':'UNAPPLIED_PAIRED_GEOMETRY_REQUIRES_RESTORATION_NATIVE_REFERENCE_CAD_AND_SI_CHECKS','baseline_sha256':SHA,'proposed_component_translations_mm':moves,'proposed_removed_tracks':removed,'center_routes':{'bottom':bottom,'top':top},'pair_width_mm':.25,'pair_gap_mm':.15,'signal_via_pad_drill_mm':[.45,.3],'paths':paths,'copper_failures':failures,'carrier_changed':False}
(E/'paired-geometry-plan.json').write_text(json.dumps(result,indent=2)+'\n');print('PAIRED_GEOMETRY',len(paths),'FAILURES',len(failures),flush=True)
