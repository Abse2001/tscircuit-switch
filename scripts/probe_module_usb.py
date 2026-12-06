"""Unapplied additive diagnostics; never supplies native paired routes."""
import sys,json,argparse
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from local_routing_context import Context
from local_copper_router import solve
args=argparse.ArgumentParser();args.add_argument('--max-vias',type=int,choices=[0,2,4],default=2);args.add_argument('--remove-track',action='append',default=[]);args.add_argument('--tag',default='additive');args.add_argument('--physical-only',action='store_true');args=args.parse_args()
layers=['top'] if args.max_vias==0 else ['top','bottom']
c=Context('dist/outer-drill-repair/circuit.json','70dd660a036fb033ce55cc48ecf9d6e1fa9fc05767c6501cbf3ff1640b4d829b')
for tid in args.remove_track:assert tid in c.trace_nets
c.objects=[o for o in c.objects if not any(o['id'].startswith(tid+':')for tid in args.remove_track)]
# Additional 0.006 mm wire envelope closes the older router outer-drill margin.
for o in c.objects:
 if o['kind']=='wire' and o['net']!='GND_REFERENCE_RESERVATION':o['g']=o['g'].buffer(.006)
# Reserve existing inner copper and non-GND barrels beneath outer USB routes.
for o in list(c.objects):
 if o['net']=='GND' or args.physical_only:continue
 for inner,outer in [('inner1','top'),('inner2','bottom')]:
  if inner in o['layers']:
   c.objects.append({**o,'id':'reference-proxy:'+o['id'],'kind':'wire','layers':{outer},'g':o['g'].buffer(.23)})
via_obstacles=[o for o in c.objects if not o['id'].startswith('reference-proxy:')]
result={'new_signal_own_transition_antipads_require_separate_reference_check':True,'removed_for_diagnostic_only':args.remove_track,'max_vias_per_leg':args.max_vias,'layers':layers,'trace_width_mm':.1,'protect_inner_copper_reference':not args.physical_only,'status':'DIAGNOSTIC_ONLY_NOT_NATIVE_OR_PAIRED_ROUTING','baseline_sha256':c.sha,'paths':[],'failures':[]}
for side,pin,dest in [('N',3,7),('P',5,8)]:
 net='USB_HOST_'+side
 try:
  route=solve(c.objects,net,c.ports[('J2',pin)],c.ports[('U50',dest)],layers,args.max_vias,width=.1,bounds=(-29,1,-12,16),step=.05,via_obstacles=via_obstacles)
  begin=len(c.objects);c.emit(route,net,'module-usb-probe-'+side);via_obstacles.extend(c.objects[begin:])
  result['paths'].append({'net':net,'source':['J2',pin],'destination':['U50',dest],'route':route})
  print(side,'found',len(route),flush=True)
 except Exception as e:
  result['failures'].append({'net':net,'error':str(e)});print(side,str(e),flush=True)
Path(f'evidence/controller/module-usb-pair/{args.tag}-{args.max_vias}-via-diagnostic.json').write_text(json.dumps(result,indent=2)+'\n')
