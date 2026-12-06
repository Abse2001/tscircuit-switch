"""Find real native return-plane interruptions before changing any copper."""
from pathlib import Path
import json,hashlib,sys
from shapely.geometry import Polygon,LineString,Point
from shapely.ops import unary_union
from shapely.strtree import STRtree
from local_routing_context import Context
R=Path(__file__).resolve().parents[1];D=R/(sys.argv[1]if len(sys.argv)>1 else'dist/module-usb-pair-initial');E=R/(sys.argv[3]if len(sys.argv)>3 else'evidence/controller/module-usb-return');E.mkdir(parents=True,exist_ok=True);raw=(D/'circuit.json').read_bytes();sha=hashlib.sha256(raw).hexdigest();c=Context(D/'circuit.json',sha);assert sha==json.loads((D/'native-build.json').read_text())['input_sha256'];
if D.name=='module-usb-pair-initial':assert sha=='b741f1aebbfde768c71368451308ceb73152c8b5ea4dbb1588619f54239c6548'
gr=json.loads((D/'ground-islands.json').read_text());assert gr['input_sha256']==sha;ids=set(gr['groups'][0]['pour_ids']);main={}
for l in ['inner1','inner2']:
 pp=[]
 for q in c.j:
  if q['type']=='pcb_copper_pour'and q['layer']==l and q['pcb_copper_pour_id']in ids:
   s=q['brep_shape'];pp.append(Polygon([(p['x'],p['y'])for p in s['outer_ring']['vertices']], [[(p['x'],p['y'])for p in h['vertices']]for h in s.get('inner_rings',[])]))
 main[l]=unary_union(pp)
paths=[];responsible={}
for t in c.j:
 if t['type']!='pcb_trace'or c.trace_nets[t['pcb_trace_id']]not in ['USB_HOST_N','USB_HOST_P']:continue
 net=c.trace_nets[t['pcb_trace_id']];own=unary_union([Point(q['x'],q['y']).buffer(.6)for q in t['route']if q['route_type']=='via']);rows=[]
 for i,(a,b)in enumerate(zip(t['route'],t['route'][1:])):
  if a['route_type']!=b['route_type']or a['route_type']!='wire'or a['layer']!=b['layer']or(a['x'],a['y'])==(b['x'],b['y']):continue
  inner='inner1'if a['layer']=='top'else'inner2';line=LineString([(a['x'],a['y']),(b['x'],b['y'])]);strip=line.buffer(max(a['width'],b['width'])/2+.15);missing=strip.difference(main[inner]).difference(own);hits=[]
  for o in c.objects:
   if inner not in o['layers']or o['net']in ['GND','GND_REFERENCE_RESERVATION',net]:continue
   # Native ground clearance to copper is 0.2 mm; this locates obstructions,
   # not a substitute for native pour regeneration.
   hit=missing.intersection(o['g'].buffer(.2));area=hit.area
   if area>1e-8:
    hits.append({'obstacle':o['id'],'kind':o['kind'],'net':o['net'],'missing_strip_overlap_mm2':area});key=o['id'];responsible.setdefault(key,{'net':o['net'],'kind':o['kind'],'segments':[]})['segments'].append({'trace':t['pcb_trace_id'],'segment':i,'inner_layer':inner,'overlap_mm2':area})
  if missing.area>1e-8:rows.append({'segment':i,'outer_layer':a['layer'],'adjacent_layer':inner,'missing_lateral_strip_mm2_outside_own_0p6mm_zones':missing.area,'missing_bounds_mm':list(missing.bounds),'obstructions':hits})
 paths.append({'net':net,'trace':t['pcb_trace_id'],'segments':rows})
out={'status':'NATIVE_RETURN_SCOPE_ASSESSMENT_NOT_SI_ACCEPTANCE','baseline_sha256':sha,'lateral_margin_mm':.15,'own_transition_diagnostic_radius_mm':.6,'paths':paths,'responsible_physical_obstructions':responsible,'new_GND_window_needed_for_bottom':D.name=='module-usb-pair-initial','copper_preservation_requires_separate_verification':True,'USB_reference_accepted':False};(E/(sys.argv[2]if len(sys.argv)>2 else'assessment.json')).write_text(json.dumps(out,indent=2)+'\n');print(json.dumps({'obstructions':{k:{'net':v['net'],'kind':v['kind'],'hits':len(v['segments'])}for k,v in responsible.items()},'missing_strip_mm2':{p['net']:sum(s['missing_lateral_strip_mm2_outside_own_0p6mm_zones']for s in p['segments'])for p in paths}},indent=2))
