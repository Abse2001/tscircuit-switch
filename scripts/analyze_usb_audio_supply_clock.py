"""Conditional added-wire resistance; no rail budget or dynamic-PDN acceptance."""
from pathlib import Path
import hashlib, json, math
R=Path(__file__).resolve().parents[1];d=R/'dist/usb-audio-supply-clock';raw=(d/'circuit.json').read_bytes();p=json.load(open(R/'evidence/power/usb-audio-supply-clock/paths.json'));branches=[]
for path in p['paths']:
 lengths={layer:sum(math.dist((u['x'],u['y']),(v['x'],v['y'])) for u,v in zip(path['route'],path['route'][1:]) if u['route_type']==v['route_type']=='wire' and u['layer']==v['layer']==layer) for layer in ['top','inner1','inner2','bottom']}
 scenarios=[]
 for label,outer,inner,width_loss,temp in [('nominal',.035,.0152,0,20),('thin_hot',.025,.012,.02,85)]:
  rho=1.724e-5*(1+.00393*(temp-20));resistance=sum(rho*length/((path['width_mm']-width_loss)*(outer if layer in ['top','bottom'] else inner))for layer,length in lengths.items())
  scenarios.append({'name':label,'assumed_outer_copper_mm':outer,'assumed_inner_copper_mm':inner,'assumed_width_loss_mm':width_loss,'assumed_temperature_C':temp,'partial_wire_R_ohms':resistance,'comparison_currents_A':([.1,.3]if path['net'].endswith('VBUS')and path['source'][0]!='R2520'else[.0001,.001]),'partial_wire_drop_V':[resistance*i for i in([.1,.3]if path['net'].endswith('VBUS')and path['source'][0]!='R2520'else[.0001,.001])]})
 branches.append({'net':path['net'],'source':path['source'],'destination':path['destination'],'width_mm':path['width_mm'],'wire_length_by_layer_mm':lengths,'wire_length_mm':sum(lengths.values()),'fullstack_vias':sum(v['route_type']=='via'for v in path['route']),'scenarios':scenarios})
report={'status':'CONDITIONAL_PARTIAL_WIRE_SCREEN_ONLY','input_sha256':hashlib.sha256(raw).hexdigest(),'branches':branches,'limits':['All per-branch comparison currents are arbitrary; none is an allocated load or protection guarantee','No barrel/contact/source/ground/dynamic or parallel-path impedance included','TPS2054B500mA continuous rating is not a500mA protection ceiling; verify fault range and shared package limits','Audio codec, headphone supply, USB sense, inrush and upstream SYS5V capacity require a complete allocation','Remote supply routing does not qualify input/output bypass placement or oscillator/USB performance','Copper thicknesses and etch loss are assumptions, not a fabricator quotation or guaranteed stack','No supply tolerance, sequencing, thermal, backpower or loop stability acceptance'],'manufacturing_ready':False,'hardware_accepted':False}
(d/'usb-switch-wire-screen.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps({'branches':len(branches),'lengths_mm':[round(x['wire_length_mm'],3)for x in branches],'vias':sum(x['fullstack_vias']for x in branches),'hardware_accepted':False}))
