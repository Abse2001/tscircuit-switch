"""Write a private geometric proposal for independent screening; not native output."""
from pathlib import Path
import json,hashlib
R=Path(__file__).resolve().parents[1];p=json.loads((R/'evidence/routing/outer-drill-repair/plan.json').read_text());raw=(R/'dist/hub-upstream-pair/circuit.json').read_bytes();assert hashlib.sha256(raw).hexdigest()==p['baseline_sha256'];j=json.loads(raw);paths={t['replaces_track']:t['route']for t in p['paths']}
ns={n['source_net_id']:n['name']for n in j if n['type']=='source_net'};st={t['source_trace_id']:t for t in j if t['type']=='source_trace'};nets={}
for t in j:
 if t['type']=='pcb_trace':
  s=t.get('source_trace_id');names=[ns[s]]if s in ns else[ns[n]for n in st.get(s,{}).get('connected_source_net_ids',[])];assert len(names)==1;nets[t['pcb_trace_id']]=names[0]
for t in j:
 if t['type']=='pcb_trace'and t['pcb_trace_id']in paths:t['route']=paths[t['pcb_trace_id']]
 elif t['type']=='pcb_via':
  net=nets.get(t.get('pcb_trace_id'),ns.get(t.get('source_net_id')))
  m=next((m for m in p['moves']if m['net']==net and abs(t['x']-m['from_xy_mm'][0])<1e-7 and abs(t['y']-m['from_xy_mm'][1])<1e-7),None)
  if m:t['x'],t['y']=m['to_xy_mm']
d=Path('/workspace/task-private/outer-drill-proposed');d.mkdir(parents=True,exist_ok=True);(d/'circuit.json').write_text(json.dumps(j,indent=2));print(d)
