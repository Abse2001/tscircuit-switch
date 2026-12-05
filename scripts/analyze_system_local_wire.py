"""Partial wire resistance only; bypass-loop and full power-path acceptance excluded."""
from pathlib import Path
import hashlib,json,math
R=Path(__file__).resolve().parents[1];D=R/'dist/system-local-supplies'
p=json.loads((R/'evidence/power/system-local-supplies/paths.json').read_text())
rows=[]
for path in p['paths']:
    lengths={l:sum(math.dist((a['x'],a['y']),(b['x'],b['y']))for a,b in zip(path['route'],path['route'][1:])
                  if a['route_type']==b['route_type']=='wire'and a['layer']==b['layer']==l)
             for l in ['top','inner1','inner2','bottom']}
    scenarios=[]
    for name,outer,inner,loss,temp in [('nominal',.035,.0152,0,20),('thin_hot',.025,.012,.02,85)]:
        rho=1.724e-5*(1+.00393*(temp-20))
        resistance=sum(rho*v/((path['width_mm']-loss)*(outer if l in ['top','bottom']else inner))for l,v in lengths.items())
        scenarios.append({'assumption':name,'outer_copper_mm':outer,'inner_copper_mm':inner,
                          'etch_width_loss_mm':loss,'temperature_C':temp,'wire_only_R_ohm':resistance,
                          'drop_V_per_1A_comparison':resistance,'1A_is_allocated_or_expected_load':False})
    rows.append({'source':path['source'],'destination':path['destination'],'width_mm':path['width_mm'],
                 'length_by_layer_mm':lengths,'length_mm':sum(lengths.values()),
                 'vias':sum(v['route_type']=='via'for v in path['route']),'scenarios':scenarios})
out={'input_sha256':hashlib.sha256((D/'circuit.json').read_bytes()).hexdigest(),
     'status':'CONDITIONAL_PARTIAL_WIRE_SCREEN_ONLY','branches':rows,
     'excluded':['via and connector resistance','source and return impedance','capacitor impedance and loop inductance',
                 'transient current and ripple','actual copper thickness and etch tolerance','heat and regulator stability'],
     'global_supply_or_PDN_accepted':False,'hardware_accepted':False}
(D/'wire-screen.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({'branches':len(rows),'max_length_mm':max(x['length_mm']for x in rows),
 'maximum_thin_hot_wire_only_ohm':max(x['scenarios'][1]['wire_only_R_ohm']for x in rows)}))
