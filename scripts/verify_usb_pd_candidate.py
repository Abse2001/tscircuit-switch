"""Strict addition-only gate for the ten USB-C controller support components."""
from pathlib import Path
import json,collections,hashlib,sys,math,gzip
r=Path(__file__).resolve().parents[1];d=r/(sys.argv[1] if len(sys.argv)>1 else 'dist/usb-pd-placement')
placement=json.loads((r/'evidence/usb-pd/support-placement.json').read_text());locations=placement['locations'];rotations=placement['rotations']
def read(p):
 raw=gzip.decompress(p.read_bytes()) if p.suffix=='.gz' else p.read_bytes();j=json.loads(raw);cs={x['source_component_id']:x for x in j if x['type']=='source_component'};sp={x['source_port_id']:x for x in j if x['type']=='source_port'};pp={x['pcb_port_id']:x for x in j if x['type']=='pcb_port'};ns={x['source_net_id']:x['name'] for x in j if x['type']=='source_net'};pcs={x['pcb_component_id']:x for x in j if x['type']=='pcb_component'};nets=collections.defaultdict(set);pads={}
 for t in j:
  if t['type']=='source_trace':
   for port in t.get('connected_source_port_ids',[]):nets[port].update(ns[n] for n in t.get('connected_source_net_ids',[]))
 for pad in j:
  if pad['type'] not in ['pcb_smtpad','pcb_plated_hole']:continue
  port=sp[pp[pad['pcb_port_id']]['source_port_id']];ref=cs[port['source_component_id']]['name'];key=(ref,port['pin_number']);assert key not in pads,key;pads[key]=(pad,nets[port['source_port_id']],pcs[pad['pcb_component_id']])
 return j,pads,{c['name']:c for c in cs.values()},hashlib.sha256(raw).hexdigest()
before,a,ac,bsha=read(r/'evidence/usb-pd/pre-pd-1.0.11.circuit.json.gz');after,b,bc,asha=read(d/'circuit.json');fixture,f,fc,fsha=read(r/'evidence/usb-pd/support-fixture.circuit.json.gz')
spec=json.loads((r/'evidence/usb-pd/carrier-additions.json').read_text());assert bsha==spec['baseline_sha256'] and fsha==spec['fixture_sha256']
assert set(b)-set(a)==set(f) and not set(a)-set(b);assert set(bc)-set(ac)==set(fc)==set(locations);assert len(a)==1326 and len(f)==43
clean=lambda x:{k:v for k,v in x.items() if not k.endswith('_id') and k!='subcircuit_connectivity_map_key'}
for key,(pad,nets,pc) in a.items():
 new,nn,npc=b[key];assert clean(pad)==clean(new),(key,'prior pad changed');assert nets==nn,(key,'prior net changed')
for key,(pad,nets,pc) in f.items():
 new,nn,npc=b[key];assert nets==nn,(key,'support pin net');ref,pin=key;target=locations[ref];assert math.dist(target,(npc['center']['x'],npc['center']['y']))<1e-7
 expected=clean(pad);dx=target[0]-pc['center']['x'];dy=target[1]-pc['center']['y']
 assert pad['shape'] in ['rect','pill'],('Unreviewed addition shape',key)
 theta=math.radians(rotations[ref]);ox=pad['x']-pc['center']['x'];oy=pad['y']-pc['center']['y'];expected['x']=target[0]+ox*math.cos(theta)-oy*math.sin(theta);expected['y']=target[1]+ox*math.sin(theta)+oy*math.cos(theta);actual=clean(new)
 for k in expected:
  if k in ['x','y']:assert abs(expected[k]-actual[k])<1e-7,(key,k)
  else:assert expected[k]==actual[k],(key,k)
for ref,c in {**ac,**fc}.items():
 for k in ['ftype','resistance','capacitance','inductance','manufacturer_part_number','supplier_part_numbers']:assert c.get(k)==bc[ref].get(k),(ref,k)
def traces(j):return collections.Counter(json.dumps([{k:v for k,v in p.items() if k not in ['start_pcb_port_id','end_pcb_port_id']} for p in x['route']],sort_keys=True) for x in j if x['type']=='pcb_trace')
from audio_rework_allowances import allowed_trace_counts,allowed_via_counts
allowed_audio=allowed_trace_counts(before,'--audio-rework' in sys.argv)
assert not (traces(before)-allowed_audio)-traces(after),'Unapproved prior trace copper changed'
assert next(x for x in before if x['type']=='pcb_board')['outline']==next(x for x in after if x['type']=='pcb_board')['outline']
checks=json.loads((d/'independent-checks.json').read_text());ground=json.loads((d/'ground-islands.json').read_text());assert checks['input_sha256']==ground['input_sha256']==asha
errors=[e for e in checks['routing']+checks['placement'] if e['type'].endswith('_error') and e['type']!='pcb_port_not_connected_error']
assert not errors,errors
assert ground['ground_ports']==343 and ground['disconnected_ground_ports']==0,ground['ground_port_components']
out={'status':'PASS: addition-only geometry and physical connectivity checks','input_sha256':asha,'baseline_sha256':bsha,'support_fixture_sha256':fsha,'added_components':10,'added_pads':43,'original_pads_unchanged':len(a),'original_trace_copper_preserved':sum((traces(before)-allowed_audio).values()),'all_original_pin_nets_and_values_preserved':True,'ground_ports_connected':343,'placement_mm':locations,'intentionally_reworked_audio_branches':sum(allowed_audio.values()),'hardware_accepted':False,'remaining':['Complete power path, current-limit, CC ESD, discharge and AON supply','MCU control routing, NVM configuration and cold-start tests','All existing carrier/display/high-speed/mechanical qualification blockers']};(d/'addition-verification.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps({k:v for k,v in out.items() if k not in ['remaining','placement_mm']},indent=2))
