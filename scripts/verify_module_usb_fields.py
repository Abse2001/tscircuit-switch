"""Full geometric USB reference gate; impedance, skew and hardware stay separate."""
from pathlib import Path
from collections import Counter
import json,hashlib,math
from shapely.geometry import Point,Polygon,LineString
from shapely.ops import unary_union
R=Path(__file__).resolve().parents[1];B=R/'dist/module-usb-return-initial';D=R/'dist/module-usb-fields-initial';E=R/'evidence/controller/module-usb-fields';load=lambda p:json.loads(p.read_text());old=load(B/'circuit.json');raw=(D/'circuit.json').read_bytes();new=json.loads(raw);sha=hashlib.sha256(raw).hexdigest();p=load(E/'field-plan.json');assert hashlib.sha256((B/'circuit.json').read_bytes()).hexdigest()==p['baseline_sha256']and len(p['paths'])==4 and not p['failures']and len(p['via_moves'])==2
for typ in ['source_component','source_port','source_net','source_trace','pcb_component','pcb_port','pcb_smtpad','pcb_plated_hole','cad_component','pcb_board']:
 assert [q for q in old if q['type']==typ]==[q for q in new if q['type']==typ],typ
clean=lambda r:[{k:v for k,v in q.items()if k not in ['start_pcb_port_id','end_pcb_port_id','copper_pour_id','is_inside_copper_pour']}for q in r]
a={q['pcb_trace_id']:q for q in old if q['type']=='pcb_trace'};b={q['pcb_trace_id']:q for q in new if q['type']=='pcb_trace'};assert a.keys()==b.keys()and len(b)==551;changed={q['replaces_track']:q for q in p['paths']};endpoint_width=[]
def spans(route):
 return Counter((u['layer'],tuple(sorted([(round(u['x'],8),round(u['y'],8)),(round(v['x'],8),round(v['y'],8))])),round(max(u['width'],v['width']),8))for u,v in zip(route,route[1:])if u['route_type']==v['route_type']=='wire'and u['layer']==v['layer']and(u['x'],u['y'])!=(v['x'],v['y']))
for tid,t in a.items():
 assert t.get('source_trace_id')==b[tid].get('source_trace_id')and t.get('connectsTo')==b[tid].get('connectsTo'),tid
 if tid not in changed:assert clean(t['route'])==clean(b[tid]['route']),tid
 elif changed[tid]['net']in ['PD_SCL','HDMI_HPD']:assert clean(b[tid]['route'])==clean(changed[tid]['route']),tid
 else:
  r=changed[tid]['route'];expected=spans(r);ends={(round(r[-1]['x'],8),round(r[-1]['y'],8))} # Only the native U50/common-port marker widens; connector escapes stay0.1mm.
  for k,n in list(expected.items()):
   if k[0]=='top'and k[2]==.1 and ends.intersection(k[1]):expected.pop(k);expected[(*k[:2],.25)]+=n;endpoint_width.append({'track':tid,'span':k[1],'planned_width_mm':.1,'native_endpoint_upper_envelope_mm':.25})
  assert expected==spans(b[tid]['route']),tid
assert len(endpoint_width)==2
pd=next(q for q in p['paths']if q['net']=='PD_SCL');previous=next(q for q in load(R/'evidence/controller/module-usb-return/control-plan.json')['paths']if q['net']=='PD_SCL');assert clean(a[pd['replaces_track']]['route'])==previous['route'];assert pd['route']==previous['prefix']+pd['replacement_patch'][1:-1]+previous['suffix']
hp=next(q for q in p['paths']if q['net']=='HDMI_HPD');hpold=clean(a[hp['replaces_track']]['route']);assert hpold[:len(hp['preserved_prefix'])]==hp['preserved_prefix']and hpold[-len(hp['preserved_suffix']):]==hp['preserved_suffix'];assert hp['route'][:len(hp['preserved_prefix'])]==hp['preserved_prefix']and hp['route'][-len(hp['preserved_suffix']):]==hp['preserved_suffix']
def bottom(r):return Counter({k:v for k,v in spans(r).items()if k[0]=='bottom'})
assert bottom(a['module_usb_pair_USB_HOST_P_0']['route'])==bottom(b['module_usb_pair_USB_HOST_P_0']['route'])

ns={q['source_net_id']:q['name']for q in new if q['type']=='source_net'};st={q['source_trace_id']:q for q in new if q['type']=='source_trace'}
def net(t):
 s=t.get('source_trace_id');return ns[s]if s in ns else next(iter({ns[n]for n in st[s]['connected_source_net_ids']}))
