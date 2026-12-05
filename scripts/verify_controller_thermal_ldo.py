"""Bound the DYD experiment to its manufacturer land, four ground taps and OUT anchor."""
import json,hashlib,copy,collections
from pathlib import Path
from verify_display_relocation_scope import view,board_spec,equal
R=Path(__file__).resolve().parents[1];d=R/'dist/controller-thermal-ldo';raw=(d/'circuit.json').read_bytes();new=json.loads(raw);old=json.load(open(R/'dist/ctrl-3v3-final-escape/circuit.json'));A,B=view(old),view(new);sha=hashlib.sha256(raw).hexdigest()
assert board_spec(old)==board_spec(new)
assert all(B[2][k]==v for k,v in A[2].items())
assert set(B[2])-set(A[2])=={('U62','6')}
expected=copy.deepcopy(A[3]);expected[((('U62','6'),),('GND',))]+=1;assert B[3]==expected
# Compare device specs after replacing generated port IDs by physical pin identity.
def specs(rows):
 cs={x['source_component_id']:x['name'] for x in rows if x['type']=='source_component'};sp={x['source_port_id']:(cs.get(x['source_component_id'],x['source_component_id']),str(x.get('pin_number',x.get('name')))) for x in rows if x['type']=='source_port'}
 return {x['name']:{**{k:v for k,v in x.items() if not k.endswith('_id') and k!='internally_connected_source_port_ids'},**({'internally_connected_source_ports':[[sp[p] for p in group] for group in x['internally_connected_source_port_ids']]} if 'internally_connected_source_port_ids' in x else {})} for x in rows if x['type']=='source_component'}
a,b=specs(old),specs(new);a['U62']['manufacturer_part_number']='TLV75533PDYDR';a['U62']['supplier_part_numbers']={'jlcpcb':['C28642215']};assert a==b
assert set(B[0])-set(A[0])=={('U62','6')}
for k,v in A[0].items():
 if k[0]!='U62':assert equal(v,B[0][k]),k
for k,v in A[1].items():
 if k!='U62':assert equal(v,B[1][k]),k
expected_pads={1:(15.2825,-18.95),2:(15.2825,-18),3:(15.2825,-17.05),4:(12.7175,-17.05),5:(12.7175,-18.95)}
for pin,(x,y) in expected_pads.items():
 p=B[0][('U62',str(pin))];assert p['shape']=='rect' and equal([p['x'],p['y'],p['width'],p['height']],[x,y,.865,.6])
p=B[0][('U62','6')];assert p['shape']=='polygon';assert equal(p['points'],[{'x':14+x,'y':-18+y} for x,y in [(.26,-.85),(-.388,-.85),(-.674,-.275),(-.674,.275),(-.388,.85),(.26,.85)]])
# Existing copper is invariant except the explicitly re-anchored output feed.
expected=copy.deepcopy(old)
for t in expected:
 if t['type']=='pcb_trace' and t['route'] and t['route'][0].get('x')==12.699901 and t['route'][0].get('y')==-18.94996:
  assert t['route'][0]['width']==.25;t['route'][0].update(x=12.7175,y=-18.95)
newtraces=[t for t in new if t['type']=='pcb_trace' and t['pcb_trace_id'].startswith('thermal_ldo_ground_')];assert len(newtraces)==4
newvias=[t for t in new if t['type']=='pcb_via' and t.get('pcb_trace_id','').startswith('thermal_ldo_ground_')];assert len(newvias)==4
# Interpret appended copper through the candidate's net references, then combine counters.
E=view(expected);G=view([r for r in new if r['type'] not in ['pcb_trace','pcb_via'] or (r in newtraces or r in newvias)])
assert B[4]==E[4]+G[4] and B[5]==E[5]+G[5];assert [(n,[{k:v for k,v in q.items() if not k.endswith('_id')} for q in t['route']]) for n,t in A[6]]==[(n,[{k:v for k,v in q.items() if not k.endswith('_id')} for q in t['route']]) for n,t in B[6]]
for f in ['independent-checks','ground-islands','ctrl-3v3-islands','power-plane-drill-clearance','inner-via-clearance','cad-verification']:
 r=json.load(open(d/(f+'.json')));assert r['input_sha256']==sha
accept=json.load(open(d/'acceptance.json'));assert accept['phase_candidate_passes'] and accept['selected_pcb_ports']==828
g=json.load(open(d/'ground-islands.json'));assert g['ground_ports']==g['main_component_ports']==344
rail=json.load(open(d/'ctrl-3v3-islands.json'));assert rail['rail_ports']==rail['main_component_ports']==72
p=json.load(open(d/'power-plane-drill-clearance.json'));assert not p['below_requirement']
assert json.load(open(d/'inner-via-clearance.json'))['below_requirement_pairs']==0
c=json.load(open(d/'cad-verification.json'));assert c['actual_placed_meshes_loaded']==292 and set(c['missing_exact_models'])=={'U62','J30'}
out={'status':'PASS_BOUNDED_ENGINEERING_CANDIDATE','input_sha256':sha,'baseline_sha256':hashlib.sha256((R/'dist/ctrl-3v3-final-escape/circuit.json').read_bytes()).hexdigest(),'part':'TLV75533PDYDR','jlcpcb':'C28642215','land_source':'TI DYD0005A drawing 4228946/C 06/2026, TLV755P PDF p38','land_source_url':'https://www.ti.com/lit/ds/symlink/tlv755p.pdf','new_GND_pads':1,'new_GND_traces':4,'new_fullstack_vias':4,'other_copper_preserved':True,'other_device_specs_and_pin_net_behavior_preserved':True,'all_72_controller_supply_pads_connected':True,'all_344_ground_pads_connected':True,'pcb_traces':334,'vias':377,'unresolved_port_findings':655,'actual_meshes_loaded':292,'missing_exact_CAD':['J30','U62'],'thermal_accepted':False,'hardware_accepted':False}
(d/'bounded-verification.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
