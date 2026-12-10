"""Searches the charger's I2C tap (U300 SCL/SDA -> the touch bus vias by the module connector) in two legs and
writes evidence/power/battery-system/i2c-tap-routes.json, which scripts/plan_carrier_power_jobs.py lays and checks.

The copper state it searches in is the battery-system plan without the tap:
  POWER_DUMP=/path/objs.pkl POWER_PARTIAL=1 python3 scripts/plan_carrier_power.py
  python3 scripts/plan_power_i2c_tap.py /path/objs.pkl
"""
import sys,json,pickle,hashlib
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from local_routing_context import Context
from local_copper_router import solve
from shapely.geometry import LineString,Point
R=Path(__file__).resolve().parents[1];D=R/'dist/carrier-power-parts/circuit.json'
c=Context(D,hashlib.sha256(D.read_bytes()).hexdigest());objs=pickle.load(open(sys.argv[1],'rb'))
# net, charger pin, waypoint on the bottom layer south of the panel connector, tap (an existing via of the bus)
JOBS=[('CTP_SCL',14,(-90.0,-26.0,'bottom'),(-40.1,-2.8,'bottom')),('CTP_SDA',15,(-91.0,-27.0,'bottom'),(-40.0,-3.4,'bottom'))]
out={}
for net,pin,way,tap in JOBS:
 a=c.ports[('U300',pin)]
 r1=solve(objs,net,a,way,['top','bottom'],2,width=.15,bounds=(-97,-46,-80,-22),step=.05,max_nodes=6_000_000,max_seconds=600,via_wire_gap=.351,hweight=1.5)
 print(net,'leg 1',len(r1),flush=True)
 r2=solve(objs,net,way,tap,['bottom','top','inner2'],4,width=.15,bounds=(-95,-30,-30,14),step=.1,max_nodes=12_000_000,max_seconds=1500,via_wire_gap=.351,hweight=2.)
 print(net,'leg 2',len(r2),flush=True)
 r=r1+r2[1:];out[net]=r
 for q,n in zip(r,r[1:]+[None]):
  if q['route_type']=='via':objs.append({'id':'tap','kind':'via','net':net,'layers':{'top','inner1','inner2','bottom'},'g':Point(q['x'],q['y']).buffer(.23)})
  elif n and n['route_type']=='wire'and n['layer']==q['layer']and(q['x'],q['y'])!=(n['x'],n['y']):objs.append({'id':'tap','kind':'wire','net':net,'layers':{q['layer']},'g':LineString([(q['x'],q['y']),(n['x'],n['y'])]).buffer(.075)})
 (R/'evidence/power/battery-system/i2c-tap-routes.json').write_text(json.dumps(out,indent=1)+'\n')
print('written',{k:len(v)for k,v in out.items()})
