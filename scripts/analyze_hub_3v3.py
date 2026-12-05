"""Conservative route-tree DC comparisons, not extracted PDN or accepted load bounds."""
from pathlib import Path
import json,hashlib,math
R=Path(__file__).resolve().parents[1];d=R/'dist/hub-3v3';plan=json.load(open(R/'evidence/power/hub-3v3/paths.json'));paths=plan['paths'];parent={tuple(p['source']):tuple(p['destination'])for p in paths};root=('L15',2);hub=[q for q in parent if q[0]=='U10'];assert len(hub)==7
scenarios=[]
for name,copper,barrel,etch,temp in [('nominal',35,25,0,20),('thin_hot',25,18,.02,85)]:
 rho=1.724e-8*(1+.00393*(temp-20));res={};segments=[]
 for p in paths:
  rr=length=0;nv=0
  for a,b in zip(p['route'],p['route'][1:]):
   if a['route_type']==b['route_type']=='wire'and a['layer']==b['layer']:
    ll=math.dist((a['x'],a['y']),(b['x'],b['y']));length+=ll;rr+=rho*ll*1e-3/((a['width']-etch)*1e-3*copper*1e-6)
   elif a['route_type']=='via':nv+=1;rr+=rho*.0016/(math.pi*((.00015+barrel*1e-6)**2-.00015**2))
  res[tuple(p['source'])]=rr;segments.append({'source':p['source'],'destination':p['destination'],'R_ohm':rr,'length_mm':length,'full_stack_barrels':nv,'width_mm':p['width_mm']})
 comparisons=[]
 for pin in hub:
  injection={q:.001 for q in parent if q[0].startswith('R')};injection[pin]=.46;flow={q:0. for q in parent}
  for q,current in injection.items():
   seen=set()
   while q!=root:assert q not in seen;seen.add(q);flow[q]+=current;q=parent[q]
  drops={root:0.}
  def drop(q):
   if q not in drops:drops[q]=drop(parent[q])+res[q]*flow[q]
   return drops[q]
  comparisons.append({'concentrated_hub_load_pin':list(pin),'hypothetical_hub_current_A':.46,'hypothetical_each_pullup_current_A':.001,'conditional_pin_drop_V':drop(pin),'conditional_max_all_hub_pin_drop_V':max(drop(q)for q in hub),'maximum_edge_current_A':max(flow.values())})
 scenarios.append({'name':name,'outer_copper_um':copper,'barrel_plating_um':barrel,'etch_loss_mm':etch,'temperature_C':temp,'segments':segments,'comparisons':comparisons,'worst_conditional_hub_drop_V':max(x['conditional_max_all_hub_pin_drop_V']for x in comparisons)})
out={'status':'CONDITIONAL_TREE_DC_ONLY','input_sha256':hashlib.sha256((d/'circuit.json').read_bytes()).hexdigest(),'source':'https://ww1.microchip.com/downloads/aemDocuments/documents/UNG/ProductDocuments/DataSheets/USB2517-USB2517i-Data-Sheet-00001598C.pdf','datasheet_table':'8-2 p50, note8-6 p51','published_7_HS_ports_typ_mA':420,'published_7_HS_ports_max_mA':460,'published_current_all_supplies_combined':True,'published_max_test_condition_not_universal_fault_peak_bound':True,'hypothesis':'Concentrate460mA at each of seven hub3V3 pins in turn, plus1mA at each same-net pullup terminal; no actual pin-current allocation or pullup bound claimed','scenarios':scenarios,'limits':['Only intended route-tree edge endpoints modeled; same-net crossings/parallel copper can reduce DC R','Ground return/source impedance, switching/transient load and source regulation excluded','Barrel charged full1.6mm conservatively; stack/plating not fabrication acceptance','Bypass placement/effective C/ESR/ESL, regulator loop/stability and temperature require separate qualification','No qualified SYS5V source or supply enables added'],'hardware_accepted':False};(d/'hub-dc-screen.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps({'input_sha256':out['input_sha256'],'scenario_worst_drops_V':[(x['name'],x['worst_conditional_hub_drop_V'])for x in scenarios],'hardware_accepted':False}))
