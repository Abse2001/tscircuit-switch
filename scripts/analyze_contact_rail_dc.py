"""Conditional resistance of new interconnects only; no supply or load acceptance."""
from pathlib import Path
import json,math,hashlib,heapq,collections
R=Path(__file__).resolve().parents[1];d=R/'dist/contact-rails';plan=json.load(open(R/'evidence/power/contact-rails/paths.json'));results=[]
for name,outer,barrel,etch,temp in [('nominal',35,25,0,20),('thin_copper_stress',25,18,.02,85)]:
 rho=1.724e-8*(1+.00393*(temp-20))
 for c in plan['clusters']:
  if c['pending'] or not c['paths']:continue
  adj=collections.defaultdict(list);terminals=set();length=0;nv=0
  def key(p,layer):return(round(p['x'],8),round(p['y'],8),layer)
  for p in c['paths']:
   route=p['route'];terminals.update([key(route[0],route[0]['layer']),key(route[-1],route[-1]['layer'])])
   for a,b in zip(route,route[1:]):
    if a['route_type']==b['route_type']=='wire' and a['layer']==b['layer']:
     ll=math.hypot(a['x']-b['x'],a['y']-b['y']);res=rho*ll*1e-3/((a['width']-etch)*1e-3*outer*1e-6);u,v=key(a,a['layer']),key(b,b['layer']);length+=ll
    elif a['route_type']=='via':
     res=rho*.0016/(math.pi*((.00015+barrel*1e-6)**2-.00015**2));u,v=key(a,a['from_layer']),key(a,a['to_layer']);nv+=1
    else:continue
    if u!=v:adj[u].append((v,res));adj[v].append((u,res))
  worst=0
  for src in terminals:
   dist={src:0};queue=[(0,src)]
   while queue:
    cost,u=heapq.heappop(queue)
    if cost>dist[u]+1e-12:continue
    for v,res in adj[u]:
     nc=cost+res
     if nc<dist.get(v,math.inf):dist[v]=nc;heapq.heappush(queue,(nc,v))
   assert terminals.issubset(dist),(c['net'],'disconnected endpoint graph')
   worst=max(worst,max(dist[t] for t in terminals))
  current={'MODULE_5V':3.,'NVME_3V3':2.,'HP_3V3':.2,'USB_PORT1_VBUS':.5}[c['net']]
  results.append({'scenario':name,'net':c['net'],'copper_temperature_C':temp,'outer_copper_um':outer,'barrel_plating_um':barrel,'width_reduction_mm':etch,'total_new_wire_mm':length,'full1_6mm_barrels_charged':nv,'maximum_terminal_pair_resistance_ohm':worst,'hypothetical_total_current_A':current,'conditional_I_times_max_pair_R_V':current*worst,'conditional_I2_times_max_pair_R_W':current*current*worst})
out={'status':'CONDITIONAL_NEW_INTERCONNECT_RESISTANCE_ONLY','input_sha256':hashlib.sha256((d/'circuit.json').read_bytes()).hexdigest(),'scenarios':results,'method':'Dijkstra over authored path endpoints, exact segment lengths and widths; full1.6mm via barrels; longest shortest-resistance terminal pair; no benefit credited for pad/plane spreading or same-net route intersections','limitations':['Hypothetical currents are analytical allocations, not guaranteed module/SSD/USB/headphone demands','No new source feed, regulator or load connector was added; worst terminal-pair R is not a qualified source-to-load path','Does not include connector contacts, source tolerance/impedance, load transients, capacitor bias/ESR, pad spreading or assembled hardware','Copper thickness/plating/etch/temperature are assumptions, not agreed fabrication or thermal acceptance','I times R and I squared R are comparisons under allocations, not a solved arbitrary multi-source injection network or a temperature-rise prediction'],'hardware_accepted':False}
(d/'contact-rail-dc-screen.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(results,indent=2))
