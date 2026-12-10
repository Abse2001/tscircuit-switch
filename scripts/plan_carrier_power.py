"""Carrier battery-system routing on dist/carrier-power-parts (see evidence/power/battery-system/README.md).

Every part is on the top side; vias are 0.30/0.45 and never in a pad (JLCPCB standard 4-layer rules: 0.20 mm drill
to foreign copper, 0.12 mm track spacing, copper 0.35 mm inside the board outline).

Two kinds of jobs, each checked against every copper object placed so far (existing board + earlier jobs):
  H  hand-laid polyline from a pad (charger and boost power stage, the wide bottom-layer trunks)
  A  bounded A* search from a pad to a pad or to a point on copper of the same net (scripts/local_copper_router.py);
     `twins` adds parallel vias at every layer change (a copy of the path whose vias sit 0.65 mm beside the first)
  D  ground drop: a stub and a via from a pad to the inner1 ground plane (n vias for power pads)
Phases: SYS_5V -> system-local-5v, AON_3V3 -> aon-local-3v3, MODULE_5V -> contacts-MODULE_5V, everything else ->
aon-local-ground-restoration. A* routes are cached (POWER_CACHE) and re-checked when replayed.
"""
from pathlib import Path
import json,hashlib,math,os,sys,time
sys.path.insert(0,str(Path(__file__).resolve().parent))
from local_routing_context import Context
from local_copper_router import solve as route1
from shapely.geometry import LineString,Point,Polygon,box
from shapely.ops import unary_union
R=Path(__file__).resolve().parents[1];D=R/'dist/carrier-power-parts';E=R/'evidence/power/battery-system'
raw=(D/'circuit.json').read_bytes();sha=hashlib.sha256(raw).hexdigest();c=Context(D/'circuit.json',sha)
NL=json.loads((E/'netlist.json').read_text());NEW=set(NL['parts'])|set(NL['swap'])
ns={x['source_net_id']:x['name']for x in c.j if x['type']=='source_net'}
rf={'USB_HOST_N','USB_HOST_P','HUB_UPSTREAM_N','HUB_UPSTREAM_P','CTRL_USB_N','CTRL_USB_P','CTRL_SWITCH_USB_N','CTRL_SWITCH_USB_P','AUDIO_USB_N','AUDIO_USB_P','USB_PORT3_N','USB_PORT3_P','USB_PORT2_N','USB_PORT2_P','USB_PORT7_N','USB_PORT7_P','AUDIO_XTI','AUDIO_XTO','HUB_XTAL1','HUB_XTAL2','CTRL_XIN','CTRL_XOUT','CTRL_XTAL_OUT'}
SLOW=('HDMI_DDC_','HDMI_HPD','HDMI_CEC','HDMI_PORT_CEC','HDMI_PORT_5V','PCIE_PERST_N','PCIE_CLKREQ_N','PCIE_WAKE_N')
for t in c.j:
 if t['type']!='pcb_trace':continue
 n=c.trace_nets[t['pcb_trace_id']]
 if not(n in rf or n.startswith(('MICROSD_','HDMI_','PCIE_','NVME_REFCLK','DSI')))or n.startswith(SLOW):continue
 for a,b in zip(t['route'],t['route'][1:]):
  if a['route_type']==b['route_type']=='wire'and a['layer']==b['layer']and a['layer']in['top','bottom']:
   L=LineString([(a['x'],a['y']),(b['x'],b['y'])]);w=max(a['width'],b['width'])/2
   c.objects.append({'id':'RF-reservation','kind':'wire','net':'GND_REFERENCE_RESERVATION','layers':{'inner1'if a['layer']=='top'else'inner2'},'g':L.buffer(w+.48)})
   c.objects.append({'id':'RF-same-layer-spacing','kind':'wire','net':'RF_SPACING_RESERVATION','layers':{a['layer']},'g':L.buffer(w+.30)})
for o in c.objects:
 if o['kind']=='via':o['g']=o['g'].buffer(.005)
