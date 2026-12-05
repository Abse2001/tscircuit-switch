"""Measure actual inner-layer via-hole to different-net wire copper clearance.

Supplement to existing native gates; never changes copper or fabrication rules.
JLCPCB's current rigid capability table specifies 0.20 mm for this measurement.
"""
import json,hashlib,sys
from pathlib import Path
from shapely.geometry import Point,LineString
from shapely.strtree import STRtree
root=Path(__file__).resolve().parents[1];p=root/(sys.argv[1] if len(sys.argv)>1 else 'dist/index/circuit.json');raw=p.read_bytes();rows=json.loads(raw)
nets={r['source_net_id']:r['name'] for r in rows if r['type']=='source_net'};sources={r['source_trace_id']:r for r in rows if r['type']=='source_trace'};trace_nets={};segments={'inner1':[],'inner2':[]};geoms={'inner1':[],'inner2':[]}
for t in rows:
 if t['type']!='pcb_trace':continue
 s=t.get('source_trace_id');names={nets[n] for n in sources.get(s,{}).get('connected_source_net_ids',[])}
 if s in nets:names.add(nets[s])
 assert names;trace_nets[t['pcb_trace_id']]=names
 for a,b in zip(t['route'],t['route'][1:]):
  if a['route_type']==b['route_type']=='wire' and a['layer']==b['layer'] and a['layer'] in segments and (a['x'],a['y'])!=(b['x'],b['y']):
   layer=a['layer'];g=LineString([(a['x'],a['y']),(b['x'],b['y'])]).buffer(max(a['width'],b['width'])/2)
   geoms[layer].append(g);segments[layer].append({'nets':names,'trace':t['pcb_trace_id']})
trees={layer:STRtree(gs) for layer,gs in geoms.items()};findings=[];minimum=None
for v in rows:
 if v['type']!='pcb_via':continue
 vn=trace_nets.get(v.get('pcb_trace_id'),{'GND'});center=Point(v['x'],v['y']);radius=v['hole_diameter']/2
 for layer in geoms:
  for idx in trees[layer].query(center.buffer(radius+.22)):
   i=int(idx);s=segments[layer][i]
   if vn.intersection(s['nets']):continue
   clearance=center.distance(geoms[layer][i])-radius
   if minimum is None or clearance<minimum:minimum=clearance
   if clearance<.2-1e-7:findings.append({'via_xy':[v['x'],v['y']],'via_nets':sorted(vn),'trace_nets':sorted(s['nets']),'layer':layer,'clearance_mm':clearance})
out={'input_sha256':hashlib.sha256(raw).hexdigest(),'source':'https://jlcpcb.com/capabilities/pcb-capabilities','checked_date':'2026-12-05','requirement_mm':.2,'measurement':'Via drill edge to different-net inner-layer wire copper; excludes same-net conductors; copper pours and PTHs require separate review','minimum_nearby_clearance_mm':minimum,'below_requirement_pairs':len(findings),'findings':findings,'fabrication_accepted':False,'existing_native_rules_changed':False};report_path=root/(sys.argv[2] if len(sys.argv)>2 else 'evidence/fanout-review/inner-via-clearance.json');report_path.write_text(json.dumps(out,indent=2)+'\n');print({k:v for k,v in out.items() if k!='findings'})
