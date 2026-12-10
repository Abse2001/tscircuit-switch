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
def free(p,net):
 """the grid point nearest p that is 0.4 mm clear of other nets on its layer"""
 x0,y0,l=p;obs=[o for o in objs if o['net']!=net and l in o['layers']and o['g'].distance(Point(x0,y0))<4]
 for d in range(0,30):
  for i in range(-d,d+1):
   for k in range(-d,d+1):
    if max(abs(i),abs(k))!=d:continue
    q=Point(round(x0+i*.1,1),round(y0+k*.1,1))
    if all(q.distance(o['g'])>=.4 for o in obs):return(q.x,q.y,l)
 raise RuntimeError(f'no free point near {p}')
def lay(r,net):
 for q,n in zip(r,r[1:]+[None]):
  if q['route_type']=='via':objs.append({'id':'tap','kind':'via','net':net,'layers':{'top','inner1','inner2','bottom'},'g':Point(q['x'],q['y']).buffer(.23)})
  elif n and n['route_type']=='wire'and n['layer']==q['layer']and(q['x'],q['y'])!=(n['x'],n['y']):objs.append({'id':'tap','kind':'wire','net':net,'layers':{q['layer']},'g':LineString([(q['x'],q['y']),(n['x'],n['y'])]).buffer(.075)})
# net, charger pin, waypoints (bottom layer north of the charger, then inner2 west and north of the panel connector),
# tap (an existing via of the bus by the module connector)
JOBS=[('CTP_SCL',14,[(-90.0,-26.0,'bottom'),(-80.0,-8.0,'inner2')],(-40.1,-2.8,'inner2')),('CTP_SDA',15,[(-91.0,-27.0,'bottom'),(-81.0,-7.2,'inner2')],(-40.0,-3.4,'inner2'))]
BOX=[(-97,-46,-80,-22),(-96,-30,-74,-3),(-85,-14,-35,8)]
F=R/'evidence/power/battery-system/i2c-tap-routes.json'
out=json.loads(F.read_text())if F.exists()and'--keep'in sys.argv else{}   # --keep: nets already in the file are not searched again
for net,pin,ways,tap in JOBS:
 if net in out:lay(out[net],net);continue
 pts=[c.ports[('U300',pin)]]+[free(w,net)for w in ways]+[tap];r=[]
 for n,(a,b) in enumerate(zip(pts,pts[1:])):
  leg=solve(objs,net,a,b,['top','bottom','inner2'],2 if n<2 else(3 if net=='CTP_SCL'else 5),width=.15,bounds=BOX[n],step=.05 if n==0 else .1,max_nodes=12_000_000,max_seconds=1500,via_wire_gap=.351,hweight=1.5 if n==0 else 3.)
  print(net,'leg',n,len(leg),flush=True);r=r+leg[1:]if r else leg
 out[net]=r

 lay(r,net)
 (R/'evidence/power/battery-system/i2c-tap-routes.json').write_text(json.dumps(out,indent=1)+'\n')
print('written',{k:len(v)for k,v in out.items()})