ALL=['top','inner1','inner2','bottom'];TB=['top','bottom'];TBI=['top','inner2','bottom']
for q in c.j:
 if q['type']=='pcb_hole':c.objects.append({'id':q['pcb_hole_id'],'kind':'wire','net':'NPTH_CLEARANCE_RESERVATION','layers':set(ALL),'g':Point(q['x'],q['y']).buffer(q.get('hole_diameter',q.get('hole_width',1))/2+.08)})
_bd=[q for q in c.j if q['type']=='pcb_board'][0];_ol=Polygon([(v['x'],v['y'])for v in _bd['outline']])
c.objects.append({'id':'board-edge','kind':'wire','net':'BOARD_EDGE_RESERVATION','layers':set(ALL),'g':_ol.buffer(8).difference(_ol.buffer(-.25))})
def pour_union(layer,net):
 gs=[]
 for x in c.j:
  if x['type']=='pcb_copper_pour'and x['layer']==layer and ns.get(x.get('source_net_id'))==net:
   b=x['brep_shape'];gs.append(Polygon([(v['x'],v['y'])for v in b['outer_ring']['vertices']],[[(v['x'],v['y'])for v in r['vertices']]for r in b.get('inner_rings',[])]).buffer(0))
 return unary_union(gs)
GNDPLANE=pour_union('inner1','GND')
def wire(q,l,w):return{'route_type':'wire','x':round(q[0],6),'y':round(q[1],6),'width':w,'layer':l}
def via(q,f,t):return{'route_type':'via','x':round(q[0],6),'y':round(q[1],6),'from_layer':f,'to_layer':t,'via_diameter':.45,'via_hole_diameter':.3}
def gapfor(o,l,w):return w/2+(.1265 if o['kind']=='via'else .12001)
TOL=3e-5
def check(route,net,objs):
 bad=[]
 for u,v in zip(route,route[1:]):
  if u['route_type']==v['route_type']=='wire'and u['layer']==v['layer']:
   g=LineString([(u['x'],u['y']),(v['x'],v['y'])])if(u['x'],u['y'])!=(v['x'],v['y'])else Point(u['x'],u['y'])
   w=max(u['width'],v['width'])
   for o in objs:
    if o['net']!=net and u['layer']in o['layers']and g.distance(o['g'])<gapfor(o,u['layer'],w)-TOL:bad.append((u['layer'],str(o['id'])[:40],o['net'],round(u['x'],2),round(u['y'],2),round(v['x'],2),round(v['y'],2),round(g.distance(o['g'])-w/2,3)));break
 for q in route:
  if q['route_type']=='via':
   p=Point(q['x'],q['y'])
   for o in objs:
    if o['kind']=='pad':need=.22501 if o['net']==net else .37501
    elif o['kind']=='via':
     if o['net']==net and p.distance(o['g'].centroid)<1e-6:continue
     need=.376
    elif o['net']==net:continue
    else:need=.351
    if p.distance(o['g'])<need-1e-9:bad.append(('via',str(o['id'])[:40],o['net'],round(q['x'],2),round(q['y'],2),round(p.distance(o['g']),3)));break
 return bad
plen=lambda r:sum(math.dist((u['x'],u['y']),(v['x'],v['y']))for u,v in zip(r,r[1:])if u['route_type']==v['route_type']=='wire'and u['layer']==v['layer'])
def objs_of(route,net,tag):
 out=[]
 for q,r in zip(route,route[1:]+[None]):
  if q['route_type']=='via':out.append({'id':tag,'kind':'via','net':net,'layers':set(ALL),'g':Point(q['x'],q['y']).buffer(.23),'new':1})
  elif r and r['route_type']=='wire'and q['layer']==r['layer']and(q['x'],q['y'])!=(r['x'],r['y']):out.append({'id':tag,'kind':'wire','net':net,'layers':{q['layer']},'g':LineString([(q['x'],q['y']),(r['x'],r['y'])]).buffer(max(q['width'],r['width'])/2),'new':1})
 return out
