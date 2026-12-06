"""Independent complete-candidate copper/annulus check before native rendering."""
from pathlib import Path
import json,hashlib
from shapely.strtree import STRtree
from shapely.geometry import Point
from local_routing_context import Context
R=Path(__file__).resolve().parents[1];E=R/'evidence/controller/hub-upstream-pair';p=json.loads((E/'reference-aware-plan.json').read_text());c=Context(R/'dist/audio-transition-returns/circuit.json',p['baseline_sha256']);removed=p['old_tracks_replaced'];original=list(c.objects)
assert p['reference_aware_obstacle_projection']and len(p['paths'])==2 and len(p['restored_paths'])==len(removed)==8
c.objects=[o for o in c.objects if not any(o['id'].startswith(k+':')for k in removed)]
first=len(c.objects)
if(E/'ground-repair-plan.json').exists():
 for i,q in enumerate(json.loads((E/'ground-repair-plan.json').read_text())['ground_vias']):c.objects.append({'kind':'via','id':'candidate-ground-'+str(i),'net':'GND','layers':{'top','inner1','inner2','bottom'},'g':Point(q['x'],q['y']).buffer(.225)})
for i,t in enumerate(p['paths']+p['restored_paths']):c.emit(t['route'],t['net'],'candidate-'+str(i))
legacy=[]
new=c.objects[first:];tree=STRtree([o['g']for o in c.objects]);bad=[]
for o in new:
 if o['kind']=='wire':
  for idx in tree.query(o['g'].buffer(.13)):
   q=c.objects[int(idx)]
   if o['net']==q['net']or not(o['layers']&q['layers']):continue
   d=o['g'].distance(q['g'])
   if d<.12-1e-8:bad.append({'kind':'wire','candidate':o['id'],'other':q['id'],'other_net':q['net'],'gap_mm':d})
 elif o['kind']=='via':
  pt=o['g'].centroid
  for idx in tree.query(pt.buffer(.62)):
   q=c.objects[int(idx)]
   if q['kind']=='via'and q['net']==o['net']and pt.distance(q['g'].centroid)<1e-8:continue
   if q['kind']=='pad':need=.22501 if q['net']==o['net']else .37501
   elif q['kind']=='via':need=.376
   elif q['net']==o['net']:continue
   else:need=.35001 if {'inner1','inner2'}&q['layers']else .34501
   d=pt.distance(q['g'])
   if d<need-1e-8:
    finding={'kind':'via','candidate':o['id'],'other':q['id'],'other_net':q['net'],'distance_mm':d,'minimum_mm':need}
    retained_barrel=any(x['kind']=='via'and x['net']==o['net']and pt.distance(x['g'].centroid)<1e-7 for x in original)
    retained_other=any(x['id']==q['id']and x['net']==q['net']and x['g'].equals_exact(q['g'],1e-10)for x in original)
    if retained_barrel and retained_other:legacy.append(finding)
    else:bad.append(finding)
out={'status':'PASS_CHANGED_PLAN_GEOMETRY_WITH_RETAINED_BASELINE_SCREEN_FINDINGS'if not bad else'REJECT_COMPLETE_PLAN_GEOMETRY','baseline_sha256':c.sha,'plan_sha256':hashlib.sha256((E/'reference-aware-plan.json').read_bytes()).hexdigest(),'candidate_primitives_checked':len(new),'violations':bad,'unchanged_baseline_screen_findings':legacy,'native_plane_reference_and_SI_accepted':False};(E/'complete-plan-geometry.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps({'status':out['status'],'violations':len(bad)}));assert not bad,bad[:5]
