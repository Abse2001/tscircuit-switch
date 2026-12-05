"""Screen R602 relocation with a bounded reset-prefix escape; keep C602 unchanged."""
import analyze_ground_islands as a
import json,hashlib,math
from shapely.geometry import Point,LineString
from shapely.affinity import rotate,translate
from shapely.strtree import STRtree
j=a.j;R=a.r;cs={x['source_component_id']:x['name'] for x in j if x['type']=='source_component'};pcs={x['pcb_component_id']:x for x in j if x['type']=='pcb_component'};pc=next(x for x in pcs.values() if cs.get(x['source_component_id'])=='R602');pads=[x for x in j if x['type']=='pcb_smtpad' and x['pcb_component_id']==pc['pcb_component_id']]
run=next(x for x in j if x['type']=='pcb_trace' and x['pcb_trace_id']=='saved_phase_null_61_1');oldroute=run['route'];ix=next(i for i,p in enumerate(oldroute) if p['route_type']=='via');assert ix==12;assert oldroute[0]['x']==1.799844
point=lambda x,y,l:{'route_type':'wire','x':x,'y':y,'width':.1,'layer':l}
via={**oldroute[ix],'x':2.3,'y':-22.3,'from_layer':'top','to_layer':'inner2'}
newroute=[oldroute[0],point(1.799844,-22.03,'top'),point(2.3,-22.3,'top'),via,point(2.3,-22.3,'inner2'),point(oldroute[ix]['x'],oldroute[ix]['y'],'inner2'),{**oldroute[ix],'from_layer':'inner2'},*oldroute[ix+1:]]
obs=[]
for x in j:
 if x['type'] in ['pcb_smtpad','pcb_plated_hole'] and x['pcb_component_id']!=pc['pcb_component_id'] and 'top' in x.get('layers',[x.get('layer')]):obs.append(a.pad_shape(x).buffer(.150001))
 elif x['type']=='pcb_via':obs.append(Point(x['x'],x['y']).buffer(x['outer_diameter']/2+.150001))
 elif x['type']=='pcb_trace':
  route=newroute if x['pcb_trace_id']==run['pcb_trace_id'] else x['route']
  for u,v in zip(route,route[1:]):
   if u['route_type']==v['route_type']=='wire' and u['layer']==v['layer']=='top':obs.append(LineString([(u['x'],u['y']),(v['x'],v['y'])]).buffer(max(u['width'],v['width'])/2+.120001))
obs.append(Point(2.3,-22.3).buffer(.225+.150001));tree=STRtree(obs);choices=[]
for x_tick in range(60,131,2):
 for y_tick in range(2220,2241):
  x,y=x_tick/100,-y_tick/100;gs=[translate(rotate(a.pad_shape(p),90,origin=(pc['center']['x'],pc['center']['y'])),x-pc['center']['x'],y-pc['center']['y']) for p in pads]
  if any(any(g.intersects(obs[int(k)]) for k in tree.query(g)) for g in gs):continue
  choices.append({'center':[x,y],'rotation':0,'XOUT_pad1':[x-.432816,y],'XTAL_OUT_pad2':[x+.432816,y],'score':math.hypot(x-.432816+.200152,y+21.425063)})
assert choices,'No screened resistor position';choices.sort(key=lambda c:c['score']);out={'status':'PROVISIONAL_LOCAL_REWORK_NOT_HARDWARE_ACCEPTED','baseline_sha256':hashlib.sha256((a.directory/'circuit.json').read_bytes()).hexdigest(),'component':'R602','old_center':pc['center'],'old_rotation':pc['rotation'],'candidate':choices[0],'reset_trace':'saved_phase_null_61_1','old_reset_prefix':oldroute[:ix+1],'new_reset_route':newroute,'scope':'R602 rigid rotation/translation and only the CTRL_RUN prefix before its first existing via; one new full-stack .45/.30 via. All capacitors/crystal and all other copper preserved.','screen':'Moved top pads versus top pads .15, full-stack vias .15 and top wires .12; new reset copper, courtyard, ground and oscillator checks still required','hardware_accepted':False};(R/'evidence/controller/oscillator-local-placement-plan.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out['candidate']))
