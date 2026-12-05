"""Actual native USB/reference geometry; no field, impedance or eye acceptance."""
from pathlib import Path
import hashlib,json,math
from shapely.geometry import Polygon,LineString,Point,box
from shapely.ops import unary_union
from local_routing_context import Context,pad_shape
R=Path(__file__).resolve().parents[1];D=R/'dist/audio-usb-pair';raw=(D/'circuit.json').read_bytes();sha=hashlib.sha256(raw).hexdigest()
j=json.loads(raw);p=json.loads((R/'evidence/controller/audio-usb/pair-plan.json').read_text())['candidate']
c=Context(D/'circuit.json',sha)
names={x['source_component_id']:x['name']for x in j if x['type']=='source_component'}
source={x['source_port_id']:x for x in j if x['type']=='source_port'};ports={x['pcb_port_id']:x for x in j if x['type']=='pcb_port'}
ns={x['source_net_id']:x['name']for x in j if x['type']=='source_net'}
ground=json.loads((D/'ground-islands.json').read_text());assert ground['input_sha256']==sha
main=set(ground['groups'][0]['pour_ids']);planes={}
for layer in ['top','inner1','inner2','bottom']:
    shapes=[]
    for x in j:
        if x['type']!='pcb_copper_pour'or x['layer']!=layer or x['pcb_copper_pour_id']not in main:continue
        b=x['brep_shape'];shapes.append(Polygon([(v['x'],v['y'])for v in b['outer_ring']['vertices']],
            [[(v['x'],v['y'])for v in h['vertices']]for h in b.get('inner_rings',[])]))
    planes[layer]=unary_union(shapes)
actual=[x for x in j if x['type']=='pcb_trace'and x['pcb_trace_id'].startswith('audio_pair_')]
assert len(actual)==2
legs=[];signal_vias=[]
for t in actual:
    net=c.trace_nets[t['pcb_trace_id']];plan=next(x for x in p['paths']if x['net']==net)
    pairs=[(tuple(plan['source']),tuple(plan['destination']))];endpads=[]
    for pad in j:
        if pad['type']!='pcb_smtpad'or pad.get('pcb_port_id')not in ports:continue
        s=source[ports[pad['pcb_port_id']]['source_port_id']]
        key=(names.get(s['source_component_id']),s['pin_number'])
        if key in pairs[0]:endpads.append(pad)
    assert len(endpads)==2
    segments=[];outside_pad=0.;total=0.
    for a,b in zip(t['route'],t['route'][1:]):
        if a['route_type']==b['route_type']=='wire'and a['layer']==b['layer']and(a['x'],a['y'])!=(b['x'],b['y']):
            line=LineString([(a['x'],a['y']),(b['x'],b['y'])]);segments.append((a['layer'],line,a['width']));total+=line.length
            pads=unary_union([pad_shape(x)for x in endpads if x['layer']==a['layer']])
            outside_pad+=line.difference(pads).length
    for i,(layer,line,w)in enumerate(segments):
        for k,(other,g,v)in enumerate(segments[:i]):
            if layer!=other:continue
            shared=(tuple(line.coords)[0]==tuple(g.coords)[-1])and i==k+1
            if not shared:assert line.distance(g)>=max(w,v)-1e-7,'Nonadjacent same-leg copper overlap'
    vias=[x for x in t['route']if x['route_type']=='via'];assert len(vias)==2
    signal_vias.extend(vias)
    legs.append({'net':net,'wire_length_mm':total,'wire_outside_endpoint_pads_mm':outside_pad,'via_count':2,
                 'layer_sequence':['top','bottom','top']})
assert abs(legs[0]['wire_length_mm']-legs[1]['wire_length_mm'])<=1
assert abs(legs[0]['wire_outside_endpoint_pads_mm']-legs[1]['wire_outside_endpoint_pads_mm'])<=1
core_y=p['coupled_core_y_mm'];h=p['coupled_center_pitch_mm']/2;w=p['pair_width_mm']
core=unary_union([box(p['core_center_x_mm']+s*h-w/2-.15,core_y[0],
                      p['core_center_x_mm']+s*h+w/2+.15,core_y[1])for s in [-1,1]])
