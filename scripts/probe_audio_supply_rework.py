"""Reserve both hub USB escapes, then probe a same-width supply replacement; no copper applied."""
import sys,json
from pathlib import Path
sys.path.insert(0,'scripts');from local_routing_context import Context
from local_copper_router import solve
c=Context('dist/audio-usb-pair/circuit.json','6087fb2334b9a8676f9646f2f052072fcf49bba213ceffc22bcb38a9f0edbd8b')
j=json.load(open('evidence/controller/audio-upstream/supply-wall-diagnostic.json'));t=next(t for t in j['trials']if t['diagnostic_removed_tracks']==['hub_3v3_18']and t['width_mm']==.3)
c.objects=[o for o in c.objects if not o['id'].startswith('hub_3v3_18:')]
for p in t['paths']:c.emit(p['route'],p['net'],'reserve-'+p['net'])
old=next(x for x in c.j if x['type']=='pcb_trace'and x['pcb_trace_id']=='hub_3v3_18');a=old['route'][0];b=old['route'][-1]
prefix=old['route'][:16];assert prefix[-1]['route_type']=='wire'and prefix[-1]['layer']=='bottom'
splice=prefix[-1];trials=[];winner=None
for layers,vc in [(['top','bottom'],1),(['top','inner1','inner2','bottom'],1)]:
 try:r=solve(c.objects,'HUB_3V3',(splice['x'],splice['y'],'bottom'),(b['x'],b['y'],'top'),layers,vc,width=.2,bounds=(-5,12,3,27),step=.1)
 except RuntimeError as e:trials.append({'layers':layers,'reason':str(e)});continue
 winner={'replaces_track':'hub_3v3_18','net':'HUB_3V3','width_mm':.2,'route':prefix+r[1:],'unchanged_original_prefix_route_nodes':len(prefix),'removed_original_suffix_begins_at_node':16,'reserved_USB_breakouts':t['paths']};break
out={'status':'SUPPLY_REWORK_FEASIBILITY_NO_COPPER_APPLIED','baseline_sha256':c.sha,'candidate':winner,'rejected_trials':trials,'ground_all_old_supply_partitions_reference_complete_USB_native_checks_required':True,'hardware_accepted':False}
Path('evidence/controller/audio-upstream/supply-rework-probe.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps({'status':out['status'],'found':bool(winner),'rejected':len(trials)}),flush=True)
