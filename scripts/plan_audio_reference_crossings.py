"""Relocate three inner-layer crossings while freezing the checked USB pair.

Additive study plan only. Each original track's exact endpoints/net and wire
width are retained. New signal-reference shadows exclude later drill antipads.
"""
from pathlib import Path
import json,math
from shapely.geometry import LineString
from local_routing_context import Context
from local_copper_router import solve
R=Path(__file__).resolve().parents[1];D=R/'evidence/controller/audio-reference-crossings';D.mkdir(exist_ok=True)
parent=json.loads((D/'four-crossing-paths.json').read_text())
c=Context(R/'dist/audio-reference-crossings-four/circuit.json','ae8b84eefe7593a27b3d336aa960e11a606562a2c00a793fb92a76ac68d453c5')
keys={'saved_phase_null_12_7':'CTRL_HAPTIC_RIGHT_SCL','saved_phase_null_13_4':'CTRL_IMU_SDA'}
allkeys={**parent['removed_tracks'],**keys}
old={t['pcb_trace_id']:t for t in c.j if t['type']=='pcb_trace'and t['pcb_trace_id']in keys}
for k,n in keys.items():assert c.trace_nets[k]==n
c.objects=[o for o in c.objects if not any(o['id'].startswith(k+':')for k in keys)]
splices={}
for k,net in keys.items():
 t=old[k];vi=[i for i,q in enumerate(t['route'])if q['route_type']=='via'];anchor=17 if k=='saved_phase_null_12_7'else 54
 i,z=next((i,z)for i,z in zip(vi,vi[1:])if i<anchor<z);assert t['route'][i]['to_layer']==t['route'][z]['from_layer']=='inner2'
 splices[k]=(i,z)
 # All retained metal is an obstacle before ANY new section is planned.
 c.emit(t['route'][:i+1],net,'retained-prefix-'+k);c.emit(t['route'][z:],net,'retained-suffix-'+k)
for t in c.j:
 if t['type']!='pcb_trace'or not t['pcb_trace_id'].startswith('upstream_pair_'):continue
 for a,b in zip(t['route'],t['route'][1:]):
  if a['route_type']==b['route_type']=='wire'and a['layer']==b['layer']and(a['x'],a['y'])!=(b['x'],b['y']):
   c.objects.append({'kind':'wire','id':'new-pair-reference-reservation','g':LineString([(a['x'],a['y']),(b['x'],b['y'])]).buffer(max(a['width'],b['width'])/2+.23),'layers':{'inner1'if a['layer']=='top'else'inner2'},'net':'GND_REFERENCE_RESERVATION'})
paths=list(parent['paths']);trials=[]
def save():
 out={'status':'CROSSINGS_REQUIRE_NATIVE_REFERENCE_AND_ALL_OLD_NET_CHECKS'if len(paths)==len(allkeys) else'PARTIAL_UNAPPLIED_NO_NATIVE_COPPER_CHANGED','baseline_sha256':parent['baseline_sha256'],'planning_baseline_sha256':c.sha,'retained_checked_four_paths':True,'all_retained_prefixes_suffixes_and_barrels_reserved_before_search':True,'removed_tracks':allkeys,'paths':paths,'trials':trials,'all_other_saved_copper_frozen':True,'new_USB_reference_reservation_buffer_beyond_wire_halfwidth_mm':.23,'order_ready':False,'hardware_accepted':False}
 (D/'paths.json').write_text(json.dumps(out,indent=2)+'\n')
for k,net in keys.items():
 t=old[k];w=min(q['width']for q in t['route']if q['route_type']=='wire');winner=None
 target='inner2'
 i,z=splices[k];a=t['route'][i];b=t['route'][z];prefix=t['route'][:i+1];suffix=t['route'][z:]
 for layers,vc in [([target],0),([target,'top','bottom'],2),([target,'top','bottom'],4)]:
  try:r=solve(c.objects,net,(a['x'],a['y'],target),(b['x'],b['y'],target),layers,vc,width=w,bounds=(min(a['x'],b['x'])-5,min(a['y'],b['y'])-5,max(a['x'],b['x'])+5,max(a['y'],b['y'])+5),step=.1)
  except RuntimeError as e:trials.append({'track':k,'section':[i,z],'layers':layers,'maxvias':vc,'reason':str(e)});save();print(trials[-1],flush=True);continue
  route=prefix+r+suffix
  winner={'replaces_track':k,'net':net,'width_mm':w,'source_trace_id':t['source_trace_id'],'route':route,'replaced_original_route_node_range':[i+1,z-1],'retained_prefix_through_original_node':i,'retained_suffix_from_original_node':z,'before_vias':sum(q['route_type']=='via'for q in t['route']),'after_vias':sum(q['route_type']=='via'for q in route)};break
 if not winner:save();print('BLOCKED',k,flush=True);continue
 paths.append(winner);c.emit(winner['route'],net,'reference-crossing-'+k);save();print('RESTORED',k,'vias',winner['before_vias'],'->',winner['after_vias'],flush=True)
save()