def P(k):x,y,l=c.ports[k];return(x,y,l)
def conn(k):return f'.{k[0]} > .pin{k[1]}'
OWNER={'SYS_5V':'system-local-5v','AON_3V3':'aon-local-3v3','MODULE_5V':'contacts-MODULE_5V'}
GRP={'system-local-5v':'sys','aon-local-3v3':'aon','contacts-MODULE_5V':'m5','aon-local-ground-restoration':'host'}
paths=[];failures=[];NETPTS={};SINGLE=[]
CACHE=Path(os.environ.get('POWER_CACHE','/tmp/claude-0/s/376226171445/scratchpad/power-cache.json'));cache=json.loads(CACHE.read_text())if CACHE.exists()else{}
def net_of(k):v=c.port_nets[k];assert len(v)==1,(k,v);return next(iter(v))
def add(net,start,route,kind):
 assert net_of(start)==net,(start,net,net_of(start))
 bad=check(route,net,c.objects)
 if bad:raise AssertionError(f'{net} {start} {bad[:3]}')
 c.objects.extend(objs_of(route,net,f'power-{net}-{len(paths)}'))
 paths.append({'net':net,'connection':conn(start),'width_mm':min(q['width']for q in route if q['route_type']=='wire'),'via_stub':'adjacent','kind':kind,'phase':OWNER.get(net,'aon-local-ground-restoration'),'route':route})
 pts=NETPTS.setdefault(net,[]);pts.append(P(start))
 for q in route:
  if q['route_type']=='wire'and q['layer']in('top','bottom'):pts.append((q['x'],q['y'],q['layer']))
def fail(tag,e):
 print('FAIL',tag,str(e)[:400],flush=True);failures.append({'job':tag,'error':str(e)[:400]})
def H(net,start,w,pts,bw=None,twins=0):
 """hand route: points, ('v',layer) changes layer at the last point; bw: width on the bottom layer"""
 try:
  x,y,l=P(start);r=[wire((x,y),l,w)]
  for p in pts:
   if p[0]=='v':
    r.append(via((x,y),l,p[1]));l=p[1];r.append(wire((x,y),l,bw if(bw and l!='top')else w))
   else:x,y=p;r.append(wire((x,y),l,bw if(bw and l!='top')else w))
  add(net,start,r,'hand')
  for _ in range(twins):
   t,ok=twin(r,net,w)
   if not ok:print('  twin incomplete',net,start,flush=True)
   if t!=r:add(net,start,t,'twin')
 except AssertionError as e:fail(f'H {net} {start}',e)
def around(a,b,m):return(min(a[0],b[0])-m,min(a[1],b[1])-m,max(a[0],b[0])+m,max(a[1],b[1])+m)
def islands(net):
 """copper of one net grouped into connected islands (touching on a shared layer; a via joins its layers)"""
 from shapely.strtree import STRtree
 objs=[o for o in c.objects if o['net']==net];par=list(range(len(objs)))
 def find(i):
  while par[i]!=i:par[i]=par[par[i]];i=par[i]
  return i
 tr=STRtree([o['g']for o in objs])
 for i,o in enumerate(objs):
  for k in tr.query(o['g'].buffer(1e-4)):
   k=int(k)
   if k>i and o['layers']&objs[k]['layers']and o['g'].distance(objs[k]['g'])<1e-6:par[find(k)]=find(i)
 def at(p):
  q=Point(p[0],p[1])
  for i,o in enumerate(objs):
   if p[2]in o['layers']and o['g'].distance(q)<1e-6:return find(i)
  return None
 return objs,find,at
