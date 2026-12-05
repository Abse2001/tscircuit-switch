"""Before planning, prove all staged copper except the four declared removals is intact."""
import json,hashlib,copy,math,gzip
from pathlib import Path
from verify_display_relocation_scope import view,specs,board_spec,equal
R=Path(__file__).resolve().parents[1];d=R/'dist/controller-usb-placement';raw=(d/'circuit.json').read_bytes();old=json.load(open(R/'dist/hub-local-bulk/circuit.json'));new=json.loads(raw);plan=json.load(open(R/'evidence/controller/usb-placement/placement.json'));moves={p['name']:p for p in plan['parts']};removed=set(plan['replaced_trace_candidates']);A,B=view(old),view(new)
assert specs(old)==specs(new)and board_spec(old)==board_spec(new)and A[2:4]==B[2:4]and A[6]==B[6]
expected=[x for x in old if not(x['type']=='pcb_trace'and x['pcb_trace_id']in removed or x['type']=='pcb_via'and x.get('pcb_trace_id')in removed)];E=view(expected);assert E[4:6]==B[4:6]
changed=0
for k,p in A[0].items():
 q=copy.deepcopy(p)
 if k[0]in moves:
  m=moves[k[0]];o=A[1][k[0]];x,y=o['center']['x'],o['center']['y'];a=math.radians(m['rotation']-o['rotation']);co,si=math.cos(a),math.sin(a);px,py=p['x']-x,p['y']-y;q['x']=m['xy'][0]+co*px-si*py;q['y']=m['xy'][1]+si*px+co*py
  if abs(si)>.5:q['width'],q['height']=p['height'],p['width']
  changed+=1
 assert equal(q,B[0][k]),k
assert changed==6
for name,c in A[1].items():
 q=copy.deepcopy(c)
 if name in moves:
  m=moves[name];q['center']=dict(zip(['x','y'],m['xy']));q['footprint_origin']=q['center'].copy()
  if (m['rotation']-c['rotation'])%180:q['width'],q['height']=c['height'],c['width']
  q['rotation']=m['rotation']
 assert equal(q,B[1][name]),name
assert sum(x['type']=='pcb_trace'for x in new)==437 and sum(x['type']=='pcb_via'for x in new)==438
hard=[x for x in new if x['type'].endswith('_error')and x['type']not in ['pcb_port_not_connected_error','pcb_autorouting_error']];assert not hard
sha=hashlib.sha256(raw).hexdigest();out={'status':'PASS_STAGED_GEOMETRY_ONLY_NOT_ROUTED_BOARD','input_sha256':sha,'baseline_sha256':plan['baseline_sha256'],'exact_declared_removed_trace_ids':sorted(removed),'all_other_copper_exact':True,'logical_design_and_parts_unchanged':True,'moved_parts':list(moves),'rigid_transformed_pads':6,'native_hard_errors':0,'tracks':437,'vias':438,'remaining_native_findings_not_acceptance':sum(x['type']=='pcb_port_not_connected_error'for x in new),'hardware_accepted':False};(d/'placement-stage-proof.json').write_text(json.dumps(out,indent=2)+'\n');folder=R/'evidence/controller/usb-placement';(folder/'placement-stage.circuit.json.gz').write_bytes(gzip.compress(raw,mtime=0));print(json.dumps(out,indent=2))
