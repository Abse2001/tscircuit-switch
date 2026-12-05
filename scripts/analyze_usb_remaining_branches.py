"""Conditional wire-only comparison; no load allocation or PDN acceptance."""
from pathlib import Path
import hashlib,json,math
R=Path(__file__).resolve().parents[1];d=R/'dist/usb-remaining-branches';raw=(d/'circuit.json').read_bytes();p=json.load(open(R/'evidence/power/usb-remaining-branches/paths.json'));branches=[]
for path in p['paths']:
 lengths={layer:sum(math.dist((u['x'],u['y']),(v['x'],v['y']))for u,v in zip(path['route'],path['route'][1:])if u['route_type']==v['route_type']=='wire'and u['layer']==v['layer']==layer)for layer in ['top','inner1','inner2','bottom']}
 scenarios=[]
 for label,outer,inner,loss,temp in [('nominal',.035,.0152,0,20),('thin_hot',.025,.012,.02,85)]:
  rho=1.724e-5*(1+.00393*(temp-20));r=sum(rho*l/((path['width_mm']-loss)*(outer if layer in ['top','bottom']else inner))for layer,l in lengths.items());scenarios.append(dict(name=label,assumed_outer_copper_mm=outer,assumed_inner_copper_mm=inner,assumed_width_loss_mm=loss,assumed_temperature_C=temp,partial_wire_R_ohms=r,comparison_current_A=.5,partial_wire_drop_V=r*.5))
 branches.append(dict(net=path['net'],source=path['source'],destination=path['destination'],width_mm=path['width_mm'],wire_length_by_layer_mm=lengths,wire_length_mm=sum(lengths.values()),fullstack_vias=sum(v['route_type']=='via'for v in path['route']),scenarios=scenarios))
out=dict(status='CONDITIONAL_PARTIAL_WIRE_SCREEN_ONLY',input_sha256=hashlib.sha256(raw).hexdigest(),branches=branches,limits=['0.5 A is a comparison with switch continuous rating; not an allocated load or short-circuit limit','No via/contact/source/return impedance, capacitor impedance, thermal or dynamic qualification','Long remote output capacitors do not replace local switching-loop bypass placement review','Fabricator copper thickness and etch assumptions are not guaranteed stackup','USB signal routes remain deferred; no USB functional, impedance or complete supply acceptance'],manufacturing_ready=False,hardware_accepted=False)
(d/'wire-screen.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps({'branches':len(branches),'lengths_mm':[x['wire_length_mm']for x in branches],'hardware_accepted':False}))
