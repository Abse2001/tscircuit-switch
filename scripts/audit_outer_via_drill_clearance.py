"""Exact circle/finite-span outer drill-to-track screen; no fabrication acceptance."""
from pathlib import Path
import json,sys,hashlib
from shapely.geometry import Point,LineString
from shapely.strtree import STRtree
R=Path(__file__).resolve().parents[1];D=R/(sys.argv[1]if len(sys.argv)>1 else'dist/hub-upstream-pair');E=R/'evidence/controller/hub-upstream-pair'
def audit(path):
 raw=path.read_bytes();j=json.loads(raw);ns={n['source_net_id']:n['name']for n in j if n['type']=='source_net'};st={t['source_trace_id']:t for t in j if t['type']=='source_trace'};nets={}
 for t in j:
  if t['type']=='pcb_trace':
   s=t.get('source_trace_id');names=[ns[s]]if s in ns else[ns[n]for n in st.get(s,{}).get('connected_source_net_ids',[])];assert len(names)==1;nets[t['pcb_trace_id']]=names[0]
 wires=[];variable=[]
 for t in j:
  if t['type']!='pcb_trace':continue
  for i,(a,b)in enumerate(zip(t['route'],t['route'][1:])):
   if a['route_type']!=b['route_type']or a['route_type']!='wire'or a['layer']!=b['layer']or a['layer']not in ['top','bottom']or(a['x'],a['y'])==(b['x'],b['y']):continue
   if a['width']!=b['width']:variable.append([t['pcb_trace_id'],i])
   points=[(a['x'],a['y']),(b['x'],b['y'])];wires.append({'track':t['pcb_trace_id'],'segment':i,'net':nets[t['pcb_trace_id']],'layer':a['layer'],'half':max(a['width'],b['width'])/2,'line':LineString(points),'endpoints':points})
 tree=STRtree([w['line']for w in wires]);radius=.35+max(w['half']for w in wires);bad=[];minimum=float('inf');unknown=[]
 for v in j:
  if v['type']!='pcb_via':continue
  net=nets.get(v.get('pcb_trace_id'),ns.get(v.get('source_net_id')))
  if net is None:unknown.append(v['pcb_via_id']);continue
  q=Point(v['x'],v['y'])
  for i in tree.query(q.buffer(radius)):
   w=wires[int(i)]
   if w['net']==net:continue
   gap=q.distance(w['line'])-w['half']-v['hole_diameter']/2;minimum=min(minimum,gap)
   if gap<.2-1e-7:
    key=(net,round(v['x'],7),round(v['y'],7),v['hole_diameter'],w['net'],w['track'],w['layer'],tuple(sorted(tuple(round(a,7)for a in xy)for xy in w['endpoints'])),w['half'])
    bad.append({'via_net':net,'via_xy_mm':[v['x'],v['y']],'via_track':v.get('pcb_trace_id'),'wire_net':w['net'],'wire_track':w['track'],'wire_segment':w['segment'],'wire_layer':w['layer'],'drill_edge_to_wire_copper_mm':gap,'_key':repr(key)})
 return {'input_sha256':hashlib.sha256(raw).hexdigest(),'finite_outer_wire_segments':len(wires),'minimum_nearby_drill_to_track_mm':minimum,'unresolved_via_nets':unknown,'nonconstant_finite_width_segments_conservatively_use_max_width':variable,'findings':sorted(bad,key=lambda x:x['drill_edge_to_wire_copper_mm'])}
base=audit((R/sys.argv[2]/'circuit.json')if len(sys.argv)>2 else R/'dist/audio-transition-returns/circuit.json');new=audit(D/'circuit.json');oldkeys={x['_key']for x in base['findings']}
for x in new['findings']:x['geometrically_identical_finding_in_baseline']=x['_key']in oldkeys;x.pop('_key')
out={'status':'OUTER_VIA_DRILL_TO_TRACK_SCREEN_NOT_FULL_DFM','source':'https://jlcpcb.com/capabilities/pcb-capabilities','checked_date':'2026-12-06','requirement_mm':.2,'scope':'Different-net via drills to finite top/bottom track copper; same-net connections, pads, pours and other PTH/NPTH checks are separate','baseline_sha256':base['input_sha256'],'baseline_findings':len(base['findings']),**new,'new_or_changed_findings':sum(not x['geometrically_identical_finding_in_baseline']for x in new['findings']),'fabrication_accepted':False};(D/'outer-via-drill-clearance.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps({k:v for k,v in out.items()if k not in ['findings','nonconstant_finite_width_segments_conservatively_use_max_width']},indent=2))
