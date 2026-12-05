"""Conditional DC path resistance only; no PDN/stability/switch-loop qualification."""
from pathlib import Path
import json,hashlib,math
R=Path(__file__).resolve().parents[1];d=R/'dist/hub-local-power';plans=[json.load(open(R/f)) for f in ['evidence/power/usb-port2/paths.json','evidence/power/usb-port2/hub-switch-path.json']];local=json.load(open(R/'evidence/power/hub-local-power/local-paths.json'));entries=[('USB_PORT2_VBUS',plans[0]['paths'][0],.5),('HUB_BUCK_SW',plans[1]['paths'][0],1.)]+[(c['net'],p,.1 if p['source'][0]=='C107' else .02)for c in local['clusters']for p in c['paths']];scenarios=[]
for name,outer,barrel,etch,temp in [('nominal',35,25,0.,20),('thin_hot',25,18,.02,85)]:
 rho=1.724e-8*(1+.00393*(temp-20));paths=[]
 for net,p,current in entries:
  rr=0.;length=0.;vias=0
  for a,b in zip(p['route'],p['route'][1:]):
   if a['route_type']==b['route_type']=='wire'and a['layer']==b['layer']:
    ll=math.hypot(a['x']-b['x'],a['y']-b['y']);length+=ll;rr+=rho*ll*1e-3/((a['width']-etch)*1e-3*outer*1e-6)
   elif a['route_type']=='via':vias+=1;rr+=rho*.0016/(math.pi*((.00015+barrel*1e-6)**2-.00015**2))
  paths.append({'net':net,'source':p['source'],'wire_length_mm':length,'full1_6mm_barrels_charged':vias,'resistance_ohm':rr,'hypothetical_current_A':current,'conditional_drop_V':rr*current})
 loops=[]
 for cap,net in [('C107','HUB_1V8_CORE'),('C108','HUB_1V8_PLL')]:
  power=next(x for x in paths if x['net']==net);ground=next(x for x in paths if x['net']=='GND'and x['source'][0]==cap);loops.append({'capacitor':cap,'supply_plus_local_ground_path_R_ohm':power['resistance_ohm']+ground['resistance_ohm'],'conditional_series_drop_V':power['conditional_drop_V']+ground['conditional_drop_V'],'ground_plane_and_hub_ground_return_included':False})
 scenarios.append({'name':name,'outer_copper_um':outer,'barrel_plating_um':barrel,'etch_width_loss_mm':etch,'temperature_C':temp,'paths':paths,'partial_bypass_loops':loops})
out={'status':'CONDITIONAL_ROUTING_DC_ONLY','input_sha256':hashlib.sha256((d/'circuit.json').read_bytes()).hexdigest(),'scenarios':scenarios,'limitations':['Currents are resistance-comparison assumptions only, not actual or accepted load/peak bounds;1.8V branches feed only capacitors, not external DC loads','Switch-node DC drop does not qualify pulsed current, ringing, loop area, EMI, magnetics or regulator stability','Bypass route R is not capacitor ESR/ESL, effective capacitance or regulator-loop qualification','Full1.6mm barrels conservatively charged even for inner-plane taps; stack/plating assumptions are not fabrication acceptance','Ground plane spreading, hub return geometry, source impedance, connector drops and transients excluded'],'hardware_accepted':False};(d/'local-dc-screen.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps({'scenarios':len(scenarios),'hardware_accepted':False}))
