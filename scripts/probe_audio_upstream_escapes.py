"""Bounded hub USB pair breakout feasibility; never changes board copper.

Searches both breakout orders with immutable saved copper. Independent local
fanouts are only feasibility evidence, not an accepted differential pair.
"""
import json,math
from pathlib import Path
from local_routing_context import Context
from local_copper_router import solve
R=Path(__file__).resolve().parents[1];D=R/'evidence/controller/audio-upstream';D.mkdir(parents=True,exist_ok=True)
c=Context(R/'dist/audio-usb-pair/circuit.json','6087fb2334b9a8676f9646f2f052072fcf49bba213ceffc22bcb38a9f0edbd8b');old=list(c.objects)
trials=[]
for width in [.3,.25,.2,.15,.1]:
 for order in [[6,7],[7,6]]:
  c.objects=list(old);paths=[];failure=None
  for pin in order:
   side='N'if pin==6 else'P';net='USB_PORT3_'+side;q=c.ports['U10',pin];assert c.port_nets['U10',pin]=={net}
   try:r=solve(c.objects,net,q,(*q[:2],'bottom'),['top','bottom'],1,width=width,bounds=(q[0]-4,q[1]-4,q[0]+4,q[1]+4),step=.05,goal_is_plane=True)
   except RuntimeError as e:failure={'net':net,'reason':str(e)};break
   c.emit(r,net,'probe-'+side);paths.append({'net':net,'source':['U10',pin],'route':r,'wire_length_mm':sum(math.dist((a['x'],a['y']),(b['x'],b['y']))for a,b in zip(r,r[1:])if a['route_type']==b['route_type']=='wire'and a['layer']==b['layer'])})
  trials.append({'width_mm':width,'order':order,'paths':paths,'failure':failure})
  out={'status':'FEASIBILITY_ONLY_NO_COPPER_APPLIED','baseline_sha256':c.sha,'trials':trials,'actual_pair_reference_impedance_and_complete_connection_accepted':False,'hardware_accepted':False}
  (D/'hub-breakout-probe.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps({'width':width,'order':order,'escaped':len(paths),'failure':failure}),flush=True)
print('PROBE_COMPLETE_NO_COPPER_APPLIED')
