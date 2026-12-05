"""Plan MCU and PD local AON bypass trees; no global source or rail enable."""
from pathlib import Path
import json
from local_routing_context import Context
from local_copper_router import solve
R=Path(__file__).resolve().parents[1];D=R/'evidence/power/aon-local-supplies';D.mkdir(parents=True,exist_ok=True)
c=Context(R/'dist/system-local-supplies/circuit.json','abf6c2bd5aa15ed5be4c8a65a4a74dd99e7b92160c392a65050d1ca345e36865')
assert 'AON_3V3'not in c.trace_nets.values(),'Do not duplicate pre-existing AON copper'
tasks=[('U97',1,'C930',1,.25),('U97',9,'C935',1,.25),('U97',24,'C931',1,.25),
 ('U97',36,'C932',1,.25),('U97',48,'C933',1,.25),
 ('C935',1,'C930',1,.3),('C931',1,'C935',1,.3),('C932',1,'C931',1,.3),('C933',1,'C930',1,.3),
 ('C934',1,'C930',1,.3),('C936',1,'C935',1,.3),
 ('R931',1,'C933',1,.2),('R933',1,'C931',1,.2),('R934',1,'R933',1,.2),
 ('U90',22,'C1901',1,.25),('R1900',1,'C1901',1,.2),
 ('R1901',1,'R1900',1,.2),('R1902',1,'R1901',1,.2),('R1903',1,'R1902',1,.2)]
paths=[];failures=[];unrouted=[]
out={'status':'PLAN_ONLY_NATIVE_AND_INDEPENDENT_CHECKS_REQUIRED','baseline_sha256':c.sha,
 'paths':paths,'unrouted':unrouted,'failures':failures,'required_tasks':len(tasks),
 'net':'AON_3V3','global_source_or_trunk_added':False,'hardware_accepted':False}
for r,p,s,t,width in tasks:
    src=(r,p);dst=(s,t);net='AON_3V3';assert c.port_nets[src]==c.port_nets[dst]=={net}
    q=c.ports[src];z=c.ports[dst];route=None
    for layers,count in [(['top'],0),(['top','bottom'],2),(['top','inner1','inner2','bottom'],2)]:
        try:
            route=solve(c.objects,net,q,z,layers,count,width=width,
                bounds=(min(q[0],z[0])-3,min(q[1],z[1])-3,max(q[0],z[0])+3,max(q[1],z[1])+3),step=.05)
            break
        except RuntimeError as e:
            failures.append({'source':src,'destination':dst,'width_mm':width,'layers':layers,'reason':str(e)})
            print('REJECT',failures[-1],flush=True)
    if route is None:unrouted.append({'source':src,'destination':dst});continue
    paths.append({'net':net,'source':src,'destination':dst,'connection':f'.{r} > .pin{p}','width_mm':width,'route':route})
    c.emit(route,net,'aon-local-'+str(len(paths)))
    print('PLANNED',src,dst,'vias',sum(x['route_type']=='via'for x in route),flush=True)
    (D/'paths.json').write_text(json.dumps(out,indent=2)+'\n')
(D/'paths.json').write_text(json.dumps(out,indent=2)+'\n')
if len(paths)==len(tasks)and not unrouted:
    (D/'initial-paths.json').write_text(json.dumps(out,indent=2)+'\n')
print('PLAN SUMMARY',len(paths),'of',len(tasks),'unrouted',len(unrouted),flush=True)
