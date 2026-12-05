"""Candidate-only gate for exactly two documented PCIe control net joins."""
from pathlib import Path
import json,gzip,hashlib,collections,sys
r=Path(__file__).resolve().parents[1];d=r/(sys.argv[1] if len(sys.argv)>1 else 'dist/pcie-controls');raw=(d/'circuit.json').read_bytes();after=json.loads(raw);base=gzip.decompress((r/'evidence/pcie/pre-controls-1.0.10.circuit.json.gz').read_bytes());before=json.loads(base);plan=json.loads((r/'evidence/pcie-controls-plan.json').read_text());assert hashlib.sha256(base).hexdigest()==plan['baseline_circuit_sha256']
allowed={(x['component'],x['pin']):(x['old_net'],x['new_net']) for x in plan['intentional_pin_net_changes']}
def extract(j):
 cs={x['source_component_id']:x for x in j if x['type']=='source_component'};ps={x['source_port_id']:x for x in j if x['type']=='source_port'};pp={x['pcb_port_id']:x for x in j if x['type']=='pcb_port'};ns={x['source_net_id']:x['name'] for x in j if x['type']=='source_net'};pn=collections.defaultdict(set);pads={}
 for t in j:
  if t['type']=='source_trace':
   for k in t.get('connected_source_port_ids',[]):pn[k].update(ns[n] for n in t.get('connected_source_net_ids',[]))
 for pad in j:
  if pad['type'] not in ['pcb_smtpad','pcb_plated_hole']:continue
  p=ps[pp[pad['pcb_port_id']]['source_port_id']];key=(cs[p['source_component_id']]['name'],p['pin_number']);pads[key]=(pad,pn[p['source_port_id']])
 return pads,{c['name']:c for c in cs.values()}
def clean(x):return {k:v for k,v in x.items() if not k.endswith('_id') and k!='subcircuit_connectivity_map_key'}
a,ac=extract(before);b,bc=extract(after);pd=json.loads((r/'evidence/usb-pd/carrier-additions.json').read_text()) if '--usb-pd' in sys.argv else {'pad_keys':[],'components':[],'added_ground_ports':0}
assert not a.keys()-b.keys() and b.keys()-a.keys()=={tuple(k) for k in pd['pad_keys']}
assert not ac.keys()-bc.keys() and bc.keys()-ac.keys()==set(pd['components'])
expected_ground_ports=334+pd['added_ground_ports']
changed=[]
for key,(old,oldnets) in a.items():
 new,newnets=b[key];assert clean(old)==clean(new),(key,'geometry')
 if key in allowed:
  assert (oldnets,newnets)==({allowed[key][0]},{allowed[key][1]}),(key,oldnets,newnets);changed.append(key)
 else:assert oldnets==newnets,(key,'unexpected net change')
assert len(changed)==2
for name,c in ac.items():
 for k in ['ftype','resistance','capacitance','inductance','manufacturer_part_number','supplier_part_numbers']:assert c.get(k)==bc[name].get(k),(name,k)
assert next(x for x in before if x['type']=='pcb_board')['outline']==next(x for x in after if x['type']=='pcb_board')['outline']
def routes(j):return collections.Counter(json.dumps([{k:v for k,v in p.items() if k not in ['start_pcb_port_id','end_pcb_port_id']} for p in t['route']],sort_keys=True) for t in j if t['type']=='pcb_trace')
from audio_rework_allowances import allowed_trace_counts,allowed_via_counts
allowed_audio=allowed_trace_counts(before,'--audio-rework' in sys.argv)
assert not (routes(before)-allowed_audio)-routes(after),'Unapproved prior trace copper changed'
check=json.loads((d/'independent-checks.json').read_text());ground=json.loads((d/'ground-islands.json').read_text());accept=json.loads((d/'acceptance.json').read_text());sha=hashlib.sha256(raw).hexdigest();assert check['input_sha256']==ground['input_sha256']==sha;assert accept['phase_candidate_passes'];assert ground['ground_ports']==expected_ground_ports and ground['disconnected_ground_ports']==0
out={'result':'PASS','input_sha256':sha,'baseline_sha256':hashlib.sha256(base).hexdigest(),'exact_pin_net_changes':plan['intentional_pin_net_changes'],'unchanged_pad_geometry':len(a),'prior_traces_preserved':sum((routes(before)-allowed_audio).values()),'all_other_pin_nets_and_values_unchanged':True,'ground_ports_connected':expected_ground_ports,'intentionally_reworked_audio_branches':sum(allowed_audio.values()),'hardware_accepted':False,'remaining':['SSD supply, reference clock, high-speed routing, firmware, mating and complete-board qualification']};(d/'pcie-controls-verification.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
