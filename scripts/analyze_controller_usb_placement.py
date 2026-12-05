"""Quantify route tradeoffs; do not accept USB impedance, return or core supply operation."""
from pathlib import Path
import json,hashlib,math
R=Path(__file__).resolve().parents[1];d=R/'dist/controller-usb-placement';old=json.load(open(R/'dist/hub-local-bulk/circuit.json'));plan=json.load(open(R/'evidence/controller/usb-placement/paths.json'));rows=json.load(open(d/'circuit.json'))
def metrics(route):
 lengths={}
 for a,b in zip(route,route[1:]):
  if a['route_type']==b['route_type']=='wire'and a['layer']==b['layer']:lengths[a['layer']]=lengths.get(a['layer'],0)+math.dist((a['x'],a['y']),(b['x'],b['y']))
 return {'wire_length_mm':sum(lengths.values()),'by_layer_mm':lengths,'vias':sum(x['route_type']=='via'for x in route),'widths_mm':sorted({x['width']for x in route if x['route_type']=='wire'})}
paths=[]
for p in plan['paths']:
 v={'net':p['net'],'new':metrics(p['route'])}
 if 'replaces_trace'in p:v.update(replaces_trace=p['replaces_trace'],old=metrics(next(t['route']for t in old if t['type']=='pcb_trace'and t['pcb_trace_id']==p['replaces_trace'])))
 else:v.update(source=p.get('source',['C607',2]),destination=p.get('destination',['GND_PLANE',p['route'][-1].get('layer')]))
 paths.append(v)
usb={p['net']:p['new']for p in paths if p['net'].startswith('CTRL_USB')or p['net'].startswith('CTRL_SWITCH_USB')};nm=usb['CTRL_USB_N']['wire_length_mm']+usb['CTRL_SWITCH_USB_N']['wire_length_mm'];pm=usb['CTRL_USB_P']['wire_length_mm']+usb['CTRL_SWITCH_USB_P']['wire_length_mm']
cs={c['source_component_id']:c for c in rows if c['type']=='source_component'};parts={c['name']:c for c in cs.values()};assert parts['R600']['resistance']==parts['R601']['resistance']==27
def physical_port(rows,ref,pin):
 cn={x['source_component_id']:x['name']for x in rows if x['type']=='source_component'};pid=next(x['source_port_id']for x in rows if x['type']=='source_port'and cn.get(x['source_component_id'])==ref and x.get('pin_number')==pin);p=next(x for x in rows if x['type']=='pcb_port'and x['source_port_id']==pid);return(p['x'],p['y'])
placement_distances=[]
for ref,pin in [('R600',46),('R601',47),('C607',48)]:placement_distances.append({'part':ref,'target_U60_pin':pin,'old_straight_pad_distance_mm':math.dist(physical_port(old,ref,1),physical_port(old,'U60',pin)),'new_straight_pad_distance_mm':math.dist(physical_port(rows,ref,1),physical_port(rows,'U60',pin)),'distance_is_not_HF_or_termination_acceptance':True})
out={'status':'ROUTE_GEOMETRY_AND_TRADEOFFS_ONLY','input_sha256':hashlib.sha256((d/'circuit.json').read_bytes()).hexdigest(),'paths':paths,'placement_distances':placement_distances,'series_resistors_ohm':27,'USB_copper_total_N_mm':nm,'USB_copper_total_P_mm':pm,'absolute_copper_length_difference_mm':abs(nm-pm),'limits':['Series resistor package, internal silicon delay and via electrical length excluded from copper-length difference','Independent geometric routes do not establish90ohm differential impedance, coupling, common-mode behavior, skew or return continuity','Bottom layer reference is not qualified by an inner1GND projection through inner2power copper','Five prior escapes and three placements changed; core branch length/via tradeoff must be qualified for supply impedance, transient response and bypass effectiveness','Controller USB is RP2040 full speed; complete controller host path and Linux operation unaccepted'],'USB_SI_accepted':False,'core_supply_operation_accepted':False,'hardware_accepted':False};(d/'route-tradeoffs.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps({'USB_N_mm':nm,'USB_P_mm':pm,'length_difference_mm':abs(nm-pm),'hardware_accepted':False}))
