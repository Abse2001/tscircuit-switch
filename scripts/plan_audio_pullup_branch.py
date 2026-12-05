"""Route existing R702 D+ pullup into the proposed upstream P copper.

No value, part, pin, or saved native copper changes. Geometry-only candidate;
native clearance, connectivity, GND reference and USB behavior remain required.
"""
from pathlib import Path
import json,hashlib
from local_routing_context import Context
from local_copper_router import solve
R=Path(__file__).resolve().parents[1];D=R/'evidence/controller/audio-upstream-channel';raw=(D/'channel-plan.json').read_bytes();p=json.loads(raw);assert p['status']=='JOINT_GEOMETRY_REQUIRES_NATIVE_AND_REFERENCE'
c=Context(R/'dist/audio-usb-pair/circuit.json',p['baseline_sha256']);q=p['candidate']
c.objects=[o for o in c.objects if not any(o['id'].startswith(k+':')for k in q['removed_tracks_for_candidate'])]
for a in q['pair_paths']+q['restored_paths']:c.emit(a['route'],a['net'],a['id'])
src=('R702',2);dst=('R701',1);net='USB_PORT3_P';assert c.port_nets[src]==c.port_nets[dst]=={net};a=c.ports[src];b=c.ports[dst]
trials=[];winner=None
for width in [.2,.15]:
 for goal,layers,vc in [(b,['top'],0),((27.3,-6.5,'bottom'),['top','bottom'],1), (b,['top','bottom'],2)]:
  try:r=solve(c.objects,net,a,goal,layers,vc,width=width,bounds=(21,-11,31,3),step=.1)
  except RuntimeError as e:trials.append({'width_mm':width,'layers':layers,'goal':goal,'reason':str(e)});continue
  winner={'id':'upstream-pullup-P','net':net,'source':list(src),'destination':list(dst),'actual_join_xy_layer':goal,'width_mm':width,'route':r};break
 if winner:break
q['branch_paths']=[winner]if winner else[];p['parent_pair_plan_sha256']=hashlib.sha256(raw).hexdigest();p['pullup_trials']=trials;p['status']='JOINT_GEOMETRY_REQUIRES_NATIVE_AND_REFERENCE'if winner else'PULLUP_BRANCH_FAILED_NO_NATIVE_BOARD_CHANGED'
(D/'channel-with-pullup-plan.json').write_text(json.dumps(p,indent=2)+'\n');print(json.dumps({'status':p['status'],'branch_found':bool(winner),'branch_vias':sum(a['route_type']=='via'for a in winner['route'])if winner else None,'rejected':len(trials)}))
