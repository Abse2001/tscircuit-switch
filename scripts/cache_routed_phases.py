"""Save already-validated phase routes for deterministic replay, without rerouting copper."""
from pathlib import Path
import json,re,collections,sys
r=Path(__file__).resolve().parents[1];path=r/(sys.argv[1] if len(sys.argv)>1 else 'dist/index/circuit.json');j=json.loads(path.read_text());plan=json.loads((r/'evidence/routing-plan.json').read_text());netphase={n:p['name'] for p in plan['phases'] for n in p['nets']};ns={n['source_net_id']:n['name'] for n in j if n['type']=='source_net'};st={n['source_trace_id']:n for n in j if n['type']=='source_trace'};sp={n['source_port_id']:n for n in j if n['type']=='source_port'};sc={n['source_component_id']:n['name'] for n in j if n['type']=='source_component'};pp={n['pcb_port_id']:n for n in j if n['type']=='pcb_port'};out=collections.defaultdict(list)
for t in j:
 if t['type']!='pcb_trace':continue
 nets=st[t['source_trace_id']].get('connected_source_net_ids',[]);names=[ns[n] for n in nets];name=ns.get(t.get('connection_name')) or next((n for n in names if n in netphase),None);assert name in netphase,(t['pcb_trace_id'],name)
 ids=[v for p in t['route'] for k,v in p.items() if k in ['start_pcb_port_id','end_pcb_port_id']];ids+=t.get('connectsTo',[]);anchor=next((pp[x] for x in ids if x in pp),None);assert anchor
 p=sp[anchor['source_port_id']];selector=f'.{sc[p["source_component_id"]]} > .pin{p["pin_number"]}'
 route=[{k:v for k,v in point.items() if k not in ['start_pcb_port_id','end_pcb_port_id']} for point in t['route']];out[netphase[name]].append({'connection':selector,'route':route})
assert sum(map(len,out.values()))==sum(x['type']=='pcb_trace' for x in j)
s=(r/'index.tsx').read_text()
for name,paths in out.items():
 pattern=r'(<autoroutingphase name="'+re.escape(name)+r'"[^\n]*?)(\s*/>)';matches=list(re.finditer(pattern,s));assert len(matches)==1
 def replace(m):
  head=re.sub(r' pcbTracePaths=\{.*\}$','',m[1]);return head+' pcbTracePaths={'+json.dumps(paths,separators=(',',':'))+'}'+m[2]
 s=re.sub(pattern,replace,s)
(r/'index.tsx').write_text(s);(r/'evidence/saved-routing-phases.json').write_text(json.dumps(out,indent=2)+'\n')
print('Saved',sum(map(len,out.values())),'routes across',len(out),'phases; replay and independent checks required')
