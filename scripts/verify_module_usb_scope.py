"""Exact bounded candidate scope; reference/SI/full acceptance remain separate."""
from pathlib import Path
from collections import Counter
import json,hashlib,math
R=Path(__file__).resolve().parents[1];D=R/'dist/module-usb-pair-initial';E=R/'evidence/controller/module-usb-pair';load=lambda p:json.loads(p.read_text())
braw=(R/'dist/outer-drill-repair/circuit.json').read_bytes();raw=(D/'circuit.json').read_bytes();old=json.loads(braw);new=json.loads(raw);p=load(E/'paired-geometry-plan.json');sha=hashlib.sha256(raw).hexdigest();assert hashlib.sha256(braw).hexdigest()==p['baseline_sha256']
assert p['proposed_component_translations_mm']=={'R501':[-1,.7]} and len(p['restored_paths'])==1 and not p['copper_failures']and not p['restoration_failures']
cs={x['source_component_id']:x['name']for x in old if x['type']=='source_component'};cid=next(k for k,v in cs.items()if v=='R501');pcs={x['pcb_component_id']:x for x in old if x['type']=='pcb_component'};rpid=next(k for k,v in pcs.items()if v.get('source_component_id')==cid)
for typ in ['source_component','source_port','source_net','source_trace','pcb_component','pcb_port','pcb_smtpad','pcb_plated_hole','cad_component','pcb_board']:
 key=typ+'_id';a={t[key]:t for t in old if t['type']==typ};b={t[key]:t for t in new if t['type']==typ};assert a.keys()<=b.keys(),typ
 if typ not in ['source_trace','source_port','pcb_component','pcb_port']:assert a.keys()==b.keys(),typ
 if typ=='pcb_component':assert len(b)-len(a)==1
 if typ in ['pcb_port','source_port']:assert len(b)-len(a)==4
 for k,t in a.items():
  expected=t
  if typ=='pcb_component'and k==rpid:expected={**t,'center':{'x':-14,'y':11.2},'footprint_origin':{'x':-14,'y':11.2},'display_offset_x':'-14mm','display_offset_y':'11.2mm'}
  if typ in ['pcb_smtpad','pcb_port']and t.get('pcb_component_id')==rpid:expected={**t,'x':t['x']-1,'y':t['y']+.7}
  if typ=='cad_component'and t.get('source_component_id')==cid:expected={**t,'position':{**t['position'],'x':t['position']['x']-1,'y':t['position']['y']+.7}}
  for z in ['x','y']:
   if z in expected and z in b[k]and abs(expected[z]-b[k][z])<1e-7:expected={**expected,z:b[k][z]}
  assert b[k]==expected,(typ,k)
clean=lambda r:[{k:v for k,v in q.items()if k not in ['start_pcb_port_id','end_pcb_port_id','copper_pour_id','is_inside_copper_pour']}for q in r]
a={t['pcb_trace_id']:t for t in old if t['type']=='pcb_trace'};b={t['pcb_trace_id']:t for t in new if t['type']=='pcb_trace'};replacement=p['restored_paths'][0];assert replacement['replaces_track']=='saved_phase_null_41_0'
for tid,t in a.items():
 assert b[tid]['source_trace_id']==t['source_trace_id']and b[tid].get('connectsTo')==t.get('connectsTo'),tid
 assert clean(b[tid]['route'])==clean(replacement['route']if tid==replacement['replaces_track']else t['route']),tid
assert len(a)==549 and len(b)==551
roundv=lambda v:round(v,8)
def spans(route):
 return Counter((u['layer'],tuple(sorted([(roundv(u['x']),roundv(u['y'])),(roundv(w['x']),roundv(w['y']))])),roundv(max(u['width'],w['width'])))for u,w in zip(route,route[1:])if u['route_type']==w['route_type']=='wire'and u['layer']==w['layer']and(u['x'],u['y'])!=(w['x'],w['y']))