def nearest(net,a,own=None,w=.15):
 """nearest reachable point of the net that is not already joined to `a`: copper routed by this plan (or seeded) or
 another pad of the net. Only when everything is one island already is a point of the same island accepted."""
 objs,find,at=islands(net);ra=at(a)
 pads=[P(k)for k,v in c.port_nets.items()if net in v and math.dist(P(k)[:2],a[:2])>1e-6]
 cand=[p for p in(list(NETPTS.get(net,[]))or pads)if math.dist(p[:2],a[:2])>1e-6]
 other=[p for p in cand if at(p)!=ra]
 for pts in(other,[]if other else cand):
  for p in sorted(pts,key=lambda p:math.dist(p[:2],a[:2])+(0 if p[2]==a[2]else .5)):
   if not check([wire(p[:2],p[2],w),wire(p[:2],p[2],w)],net,c.objects):return p
 raise RuntimeError(f'no reachable point of {net}')
def twin(route,net,w):
 """a copy of the route with every via moved 0.65-0.9 mm aside (joined on both layers): doubles each layer change"""
 out=[];ok=True
 for i,q in enumerate(route):
  if q['route_type']!='via':out.append(q);continue
  A_,B_=q['from_layer'],q['to_layer'];V=(q['x'],q['y']);done=False
  wa=out[-1]['width'];wb=route[i+1]['width']
  for d in(.65,.75,.9):
   for k in range(16):
    V2=(round(V[0]+d*math.cos(k*math.pi/8),4),round(V[1]+d*math.sin(k*math.pi/8),4))
    seg=[wire(V,A_,wa),wire(V2,A_,wa),via(V2,A_,B_),wire(V2,B_,wb),wire(V,B_,wb)]
    if not check(seg,net,c.objects):out+=seg[1:4];done=True;break
   if done:break
  if not done:out.append(q);ok=False
 return out,ok
def padof(k):
 x,y,l=c.ports[k];n=net_of(k)
 return min((o for o in c.objects if o['kind']=='pad'and o['net']==n and l in o['layers']),key=lambda o:o['g'].distance(Point(x,y)))['g']
def offpad(k):x,y,l=c.ports[k];return padof(k).distance(Point(x,y))>1e-6
def anchor(k):
 g=padof(k);q=g.buffer(-.09)
 q=(max(q.geoms,key=lambda t:t.area)if q.geom_type=='MultiPolygon'else q)if not q.is_empty else g
 p=q.representative_point();return(round(p.x,4),round(p.y,4),c.ports[k][2])
def fatten(r,net,targets=(1.0,.8,.6,.5,.4)):
 """widen every wire segment to the largest target width that keeps its clearances (a width change sits on a
 doubled point, so no segment has two widths)"""
 out=[];thin=0.
 for i,q in enumerate(r):
  if q['route_type']!='wire'or i+1>=len(r)or r[i+1]['route_type']!='wire'or r[i+1]['layer']!=q['layer']:
   if q['route_type']=='wire'and out and out[-1]['route_type']=='wire'and out[-1]['layer']==q['layer']:out.append({**q,'width':out[-1]['width']})
   else:out.append(q)
   continue
  n=r[i+1];w=q['width']
  for t in targets:
   if t>w and not check([wire((q['x'],q['y']),q['layer'],t),wire((n['x'],n['y']),q['layer'],t)],net,c.objects):w=t;break
  if w<.4:thin+=math.dist((q['x'],q['y']),(n['x'],n['y']))
  if out and out[-1]['route_type']=='wire'and out[-1]['layer']==q['layer']and(out[-1]['x'],out[-1]['y'])==(q['x'],q['y']):
   if out[-1]['width']!=w:out.append({**q,'width':w})
  else:out.append({**q,'width':w})
  out.append({**n,'width':w})
 # drop exact duplicates
 res=[]
 for q in out:
  if res and res[-1]==q:continue
  res.append(q)
 print('  fattened',net,'below 0.4 mm:',round(thin,1),'mm',flush=True)
 return res
