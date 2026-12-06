"""Frozen native module/mux/hub channel inventory; no electrical acceptance.

Checks actual source-net memberships and native endpoint IDs, then sums the two
carrier sections in series across the exact TS3USB221E port-1 truth-table path.
Package, module PCB and connector internals are deliberately not invented.
"""
from pathlib import Path
from collections import defaultdict
import hashlib, json, math, sys
from shapely.geometry import Polygon, LineString, Point
from shapely.ops import unary_union
R=Path(__file__).resolve().parents[1]
D=R/(sys.argv[1] if len(sys.argv)>1 else 'dist/module-usb-fields-initial')
E=R/'evidence/controller/usb-channel-review';E.mkdir(parents=True,exist_ok=True)
raw=(D/'circuit.json').read_bytes();sha=hashlib.sha256(raw).hexdigest();j=json.loads(raw)
assert sha=='6393981b03abde5536a3b7930b9b6f2b6a56fa5326d5603700104783acc31eaa'
cs={x['source_component_id']:x for x in j if x['type']=='source_component'}
sp={x['source_port_id']:x for x in j if x['type']=='source_port'}
pp={x['pcb_port_id']:x for x in j if x['type']=='pcb_port'}
ns={x['source_net_id']:x['name']for x in j if x['type']=='source_net'}
st={x['source_trace_id']:x for x in j if x['type']=='source_trace'}
components={x['name']:x for x in cs.values()}
assert components['U50']['manufacturer_part_number']=='TS3USB221ERSER'
assert components['U10']['manufacturer_part_number']=='USB2517I-JZX'
board=next(x for x in j if x['type']=='pcb_board');assert board['num_layers']==4 and board['thickness']==1.6

def label(pid):
 s=sp[pp[pid]['source_port_id']];return cs[s['source_component_id']]['name']+'.'+str(s['pin_number'])

def net(t):
 s=t['source_trace_id'];names=[ns[s]]if s in ns else [ns[n]for n in st[s]['connected_source_net_ids']];assert len(names)==1;return names[0]

members=defaultdict(set)
for t in st.values():
 for n in t.get('connected_source_net_ids',[]):
  for p in t.get('connected_source_port_ids',[]):
   s=sp[p];c=cs.get(s['source_component_id'])
   if c:members[ns[n]].add(c['name']+'.'+str(s['pin_number']))
expected={'USB_HOST_N':{'J2.3','U50.7'},'USB_HOST_P':{'J2.5','U50.8'},'HUB_UPSTREAM_N':{'U10.58','U50.2'},'HUB_UPSTREAM_P':{'U10.59','U50.1'}}
refs=['module-usb-reference-audit.json','hub-upstream-reference-audit.json']
gr=json.loads((D/'ground-islands.json').read_text());assert gr['input_sha256']==sha
main=set(gr['groups'][0]['pour_ids']);planes={l:[]for l in ['inner1','inner2']}
for p in j:
 if p['type']=='pcb_copper_pour'and p['pcb_copper_pour_id']in main and p['layer']in planes:
  b=p['brep_shape'];g=Polygon([(v['x'],v['y'])for v in b['outer_ring']['vertices']], [[(v['x'],v['y'])for v in h['vertices']]for h in b.get('inner_rings',[])]);assert g.is_valid;planes[p['layer']].append(g)