endpoint_changes=[]
for path in p['paths']:
 tid='module_usb_pair_'+path['net']+'_0';expected=spans(path['route']);ends={(roundv(path['route'][i]['x']),roundv(path['route'][i]['y']))for i in [0,-1]}
 for k,count in list(expected.items()):
  if k[0]=='top'and k[2]==.1 and ends.intersection(k[1]):
   expected.pop(k);expected[(*k[:2],.25)]+=count;endpoint_changes.append({'net':path['net'],'segment':k[1],'planned_width_mm':.1,'native_endpoint_span_width_mm':.25})
 assert spans(b[tid]['route'])==expected,tid
assert len(endpoint_changes)==4
oldvias=[t for t in old if t['type']=='pcb_via'];newvias=[t for t in new if t['type']=='pcb_via'];nv={v['pcb_via_id']:v for v in newvias}
vk=lambda v:json.dumps({k:x for k,x in v.items()if k!='pcb_via_id'},sort_keys=True)
assert not(Counter(vk(v)for v in oldvias)-Counter(vk(v)for v in newvias)),'Old via geometry or bindings changed'
assert len(oldvias)==591 and len(newvias)==596
for v in newvias:assert v['hole_diameter']==.3 and v['outer_diameter']==.45 and set(v['layers'])=={'top','inner1','inner2','bottom'}
g=load(E/'ground-stitch-plan.json');x,y=g['via']['x'],g['via']['y']
oldcp={t['pcb_component_id']for t in old if t['type']=='pcb_component'};added=[t for t in new if t['type']=='pcb_component'and t['pcb_component_id']not in oldcp];assert len(added)==1;cp=added[0];assert cp['source_component_id']=='source_manually_placed_via_35'and cp['center']=={'x':x,'y':y}and cp['width']==cp['height']==.45
oldsp={t['source_port_id']for t in old if t['type']=='source_port'};addedsp=[t for t in new if t['type']=='source_port'and t['source_port_id']not in oldsp];assert len(addedsp)==4 and {t['name']for t in addedsp}=={'top','inner1','inner2','bottom'}and all(t['source_component_id']==cp['source_component_id']for t in addedsp)
oldpp={t['pcb_port_id']for t in old if t['type']=='pcb_port'};addedpp=[t for t in new if t['type']=='pcb_port'and t['pcb_port_id']not in oldpp];assert len(addedpp)==4 and all(t['pcb_component_id']==cp['pcb_component_id']and t['x']==x and t['y']==y for t in addedpp)
spmap={t['source_port_id']:t for t in addedsp};assert {t['source_port_id']for t in addedpp}==set(spmap)and all(t['layers']==[spmap[t['source_port_id']]['name']]for t in addedpp)
manual=[v for v in newvias if v['x']==x and v['y']==y and not v.get('pcb_trace_id')];assert len(manual)==1 and set(manual[0]['pcb_port_ids'])=={t['pcb_port_id']for t in addedpp};ns={q['source_net_id']:q['name']for q in new if q['type']=='source_net'};assert ns[manual[0]['source_net_id']]=='GND'
native=load(D/'native-build.json');assert native['input_sha256']==sha and not native['hard_errors']and native['replacement_routes_applied']==1
out={'status':'PASS_EXACT_SCOPE_ONLY_REFERENCE_DFM_SI_AND_HARDWARE_UNQUALIFIED','input_sha256':sha,'baseline_sha256':p['baseline_sha256'],'preserved_tracks':548,'replaced_select_tracks':1,'new_tracks':2,'tracks':551,'preserved_vias_exact':591,'new_signal_vias':4,'vias':596,'new_DC_ground_vias':1,'moved_component':'R501','move_mm':[-1,.7],'parts_logic_models_other_pads_and_poses_preserved':True,'native_port_findings':native['port_findings'],'new_manual_GND_via_source_component':'source_manually_placed_via_35','native_endpoint_span_width_changes':endpoint_changes,'full_acceptance':False,'order_ready':False};(D/'scope-verification.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
