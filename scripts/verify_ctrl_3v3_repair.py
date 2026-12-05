"""Bounded supply/capacitor/signal repair; requires physical DRC and ground continuity."""
import json,hashlib,collections,copy,sys
from pathlib import Path
from shapely.geometry import Point
from verify_display_relocation_scope import view,specs,board_spec,equal
R=Path(__file__).resolve().parents[1];d=R/'dist/ctrl-3v3-repair';bp=R/'dist/ctrl-3v3-local/circuit.json';old=json.loads(bp.read_bytes());raw=(d/'circuit.json').read_bytes();new=json.loads(raw);sha=hashlib.sha256(raw).hexdigest();placement=json.load(open(R/'evidence/controller/ctrl-3v3-placement-paths.json'));repair=json.load(open(R/'evidence/controller/ctrl-3v3-signal-repair-paths.json'))
assert placement['baseline_sha256']==repair['baseline_sha256']==hashlib.sha256(bp.read_bytes()).hexdigest();assert specs(old)==specs(new) and board_spec(old)==board_spec(new)
assert len(placement['paths'])==4 and len(repair['paths'])==2 and set(placement['component_changes'])=={'C604','C606'} and {c['trace_id'] for c in repair['signal_changes']}=={'saved_phase_null_4_16','saved_phase_null_5_1','saved_phase_null_62_2'}
A,B=view(old),view(new);assert A[2:4]==B[2:4],'Changed source port/net graph'
for key,p in A[0].items():
 q=p.copy();c=placement['component_changes'].get(key[0])
 if c:q['x']+=c['delta'][0];q['y']+=c['delta'][1]
 assert equal(q,B[0][key]),('Unexpected pad change',key)
for name,p in A[1].items():
 q=copy.deepcopy(p);c=placement['component_changes'].get(name)
 if c:
  for k in ['center','footprint_origin']:q[k]={'x':c['center'][0],'y':c['center'][1]}
 assert equal(q,B[1][name]),('Unexpected part change',name)
assert [(n,t['route']) for n,t in A[6]]==[(n,t['route']) for n,t in B[6]],'Changed display ties'
# Construct the exact expected conductor multiset from the explicitly authored changes.
expected=copy.deepcopy(old);changed={c['trace_id']:c for c in repair['signal_changes']};expected=[x for x in expected if x['type']!='pcb_via' or x.get('pcb_trace_id')not in changed]
for x in expected:
 if x['type']=='pcb_trace' and x['pcb_trace_id']in changed:x['route']=changed[x['pcb_trace_id']]['route']
sc={x['source_component_id']:x['name'] for x in old if x['type']=='source_component'};sp={(sc.get(x['source_component_id']),x.get('pin_number')):x['source_port_id'] for x in old if x['type']=='source_port'}
for i,p in enumerate(placement['paths']+repair['paths']):
 source=sp[tuple(p['source'])];t=next(t for t in old if t['type']=='source_trace' and source in t.get('connected_source_port_ids',[]));expected.append({'type':'pcb_trace','pcb_trace_id':'expected_'+str(i),'source_trace_id':t['source_trace_id'],'route':p['route']})
for t in [x for x in expected if x['type']=='pcb_trace' and (x['pcb_trace_id']in changed or x['pcb_trace_id'].startswith('expected_'))]:
 for i,v in enumerate(t['route']):
  if v['route_type']=='via':expected.append({'type':'pcb_via','pcb_via_id':'expected_'+t['pcb_trace_id']+'_'+str(i),'pcb_trace_id':t['pcb_trace_id'],'x':v['x'],'y':v['y'],'hole_diameter':v['via_hole_diameter'],'outer_diameter':v['via_diameter'],'layers':['top','inner1','inner2','bottom']})
E=view(expected);assert E[4:6]==B[4:6],'Conductor geometry differs outside authored scope'
for c in repair['signal_changes']:
 before=next(x['route'] for x in old if x.get('pcb_trace_id')==c['trace_id'] and x['type']=='pcb_trace');after=c['route']
 if c.get('prefix_cut_index')is not None:
  cut=c['prefix_cut_index'];assert after[-len(before[cut+1:]):]==before[cut+1:],'Changed retained signal suffix'
 elif c.get('start_index')is not None:
  a,b=c['start_index'],c['end_index'];assert after[:a]==before[:a] and after[-len(before[b+1:]):]==before[b+1:],'Changed copper outside signal segment'
checks=json.load(open(d/'independent-checks.json'));ground=json.load(open(d/'ground-islands.json'));audit=json.load(open(d/'inner-via-clearance.json'));cad=json.load(open(d/'cad-verification.json'));accept=json.load(open(d/'acceptance.json'));assert all(x['input_sha256']==sha for x in [checks,ground,audit,cad]);assert accept['phase_candidate_passes'] and ground['ground_ports']==343 and ground['disconnected_ground_ports']==0 and audit['below_requirement_pairs']==0;assert cad['actual_placed_meshes_loaded']==293 and cad['failed_mesh_loads']==0
plane=json.load(open(d/'power-plane-drill-clearance.json'));rail=json.load(open(d/'ctrl-3v3-islands.json'));dc=json.load(open(d/'local-escape-dc.json'));assert all(x['input_sha256']==sha for x in [plane,rail,dc]) and not plane['below_requirement'] and dc['passes_local_budget'];assert rail['rail_ports']==72 and rail['main_component_ports']==70 and rail['disconnected_rail_ports']==2
report={'status':'PASS_BOUNDED_SUPPLY_REPAIR','input_sha256':sha,'baseline_sha256':repair['baseline_sha256'],'moved_capacitors':placement['component_changes'],'added_power_routes':len(placement['paths'])+len(repair['paths']),'changed_signal_nets':[c['net'] for c in repair['signal_changes']],'other_copper_exactly_preserved':True,'source_pin_net_values_unchanged':True,'all_343_ground_pads_connected':True,'actual_CAD_meshes_loaded':293,'remaining_port_findings':accept['remaining_port_connectivity_findings'],'main_3v3_component_ports':70,'supply_ports_outside_main_component':2,'full_3v3_rail_accepted':False,'hardware_accepted':False};(d/'bounded-repair-verification.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report))
