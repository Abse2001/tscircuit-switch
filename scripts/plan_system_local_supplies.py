"""Route local bypass clusters only; no new power source or global trunk."""
from pathlib import Path
import json
from local_routing_context import Context
from local_copper_router import solve

R=Path(__file__).resolve().parents[1]
D=R/'evidence/power/system-local-supplies';D.mkdir(parents=True,exist_ok=True)
c=Context(R/'dist/hub-control-escape/circuit.json','e77e41647b79cbe31c50716bfba84aad48ca7a3ec3538bb9aa1fb19a025fed19')
tasks=[
 ('U71',3,'C744',1,.45),('U71',13,'C745',1,.45),('U71',9,'C746',1,.45),
 ('C747',1,'C746',1,.5),('U71',9,'U71',3,.45),('U71',9,'U71',13,.45),
 ('C150',1,'U15',2,.4),('C151',1,'C150',1,.4),
 ('C200',1,'U20',2,.5),('C201',1,'U20',6,.5),
 ('C202',1,'U21',2,.5),('C203',1,'U21',6,.5),
 ('U110',5,'C1100',1,.4),('U110',4,'U110',5,.15)]
paths=[];failures=[];unrouted=[]
out={'status':'PLAN_ONLY_NATIVE_AND_INDEPENDENT_CHECKS_REQUIRED','baseline_sha256':c.sha,
     'paths':paths,'unrouted':unrouted,'failures':failures,'required_tasks':len(tasks),
     'global_source_or_trunk_added':False,'hardware_accepted':False}
for r,p,s,t,width in tasks:
    src=(r,p);dst=(s,t);net='SYS_5V';assert c.port_nets[src]==c.port_nets[dst]=={net}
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
    path={'net':net,'source':src,'destination':dst,'connection':f'.{r} > .pin{p}','width_mm':width,'route':route}
    paths.append(path);c.emit(route,net,'system-local-'+str(len(paths)))
    print('PLANNED',src,dst,'vias',sum(x['route_type']=='via'for x in route),flush=True)
    (D/'paths.json').write_text(json.dumps(out,indent=2)+'\n')
out.update(unrouted=unrouted,failures=failures)
(D/'paths.json').write_text(json.dumps(out,indent=2)+'\n')
print('PLAN SUMMARY',len(paths),'of',len(tasks),'unrouted',len(unrouted),flush=True)
