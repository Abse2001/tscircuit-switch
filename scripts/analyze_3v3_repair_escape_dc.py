"""Conservative local-track screen only; excludes distribution plane and regulator."""
import json,math,hashlib
from pathlib import Path
R=Path(__file__).resolve().parents[1];d=R/'dist/ctrl-3v3-repair';plan=json.load(open(R/'evidence/controller/ctrl-3v3-local-paths.json'));plan['paths']+=json.load(open(R/'evidence/controller/ctrl-3v3-placement-paths.json'))['paths']+json.load(open(R/'evidence/controller/ctrl-3v3-signal-repair-paths.json'))['paths'];rho=1.724e-8*(1+.00393*(85-20));rows=[]
for p in plan['paths']:
 route=p['route'];length=sum(math.hypot(a['x']-b['x'],a['y']-b['y']) for a,b in zip(route,route[1:]) if a['route_type']==b['route_type']=='wire' and a['layer']==b['layer']);nv=sum(q['route_type']=='via' for q in route)
 # Width undersize of 20um and thin 25um outer copper, full 1.6mm barrel per via.
 resistance=rho*length*.001/((p['width_mm']-.02)*.001*25e-6)+nv*rho*.0016/(math.pi*.0003*18e-6)
 rows.append({'source':p['source'],'width_mm':p['width_mm'],'length_mm':length,'via_count':nv,'resistance_ohm':resistance,'drop_at_100mA_mV':resistance*100})
out={'input_sha256':hashlib.sha256((d/'circuit.json').read_bytes()).hexdigest(),'status':'LOCAL_ESCAPE_ONLY_NOT_COMPLETE_RAIL_QUALIFICATION','assumptions':{'temperature_C':85,'outer_copper_um':25,'width_reduction_um':20,'barrel_copper_um':18,'per_path_screen_current_A':.1,'allocated_local_drop_budget_mV':33},'maximum_screen_drop_mV':max(p['drop_at_100mA_mV'] for p in rows),'paths':rows,'passes_local_budget':all(p['drop_at_100mA_mV']<33 for p in rows),'limitations':['Plane current spreading, root shared current, load transients and regulator regulation excluded','Assumed copper thicknesses are not guaranteed fabrication minima','No per-pin current or regulator thermal qualification']};(d/'local-escape-dc.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps({k:v for k,v in out.items() if k!='paths'}));assert out['passes_local_budget']
