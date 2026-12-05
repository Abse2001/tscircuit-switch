"""Quantify route tradeoffs; do not accept USB impedance, return or core supply operation."""
from pathlib import Path
import json,hashlib,math
R=Path(__file__).resolve().parents[1];d=R/'dist/controller-usb-joint';old=json.load(open(R/'dist/hub-local-bulk/circuit.json'));plan=json.load(open(R/'evidence/controller/usb-pair/joint-three-control-trial.json'))['candidate'];rows=json.load(open(d/'circuit.json'))
def metrics(route):
 lengths={}
 for a,b in zip(route,route[1:]):
  if a['route_type']==b['route_type']=='wire'and a['layer']==b['layer']:lengths[a['layer']]=lengths.get(a['layer'],0)+math.dist((a['x'],a['y']),(b['x'],b['y']))
 return {'wire_length_mm':sum(lengths.values()),'by_layer_mm':lengths,'vias':sum(x['route_type']=='via'for x in route),'widths_mm':sorted({x['width']for x in route if x['route_type']=='wire'})}
paths=[]
for p in plan['paths']:
 v={'net':p['net'],'new':metrics(p['route'])}
 if 'replaces_trace'in p:v.update(replaces_trace=p['replaces_trace'],old=metrics(next(t['route']for t in old if t['type']=='pcb_trace'and t['pcb_trace_id']==p['replaces_trace'])))
 else:v.update(source=p['source'],destination=p['destination'])
 paths.append(v)
usb={p['net']:p['new']for p in paths if p['net'].startswith('CTRL_USB')or p['net'].startswith('CTRL_SWITCH_USB')};nm=usb['CTRL_USB_N']['wire_length_mm']+usb['CTRL_SWITCH_USB_N']['wire_length_mm'];pm=usb['CTRL_USB_P']['wire_length_mm']+usb['CTRL_SWITCH_USB_P']['wire_length_mm']
cs={c['source_component_id']:c for c in rows if c['type']=='source_component'};parts={c['name']:c for c in cs.values()};assert parts['R600']['resistance']==parts['R601']['resistance']==27
out={'status':'ROUTE_GEOMETRY_AND_TRADEOFFS_ONLY','input_sha256':hashlib.sha256((d/'circuit.json').read_bytes()).hexdigest(),'paths':paths,'series_resistors_ohm':27,'USB_copper_total_N_mm':nm,'USB_copper_total_P_mm':pm,'absolute_copper_length_difference_mm':abs(nm-pm),'limits':['Series resistor package, internal silicon delay and via electrical length excluded from copper-length difference','Independent geometric routes do not establish90ohm differential impedance, coupling, common-mode behavior, skew or return continuity','Bottom layer reference is not qualified by an inner1GND projection through inner2power copper','Three prior escapes changed; core branch length/via tradeoff must be qualified for supply impedance, transient response and bypass effectiveness','Controller USB is RP2040 full speed; complete controller host path and Linux operation unaccepted'],'USB_SI_accepted':False,'core_supply_operation_accepted':False,'hardware_accepted':False};(d/'route-tradeoffs.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps({'USB_N_mm':nm,'USB_P_mm':pm,'length_difference_mm':abs(nm-pm),'hardware_accepted':False}))