def A(net,start,goal=None,w=.15,layers=TB,maxvias=2,m=3.,step=.05,twins=0,bw=None,secs=300,hw=1.,tag='',from_pt=None,pre=None,fat=False):
 """A* from a pad (after the optional hand-laid `pre` points) to goal: a (comp,pin), an (x,y,layer) point of the
 same net, or None = the nearest point of the net routed so far"""
 try:
  if offpad(start):
   # an L-shaped pad whose port is off its copper cannot start a trace: the trace runs from the other pad to it
   assert goal is not None and len(goal)==2 and not offpad(goal)and not pre,('off-copper start',start,goal)
   start,goal=goal,anchor(start)
  elif goal is not None and len(goal)==2 and offpad(goal):goal=anchor(goal)
  a=P(start);r0=[wire(a[:2],a[2],w)]
  for p in pre or[]:r0.append(wire(p,a[2],w));a=(p[0],p[1],a[2])
  if goal is None:b=nearest(net,a,w=w)
  elif len(goal)==2:b=P(goal)
  else:b=goal
  key=json.dumps([net,start,[round(v,4)if isinstance(v,float)else v for v in a],[round(v,4)if isinstance(v,float)else v for v in b],w,layers,maxvias,tag])
  r=cache.get(key)
  if r is not None and check(r,net,c.objects):r=None
  if r is None:
   r=route1(c.objects,net,a,b,layers,maxvias,width=w,bounds=around(a,b,m),step=step,max_nodes=12_000_000,max_seconds=secs,via_wire_gap=.351,hweight=hw)
   cache[key]=r;CACHE.write_text(json.dumps(cache))
  r=r0[:-1]+r if pre else r
  if bw:
   r=[({**q,'width':bw}if q['route_type']=='wire'and q['layer']=='bottom'else q)for q in r]
   if check(r,net,c.objects):raise AssertionError(f'bottom width {bw} does not fit: {check(r,net,c.objects)[:2]}')
  if fat:r=fatten(r,net)
  add(net,start,r,'search')
  for _ in range(twins):
   t,ok=twin(r,net,w)
   if not ok:print('  twin incomplete',net,start,flush=True)
   if t!=r:add(net,start,t,'twin')
  return True
 except(RuntimeError,AssertionError)as e:fail(f'A {net} {start} {goal}',e);return False
def Dr(k,n=1,w=.25,m=2.5):
 """n ground vias from a pad to the inner1 plane"""
 a=P(k)
 for i in range(n):
  try:
   key=json.dumps(['GND',k,i,w]);r=cache.get(key)
   if r is not None and check(r,'GND',c.objects):r=None
   if r is None:
    r=route1(c.objects,'GND',a,(a[0],a[1],'inner1'),['top','inner1'],1,width=w,bounds=(a[0]-m,a[1]-m,a[0]+m,a[1]+m),step=.05,goal_is_plane=True,plane_geometry=GNDPLANE,max_nodes=2_000_000,max_seconds=120,via_wire_gap=.351)
    cache[key]=r;CACHE.write_text(json.dumps(cache))
   add('GND',k,r,'drop')
  except(RuntimeError,AssertionError)as e:
   # no via site by the pad: a top-layer link to the nearest grounded copper of this plan; a missing extra via is noted
   if i:print('  single ground via',k,flush=True);SINGLE.append(list(k));break
   n_=len(failures)
   if A('GND',k,None,w=min(w,.2),layers=['top'],maxvias=0,m=4,tag='link'):del failures[n_:]
   else:fail(f'D {k} {i}',e)
exec((Path(__file__).parent/'plan_carrier_power_jobs.py').read_text())
report={}
for p_ in paths:
 q=report.setdefault(p_['net'],{'length_mm':0,'vias':0,'paths':0});q['length_mm']=round(q['length_mm']+plen(p_['route']),3);q['vias']+=sum(x['route_type']=='via'for x in p_['route']);q['paths']+=1