planes={l:unary_union(gs)for l,gs in planes.items()}
rows={}
for n,ends in expected.items():
 assert members[n]==ends,(n,members[n])
 ts=[t for t in j if t['type']=='pcb_trace'and net(t)==n];assert len(ts)==1
 t=ts[0];r=t['route'];assert {label(r[0]['start_pcb_port_id']),label(r[-1]['end_pcb_port_id'])}==ends
 for a,b in zip(r,r[1:]):
  if a['route_type']!=b['route_type']:assert math.dist((a['x'],a['y']),(b['x'],b['y']))<1e-8
  elif a['route_type']=='wire':assert a['layer']==b['layer']
 vias=[v for v in r if v['route_type']=='via'];assert len(vias)==(2 if n.startswith('USB_HOST')else 4)
 assert all({v['from_layer'],v['to_layer']}=={'top','bottom'}and v['via_diameter']==.45 and v['via_hole_diameter']==.3 for v in vias)
 for v in vias:
  matches=[q for q in j if q['type']=='pcb_via'and q.get('pcb_trace_id')==t['pcb_trace_id']and math.dist((v['x'],v['y']),(q['x'],q['y']))<1e-8]
  assert len(matches)==1 and set(matches[0]['layers'])=={'top','inner1','inner2','bottom'}
 perlayer=defaultdict(float);widths=defaultdict(float);margins={str(m):{'missing_mm2_no_exclusions':0.,'missing_mm2_outside_own_0p6mm_zones':0.}for m in [.15,.4,.75]};holes=unary_union([Point(v['x'],v['y']).buffer(.6)for v in vias])
 for a,b in zip(r,r[1:]):
  if a['route_type']!=b['route_type']or a['route_type']!='wire':continue
  line=LineString([(a['x'],a['y']),(b['x'],b['y'])]);perlayer[a['layer']]+=line.length;widths[str(max(a['width'],b['width']))]+=line.length
  if line.length==0:continue
  plane=planes[{'top':'inner1','bottom':'inner2'}[a['layer']]]
  for m in [.15,.4,.75]:
   missing=line.buffer(max(a['width'],b['width'])/2+m).difference(plane)
   margins[str(m)]['missing_mm2_no_exclusions']+=missing.area
   margins[str(m)]['missing_mm2_outside_own_0p6mm_zones']+=missing.difference(holes).area
 rows[n]={'trace_id':t['pcb_trace_id'],'endpoint_ports':sorted(ends),'source_net_has_only_expected_ports':True,'route_endpoints_and_via_continuity_checked':True,'wire_length_mm':sum(perlayer.values()),'wire_by_layer_mm':dict(perlayer),'wire_by_maximum_endpoint_width_mm':dict(widths),'top_bottom_signal_vias':len(vias),'nominal_vertical_travel_using_board_thickness_mm':len(vias)*board['thickness'],'reference_margin_sensitivity':margins}
channel={pol:{'carrier_wire_mm':sum(rows[n+'_'+pol]['wire_length_mm']for n in ['USB_HOST','HUB_UPSTREAM']),'nominal_vertical_mm':sum(rows[n+'_'+pol]['nominal_vertical_travel_using_board_thickness_mm']for n in ['USB_HOST','HUB_UPSTREAM']),'vias':sum(rows[n+'_'+pol]['top_bottom_signal_vias']for n in ['USB_HOST','HUB_UPSTREAM'])}for pol in ['N','P']}
diff=channel['N']['carrier_wire_mm']-channel['P']['carrier_wire_mm'];assert abs(diff-5.5641190923)<1e-7
out={'status':'CARRIER_CHANNEL_INVENTORY_AND_REFERENCE_SENSITIVITY_NOT_ELECTRICAL_ACCEPTANCE','input_sha256':sha,'source':str(D.relative_to(R)/'circuit.json'),'exact_mux':'TS3USB221ERSER','exact_hub':'USB2517I-JZX','path_when_enabled_and_select_low':{'N':['J2.3 (absolute 103)','U50.7 common D-','U50.2 port-1 D-','U10.58 upstream D-'],'P':['J2.5 (absolute 105)','U50.8 common D+','U50.1 port-1 D+','U10.59 upstream D+']},'sections':rows,'combined_carrier_channel':channel,'signed_carrier_wire_mismatch_N_minus_P_mm':diff,'signed_carrier_wire_mismatch_mil':diff/.0254,'vertical_distance_difference_mm':channel['N']['nominal_vertical_mm']-channel['P']['nominal_vertical_mm'],'mux_default_enabled':False,'recovery_alternative_routed':False,'selected_fabrication_stackup':None,'impedance_result_ohm':None,'full_channel_skew_ps':None,'limits':['Native pad-centre paths exclude module PCB, mating-connector internals, mux/package internals and hub package.','Nominal vertical travel uses current board thickness, not layer-centre fabrication coordinates or an electromagnetic via model. Equal counts cancel only this nominal geometric contribution.','Per-segment swept-strip missing areas are additive diagnostics, not union areas or RF field extraction. Larger margins are sensitivity checks, not universal acceptance limits.','The 0.15mm margin and own 0.6mm diagnostic zones remain unchanged from prior studies; zero at that setting does not qualify impedance or return inductance.','The exact mux has load-dependent RC propagation and specified skew; a PCB length sum is not an electrical skew budget.','No fixed delay-per-mm is assumed; actual stackup, bounded planes, same-layer copper, coupling and discontinuities need extraction.'],'board_or_hardware_accepted':False,'order_ready':False,'goal_status':'ACTIVE'}
(E/'channel-audit.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({'input_sha256':sha,'channel':channel,'signed_wire_mismatch_mm':diff,'margin_sensitivity':{n:r['reference_margin_sensitivity']for n,r in rows.items()}},indent=2))
