import sys,json
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from local_routing_context import Context
from paired_corridor_router import solve
c=Context('dist/outer-drill-repair/circuit.json','70dd660a036fb033ce55cc48ecf9d6e1fa9fc05767c6501cbf3ff1640b4d829b');out={'status':'UNAPPLIED_CENTERLINE_ONLY_NOT_COMPLETE_PAIRED_ROUTING','baseline_sha256':c.sha,'paths':[],'failures':[]}
for y in [12.4,13.6]:
 try:
  r=solve(c.objects,'PAIR_CORRIDOR',(-20.4,y,'top'),(-12.8,9,'top'),['top'],0,width=.65,bounds=(-22,6,-10,17),step=.05)
  out['paths'].append({'start_y':y,'center_route':r})
 except Exception as e:out['failures'].append({'start_y':y,'error':str(e)})
Path('evidence/controller/module-usb-pair/top-corridor-diagnostic.json').write_text(json.dumps(out,indent=2)+'\n');print('corridors',len(out['paths']),out['failures'])
