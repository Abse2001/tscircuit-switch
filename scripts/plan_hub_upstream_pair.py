"""Bounded additive hub upstream pair; no native copper applied by this planner."""
from pathlib import Path
import json,math,os,hashlib,traceback
from shapely.geometry import Point,LineString
from shapely.strtree import STRtree
from local_routing_context import Context
from local_copper_router import solve
from paired_corridor_router import solve as corridor
def main():
 R=Path(__file__).resolve().parents[1];E=R/'evidence/controller/hub-upstream-pair';E.mkdir(parents=True,exist_ok=True)
 c=Context(R/'dist/audio-transition-returns/circuit.json','af41f22f079d2ff669e2639a6dcae289601350752f866f579335f9f760d2f155');removed=['hub_3v3_11','hub_3v3_18','hub_bypass_supply_5','module_3v3_8','hub_3v3_8','saved_phase_null_16_5','saved_phase_null_51_1','saved_phase_null_0_14'];assert [c.trace_nets[k]for k in removed]==['HUB_3V3']*3+['MODULE_3V3','HUB_3V3','USB_PORT4_POWER_EN','PD_SCL','HUB_RBIAS']
 patches=json.loads((E/'reference-crossing-patches.json').read_text());assert patches['baseline_sha256']==c.sha;patches={p['replaces_track']:p for p in patches['patches']}
 oldtracks={t['pcb_trace_id']:t for t in c.j if t['type']=='pcb_trace'and t['pcb_trace_id']in removed}
 c.objects=[o for o in c.objects if not any(o['id'].startswith(k+':')for k in removed)]
 for tid,p in patches.items():
  r=oldtracks[tid]['route'];c.emit(r[:p['lo']+1],p['net'],tid+':preserved_prefix');c.emit(r[p['hi']:],p['net'],tid+':preserved_suffix')
 for t in c.j:
  if t['type']=='pcb_trace'and c.trace_nets[t['pcb_trace_id']]in ['HUB_XTAL1','HUB_XTAL2']:
   for a,b in zip(t['route'],t['route'][1:]):
    if a['route_type']==b['route_type']=='wire'and a['layer']==b['layer']:
     c.objects.append({'kind':'wire','id':'hub-clock-reference-reservation','net':'GND_REFERENCE_RESERVATION','layers':{'inner1'if a['layer']=='top'else'inner2'},'g':LineString([(a['x'],a['y']),(b['x'],b['y'])]).buffer(max(a['width'],b['width'])/2+.15)})
 if(E/'ground-repair-plan.json').exists():
  for i,q in enumerate(json.loads((E/'ground-repair-plan.json').read_text())['ground_vias']):c.objects.append({'kind':'via','id':'planned-ground-stitch-'+str(i),'net':'GND','layers':{'top','inner1','inner2','bottom'},'g':Point(q['x'],q['y']).buffer(.225)})
 original=list(c.objects);failures=[];vtree=STRtree([o['g']for o in original])
 def via_ok(xy,net):
  q=Point(xy)
  for idx in vtree.query(q.buffer(.7)):
   o=original[int(idx)]
   if o['kind']=='via':need=.376
   elif o['kind']=='pad':need=.22501 if o['net']==net else .37501
   elif o['net']==net:continue
   else:need=.35001 if {'inner1','inner2'}&o['layers']else .34501
   if q.distance(o['g'])<need:return False
  return True

 def choose(kind):
  if kind=='hub':
   for y in [23+i*.2 for i in range(46)]:
    for x in [-1]+[i*.2 for i in range(-20,21)]:
     xy={'N':(x+.31,y),'P':(x-.31,y)}
     if all(via_ok(v,'HUB_UPSTREAM_'+s)for s,v in xy.items()):return xy
  else:
   for x in [-17.2,-17.4,-17.6,-17.8,-18.2,-18.6,-19,-19.4,-20,-20.4]:
    for y in [9.5,10,10.5,11,8.5,8]:
     xy={'N':(x,y-.31),'P':(x,y+.31)}
     if all(via_ok(v,'HUB_UPSTREAM_'+s)for s,v in xy.items()):return xy
  raise RuntimeError('No legal '+kind+' via field')
 hub=choose('hub');mux=choose('mux');print('FIELDS',hub,mux,flush=True)
 base=list(c.objects);paths=[];escapes=[]
 def w(q,layer='bottom',width=.25):return {'route_type':'wire','x':q[0],'y':q[1],'layer':layer,'width':width}
 def v(q):return {'route_type':'via','x':q[0],'y':q[1],'from_layer':'top','to_layer':'bottom','via_diameter':.45,'via_hole_diameter':.3}
 for side,src,dst in [('N',('U10',58),('U50',2)),('P',('U10',59),('U50',1))]:
  net='HUB_UPSTREAM_'+side;assert c.port_nets[src]==c.port_nets[dst]=={net}
  a=solve(c.objects,net,c.ports[src],(*hub[side],'top'),['top'],0,width=.1,bounds=(-5,21,5,33),step=.05);c.emit(a,net,'hub-escape-'+side)
  b=solve(c.objects,net,c.ports[dst],(*mux[side],'top'),['top'],0,width=.1,bounds=(-22,6,-14,13),step=.05);c.emit(b,net,'mux-escape-'+side)
  c.emit([w(hub[side],'top',.1),v(hub[side]),w(hub[side])],net,'hub-via-'+side);c.emit([w(mux[side],'top',.1),v(mux[side]),w(mux[side])],net,'mux-via-'+side)
  escapes.append({'side':side,'net':net,'source':list(src),'destination':list(dst),'hub_escape':a,'mux_escape':b})
 # Reserve each non-ground inner wire/barrel's adjacent outer reference shadow.
 # Pours are not assumed connected until a native build and independent check.
 for o in list(c.objects)if os.environ.get('HUB_UPSTREAM_REFERENCE_AWARE','1')=='1'else[]:
  if o['net']=='GND'or o['id']=='known-reference-reservation':continue
  if o['id'].startswith(('hub-escape','mux-escape','hub-via','mux-via')):continue
  for inner,outer in [('inner1','top'),('inner2','bottom')]:
   if inner in o['layers']:c.objects.append({**o,'id':'reference-proxy:'+o['id'],'kind':'wire','layers':{outer},'g':o['g'].buffer(.23)})
 # The virtual corridor is same-net with both routes for the corridor search.
 # Own escaped copper must not be treated as foreign corridor obstacles.
 c.objects=[{**o,'net':'PAIR_CORRIDOR'}if o['net']in ['HUB_UPSTREAM_N','HUB_UPSTREAM_P']else o for o in c.objects]
 start=(sum(q[0]for q in hub.values())/2,hub['N'][1]+1.2);end=(mux['N'][0]-1.2,sum(q[1]for q in mux.values())/2)
 print('CENTER_OBSTACLES',start,end,[(o['net'],o['id'],round(Point(start).distance(o['g']),3))for o in c.objects if 'bottom'in o['layers']and Point(start).distance(o['g'])<.55],flush=True)
 center=corridor(c.objects,'PAIR_CORRIDOR',(*start,'bottom'),(*end,'bottom'),['bottom','top'],2,width=.65,bounds=(-28,4,6,35),step=.1)
 (E/('reference-aware-seed.json'if os.environ.get('HUB_UPSTREAM_REFERENCE_AWARE','1')=='1'else'geometry-only-seed.json')).write_text(json.dumps({'status':'CENTERLINE_ONLY_UNAPPLIED_NOT_COMPLETE_PAIR','baseline_sha256':c.sha,'center_route':center,'escapes':escapes,'via_fields':{'hub':hub,'mux':mux},'proposed_replaced_tracks':removed,'carrier_changed':False},indent=2)+'\n')
 center=[w((start[0],start[1]-.6))]+center+[w((end[0]+.6,end[1]))]
 groups=[{'layer':'bottom','coords':[]}];fields=[]
 for q in center:
  if q['route_type']=='via':fields.append(q);groups.append({'layer':q['to_layer'],'coords':[]})
  else:
   xy=(q['x'],q['y'])
   if not groups[-1]['coords']or xy!=groups[-1]['coords'][-1]:groups[-1]['coords'].append(xy)
 def normal(a,b):
  dx=b[0]-a[0];dy=b[1]-a[1];length=math.hypot(dx,dy);assert length>0;return(-dy/length,dx/length)
 def off(q,n,d):return(q[0]+n[0]*d,q[1]+n[1]*d)
 field_normals=[]
 for g,h in zip(groups,groups[1:]):
  n=normal(*g['coords'][-2:]);m=normal(*h['coords'][:2]);d=(n[0]+m[0],n[1]+m[1]);length=math.hypot(*d);assert length>1;field_normals.append((d[0]/length,d[1]/length))
 for x in escapes:
  side=x['side'];sign=1 if side=='P'else -1
  route=x['hub_escape']+[v(hub[side]),w(hub[side])]
  for i,g in enumerate(groups):
   offset=LineString(g['coords']).offset_curve(sign*.2,join_style='round',quad_segs=8);assert offset.geom_type=='LineString'and not offset.is_empty
   q=list(offset.coords);assert math.dist(q[0],off(g['coords'][0],normal(*g['coords'][:2]),sign*.2))<1e-6 and math.dist(q[-1],off(g['coords'][-1],normal(*g['coords'][-2:]),sign*.2))<1e-6
   route.extend(w(p,g['layer'])for p in q)
   if i<len(fields):
    f=fields[i];xy=off((f['x'],f['y']),field_normals[i],sign*.45);vi=v(xy);vi['from_layer']=g['layer'];vi['to_layer']=groups[i+1]['layer'];route += [w(xy,g['layer']),vi,w(xy,groups[i+1]['layer'])]
  assert math.dist((route[-1]['x'],route[-1]['y']),(end[0]+.6,end[1]+sign*.2))<1e-6
  reverse=[dict(z)for z in reversed(x['mux_escape'])];vi=v(mux[side]);vi['from_layer']='bottom';vi['to_layer']='top'
  route += [w(mux[side]),vi,w(mux[side],'top',.1)]+reverse[1:]
  paths.append({'net':x['net'],'source':x['source'],'destination':x['destination'],'connection':f'.{x["source"][0]} > .pin{x["source"][1]}','route':route})
 # Check all complete wire spans and drill fields, including one another, again.
 c.objects=base
 for p in paths:c.emit(p['route'],p['net'],'new-'+p['net'])
 for p in paths:
  obs=[o for o in c.objects if o['net']!=p['net']];tree=STRtree([o['g']for o in obs])
  for a,b in zip(p['route'],p['route'][1:]):
   if a['route_type']==b['route_type']=='wire'and a['layer']==b['layer']and(a['x'],a['y'])!=(b['x'],b['y']):
    g=LineString([(a['x'],a['y']),(b['x'],b['y'])]).buffer(max(a['width'],b['width'])/2)
    for idx in tree.query(g.buffer(.14)):
     o=obs[int(idx)];assert a['layer']not in o['layers']or g.distance(o['g'])>=.12-1e-8,(p['net'],o['id'],g.distance(o['g']))
 for p in paths:
  for a,b in zip(p['route'],p['route'][1:]):
   if a['route_type']==b['route_type']=='wire'and a['layer']==b['layer']:
    c.objects.append({'kind':'wire','id':'new-pair-reference-reservation','net':'GND_REFERENCE_RESERVATION','layers':{'inner1'if a['layer']=='top'else'inner2'},'g':LineString([(a['x'],a['y']),(b['x'],b['y'])]).buffer(max(a['width'],b['width'])/2+.23)})
 restored=[]
 cache_path=E/'control-restoration-cache.json';cache_key=hashlib.sha256(json.dumps({'baseline':c.sha,'paths':paths,'removed':removed,'patches':patches},sort_keys=True).encode()).hexdigest();cache=json.loads(cache_path.read_text())if cache_path.exists()else{}
 if cache.get('key')!=cache_key:cache={'key':cache_key,'paths':{}}
 for tid in list(patches)+[k for k in removed if k not in patches]:
  old=oldtracks[tid]['route'];prefix=[];suffix=[];net=c.trace_nets[tid]
  # hub_3v3_18 is restored from its original physical endpoints.
  first=prefix[-1]if prefix else old[0];last=old[-1];newroute=None
  if tid=='hub_3v3_18':
   assert c.port_nets[('C101',1)]=={'HUB_3V3'};xy=c.ports[('C101',1)];last={'x':xy[0],'y':xy[1],'layer':xy[2]}
  if tid in patches:
   p=patches[tid];prefix=[{k:v for k,v in q.items()if k not in ['start_pcb_port_id','end_pcb_port_id','is_inside_copper_pour','copper_pour_id']}for q in old[:p['lo']+1]];suffix=[{k:v for k,v in q.items()if k not in ['start_pcb_port_id','end_pcb_port_id','is_inside_copper_pour','copper_pour_id']}for q in old[p['hi']+1:]];first=old[p['lo']];last=old[p['hi']]
  if tid in patches and tid in cache['paths']:
   cached=cache['paths'][tid];clip=cached[patches[tid]['lo']:len(cached)-(len(old)-patches[tid]['hi']-1)];begin=len(c.objects);c.emit(clip,net,'cached-probe');probe=c.objects[begin:];c.objects=c.objects[:begin];tree=STRtree([o['g']for o in c.objects]);valid=True
   for o in probe:
    if o['kind']=='wire':
     for idx in tree.query(o['g'].buffer(.13)):
      q=c.objects[int(idx)]
      if q['net']!=net and o['layers']&q['layers']and o['g'].distance(q['g'])<.12001-1e-8:valid=False;break
    elif o['kind']=='via':
     pt=o['g'].centroid
     for idx in tree.query(pt.buffer(.62)):
      q=c.objects[int(idx)]
      if q['kind']=='pad':need=.22501 if q['net']==net else .37501
      elif q['kind']=='via':need=.376
      elif q['net']==net:continue
      else:need=.35001 if {'inner1','inner2'}&q['layers']else .34501
      if pt.distance(q['g'])<need-1e-8:valid=False;break
   if not valid:del cache['paths'][tid]
  if tid in patches and tid in cache['paths']:
   route=cache['paths'][tid];restored.append({'replaces_track':tid,'net':net,'route':route,**({'destination_retarget':['C101',1],'destination_retarget_reason':'Join the same existing HUB_3V3 tree at its left-side bypass instead of crossing the upstream-pair ground corridor'}if tid=='hub_3v3_18'else{})});c.emit(route,net,'restored-'+tid);print('CACHED_CONTROL',tid,flush=True);continue
  for layers,mv in ([(['top','bottom'],2)]if {first['layer'],last['layer']}<={'top','bottom'}else[])+[(['top','inner1','inner2','bottom'],3)]:
   try:newroute=solve(c.objects,net,(first['x'],first['y'],first['layer']),(last['x'],last['y'],last['layer']),layers,mv,width=old[0]['width'],bounds=(min(first['x'],last['x'])-4,min(first['y'],last['y'])-4,max(first['x'],last['x'])+4,max(first['y'],last['y'])+4)if tid in patches or tid=='hub_3v3_18'else(-21,6,-12,13)if net=='MODULE_3V3'else(-5,9,5,29),step=.05);break
   except RuntimeError as exc:failures.append(str(exc))
  assert newroute is not None,('Could not restore supply',tid,failures)
  route=(prefix+newroute[1:]if prefix else newroute)+suffix;restored.append({'replaces_track':tid,'net':net,'route':route,**({'destination_retarget':['C101',1],'destination_retarget_reason':'Join the same existing HUB_3V3 tree at its left-side bypass instead of crossing the upstream-pair ground corridor'}if tid=='hub_3v3_18'else{})});c.emit(route,net,'restored-'+tid)
  if tid in patches:cache['paths'][tid]=route;cache_path.write_text(json.dumps(cache,indent=2)+'\n')
 lengths={p['net']:sum(math.dist((a['x'],a['y']),(b['x'],b['y']))for a,b in zip(p['route'],p['route'][1:])if a['route_type']==b['route_type']=='wire'and a['layer']==b['layer'])for p in paths}
 out={'status':'UNAPPLIED_GEOMETRY_ONLY_NOT_NATIVE_REFERENCE_OR_SI_ACCEPTANCE','baseline_sha256':c.sha,'paths':paths,'lengths_mm':lengths,'length_difference_mm':abs(lengths['HUB_UPSTREAM_N']-lengths['HUB_UPSTREAM_P']),'centerline_groups':groups,'virtual_fields':fields,'pair_width_mm':.25,'pair_gap_mm':.15,'via_fields':{'hub':hub,'mux':mux},'old_tracks_replaced':removed,'restored_paths':restored,'impedance_and_hardware_accepted':False,'reference_aware_obstacle_projection':os.environ.get('HUB_UPSTREAM_REFERENCE_AWARE','1')=='1','source':'https://www.ti.com/lit/ds/symlink/ts3usb221e.pdf'}
 (E/('reference-aware-plan.json'if os.environ.get('HUB_UPSTREAM_REFERENCE_AWARE','1')=='1'else'geometry-only-plan.json')).write_text(json.dumps(out,indent=2)+'\n');print(json.dumps({k:v for k,v in out.items()if k!='paths'}),flush=True)

if __name__=='__main__':
 try:main()
 except (RuntimeError,AssertionError)as exc:
  e=Path(__file__).resolve().parents[1]/'evidence/controller/hub-upstream-pair';e.mkdir(parents=True,exist_ok=True)
  path=Path(__file__).resolve().parents[1]/'dist/audio-transition-returns/circuit.json'
  out={'status':'INCOMPLETE_UNAPPLIED_NO_NATIVE_BOARD_CHANGE','baseline_sha256':hashlib.sha256(path.read_bytes()).hexdigest(),'planner_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'reference_aware_obstacle_projection':os.environ.get('HUB_UPSTREAM_REFERENCE_AWARE','1')=='1','failure_location':[{'file':Path(f.filename).name,'line':f.lineno,'function':f.name,'text':f.line}for f in traceback.extract_tb(exc.__traceback__)],'exception_type':type(exc).__name__,'reason':str(exc),'carrier_tracks':547,'carrier_vias':574,'carrier_findings':280,'impedance_and_hardware_accepted':False}
  (e/('reference-aware-plan.json'if out['reference_aware_obstacle_projection']else'geometry-only-plan.json')).write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out),flush=True)
