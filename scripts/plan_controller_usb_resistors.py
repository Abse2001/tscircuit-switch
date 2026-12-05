"""Plan USB plus two required control replacements; reject incomplete combined rework."""
import sys,contextlib,io,json,hashlib,math
from pathlib import Path
with contextlib.redirect_stdout(io.StringIO()):import analyze_ground_islands as a
from shapely.geometry import Point,LineString
from local_copper_router import solve
assert hashlib.sha256((a.directory/'circuit.json').read_bytes()).hexdigest()=='2e0fb978371ec4b5036c7ad42bed61c22e3eb9df1b1bcb3a8dc2cb2da6dd2374','Unverified predecessor'
j=a.j;R=a.r;ns=a.ns;st={x['source_trace_id']:x for x in j if x['type']=='source_trace'};net='CTRL_3V3';objects=[]
def trace_net(t):
 s=t.get('source_trace_id');names=[ns[s]] if s in ns else [ns[n] for n in st.get(s,{}).get('connected_source_net_ids',[])];assert len(names)==1;return names[0]
def emit(route,n,label):
 for i,(u,v) in enumerate(zip(route,route[1:])):
  if u['route_type']==v['route_type']=='wire' and u['layer']==v['layer'] and (u['x'],u['y'])!=(v['x'],v['y']):objects.append({'kind':'wire','id':label+':'+str(i),'g':LineString([(u['x'],u['y']),(v['x'],v['y'])]).buffer(max(u['width'],v['width'])/2),'layers':{u['layer']},'net':n})
 for i,v in enumerate(route):
  if v['route_type']=='via':objects.append({'kind':'via','id':label+':via'+str(i),'g':Point(v['x'],v['y']).buffer(v['via_diameter']/2),'layers':{'top','inner1','inner2','bottom'},'net':n})
tn={x['pcb_trace_id']:trace_net(x) for x in j if x['type']=='pcb_trace'}
for x in j:
 if x['type'] in ['pcb_smtpad','pcb_plated_hole']:
  sp=a.pp.get(x.get('pcb_port_id'),{}).get('source_port_id');nets=a.pn.get(sp,set());objects.append({'kind':'pad','id':x.get('pcb_smtpad_id',x.get('pcb_plated_hole_id')),'g':a.pad_shape(x),'layers':set(x.get('layers',[x.get('layer')])),'net':next(iter(nets)) if len(nets)==1 else None})
 elif x['type']=='pcb_trace':emit(x['route'],tn[x['pcb_trace_id']],x['pcb_trace_id'])
 elif x['type']=='pcb_via' and x.get('pcb_trace_id') not in tn:objects.append({'kind':'via','id':x['pcb_via_id'],'g':Point(x['x'],x['y']).buffer(x['outer_diameter']/2),'layers':set(x['layers']),'net':ns.get(x.get('source_net_id'))})
cs={x['source_component_id']:x['name'] for x in j if x['type']=='source_component'};sp={x['source_port_id']:(cs.get(x['source_component_id']),x.get('pin_number')) for x in j if x['type']=='source_port'};ports={sp[x['source_port_id']]:(x['x'],x['y'],x['layers'][0]) for x in j if x['type']=='pcb_port'}






from shapely.affinity import rotate,translate
from shapely.geometry import box
from shapely.strtree import STRtree
# Only the two completely unrouted series resistors may move. All copper is immutable.
move_names={'R600','R601'};pcs={x['pcb_component_id']:x for x in j if x['type']=='pcb_component'}
pads=[x for x in j if x['type']=='pcb_smtpad'and cs.get(pcs[x['pcb_component_id']]['source_component_id'])in move_names];padids={x['pcb_smtpad_id']for x in pads};base=[o for o in objects if o['id']not in padids];tree=STRtree([o['g']for o in base])
# Explicit engineering courtyard1.9x1.0mm; old actual components get pad-envelope +.10mm.
courts=[]
for p in pcs.values():
 if cs.get(p['source_component_id'])in move_names or p.get('layer')!='top':continue
 x,y=p['center']['x'],p['center']['y'];w,h=p['width'],p['height']
 if cs.get(p['source_component_id'])=='U60':w=h=7.0
 courts.append(box(x-w/2-.1,y-h/2-.1,x+w/2+.1,y+h/2+.1))
