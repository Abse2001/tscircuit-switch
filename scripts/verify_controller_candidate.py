"""Verify explicit capacitor moves, signal-route preservation and ground continuity.
Candidate validation only; no complete hardware acceptance.
"""
import json,sys,collections,hashlib,math,gzip
from pathlib import Path
from shapely.geometry import Polygon,box,Point
from shapely.affinity import rotate,translate
r=Path(__file__).resolve().parents[1];directory=r/(sys.argv[1] if len(sys.argv)>1 else 'dist/controller-cap-placement');raw=(directory/'circuit.json').read_bytes();after=json.loads(raw);before=json.loads(gzip.decompress((r/'evidence/controller/pre-controller-1.0.8.circuit.json.gz').read_bytes()));moves={m['name']:m for m in json.loads((r/'evidence/controller-cap-placement.json').read_text())['moves']}
def records(j):
 cs={x['source_component_id']:x for x in j if x['type']=='source_component'};sp={x['source_port_id']:x for x in j if x['type']=='source_port'};pp={x['pcb_port_id']:x for x in j if x['type']=='pcb_port'};ns={x['source_net_id']:x['name'] for x in j if x['type']=='source_net'};pn=collections.defaultdict(set);pads={}
 for t in j:
  if t['type']=='source_trace':
   for p in t.get('connected_source_port_ids',[]):pn[p].update(ns[n] for n in t.get('connected_source_net_ids',[]))
 for p in j:
  if p['type'] not in ['pcb_smtpad','pcb_plated_hole']:continue
  spid=pp[p['pcb_port_id']]['source_port_id'];s=sp[spid];key=(cs[s['source_component_id']]['name'],s['pin_number']);pads[key]=(p,pn[spid])
 return pads,{c['name']:c for c in cs.values()}
a,ac=records(before);b,bc=records(after);pd=json.loads((r/'evidence/usb-pd/carrier-additions.json').read_text()) if '--usb-pd' in sys.argv else {'pad_keys':[],'components':[],'added_ground_ports':0}
assert not a.keys()-b.keys() and b.keys()-a.keys()=={tuple(k) for k in pd['pad_keys']}
assert not ac.keys()-bc.keys() and bc.keys()-ac.keys()==set(pd['components'])
expected_ground_ports=334+pd['added_ground_ports']
for name,c in ac.items():
 for key in ['ftype','resistance','capacitance','inductance','supplier_part_numbers','manufacturer_part_number']:
  assert c.get(key)==bc[name].get(key),(name,key)
def clean(p):return {k:v for k,v in p.items() if not k.endswith('_id') and k not in ['subcircuit_connectivity_map_key']}
pcie={(c['component'],c['pin']):c for c in json.loads((r/'evidence/pcie/control-net-changes.json').read_text())['changes']} if '--pcie-controls' in sys.argv else {}
changed=[]
for key,(old,nets) in a.items():
 new,newnets=b[key]
 if key in pcie:
  c=pcie[key];assert nets==set(c['old_nets']) and newnets==set(c['new_nets']),(key,'PCIe net assignment')
 else:assert nets==newnets,(key,'net assignment')
 name,pin=key
 if name not in moves:assert clean(old)==clean(new),(key,'unplanned geometry');continue
 m=moves[name];assert old['type']==new['type']=='pcb_smtpad';assert old['shape']==new['shape']=='rect';delta=m['new_rotation']-m['old_rotation'];ox,oy=m['old_center'];nx,ny=m['new_center'];p=rotate(Point(old['x'],old['y']),delta,origin=(ox,oy));expected=(p.x+nx-ox,p.y+ny-oy);assert math.dist(expected,(new['x'],new['y']))<1e-6,(key,'position')
 g=box(-old['width']/2,-old['height']/2,old['width']/2,old['height']/2);g=translate(rotate(g,old.get('ccw_rotation',0),origin=(0,0)),old['x'],old['y']);g=translate(rotate(g,delta,origin=(ox,oy)),nx-ox,ny-oy)
 h=box(-new['width']/2,-new['height']/2,new['width']/2,new['height']/2);h=translate(rotate(h,new.get('ccw_rotation',0),origin=(0,0)),new['x'],new['y']);assert g.symmetric_difference(h).area<1e-7,(key,'rigid pad geometry');assert old.get('layer')==new.get('layer') and old.get('corner_radius',0)==new.get('corner_radius',0);changed.append(key)
assert len(changed)==4
assert next(x for x in before if x['type']=='pcb_board')['outline']==next(x for x in after if x['type']=='pcb_board')['outline']
def routes(j):
 return collections.Counter(json.dumps([{k:v for k,v in p.items() if k not in ['start_pcb_port_id','end_pcb_port_id']} for p in x['route']],sort_keys=True) for x in j if x['type']=='pcb_trace')
from audio_rework_allowances import allowed_trace_counts,allowed_via_counts
allowed_audio=allowed_trace_counts(before,'--audio-rework' in sys.argv)
assert not (routes(before)-allowed_audio)-routes(after),'Unapproved prior trace copper changed'
checks=json.loads((directory/'independent-checks.json').read_text());ground=json.loads((directory/'ground-islands.json').read_text());accept=json.loads((directory/'acceptance.json').read_text());digest=hashlib.sha256(raw).hexdigest();assert checks['input_sha256']==ground['input_sha256']==digest;assert accept['phase_candidate_passes'];assert ground['ground_ports']==expected_ground_ports and ground['disconnected_ground_ports']==0
out={'input_sha256':digest,'result':'PASS','explicitly_moved_components':sorted(moves),'moved_pads':4,'other_conductive_pads_unchanged':len(a)-4,'all_other_pin_nets_unchanged':True,'explicit_pcie_pin_net_changes':len(pcie),'original_trace_copper_preserved':sum((routes(before)-allowed_audio).values()),'ground_ports_connected':expected_ground_ports,'selected_nets':accept['selected_nets'],'remaining_unconnected_findings':accept['remaining_port_connectivity_findings'],'intentionally_reworked_audio_branches':sum(allowed_audio.values()),'hardware_accepted':False,'remaining':['Full supply routing and decoupling inductance/return-path qualification','Clock/flash timing and signal integrity','Remaining schematic, sourcing, manufacturing and mechanical blockers']};(directory/'controller-verification.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
