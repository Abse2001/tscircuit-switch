"""Export board-frame routes for replay; replay plus independent checks remains mandatory.

Only supports this carrier's fixed root-board placement (no translated layout groups).
Branches may reference another port on the same named net. Core verifies that the
complete route graph reaches all phase terminals when the saved paths are replayed.
"""
from pathlib import Path
import json,sys,collections
r=Path(__file__).resolve().parents[1];j=json.loads((r/sys.argv[1]).read_text());plan=json.loads((r/sys.argv[2]).read_text());out=r/sys.argv[3];out.mkdir(parents=True,exist_ok=True)
sc={x['source_component_id']:x['name'] for x in j if x['type']=='source_component'};sp={x['source_port_id']:x for x in j if x['type']=='source_port'};pp={x['pcb_port_id']:x for x in j if x['type']=='pcb_port'};st={x['source_trace_id']:x for x in j if x['type']=='source_trace'};ns={x['source_net_id']:x['name'] for x in j if x['type']=='source_net'};np={n:p['name'] for p in plan['phases'] for n in p['nets']};netports=collections.defaultdict(set)
for t in st.values():
 for n in t.get('connected_source_net_ids',[]):netports[ns[n]].update(t.get('connected_source_port_ids',[]))
paths=collections.defaultdict(list)
for t in j:
 if t['type']!='pcb_trace':continue
 names=[ns[n] for n in st.get(t['source_trace_id'],{}).get('connected_source_net_ids',[])];name=ns.get(t.get('connection_name')) or next(iter(names),None) or ns.get(t['source_trace_id']);assert name in np,(t['pcb_trace_id'],name)
 ids=[v for p in t['route'] for k,v in p.items() if k in ['start_pcb_port_id','end_pcb_port_id']]+t.get('connectsTo',[]);port=next((sp[pp[x]['source_port_id']] for x in ids if x in pp),None)
 if port is None:port=sp[sorted(netports[name])[0]]
 selector=f'.{sc[port["source_component_id"]]} > .pin{port["pin_number"]}'
 route=[{k:v for k,v in p.items() if k not in ['start_pcb_port_id','end_pcb_port_id']} for p in t['route']]
 paths[np[name]].append({'connection':selector,'route':route})
for name,records in paths.items():(out/(name+'.paths.json')).write_text(json.dumps(records,separators=(',',':')))
print('Exported',sum(map(len,paths.values())),'routes across',len(paths),'phases; not an acceptance result')