tn={t['pcb_trace_id']:net(t)for t in a.values()}
def vk(v,transform=False):
 q={k:x for k,x in v.items()if k!='pcb_via_id'};n=tn.get(v.get('pcb_trace_id'),ns.get(v.get('source_net_id')))
 if transform:
  hit=next((m for m in p['via_moves']if m['net']==n and math.dist(m['from'],[v['x'],v['y']])<1e-7),None)
  if hit:q.update(x=hit['to'][0],y=hit['to'][1])
 q['x']=round(q['x'],8);q['y']=round(q['y'],8);return json.dumps(q,sort_keys=True)
ov=[v for v in old if v['type']=='pcb_via'];nv=[v for v in new if v['type']=='pcb_via'];assert len(ov)==len(nv)==604 and Counter(vk(v,True)for v in ov)==Counter(vk(v)for v in nv)
assert all(v['hole_diameter']==.3 and v['outer_diameter']==.45 and set(v['layers'])=={'top','inner1','inner2','bottom'}for v in nv)
for name in ['native-build','independent-checks','ground-islands','ctrl-3v3-islands','module-usb-reference-audit','reference-audit','clock-reference-audit','hub-upstream-reference-audit','controller-clock-reference-audit','cad-verification','outer-via-drill-clearance','inner-via-clearance','power-plane-drill-clearance']:
 assert load(D/(name+'.json'))['input_sha256']==sha,name
native=load(D/'native-build.json');assert native['tracks']==551 and native['vias']==604 and native['port_findings']==264 and not native['hard_errors']and native['control_replacement_routes_applied']==2
checks=load(D/'independent-checks.json');assert not[q for q in checks['routing']+checks['placement']if q['type'].endswith('_error')and q['type']!='pcb_port_not_connected_error'];acc=load(D/'acceptance.json');assert acc['phase_candidate_passes']and acc['selected_nets']==192 and acc['selected_pcb_ports']==992
assert load(D/'ground-islands.json')['main_component_ports']==346 and load(D/'ctrl-3v3-islands.json')['main_component_ports']==72
partition=lambda q:sorted(sorted(v['label']for v in g['ports'])for g in q['groups']if g['ports'])
for n in ['SYS_5V','AON_3V3','HUB_3V3','MODULE_3V3','USB_MUX_OE_N','USB_MUX_SELECT_RECOVERY','PD_RESET','PD_SCL','HDMI_DDC_SCL','HDMI_HPD']:
 q=load(D/(n+'-islands.json'));assert q['input_sha256']==sha;base=E/('baseline-'+n+'-islands.json')if n in ['PD_RESET','PD_SCL','HDMI_DDC_SCL','HDMI_HPD']else B/(n+'-islands.json');assert partition(q)==partition(load(base)),n
for n in ['USB_HOST_N','USB_HOST_P']:
 q=load(D/(n+'-islands.json'));assert q['input_sha256']==sha and q['main_component_ports']==2 and q['rail_port_components']==1
assert not load(D/'outer-via-drill-clearance.json')['findings']and not load(D/'inner-via-clearance.json')['below_requirement_pairs']and not load(D/'power-plane-drill-clearance.json')['below_requirement']
for name in ['reference-audit','clock-reference-audit','hub-upstream-reference-audit','controller-clock-reference-audit']:
 x,y=load(B/(name+'.json')),load(D/(name+'.json'));assert len(x['paths'])==len(y['paths'])
 for u,v in zip(x['paths'],y['paths']):
  assert u['net']==v['net']and len(u['segments'])==len(v['segments'])
  for s,t in zip(u['segments'],v['segments']):
   for metric in ['centerline_without_connected_adjacent_GND_mm','copper_sweep_outside_adjacent_GND_mm2','without_adjacent_GND_outside_own_transition_disks_mm']:assert t[metric]<=s[metric]+1e-7,(name,u['net'],metric)
main=set(load(D/'ground-islands.json')['groups'][0]['pour_ids']);planes={}
for l in ['inner1','inner2']:
 pp=[]
 for q in new:
  if q['type']=='pcb_copper_pour'and q['layer']==l and q['pcb_copper_pour_id']in main:
   s=q['brep_shape'];pp.append(Polygon([(v['x'],v['y'])for v in s['outer_ring']['vertices']], [[(v['x'],v['y'])for v in h['vertices']]for h in s.get('inner_rings',[])]))
 planes[l]=unary_union(pp)
oldmain=set(load(B/'ground-islands.json')['groups'][0]['pour_ids']);oldplanes={}
for l in ['inner1','inner2']:
 pp=[]
 for q in old:
  if q['type']=='pcb_copper_pour'and q['layer']==l and q['pcb_copper_pour_id']in oldmain:
   sh=q['brep_shape'];pp.append(Polygon([(v['x'],v['y'])for v in sh['outer_ring']['vertices']], [[(v['x'],v['y'])for v in h['vertices']]for h in sh.get('inner_rings',[])]))
 oldplanes[l]=unary_union(pp)
