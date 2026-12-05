"""Report current physical terminals and unresolved native connectivity by named net."""
from pathlib import Path
import json,collections,hashlib
r=Path(__file__).resolve().parents[1];raw=(r/'dist/index/circuit.json').read_bytes();j=json.loads(raw);sc={x['source_component_id']:x['name'] for x in j if x['type']=='source_component'};sp={x['source_port_id']:x for x in j if x['type']=='source_port'};pp={x['pcb_port_id']:x for x in j if x['type']=='pcb_port'};ns={x['source_net_id']:x['name'] for x in j if x['type']=='source_net'};pn=collections.defaultdict(set)
for t in j:
 if t['type']=='source_trace':
  for p in t.get('connected_source_port_ids',[]):pn[p].update(ns[n] for n in t.get('connected_source_net_ids',[]))
errors=[x for x in j if x['type']=='pcb_port_not_connected_error'];bad={p for e in errors for p in e['pcb_port_ids']};nets=collections.defaultdict(list)
for p in pp.values():
 s=sp[p['source_port_id']]
 if s['source_component_id'] not in sc:continue
 for n in pn[s['source_port_id']]:nets[n].append({'component':sc[s['source_component_id']],'pin':s.get('pin_number'),'name':s['name'],'pcb_port_id':p['pcb_port_id'],'x':p['x'],'y':p['y'],'unconnected':p['pcb_port_id'] in bad})
rows=[]
for name,terminals in sorted(nets.items()):
 if not any(p['unconnected'] for p in terminals):continue
 rows.append({'net':name,'terminal_count':len(terminals),'unconnected_terminals':sum(p['unconnected'] for p in terminals),'review_kind':'Single physical endpoint: investigate missing component/interface, do not invent a route' if len(terminals)==1 else 'Multiple endpoints: electrical/power/timing review plus routing required','terminals':terminals})
out={'input_sha256':hashlib.sha256(raw).hexdigest(),'native_unconnected_findings':len(errors),'unique_unconnected_pcb_ports':len(bad),'open_named_nets':len(rows),'single_terminal_open_nets':sum(x['terminal_count']==1 for x in rows),'multi_terminal_open_nets':sum(x['terminal_count']>1 for x in rows),'hardware_accepted':False,'nets':rows};(r/'dist/open-net-review.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps({k:v for k,v in out.items() if k!='nets'},indent=2))
