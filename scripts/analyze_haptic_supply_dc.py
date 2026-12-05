"""Conservative route-only input-drop screen; current allocations are not approval."""
import json,hashlib,math,heapq,collections
from pathlib import Path
R=Path(__file__).resolve().parents[1];d=R/'dist/haptic-supply';raw=(d/'circuit.json').read_bytes();j=json.loads(raw);ns={x['source_net_id']:x['name'] for x in j if x['type']=='source_net'};st={x['source_trace_id']:x for x in j if x['type']=='source_trace'};cs={x['source_component_id']:x['name'] for x in j if x['type']=='source_component'};sp={x['source_port_id']:(cs.get(x['source_component_id']),x.get('pin_number')) for x in j if x['type']=='source_port'}
def key(x,y,l):return (round(x,6),round(y,6),l)
ports={sp[x['source_port_id']]:key(x['x'],x['y'],x['layers'][0]) for x in j if x['type']=='pcb_port'}
def net(t):
 s=t.get('source_trace_id');return ns.get(s) or next(iter([ns[n] for n in st[s]['connected_source_net_ids']]),None)
traces=[t for t in j if t['type']=='pcb_trace' and net(t)=='HAPTIC_3V3'];assert len(traces)==17
scenarios=[]
for name,outer_um,barrel_um,etch_mm,temp,loads in [('design_allocation',35,20,0,80,[(('U64',10),.065),(('U65',10),.065),(('U67',8),.009),(('U68',8),.009),(('U69',6),.002)]),('thin_copper_stress',25,18,.02,85,[(('U64',10),.09),(('U65',10),.09),(('U67',8),.009),(('U68',8),.009),(('U69',6),.002)])]:
 rho=1.724e-8*(1+.00393*(temp-20));edges=[];adj=collections.defaultdict(list)
 for t in traces:
  for a,b in zip(t['route'],t['route'][1:]):
   if a['route_type']==b['route_type']=='wire' and a['layer']==b['layer']:
    length=math.hypot(a['x']-b['x'],a['y']-b['y']);u=key(a['x'],a['y'],a['layer']);v=key(b['x'],b['y'],b['layer']);res=rho*(length*1e-3)/((a['width']-etch_mm)*1e-3*outer_um*1e-6);kind='wire'
   elif a['route_type']=='via':
    u=key(a['x'],a['y'],a['from_layer']);v=key(a['x'],a['y'],a['to_layer']);length=1.6;res=rho*.0016/(math.pi*((.3e-3/2+barrel_um*1e-6)**2-(.3e-3/2)**2));kind='barrel'
   else:continue
   if u==v:continue
   i=len(edges);edges.append({'u':u,'v':v,'R':res,'kind':kind,'length_mm':length});adj[u].append((v,i));adj[v].append((u,i))
 source=ports[('U66',1)];dist={source:0};prev={};queue=[(0,source)]
 while queue:
  cost,u=heapq.heappop(queue)
  if cost>dist[u]+1e-12:continue
  for v,i in adj[u]:
   newcost=cost+edges[i]['R']
   if newcost<dist.get(v,math.inf)-1e-12:dist[v]=newcost;prev[v]=(u,i);heapq.heappush(queue,(newcost,v))
 paths={};currents=collections.defaultdict(float)
 for label,current in loads:
  node=ports[label];assert node in dist,label;path=[]
  while node!=source:
   node,i=prev[node];path.append(i);currents[i]+=current
  paths[label]=path
 sinks=[]
 for label,current in loads:
  path=paths[label];sinks.append({'sink':label,'assumed_current_A':current,'path_resistance_ohm':sum(edges[i]['R'] for i in path),'drop_V_including_shared_feed_load':sum(edges[i]['R']*currents[i] for i in path),'wire_length_mm':sum(edges[i]['length_mm'] for i in path if edges[i]['kind']=='wire'),'full_length_barrels_charged':sum(edges[i]['kind']=='barrel' for i in path)})
 scenarios.append({'name':name,'outer_copper_um':outer_um,'barrel_plating_um':barrel_um,'width_reduction_mm':etch_mm,'copper_temperature_C':temp,'assumed_total_current_A':sum(i for n,i in loads),'sinks':sinks,'route_I2R_W':sum(edges[i]['R']*current**2 for i,current in currents.items())})
out={'input_sha256':hashlib.sha256(raw).hexdigest(),'status':'ROUTING_SCREEN_ONLY','method':'Endpoint graph of explicit seventeen supply paths; shortest-resistance paths; shared feed carries sum of assumed sink currents; parallel-path benefit ignored; full 1.6mm barrels charged','scenarios':scenarios,'limitations':['Load split is an engineering allocation, not a guaranteed controller or motor current maximum','150mA/200mA total haptic load splits are hypothetical; actual actuators and firmware remain unspecified; neither is an approved load bound','Excludes U66 output tolerance/impedance, pad spreading, regulator transient response, capacitor impedance and thermal behavior','Copper and barrel stress dimensions are assumptions, not an agreed fabrication stack','LDO/driver bypass and return loops require separate review; main CTRL_SYS5V switch also carries controller and LDO ground currents'],'hardware_accepted':False};(d/'haptic-dc-screen.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