poses={}
for name,pin in [('R600',46),('R601',47)]:
 source=[p for p in pads if cs[pcs[p['pcb_component_id']]['source_component_id']]==name];old=pcs[source[0]['pcb_component_id']]['center'];out=[]
 for rot in [0,90,180,270]:
  w,h=(1.9,1.0)if rot%180==0 else(1.0,1.9)
  for ix in range(-40,101):
   for iy in range(-141,-59):
    x,y=ix*.1,iy*.1;court=box(x-w/2,y-h/2,x+w/2,y+h/2)
    if any(court.intersects(c)for c in courts):continue
    new=[];xy={};okay=True
    for p in source:
     ident=sp[a.pp[p['pcb_port_id']]['source_port_id']];n='CTRL_USB_'+('N'if name=='R600'else'P')if ident[1]==1 else'CTRL_SWITCH_USB_'+('N'if name=='R600'else'P');g=translate(rotate(a.pad_shape(p),rot,origin=(old['x'],old['y'])),x-old['x'],y-old['y'])
     for z in tree.query(g.buffer(.4)):
      o=base[int(z)];gap=.15 if o['kind']=='pad'else .12
      if o['net']!=n and g.distance(o['g'])<gap+1e-5:okay=False;break
     if not okay:break
     new.append({'kind':'pad','id':p['pcb_smtpad_id'],'g':g,'layers':{'top'},'net':n});xy[ident]=(*g.centroid.coords[0],'top')
    if okay:
     score=math.dist(xy[(name,1)][:2],ports[('U60',pin)][:2]);out.append({'name':name,'xy':[x,y],'rotation':rot,'score':score,'court':court,'pads':new,'ports':xy})
 out.sort(key=lambda p:p['score']);poses[name]=out;print('poses',name,len(out),[{k:q[k]for k in ['xy','rotation','score']}for q in out[:10]],flush=True)
# Prefer distinct poses rather than many .1mm variants in the same pocket.
def spaced(ps):
 out=[]
 for p in ps:
  if all(math.dist(p['xy'],q['xy'])>=.35 or p['rotation']!=q['rotation']for q in out):out.append(p)
  if len(out)>=65:break
 return out
pairs=sorted([(n['score']+p['score'],n,p)for n in spaced(poses['R600'])for p in spaced(poses['R601'])if not n['court'].intersects(p['court'])],key=lambda v:v[0]);trials=[];success=None
for _,n,p in pairs[:45]:
 available=base+n['pads']+p['pads'];pp={**ports,**n['ports'],**p['ports']};paths=[];fail=None
 for net,src,dst in [('CTRL_USB_N',('U60',46),('R600',1)),('CTRL_USB_P',('U60',47),('R601',1)),('CTRL_SWITCH_USB_N',('R600',2),('U113',7)),('CTRL_SWITCH_USB_P',('R601',2),('U113',8))]:
  route=None
  for vias in [0,2]:
   try:route=solve(available,net,pp[src],pp[dst],['top','bottom'],vias,width=.1,bounds=(-4,-22,15,-8),step=.05);break
   except RuntimeError as exc:fail={'net':net,'reason':str(exc)}
  if route is None:break
  paths.append({'net':net,'source':list(src),'destination':list(dst),'route':route,'width_mm':.1});begin=len(objects);emit(route,net,'trial-'+net);available+=objects[begin:]
 parts=[{k:q[k]for k in ['name','xy','rotation','score']}for q in [n,p]];trials.append({'parts':parts,'successful_paths':len(paths),'failure':fail});print(json.dumps(trials[-1]),flush=True)
 if len(paths)==4:success={'parts':parts,'paths':paths};break
out={'status':'PLAN_REQUIRES_NATIVE_CONTINUITY_CAD_PAIR_REVIEW'if success else'REJECTED_NO_COPPER_APPLIED','baseline_sha256':hashlib.sha256((a.directory/'circuit.json').read_bytes()).hexdigest(),'all_old_copper_immutable':True,'trials':trials,'candidate':success,'hardware_accepted':False};(R/'evidence/controller/usb-pair/resistor-placement-trial.json').write_text(json.dumps(out,indent=2)+'\n')
