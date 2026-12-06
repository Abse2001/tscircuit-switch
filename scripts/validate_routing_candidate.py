import json,hashlib,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];directory=ROOT/(sys.argv[1] if len(sys.argv)>1 else 'dist/routing-candidate');raw=(directory/'circuit.json').read_bytes();j=json.loads(raw);checks=json.loads((directory/'independent-checks.json').read_text())
assert checks['input_sha256']==hashlib.sha256(raw).hexdigest(),'Stale independent checks'
plan=json.loads((ROOT/(sys.argv[2] if len(sys.argv)>2 else 'evidence/routing-plan.json')).read_text());selected={n for p in plan['phases'] for n in p['nets']}
cs={c['source_component_id']:c for c in j if c['type']=='source_component'};ps={p['source_port_id']:p for p in j if p['type']=='source_port'};ns={n['source_net_id']:n['name'] for n in j if n['type']=='source_net'};pn={}
for t in j:
 if t['type']=='source_trace':
  for p in t.get('connected_source_port_ids',[]):pn.setdefault(p,set()).update(ns[n] for n in t.get('connected_source_net_ids',[]))
selected_ports={p['pcb_port_id'] for p in j if p['type']=='pcb_port' and selected.intersection(pn.get(p['source_port_id'],set()))}
unconnected=[x for x in checks['routing'] if x['type']=='pcb_port_not_connected_error'];bad_ports={p for x in unconnected for p in x['pcb_port_ids']}
errors=[x for x in checks['routing']+checks['placement'] if x['type'].endswith('_error') and x['type']!='pcb_port_not_connected_error']
vias=[v for v in j if v['type']=='pcb_via'];bad_vias=[v for v in vias if abs(v['hole_diameter']-.3)>1e-7 or abs(v['outer_diameter']-.45)>1e-7 or set(v['layers'])!={'top','inner1','inner2','bottom'}]
report={'input_sha256':hashlib.sha256(raw).hexdigest(),'selected_nets':len(selected),'selected_pcb_ports':len(selected_ports),'selected_unconnected_ports':sorted(selected_ports & bad_ports),'independent_drc_errors':errors,'invalid_economy_vias':bad_vias,'pcb_traces':sum(x['type']=='pcb_trace' for x in j),'vias':len(vias),'remaining_port_connectivity_findings':len(unconnected),'complete_board_accepted':False}
report['phase_candidate_passes']=not errors and not bad_vias and not report['selected_unconnected_ports']
(directory/'acceptance.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps({k:v for k,v in report.items() if k not in ('independent_drc_errors','invalid_economy_vias')},indent=2))
assert report['phase_candidate_passes'],'Candidate requires correction; do not promote'
