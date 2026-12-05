"""Validate exactly three bounded via repairs, optionally one authored control net.
Every other named-net wire segment, via, component and pad must be identical.
"""
import collections,gzip,hashlib,json,math,sys
from pathlib import Path
r=Path(__file__).resolve().parents[1];d=r/sys.argv[1];left='--left-stick' in sys.argv
raw=(d/'circuit.json').read_bytes();after=json.loads(raw);before_raw=gzip.decompress((r/'evidence/fabrication-rework/pre-rework-1.0.17.circuit.json.gz').read_bytes());before=json.loads(before_raw);assert hashlib.sha256(before_raw).hexdigest()=='586e7001e1964dc192c8e779c8661ad7244f4312d5a2bf537046d4720c34c2c4';plan=json.load(open(r/'evidence/fabrication-rework/via-moves.json'));assert plan['baseline_sha256']==hashlib.sha256(before_raw).hexdigest()
allowed={(4.223190153248536,-17.324958554769296):('CTRL_IMU_INTERRUPT',),(4.979539093402234,-17.623165348037382):('CTRL_HAPTIC_RIGHT_SCL',),(9.95,-13.125):('GND',)};assert {tuple(m['old_xy']):tuple(m['net']) for m in plan['moves']}==allowed
for m in plan['moves']:assert math.dist(m['old_xy'],m['new_xy'])<=.02
moves={tuple(m['old_xy']):m for m in plan['moves']}
def identities(rows):
 cs={x['source_component_id']:x for x in rows if x['type']=='source_component'};sp={x['source_port_id']:x for x in rows if x['type']=='source_port'};pp={x['pcb_port_id']:x for x in rows if x['type']=='pcb_port'};ns={x['source_net_id']:x['name'] for x in rows if x['type']=='source_net'};st={x['source_trace_id']:x for x in rows if x['type']=='source_trace'};pn=collections.defaultdict(set)
 for t in st.values():
  for p in t.get('connected_source_port_ids',[]):pn[p].update(ns[n] for n in t.get('connected_source_net_ids',[]))
 def pin(p):x=sp[p];return cs[x['source_component_id']]['name'],x.get('pin_number',x['name'])
 pads={pin(pp[x['pcb_port_id']]['source_port_id']):{k:v for k,v in x.items() if not k.endswith('_id') and k not in ['subcircuit_connectivity_map_key','port_hints']} for x in rows if x['type'] in ['pcb_smtpad','pcb_plated_hole']}
 comps={c['name']:{k:c.get(k) for k in ['ftype','resistance','capacitance','inductance','manufacturer_part_number','supplier_part_numbers']} for c in cs.values()};nets={pin(p):sorted(v) for p,v in pn.items()};board={k:v for k,v in next(x for x in rows if x['type']=='pcb_board').items() if not k.endswith('_id')}
 return pads,comps,nets,board,ns,st
old,new=identities(before),identities(after);assert old[:4]==new[:4],'Pad, component, pin/net or board changes outside scope'
def copper(rows,ids,transform=False):
 ns,st=ids[4:];wires=collections.Counter();vias=collections.Counter();tn={};moved=0
 for t in rows:
  if t['type']!='pcb_trace':continue
  s=t.get('source_trace_id');names=tuple(sorted(ns[n] for n in st.get(s,{}).get('connected_source_net_ids',[])))
  if s in ns:names=(ns[s],)
  assert names;tn[t['pcb_trace_id']]=names;route=[]
  for p in t['route']:
   p=p.copy();move=moves.get((p['x'],p['y']))
   if transform and move:
    assert names==tuple(move['net']);p['x'],p['y']=move['new_xy']
   route.append(p)
  for a,b in zip(route,route[1:]):
   if a['route_type']==b['route_type']=='wire' and a['layer']==b['layer']:
    p,q=(a['x'],a['y']),(b['x'],b['y'])
    if p!=q:wires[(names,a['layer'],a['width'],b['width'],*sorted((p,q)))]+=1
 for v in rows:
  if v['type']!='pcb_via':continue
  pos=(v['x'],v['y']);move=moves.get(pos)
  if transform and move:
   assert tn.get(v.get('pcb_trace_id'),('GND',))==tuple(move['net']);pos=tuple(move['new_xy']);moved+=1
  vias[(pos,v['hole_diameter'],v['outer_diameter'],tuple(v['layers']))]+=1
 if transform:assert moved==3
 return wires,vias
expected=copper(before,old,True)
if left:
 spec=json.load(open(r/'evidence/control-escapes/left-stick-prefix-candidate.json'));route=spec['paths'][0]['route'];extra_w=collections.Counter();extra_v=collections.Counter()
 for a,b in zip(route,route[1:]):
  if a['route_type']==b['route_type']=='wire' and a['layer']==b['layer']:
   p,q=(a['x'],a['y']),(b['x'],b['y'])
   if p!=q:extra_w[(('CTRL_BTN_LEFT_STICK_CLICK_N',),a['layer'],a['width'],b['width'],*sorted((p,q)))]+=1
 for v in route:
  if v['route_type']=='via':extra_v[((v['x'],v['y']),v['via_hole_diameter'],v['via_diameter'],('top','inner1','inner2','bottom'))]+=1
 expected=(expected[0]+extra_w,expected[1]+extra_v)
actual=copper(after,new);assert expected==actual,'Unexpected changed, lost or added copper'
sha=hashlib.sha256(raw).hexdigest();checks=json.load(open(d/'independent-checks.json'));ground=json.load(open(d/'ground-islands.json'));accept=json.load(open(d/'acceptance.json'));audit=json.load(open(d/'inner-via-clearance.json'));assert all(x['input_sha256']==sha for x in [checks,ground,audit]);assert accept['phase_candidate_passes'] and ground['ground_ports']==343 and ground['disconnected_ground_ports']==0;assert audit['below_requirement_pairs']==0
out={'result':'PASS','input_sha256':sha,'baseline_sha256':hashlib.sha256(before_raw).hexdigest(),'bounded_moved_vias':3,'maximum_displacement_mm':max(math.dist(m['old_xy'],m['new_xy']) for m in plan['moves']),'all_other_wire_and_via_geometry_exact':True,'pads_unchanged':len(old[0]),'component_values_and_pin_nets_unchanged':True,'ground_ports_connected':343,'inner_via_gap_findings':0,'added_control_net':'CTRL_BTN_LEFT_STICK_CLICK_N' if left else None,'hardware_accepted':False};(d/'bounded-rework-verification.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