rf={'HUB_UPSTREAM_N','HUB_UPSTREAM_P','CTRL_USB_N','CTRL_USB_P','CTRL_SWITCH_USB_N','CTRL_SWITCH_USB_P','AUDIO_USB_N','AUDIO_USB_P','USB_PORT3_N','USB_PORT3_P','AUDIO_XTI','AUDIO_XTO','HUB_XTAL1','HUB_XTAL2','CTRL_XIN','CTRL_XOUT','CTRL_XTAL_OUT'};old_lateral={}
for tid,t in a.items():
 if tn[tid]not in rf:continue
 own=unary_union([Point(v['x'],v['y']).buffer(.6)for v in t['route']if v['route_type']=='via']);sums=[0.,0.]
 for u,v in zip(t['route'],t['route'][1:]):
  if u['route_type']==v['route_type']=='wire'and u['layer']==v['layer']and u['layer']in ['top','bottom']and(u['x'],u['y'])!=(v['x'],v['y']):
   l='inner1'if u['layer']=='top'else'inner2';sweep=LineString([(u['x'],u['y']),(v['x'],v['y'])]).buffer(max(u['width'],v['width'])/2+.15);before=sweep.difference(oldplanes[l]).difference(own).area;after=sweep.difference(planes[l]).difference(own).area;assert after<=before+1e-7,('old lateral reference',tid,before,after);sums[0]+=before;sums[1]+=after
 old_lateral[tid]={'net':tn[tid],'before_mm2':sums[0],'after_mm2':sums[1]}
annuli=[]
for q in load(R/'evidence/controller/module-usb-return/ground-plan.json')['ground_vias']:
 ring=Point(q['x'],q['y']).buffer(.225).difference(Point(q['x'],q['y']).buffer(.15));missing={l:ring.difference(pg).area for l,pg in planes.items()};assert all(z<1e-8 for z in missing.values()),(q,missing);annuli.append({'xy':[q['x'],q['y']],'outside_main_GND_mm2':missing})
ref=load(D/'module-usb-reference-audit.json');assert all(t['without_adjacent_main_GND_outside_own_transition_disks_mm']<1e-7 for t in ref['by_layer'].values());assessment=load(E/'native-assessment.json');assert assessment['baseline_sha256']==sha;area={q['net']:sum(s['missing_lateral_strip_mm2_outside_own_0p6mm_zones']for s in q['segments'])for q in assessment['paths']};assert all(v<1e-8 for v in area.values()),area
cad=load(D/'cad-verification.json');assert cad['actual_placed_meshes_loaded']==295 and cad['failed_mesh_loads']==0 and set(cad['missing_exact_models'])=={'J30','U62'}
lengths={tid:sum(math.dist((u['x'],u['y']),(v['x'],v['y']))for u,v in zip(t['route'],t['route'][1:])if u['route_type']==v['route_type']=='wire'and u['layer']==v['layer'])for tid,t in b.items()if tid.startswith('module_usb_pair_')}
out={'status':'PASS_FULL_GEOMETRIC_MODULE_USB_REFERENCE_NOT_SI_OR_HARDWARE_ACCEPTANCE','input_sha256':sha,'tracks':551,'vias':604,'remaining_findings':264,'selected_nets':192,'selected_ports':992,'GND_connected_pads':346,'CTRL_supply_connected_pads':72,'preserved_tracks':547,'explicit_tracks_reworked':sorted(changed),'explicit_barrel_moves':p['via_moves'],'all_other_602_barrels_preserved':True,'original_parts_pads_poses_logic_CAD_GND_window_and_returns_exact':True,'old_supply_control_partitions_preserved':True,'old_USB_audio_and_clock_reference_not_worse':True,'old_RF_lateral_reference_comparison':old_lateral,'module_USB_centreline_gap_outside_own_0p45mm_zones_mm':{l:q['without_adjacent_main_GND_outside_own_transition_disks_mm']for l,q in ref['by_layer'].items()},'lateral_gap_area_outside_own_0p6mm_zones_mm2':area,'unchanged_full_annulus_GND_returns':annuli,'outer_inner_plane_drill_findings':0,'native_endpoint_width_envelopes':endpoint_width,'connector_escapes_preserve_0p1mm_native_width':True,'new_pair_length_mm':lengths,'actual_meshes_loaded':295,'warnings':checks['counts'],'stackup_impedance_full_channel_skew_eye_enumeration_and_hardware_accepted':False,'order_ready':False,'goal_status':'ACTIVE'};(D/'field-verification.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
