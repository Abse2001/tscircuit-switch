"""Propose tiny, bounded moves for the three inherited via clearance failures.
Native rebuild, original copper accounting and ground checks remain required.
"""
import json,math,hashlib,gzip
from pathlib import Path
from shapely.geometry import Point,LineString
from shapely.strtree import STRtree
import analyze_ground_islands as a
r=a.r;j=a.j;raw=(a.directory/'circuit.json').read_bytes();digest=hashlib.sha256(raw).hexdigest();assert digest=='586e7001e1964dc192c8e779c8661ad7244f4312d5a2bf537046d4720c34c2c4'
ns={x['source_net_id']:x['name'] for x in j if x['type']=='source_net'};st={x['source_trace_id']:x for x in j if x['type']=='source_trace'};tn={};wires=[]
for t in j:
 if t['type']!='pcb_trace':continue
 source=t.get('source_trace_id');names={ns[n] for n in st.get(source,{}).get('connected_source_net_ids',[])}
 if source in ns:names.add(ns[source])
 assert names;tn[t['pcb_trace_id']]=names
 for u,v in zip(t['route'],t['route'][1:]):
  if u['route_type']==v['route_type']=='wire' and u['layer']==v['layer'] and (u['x'],u['y'])!=(v['x'],v['y']):wires.append((u['layer'],names,LineString([(u['x'],u['y']),(v['x'],v['y'])]).buffer(max(u['width'],v['width'])/2)))
pads=[(a.pad_shape(x), a.pn.get(a.pp[x['pcb_port_id']]['source_port_id'],set()), x['type']) for x in j if x['type'] in ['pcb_smtpad','pcb_plated_hole']];vias=[x for x in j if x['type']=='pcb_via'];findings=json.load(open(r/'evidence/fanout-review/inner-via-clearance.json'))['findings'];targets=sorted({tuple(f['via_xy']) for f in findings});moves=[]
for old in targets:
 via=next(v for v in vias if (v['x'],v['y'])==old);own=tn.get(via.get('pcb_trace_id'),{'GND'});obs=[(layer,g) for layer,names,g in wires if not names.intersection(own)];tree=STRtree([g for _,g in obs]);near=tree.query(Point(old).buffer(.7));local=[obs[int(i)] for i in near]
 candidates=[(old[0]+dx*.005,old[1]+dy*.005) for dx in range(-20,21) for dy in range(-20,21)];candidates.sort(key=lambda p:(math.dist(p,old),p));chosen=None
 for pos in candidates:
  center=Point(pos)
  if any(center.distance(shape)<(.22501 if typ=='pcb_smtpad' and own.intersection(names) else .37501) for shape,names,typ in pads):continue
  if any(math.dist(pos,(v['x'],v['y']))<.60001 for v in vias if (v['x'],v['y'])!=old):continue
  if any(center.distance(g)<(.35501 if layer in ['inner1','inner2'] else .34501) for layer,g in local):continue
  chosen=pos;break
 assert chosen is not None,('No legal bounded move',old)
 moves.append({'net':sorted(own),'old_xy':old,'new_xy':chosen,'displacement_mm':math.dist(old,chosen),'via_pad_mm':.45,'via_drill_mm':.3})
 for v in vias:
  if (v['x'],v['y'])==old:v['x'],v['y']=chosen
out={'baseline_sha256':digest,'reason':'Current JLCPCB 0.20 mm inner via-drill to different-net wire requirement; target at least 0.205 mm','maximum_displacement_mm':.15,'moves':moves,'status':'Proposed bounded rework; not promoted','hardware_accepted':False};p=r/'evidence/fabrication-rework';p.mkdir(exist_ok=True);(p/'via-moves.json').write_text(json.dumps(out,indent=2)+'\n');(p/'pre-rework-1.0.17.circuit.json.gz').write_bytes(gzip.compress(raw,mtime=0));print(json.dumps(out,indent=2))
