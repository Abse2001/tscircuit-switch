"""Shared physical inputs for bounded oscillator routing. No source/copper mutation."""
import analyze_ground_islands as a
import json,hashlib
from shapely.geometry import Point,Polygon
from shapely.affinity import rotate,translate
j=a.j;R=a.r;ns=a.ns;cs={x['source_component_id']:x['name'] for x in j if x['type']=='source_component'};pcs={x['pcb_component_id']:x for x in j if x['type']=='pcb_component'};st={x['source_trace_id']:x for x in j if x['type']=='source_trace'}
def net(t):
 s=t.get('source_trace_id');n=(ns[s],) if s in ns else tuple(sorted(ns[n] for n in st.get(s,{}).get('connected_source_net_ids',[])));assert len(n)==1;return n[0]
trace={x['pcb_trace_id']:x for x in j if x['type']=='pcb_trace'};tn={k:net(t) for k,t in trace.items()};pn={p:next(iter(n)) for p,n in a.pn.items() if len(n)==1}
changes={'C602':{'center':[-1.3,-23.0],'rotation':180},'C608':{'center':[.6,-23.0],'rotation':0},'R602':{'center':[0,-24.1],'rotation':180},'Y60':{'center':[.3,-26.5],'rotation':0}}
ground_move={'old_xy':[.8,-23.8201],'new_xy':[1.925,-23.9951]}
wire=lambda x,y,l='top':{'route_type':'wire','x':x,'y':y,'width':.1,'layer':l}
def via(x,y,f,t):return {'route_type':'via','x':x,'y':y,'from_layer':f,'to_layer':t,'via_diameter':.45,'via_hole_diameter':.3}
def moved(g,pc,name):
 if name not in changes:return g
 c=changes[name];return translate(rotate(g,c['rotation']-pc['rotation'],origin=(pc['center']['x'],pc['center']['y'])),c['center'][0]-pc['center']['x'],c['center'][1]-pc['center']['y'])
objects=[];courts=[]
for x in j:
 if x['type'] in ['pcb_smtpad','pcb_plated_hole']:
  pc=pcs[x['pcb_component_id']];name=cs.get(pc['source_component_id']);sp=a.pp.get(x.get('pcb_port_id'),{}).get('source_port_id');objects.append({'kind':'pad','id':x.get('pcb_smtpad_id',x.get('pcb_plated_hole_id')),'g':moved(a.pad_shape(x),pc,name),'layers':set(x.get('layers',[x.get('layer')])),'net':pn.get(sp)})
 elif x['type']=='pcb_via' and x.get('pcb_trace_id') not in tn:
  assert ns.get(x.get('source_net_id'))=='GND';pos=[x['x'],x['y']];pos=ground_move['new_xy'] if pos==ground_move['old_xy'] else pos;objects.append({'kind':'via','id':x['pcb_via_id'],'g':Point(*pos).buffer(.225),'layers':set(x['layers']),'net':'GND'})
 elif x['type']=='pcb_courtyard_outline':
  pc=pcs[x['pcb_component_id']];name=cs.get(pc['source_component_id']);g=Polygon([(p['x'],p['y']) for p in x['outline']]);courts.append((name,moved(g,pc,name),x['layer']))
if __name__=='__main__':
 conflicts=[]
 for i,(name,g,l) in enumerate(courts):
  for other,gg,ll in courts[i+1:]:
   if l==ll and (name in changes or other in changes) and g.intersection(gg).area>1e-8:conflicts.append([name,other])
 report={'status':'COURTYARD_SCREEN_PASS' if not conflicts else 'REJECTED','baseline_sha256':hashlib.sha256((a.directory/'circuit.json').read_bytes()).hexdigest(),'component_changes':changes,'ground_via_move':ground_move,'courtyard_conflicts':conflicts,'limits':'Local path search, native checks, ground connectivity, exact scope and actual CAD transform verification remain mandatory','hardware_accepted':False};(R/'evidence/controller/oscillator-cluster-part-plan.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report))