groups={g:{'connections':sorted({p_['connection']for p_ in paths if GRP[p_['phase']]==g}),'paths':[p_ for p_ in paths if GRP[p_['phase']]==g]}for g in GRP.values()}
# every new pad with a net must be the start of a path or lie on routed copper of its net
loose=[]
for k,nets in c.port_nets.items():
 if k[0]in NEW and nets:
  n=next(iter(nets));x,y,l=c.ports[k]
  pad=min((o for o in c.objects if o['kind']=='pad'and o['net']==n and l in o['layers']),key=lambda o:o['g'].distance(Point(x,y)))['g']
  if not any(o.get('new')and o['net']==n and l in o['layers']and o['g'].intersects(pad)for o in c.objects):loose.append([k[0],k[1],n])
# every net of the new parts (ground is checked on the build, with its pours) must be one copper island over all its pads
split={}
for n in sorted({n for k,v in c.port_nets.items()if k[0]in NEW for n in v}-{'GND'}):
 objs,find,at=islands(n);g={}
 for k,v in c.port_nets.items():
  if n in v:g.setdefault(find(next(i for i,o in enumerate(objs)if o['kind']=='pad'and o['g'].equals(padof(k)))),[]).append(f'{k[0]}.{k[1]}')
 if len(g)>1:split[n]=sorted(g.values(),key=len)[:-1]
print('split nets',json.dumps(split)[:1500],flush=True)
out={'status':'UNAPPLIED_CARRIER_POWER_REQUIRES_NATIVE_AND_ALL_CHECKS','baseline_sha256':sha,'single_ground_via':SINGLE,'groups':groups,'report':report,'failures':failures,'loose_pads':loose,'split_nets':split,
 'incomplete':bool(failures)or bool(loose)or bool(split)or bool(os.environ.get('POWER_PARTIAL')),'paths':len(paths)}
(E/('routing-plan.json'if not out['incomplete']else'routing-plan.partial.json')).write_text(json.dumps(out,indent=1)+'\n')
print('written',len(paths),'paths',len(failures),'failures',len(loose),'loose',loose[:40],flush=True)
if os.environ.get('POWER_PNG'):
 sys.path.insert(0,'/tmp/claude-0/s/376226171445/scratchpad');import importlib.util
 from PIL import Image,ImageDraw
 def render(out_,bx,K,layers):
  x0,y0,x1,y1=bx;im=Image.new('RGB',(int((x1-x0)*K),int((y1-y0)*K)),(255,255,255));d=ImageDraw.Draw(im,'RGBA');Pt=lambda x,y:((x-x0)*K,(y1-y)*K);B=box(*bx)
  for gx in range(int(x0),int(x1)+1):
   d.line([Pt(gx,y0),Pt(gx,y1)],fill=(232,232,232)if gx%5 else(150,150,150))
   if gx%5==0:d.text(Pt(gx+.1,y1-.1),str(gx),fill=(0,0,0))
  for gy in range(int(y0),int(y1)+1):
   d.line([Pt(x0,gy),Pt(x1,gy)],fill=(232,232,232)if gy%5 else(150,150,150))
   if gy%5==0:d.text(Pt(x0+.1,gy+.4),str(gy),fill=(0,0,0))
  COL={'top':(220,40,40,150),'bottom':(40,60,220,120),'inner1':(40,160,40,140),'inner2':(200,140,0,140)}
  for o in c.objects:
   if'RESERVATION'in str(o['net'])or not o['g'].intersects(B):continue
   for l in o['layers']:
    if l not in layers and o['kind']!='via':continue
    for g in([o['g']]if o['g'].geom_type=='Polygon'else list(getattr(o['g'],'geoms',[]))):
     col=(0,0,0,255)if o['kind']=='via'else(120,120,120,160)if o['kind']=='pad'else COL[l]
     if o['kind']!='pad'and not o.get('new'):col=(0,150,0,170)if o['kind']=='via'else(150,110,0,150)
     d.polygon([Pt(*q)for q in g.exterior.coords],fill=col)
    if o['kind']=='via':break
  im.save(out_)
 for spec in os.environ['POWER_PNG'].split(';'):
  f,bx,K,ls=spec.split('|');render(f,tuple(float(v)for v in bx.split(',')),float(K),ls.split('+'))
