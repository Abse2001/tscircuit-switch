"""Preserve the full carrier and require short top-layer codec bypass connections."""
from pathlib import Path
import sys,json,collections,hashlib,math,gzip
r=Path(__file__).resolve().parents[1]
rework='--dac-rework' in sys.argv
if rework:sys.argv.remove('--dac-rework')
if len(sys.argv)==1:sys.argv.append('dist/audio-dac-rework' if rework else 'dist/audio-short-decoupling')
def read(p):
 raw=gzip.decompress(p.read_bytes()) if p.suffix=='.gz' else p.read_bytes();j=json.loads(raw);cs={x['source_component_id']:x for x in j if x['type']=='source_component'};sp={x['source_port_id']:x for x in j if x['type']=='source_port'};pp={x['pcb_port_id']:x for x in j if x['type']=='pcb_port'};ns={x['source_net_id']:x['name'] for x in j if x['type']=='source_net'};pcs={x['pcb_component_id']:x for x in j if x['type']=='pcb_component'};nets=collections.defaultdict(set);pads={}
 for t in j:
  if t['type']=='source_trace':
   for port in t.get('connected_source_port_ids',[]):nets[port].update(ns[n] for n in t.get('connected_source_net_ids',[]))
 for pad in j:
  if pad['type'] not in ['pcb_smtpad','pcb_plated_hole']:continue
  port=sp[pp[pad['pcb_port_id']]['source_port_id']];ref=cs[port['source_component_id']]['name'];key=(ref,port['pin_number']);assert key not in pads,key;pads[key]=(pad,nets[port['source_port_id']],pcs[pad['pcb_component_id']])
 return j,pads,{c['name']:c for c in cs.values()},hashlib.sha256(raw).hexdigest()
clean=lambda x:{k:v for k,v in x.items() if not k.endswith('_id') and k!='subcircuit_connectivity_map_key'}
def traces(j):return collections.Counter(json.dumps([{k:v for k,v in p.items() if k not in ['start_pcb_port_id','end_pcb_port_id']} for p in x['route']],sort_keys=True) for x in j if x['type']=='pcb_trace')
d=r/sys.argv[1]
before,a,ac,bsha=read(r/'evidence/audio/pre-audio-1.0.13.circuit.json.gz');after,b,bc,asha=read(d/'circuit.json')
assert bsha=='7807b9d4101cf95278bfb1d18cddd64a1369d17b71711f732b505c83e50a4f49'
assert a.keys()==b.keys() and ac.keys()==bc.keys()
assert next(x for x in before if x['type']=='pcb_board')['outline']==next(x for x in after if x['type']=='pcb_board')['outline']
checks=json.loads((d/'independent-checks.json').read_text());ground=json.loads((d/'ground-islands.json').read_text());assert checks['input_sha256']==ground['input_sha256']==asha
assert not [e for e in checks['routing']+checks['placement'] if e['type'].endswith('_error') and e['type']!='pcb_port_not_connected_error']
assert ground['ground_ports']==343 and ground['disconnected_ground_ports']==0
for key,(pad,nets,pc) in a.items():
 new,nn,npc=b[key];assert clean(pad)==clean(new) and nets==nn,(key,'prior geometry/net')
for ref,c in ac.items():
 for k in ['ftype','resistance','capacitance','inductance','manufacturer_part_number','supplier_part_numbers']:assert c.get(k)==bc[ref].get(k),(ref,k)
allowed=collections.Counter()
if rework:
 spec=json.loads((r/'evidence/audio/intentional-dac-r-rework.json').read_text());assert spec['baseline_sha256']==bsha
 allowed=collections.Counter(json.dumps(route,sort_keys=True) for route in spec['prior_trace_routes']);assert sum(allowed.values())==4
 assert not allowed-traces(before),'Allowed change is not in the pinned baseline'
assert not (traces(before)-allowed)-traces(after),'Unapproved prior trace copper changed'
def vias(j):return collections.Counter(json.dumps({k:x[k] for k in ['x','y','hole_diameter','outer_diameter','layers']},sort_keys=True) for x in j if x['type']=='pcb_via')
allowed_vias=collections.Counter()
if rework:
 positions={(p['x'],p['y']) for route in spec['prior_trace_routes'] for p in route if p['route_type']=='via'}
 for t in before:
  if t['type']=='pcb_trace' and json.dumps([{k:v for k,v in p.items() if k not in ['start_pcb_port_id','end_pcb_port_id']} for p in t['route']],sort_keys=True) not in allowed:
   positions-={(p['x'],p['y']) for p in t['route'] if p['route_type']=='via'}
 allowed_vias=vias([v for v in before if v['type']=='pcb_via' and (v['x'],v['y']) in positions])
assert not (vias(before)-allowed_vias)-vias(after),'Unapproved prior via copper changed'
from reconstructed_selection_gate import selected_count
accept=json.loads((d/'acceptance.json').read_text());assert accept['phase_candidate_passes'] and accept['selected_nets']==selected_count(141,d,'--reconstructed-controls' in sys.argv)
# Two-endpoint bypass connections must stay local. This is a geometric screen,
# not an inductance/return-plane or analog performance qualification.
local=[]
for cap,pin in [('C700',5),('C701',15),('C702',19),('C703',21),('C704',26)]:
 assert math.isclose(bc[cap]['capacitance'],1e-6,rel_tol=1e-9)
 cp=b[(cap,1)][0];up=b[('U70',pin)][0]
 candidates=[]
 for t in after:
  if t['type']!='pcb_trace':continue
  pts=t['route']
  if not pts:continue
  endpoints=[(pts[0]['x'],pts[0]['y']),(pts[-1]['x'],pts[-1]['y'])]
  if not (any(math.dist(x,(cp['x'],cp['y']))<.001 for x in endpoints) and any(math.dist(x,(up['x'],up['y']))<.001 for x in endpoints)):continue
  assert all(p['route_type']=='wire' and p['layer']=='top' and p['width']>=.2-1e-8 for p in pts),(cap,'Nonlocal layer/width')
  length=sum(math.dist((x['x'],x['y']),(y['x'],y['y'])) for x,y in zip(pts,pts[1:]));assert length<=3,(cap,length)
  candidates.append(length)
 assert len(candidates)==1,(cap,'No unique direct bypass branch',candidates)
 local.append({'capacitor':cap,'chip_pin':pin,'length_mm':candidates[0],'width_mm':.2,'layer':'top','vias':0})
out={'status':'PASS','baseline_sha256':bsha,'candidate_sha256':asha,'unchanged_pad_shapes_and_pin_nets':len(a),'prior_traces_preserved':sum(traces(before).values())-sum(allowed.values()),'intentionally_replaced_DAC_R_branches':sum(allowed.values()),'prior_vias_required_unchanged':sum(vias(before).values())-sum(allowed_vias.values()),'exclusive_DAC_R_vias_allowed_to_change':sum(allowed_vias.values()),'local_bypass_routes':local,'selected_nets':accept['selected_nets'],'selected_ports':accept['selected_pcb_ports'],'remaining_unconnected_findings':accept['remaining_port_connectivity_findings'],'hardware_accepted':False,'remaining':['Ground return inductance, effective capacitance and analog noise qualification','USB data, clock, port power, suspend and real audio operation','All other complete-board qualification blockers']}
(d/'audio-preservation-verification.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
