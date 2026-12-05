"""Independent geometry/netlist preservation gate for the named local clock rework."""
import json,hashlib,collections,sys,math
from pathlib import Path
from verify_display_relocation_scope import view,equal,specs,board_spec
R=Path(__file__).resolve().parents[1];d=R/(sys.argv[1] if len(sys.argv)>1 else 'dist/oscillator-cluster-rework');bp=R/'dist/manufacturer-cad-repair/circuit.json';old=json.loads(bp.read_bytes());raw=(d/'circuit.json').read_bytes();new=json.loads(raw);plan=json.load(open(R/'evidence/controller/oscillator-cluster-routes.json'));assert plan['status']=='ROUTED_NATIVE_CHECKS_REQUIRED';assert plan['baseline_sha256']==hashlib.sha256(bp.read_bytes()).hexdigest()
assert specs(old)==specs(new) and board_spec(old)==board_spec(new),'Changed part values/MPNs or board'
A,B=view(old),view(new);assert A[2]==B[2] and A[3]==B[3],'Changed port identities or source pin/net graph'
# Independent rotated-pad polygon proof uses the actual checker geometry helpers.
from contextlib import redirect_stdout
import io
saved=sys.argv;sys.argv=[sys.argv[0],str(d)]
with redirect_stdout(io.StringIO()):import analyze_ground_islands as a
sys.argv=saved
from shapely.affinity import rotate,translate
cs={x['source_component_id']:x['name'] for x in old if x['type']=='source_component'};pc={x['pcb_component_id']:x for x in old if x['type']=='pcb_component'};names={x['pcb_component_id']:cs.get(x['source_component_id']) for x in old if x['type']=='pcb_component'};newpads={x.get('pcb_smtpad_id',x.get('pcb_plated_hole_id')):x for x in new if x['type'] in ['pcb_smtpad','pcb_plated_hole']};count=0
for x in old:
 if x['type'] not in ['pcb_smtpad','pcb_plated_hole']:continue
 key=x.get('pcb_smtpad_id',x.get('pcb_plated_hole_id'));actual=newpads[key];name=names[x['pcb_component_id']];expected=a.pad_shape(x);c=plan['component_changes'].get(name)
 if c:
  p=pc[x['pcb_component_id']];expected=translate(rotate(expected,c['rotation']-p['rotation'],origin=(p['center']['x'],p['center']['y'])),c['center'][0]-p['center']['x'],c['center'][1]-p['center']['y']);count+=1
 else:assert equal({k:v for k,v in x.items() if not k.endswith('_id')},{k:v for k,v in actual.items() if not k.endswith('_id')}),('Unexpected pad change',name,key)
 assert expected.symmetric_difference(a.pad_shape(actual)).area<1e-7,('Unexpected rigid pad geometry',name,key)
 assert x['type']==actual['type'] and x['shape']==actual['shape'] and x.get('layer')==actual.get('layer') and x.get('is_covered_with_solder_mask')==actual.get('is_covered_with_solder_mask')
assert count==10 and len(newpads)==1369
assert A[1].keys()==B[1].keys()
for n,p in A[1].items():
 q=B[1][n];c=plan['component_changes'].get(n)
 if c:
  assert all(abs(q['center'][k]-v)<1e-7 for k,v in zip(['x','y'],c['center'])) and abs(q['rotation']-c['rotation'])<1e-7
  rotated=(c['rotation']-p['rotation'])%180!=0
  assert abs(q['width']-p['height' if rotated else 'width'])<1e-7 and abs(q['height']-p['width' if rotated else 'height'])<1e-7
 elif n.startswith('source_manually_placed_via_') and list(p['center'].values())==plan['ground_via_move']['old_xy']:assert list(q['center'].values())==plan['ground_via_move']['new_xy']
 else:assert equal(p,q),('Unexpected component change',n)
def contribution(route,net):
 wires=collections.Counter();vias=collections.Counter()
 for u,v in zip(route,route[1:]):
  if u['route_type']==v['route_type']=='wire' and u['layer']==v['layer'] and (u['x'],u['y'])!=(v['x'],v['y']):wires[((net,),u['layer'],u['width'],v['width'],*sorted(((u['x'],u['y']),(v['x'],v['y']))))]+=1
 for v in route:
  if v['route_type']=='via':vias[((net,),v['x'],v['y'],v['via_hole_diameter'],v['via_diameter'],('top','inner1','inner2','bottom'))]+=1
 return wires,vias
w,v=A[4].copy(),A[5].copy();oldtr={x['pcb_trace_id']:x for x in old if x['type']=='pcb_trace'}
for path in plan['paths']:
 tid=path['trace_id'];n=path['net']
 if tid in oldtr:
  ww,vv=contribution(oldtr[tid]['route'],n);w.subtract(ww);v.subtract(vv)
  if tid in ['saved_phase_null_4_13','saved_phase_null_4_14']:
   oldroute=oldtr[tid]['route'];ix=next(i for i,p in enumerate(oldroute) if p['route_type']=='via');suffix=oldroute[ix:] if tid.endswith('_14') else oldroute[ix+1:];assert path['route'][-len(suffix):]==suffix,'Lost long control suffix'
 ww,vv=contribution(path['route'],n);w.update(ww);v.update(vv)
m=plan['ground_via_move'];v[(('GND',),*m['old_xy'],.3,.45,('top','inner1','inner2','bottom'))]-=1;v[(('GND',),*m['new_xy'],.3,.45,('top','inner1','inner2','bottom'))]+=1
assert all(q>=0 for q in w.values()) and all(q>=0 for q in v.values()),'Removed copper outside the baseline';w=+w;v=+v;assert w==B[4],'Changed copper outside authored scope';assert v==B[5],'Changed via outside authored scope';assert [(n,t['route']) for n,t in A[6]]==[(n,t['route']) for n,t in B[6]],'Changed display ties'
sha=hashlib.sha256(raw).hexdigest();check=json.load(open(d/'independent-checks.json'));ground=json.load(open(d/'ground-islands.json'));audit=json.load(open(d/'inner-via-clearance.json'));accept=json.load(open(d/'acceptance.json'));assert all(x['input_sha256']==sha for x in [check,ground,audit]);assert accept['phase_candidate_passes'] and accept['selected_nets']==153 and accept['selected_pcb_ports']==749;assert ground['ground_ports']==343 and ground['disconnected_ground_ports']==0 and audit['below_requirement_pairs']==0
out={'status':'PASS','input_sha256':sha,'baseline_sha256':hashlib.sha256(bp.read_bytes()).hexdigest(),'rigidly_moved_parts':list(plan['component_changes']),'rigidly_moved_pads':count,'real_pads_total':len(newpads),'preserved_pin_nets_part_values':True,'preserved_all_copper_outside_authored_scope':True,'preserved_PLUS_MINUS_long_routes':True,'ground_ports_connected':343,'remaining_port_findings':accept['remaining_port_connectivity_findings'],'clock_operation_accepted':False,'hardware_accepted':False};(d/'bounded-cluster-verification.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out))
