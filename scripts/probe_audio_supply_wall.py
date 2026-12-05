"""Diagnostic obstacle removal to identify hub breakout blockers; no copper applied."""
import sys,json
from pathlib import Path
sys.path.insert(0,'scripts');from local_routing_context import Context
from local_copper_router import solve
c=Context('dist/audio-usb-pair/circuit.json','6087fb2334b9a8676f9646f2f052072fcf49bba213ceffc22bcb38a9f0edbd8b');old=list(c.objects);trials=[]
for removed in [['hub_3v3_18'],['hub_bypass_supply_6'],['hub_3v3_18','hub_bypass_supply_6']]:
 for width in [.3,.25,.2]:
  c.objects=[o for o in old if not any(o['id'].startswith(t+':')for t in removed)];paths=[];error=None
  for pin in [6,7]:
   net='USB_PORT3_'+('N'if pin==6 else'P');q=c.ports['U10',pin]
   try:r=solve(c.objects,net,q,(*q[:2],'bottom'),['top','bottom'],1,width=width,bounds=(q[0]-4,q[1]-4,q[0]+4,q[1]+4),step=.05,goal_is_plane=True)
   except RuntimeError as e:error=str(e);break
   paths.append({'net':net,'route':r});c.emit(r,net,'probe-'+str(pin))
  trials.append({'diagnostic_removed_tracks':removed,'width_mm':width,'paths':paths,'error':error});print(removed,width,len(paths),error,flush=True)
Path('evidence/controller/audio-upstream/supply-wall-diagnostic.json').write_text(json.dumps({'status':'DIAGNOSTIC_OBSTACLE_REMOVAL_ONLY_NO_BOARD_COPPER_CHANGED','baseline_sha256':c.sha,'trials':trials,'any_supply_reroute_or_USB_pair_accepted':False},indent=2)+'\n')
