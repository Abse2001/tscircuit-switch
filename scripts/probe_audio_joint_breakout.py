"""Enumerate alternative paired hub breakouts without changing saved copper.

Unlike greedy nearest-via probes, constrain the first leg's actual via site,
then reserve its copper before searching the other. No impedance acceptance.
"""
from pathlib import Path
import json,math,contextlib,io
from shapely.geometry import Point
from shapely.strtree import STRtree
from local_routing_context import Context
from local_copper_router import solve
R=Path(__file__).resolve().parents[1];D=R/'evidence/controller/audio-upstream';D.mkdir(exist_ok=True)
c=Context(R/'dist/audio-usb-pair/circuit.json','6087fb2334b9a8676f9646f2f052072fcf49bba213ceffc22bcb38a9f0edbd8b');original=list(c.objects);tree=STRtree([o['g']for o in original])
def canvia(x,y,net):
 q=Point(x,y)
 for z in tree.query(q.buffer(.62)):
  o=original[int(z)]
  if o['kind']=='pad':need=.22501 if o['net']==net else .37501
  elif o['kind']=='via':need=.376
  elif o['net']==net:continue
  else:need=.35001 if {'inner1','inner2'}&o['layers']else .34501
  if q.distance(o['g'])<need:return False
 return True
trials=[];winner=None
for width in [.2,.15,.1]:
 for order in [[6,7],[7,6]]:
  src=c.ports['U10',order[0]];net='USB_PORT3_'+('N'if order[0]==6 else'P');candidates=[]
  for i in range(-40,41):
   for k in range(-40,41):
    x=round(src[0]+i*.1,8);y=round(src[1]+k*.1,8)
    if canvia(x,y,net):candidates.append((math.hypot(i,k),x,y))
  candidates.sort()
  # A bounded first-site search. Failure here is not a proof that all routing
  # is impossible; keep the inspected sites and exact search scope in output.
  for _,x,y in candidates[:96]:
   c.objects=list(original);paths=[];why=None
   with contextlib.redirect_stdout(io.StringIO()):
    try:r=solve(c.objects,net,src,(x,y,'top'),['top'],0,width=width,bounds=(src[0]-4,src[1]-4,src[0]+4,src[1]+4),step=.05)
    except RuntimeError as e:why=str(e)
   if why:trials.append({'width_mm':width,'order':order,'first_site':[x,y],'reason':why});continue
   r += [{'route_type':'via','x':x,'y':y,'from_layer':'top','to_layer':'bottom','via_diameter':.45,'via_hole_diameter':.3},{'route_type':'wire','x':x,'y':y,'layer':'bottom','width':width}]
   paths.append({'net':net,'source':['U10',order[0]],'route':r});c.emit(r,net,'joint-first')
   pin=order[1];other='USB_PORT3_'+('N'if pin==6 else'P');q=c.ports['U10',pin]
   with contextlib.redirect_stdout(io.StringIO()):
    try:r2=solve(c.objects,other,q,(*q[:2],'bottom'),['top','bottom'],1,width=width,bounds=(q[0]-4,q[1]-4,q[0]+4,q[1]+4),step=.05,goal_is_plane=True)
    except RuntimeError as e:why=str(e)
   if why:trials.append({'width_mm':width,'order':order,'first_site':[x,y],'reason':why});continue
   paths.append({'net':other,'source':['U10',pin],'route':r2});winner={'width_mm':width,'order':order,'paths':paths};break
  print(json.dumps({'width_mm':width,'order':order,'candidate_sites':len(candidates),'attempts':len(trials),'winner':bool(winner)}),flush=True)
  if winner:break
 if winner:break
out={'status':'PAIRED_BREAKOUT_FEASIBILITY_ONLY_NO_COPPER_APPLIED'if winner else'NO_PAIR_IN_BOUNDED_SEARCH_NO_COPPER_APPLIED','baseline_sha256':c.sha,'candidate':winner,'first_via_grid_mm':.1,'wire_search_grid_mm':.05,'local_half_width_mm':4,'maximum_first_sites_per_order_and_width':96,'rejected_trials':trials,'ground_reference_full_channel_impedance_and_hardware_accepted':False}
(D/'joint-breakout-probe.json').write_text(json.dumps(out,indent=2)+'\n');print(out['status'],flush=True)