missing=core.difference(planes['inner2']);assert missing.area<1e-7,'Actual main GND does not cover coupled strip and lateral margin'
references=[];via_zones=unary_union([Point(v['x'],v['y']).buffer(.6)for v in signal_vias])
for t in actual:
    record={'net':c.trace_nets[t['pcb_trace_id']]}
    for layer,adjacent in [('top','inner1'),('bottom','inner2')]:
        lines=[]
        for a,b in zip(t['route'],t['route'][1:]):
            if a['route_type']==b['route_type']=='wire'and a['layer']==b['layer']==layer and(a['x'],a['y'])!=(b['x'],b['y']):lines.append(LineString([(a['x'],a['y']),(b['x'],b['y'])]))
        g=unary_union(lines);eligible=g.difference(via_zones)
        record[layer]={'wire_mm':g.length,'without_adjacent_main_GND_mm':g.difference(planes[adjacent]).length,
            'wire_outside_0p6mm_via_zones_mm':eligible.length,
            'outside_via_zones_without_main_GND_mm':eligible.difference(planes[adjacent]).length,
            'via_zone_radius_is_engineering_diagnostic_not_USB_spec':True}
        assert record[layer]['outside_via_zones_without_main_GND_mm']<1e-7,'Reference gap outside diagnostic via-transition zones'
    references.append(record)
return_vias=[]
for q in p['ground_vias']:
    v=next(x for x in j if x['type']=='pcb_via'and abs(x['x']-q['x'])<1e-7 and abs(x['y']-q['y'])<1e-7)
    assert ns.get(v.get('source_net_id'))=='GND'
    ring=Point(v['x'],v['y']).buffer(.225).difference(Point(v['x'],v['y']).buffer(.15))
    areas={l:ring.intersection(planes[l]).area for l in planes}
    assert areas['inner2']>1e-7 and areas['inner1']>1e-7,'Ground return not attached to actual main planes'
    return_vias.append({'xy_mm':[v['x'],v['y']],'main_GND_contact_area_mm2_by_layer':areas})
prior=Context(R/'dist/aon-local-supplies/circuit.json','5ac86f0aaf0bb6359606f9d15ecfeac743eb0eac6d4b883ab9d1d13662540aec')
for layer in ['inner1','inner2']:
    before=unary_union([o['g']for o in prior.objects if o['id']=='known-reference-reservation'and layer in o['layers']])
    protected=unary_union([o['g']for o in c.objects if o['id']=='known-reference-reservation'and layer in o['layers']])
    assert before.difference(protected).area<1e-8,'Lost a prior routing reference reservation'
    for t in actual:
        for a,b in zip(t['route'],t['route'][1:]):
            if a['route_type']==b['route_type']=='wire'and a['layer']==b['layer']==('top'if layer=='inner1'else'bottom')and(a['x'],a['y'])!=(b['x'],b['y']):
                required=LineString([(a['x'],a['y']),(b['x'],b['y'])]).buffer(max(a['width'],b['width'])/2+.15)
                assert required.difference(protected).area<1e-8,'New audio reference not protected from later routing'
out={'status':'PASS_ACTUAL_PAIR_AND_MAIN_GND_PROJECTION_ONLY','input_sha256':sha,'legs':legs,
     'wire_skew_mm':abs(legs[0]['wire_length_mm']-legs[1]['wire_length_mm']),
     'outside_pad_wire_skew_mm':abs(legs[0]['wire_outside_endpoint_pads_mm']-legs[1]['wire_outside_endpoint_pads_mm']),
     'provisional_skew_bound_mm':1.,'bound_is_USB_specification':False,
     'nonadjacent_same_leg_copper_overlap':False,'coupled_width_mm':w,'coupled_gap_mm':p['coupled_gap_mm'],
     'straight_coupled_length_mm':core_y[1]-core_y[0],'coupled_GND_lateral_margin_mm':.15,
     'coupled_strip_missing_main_GND_area_mm2':missing.area,'all_wire_reference_diagnostics':references,
     'new_ground_return_vias':return_vias,'complete_upstream_USB_port3_connection_accepted':False,
     'prior_routing_reference_reservations_preserved':True,'new_audio_reference_reservations_present':True,
     'actual_impedance_delay_return_inductance_eye_and_USB_compliance_accepted':False,'hardware_accepted':False}
(D/'pair-reference-review.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({k:v for k,v in out.items()if k not in ['all_wire_reference_diagnostics','new_ground_return_vias']},indent=2))
