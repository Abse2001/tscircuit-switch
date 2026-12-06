"""Plan four full-annulus return connections to an unapplied inner2 GND window."""
from pathlib import Path
import json,math
from shapely.geometry import Point,Polygon,box
from shapely.ops import unary_union
from shapely.strtree import STRtree
from local_routing_context import Context
R=Path(__file__).resolve().parents[1];D=R/'dist/module-usb-pair-initial';E=R/'evidence/controller/module-usb-return';p=json.loads((E/'control-plan.json').read_text());assert len(p['paths'])==3 and not p['failures'];c=Context(D/'circuit.json',p['baseline_sha256']);g=json.loads((D/'ground-islands.json').read_text());ids=set(g['groups'][0]['pour_ids']);pp=[]
for q in c.j:
 if q['type']=='pcb_copper_pour'and q['layer']=='inner1'and q['pcb_copper_pour_id']in ids:
  s=q['brep_shape'];pp.append(Polygon([(v['x'],v['y'])for v in s['outer_ring']['vertices']], [[(v['x'],v['y'])for v in h['vertices']]for h in s.get('inner_rings',[])]))
main=unary_union(pp);window=box(*p['proposed_GND_window_inner2_mm']);removed=[q['replaces_track']for q in p['paths']];c.objects=[o for o in c.objects if o['net']!='GND_REFERENCE_RESERVATION'and not any(o['id'].startswith(t+':')for t in removed)]
for q in p['paths']:c.emit(q['route'],q['net'],'reworked-'+q['replaces_track'])
planned=[]
for label,wanted in [('connector-N',(-23.8,8.6)),('connector-P',(-23.8,6.1)),('field-N',(-20.4,14.85)),('field-P',(-20.4,12.35))]:
 tree=STRtree([o['g']for o in c.objects]);answer=None
 for xy in sorted([(wanted[0]+i*.05,wanted[1]+k*.05)for i in range(-30,31)for k in range(-30,31)],key=lambda q:math.dist(q,wanted)):
  q=Point(xy);a=q.buffer(.225)
  if not main.covers(a)or not window.buffer(-.3).covers(a):continue
  ok=True
  for idx in tree.query(q.buffer(.7)):
   o=c.objects[int(idx)]
   if o['kind']=='via':need=.376
   elif o['kind']=='pad':need=.32501 if o['net']=='GND'else .37501
   elif o['net']=='GND':continue
   else:need=.35001
   if o['net']!='GND'and {'inner1','inner2'}&o['layers']:need=max(need,.42501)
   if q.distance(o['g'])<need:ok=False;break
  if ok:answer={'label':label,'x':xy[0],'y':xy[1]};break
 assert answer,('No full-annulus GND return',label);planned.append(answer);c.objects.append({'kind':'via','id':'return-'+label,'net':'GND','layers':{'top','inner1','inner2','bottom'},'g':Point(answer['x'],answer['y']).buffer(.225)})
out={'status':'UNAPPLIED_GND_WINDOW_AND_FOUR_FULL_ANNULUS_RETURNS_REQUIRE_NATIVE_CHECKS','baseline_sha256':c.sha,'window_inner2_mm':p['proposed_GND_window_inner2_mm'],'CTRL_cutout_gap_mm':p['CTRL_cutout_gap_mm'],'ground_vias':planned,'pad_drill_mm':[.45,.3],'existing_inner1_full_annulus_screen_passes':True,'planned_inner2_full_annulus_screen_passes':True,'native_annuli_connectivity_and_rail_partitions_accepted':False,'USB_SI_or_hardware_accepted':False};(E/'ground-plan.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
