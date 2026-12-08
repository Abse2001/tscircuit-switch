"""DSI1 lanes J2 (module) -> J120 (panel FPC) as coupled pairs for scripts/plan_carrier_panel.py.

Each pair: 0.15 mm traces with a 0.15 mm gap (0.30 mm pitch), routed as one 0.45 mm centreline corridor
(paired_corridor_router) and offset +/-0.15 mm. A corridor layer change becomes two side-by-side 0.45/0.30 vias
0.64 mm apart (each one 0.20 mm drill-to-copper from everything else, JLCPCB). Pairs keep 0.25 mm extra edge
spacing from each other (0.37 mm edge to edge) and every DSI run reserves the plane under it (inner1 under top runs,
inner2 under bottom runs, bottom under inner2 runs) so later routes do not cut its return path.

Polarity: on J2 the N pad of every lane is north of its P pad, on J120 P is the lower pin number (west). A pair
cannot reach J120 from J2 without its P and N changing sides, so each pair crosses over at J120: the corridor arrives
heading south on an inner/bottom layer, N drops to the top through a via north-west of P's via and runs east round
P's via to the east pad, P runs south-west to the west pad (a planar crossover; no polarity inversion is assumed in
the module or the panel). J120's lane-separating ground pads drop south to tented vias under the connector body.

Route: J2's pocket is fenced by the HDMI lanes' inner2 runs (no room for a via pair east of x -41.9), the PCIe lanes
on top and NVME_REFCLK on bottom/inner2 to the south. Each pair runs west on top past the HDMI runs, changes layer
and comes back east on the bottom to its own place in the bottom gate south of J2 (between NVME_REFCLK's vias and
the HDMI vias), then on to J120. Order: J2 -> gate outermost first (D0, D1, CLK, D2), each held as a stand-in; then
gate -> J120 east first (D0, D1, CLK, D2); then D3 (east column).
"""
import sys,json,math,os,time
from shapely.geometry import LineString,Point,box
from shapely.ops import unary_union
from paired_corridor_router import solve as corridor
# no layer change in J2's pocket east of the HDMI lanes' inner2 runs (they leave no room for a via pair): the pairs
# run west on top past x -41.9, change layer there and come back east on the bottom
NO_VIA_ZONE=box(-41.9,-13.,-19.,30.)
# where each pair turns back (its layer change west of the HDMI runs), one band per pair in J2's order: the pairs
# keep to their own rows out and back
TURN={'DSI1_D0':(-46.,-8.0,-41.9,-6.8),'DSI1_D1':(-46.,-9.25,-41.9,-8.0),'DSI1_CLK':(-46.,-10.5,-41.9,-9.25),'DSI1_D2':(-46.,-11.75,-41.9,-10.5)}
# the pocket's north side for the first halves (search only): the pairs leave J2 westwards, not north along it
POCKET_FENCE=[{'id':'dsi-pocket-fence','kind':'wire','net':'DSI_FENCE','layers':{'top','bottom'},'g':box(-41.,-6.65,-25.0,-6.55)}]
# the lanes run due south through the gate from y -12.4 (between NVME_REFCLK's vias, moved to x -28.2, and HDMI_DDC_SDA's
# bottom run): side fences from there down to each lane's gate (search only)
# stepped one pair pitch per lane: each lane comes down to its lead at 45 degrees, nested outside the one before
# stepped about one pair pitch (1.2 mm with the reference-plane reservations) per lane: each lane comes down to its
# lead at 45 degrees, nested outside the one before; the leads start 0.2 mm lower per lane to keep that pitch
BAND={'DSI1_D0':[box(6.,-47.,33.,-34.2)],'DSI1_D1':[box(6.,-47.,31.72,-35.4)],'DSI1_CLK':[box(6.,-47.,31.22,-36.6)],
 'DSI1_D2':[box(6.,-47.,30.72,-37.8)]}
YG_GATED={'DSI1_D1':-38.8,'DSI1_CLK':-39.0,'DSI1_D2':-39.2,'DSI1_D3':-39.6}
GATE_TOP=-12.4
# hand-laid pocket rows: row y, layer change x, 45-degree bundle line x+y=K (outermost D0 clears the HDMI via column at
# (-23.4,-10.3) by 0.18 mm; the diagonals 1 mm west of the column of HDMI vias leave D3 its layer change)
HAND={'DSI1_D0':(-7.7,-42.9,-35.6),'DSI1_D1':(-8.9,-42.3,-36.76),'DSI1_CLK':(-10.1,-42.9,-37.92),'DSI1_D2':(-11.18,-43.5,-39.08)}
# D3 (J2's east column, hemmed in by the PCIe lanes on top): west out of its pads, a layer change between J2's columns
# (east of the bundle's diagonals) and back east on the bottom under its pads; it crosses the bundle on top west of
# J120 and runs into its pads on top (the one reversal leaves P on the west: no crossover)
# each line laid by hand from its pad to its own via (N's north, P's south, between J2's columns: N's clears the
# inner1 reservation under the HDMI stub at y -10.3, P's HDMI_DDC_SDA's bottom run) and back east on the bottom into
# the pair, whose search starts under the pads
D3_START=(-20.6,-11.6)
D3_HAND={'DSI1_D3_N':[((-21.9,-11.1),'top'),((-22.08,-11.28),'top'),((-22.35,-11.28),'top'),'via',((-21.95,-11.28),'bottom'),((-21.8,-11.43),'bottom')],
 'DSI1_D3_P':[((-21.85,-11.5),'top'),((-22.27,-11.92),'top'),((-22.35,-11.92),'top'),'via',((-21.95,-11.92),'bottom'),((-21.8,-11.77),'bottom')]}
# DSI1_D3 crosses the other lanes on top: never over the bias/backlight cluster (D230's and L231's switch nodes, the
# bias and backlight power loops), only down the column kept free east of L231 (placement reservation) and on at 45
# degrees into its lead (search only)
D3_CLUSTER=box(6.,-41.2,31.5,-28.5).difference(box(29.6,-41.2,31.5,-36.7))
D3_JOIN=-21.7   # the pair's centreline starts here, due east into the search's start (the lines' offsets turn with it)
TOP_END={'DSI1_D3'}
# length match: DSI1_D3 takes the short way (J2's east column, under the pocket lanes) and is ~47 mm shorter than the
# other lanes; a square-wave serpentine of its centreline on its bottom run along y -30.1 (legs 1.2 mm apart, swing tuned to CLK's length; so a
# pair edge 0.75 mm = 5 widths from the next leg; 0.3 mm chamfers; each up-and-down bump turns left, right, right,
# left, so P and N stay matched) between CTRL_RUN's vias north (y -25.4) and DSI1_D0's inner2 lane south (y -33.5)
MEANDER={'DSI1_D3':{'x0':4.4,'d':1.2,'n':8,'ytop':-26.8,'ybot':-32.8,'ch':.3}}
def meander(centre,m):
 xs=[m['x0']+i*m['d']for i in range(m['n'])]
 for i,(u,v)in enumerate(zip(centre,centre[1:])):
  if u['route_type']==v['route_type']=='wire'and u['layer']==v['layer']and abs(u['y']-v['y'])<1e-3 and u['x']<xs[0]-.5 and v['x']>xs[-1]+.5:
   Y=u['y'];yc=Y;pts=[]
   for j,x in enumerate(xs):
    yt=Y if j==len(xs)-1 else(m['ytop']if j%2==0 else m['ybot']);sg=1 if yt>yc else -1;ch=m['ch']
    pts+=[(x-ch,yc),(x,yc+sg*ch),(x,yt-sg*ch),(x+ch,yt)];yc=yt
   return centre[:i+1]+[{**u,'x':round(x,6),'y':round(y,6)}for x,y in pts]+centre[i+1:]
 raise AssertionError(('meander: no straight run',m))
# each lane's place in the bottom gate between NVME_REFCLK's vias and HDMI_DDC_SDA's via south of J2
GATES=json.loads(os.environ.get('DSI_GATES','{"DSI1_D2":[-25.85,-14.3],"DSI1_CLK":[-25.0,-14.3],"DSI1_D1":[-24.15,-14.3],"DSI1_D0":[-23.3,-14.3]}'))
W=.15;GAP=.15;OFF=(W+GAP)/2;FIELD=.32;SPACING=.25
LANES=['DSI1_D0','DSI1_D1','DSI1_CLK','DSI1_D2','DSI1_D3']
J120Y=-41.055   # north edge of J120's signal pads
CROSS_ZONE=box(29.3,-43.,37.6,-36.4)
def wire(q,l):return{'route_type':'wire','x':round(q[0],6),'y':round(q[1],6),'width':W,'layer':l}
def via(q,f,t):return{'route_type':'via','x':round(q[0],6),'y':round(q[1],6),'from_layer':f,'to_layer':t,'via_diameter':.45,'via_hole_diameter':.3}
def normal(a,b):dx,dy=b[0]-a[0],b[1]-a[1];L=math.hypot(dx,dy);return(-dy/L,dx/L)
def plan(c,check,objs_of,cache,SI,CACHE):
 """Routes the lanes, checks them, adds their copper and reservations to c.objects; returns paths and report."""
 ports_of={}
 for k,v in c.port_nets.items():
  for n in v:ports_of.setdefault(n,[]).append(k)
 pin=lambda net,comp:next(k for k in ports_of[net]if k[0]==comp)
 P=lambda k:c.ports[k]
 paths=[];report={};res=[]
 YG=json.loads(os.environ.get('DSI_YG','{}'))   # per-lane corridor end heights at J120 (default -38.6)
 memo={}
 # centrelines of the gated lanes routed so far: walls on every layer for the next ones (a later lane must not hop
 # over an earlier one by changing layer; it nests outside it)
 walls=[]
 def cached(key,fn):
  i=SI[0]
  if i<len(cache)and cache[i]['key']==key:SI[0]+=1;return cache[i]['route']
  r=fn();del cache[i:];cache.append({'key':key,'route':r});SI[0]+=1;CACHE.write_text(json.dumps(cache));return r
 # objects of every lane but this one: a lane's own first half (held in c.objects as a stand-in while the other
 # lanes are planned) is no obstacle to itself
 own=lambda lane:[o for o in c.objects if o.get('tmp')!=lane]
 def run(o_,pair,a_,b_,mv,no_via,zone=None):
  nv=unary_union([Point(q).buffer(.8)for q in no_via]+[NO_VIA_ZONE]+([zone]if zone is not None else[]))
  return corridor(o_,pair,a_,b_,['top','bottom','inner2'],mv,width=2*W+GAP,
   bounds=(-50.,-47.,46.,12.),step=.1,max_nodes=20_000_000,max_seconds=int(os.environ.get('DSI_SECS','1500')),straight_vias=True,field=FIELD,via_cost=3.,straight_before=8,smooth='keep_vias',via_gap=.1275,max_turn=90,reverse_vias=True,via_dir=True,turn_cost=.02,no_via=nv)
 def lane_head(lane):
  jp=P(pin(lane+'_P','J2'));jn=P(pin(lane+'_N','J2'));yc=(jp[1]+jn[1])/2
  return [(jp[0]-.36,yc),(jp[0]-.87,yc)]if jp[0]<-23 or lane in TOP_END else[(jp[0]+.36,yc),(jp[0]+.87,yc)]
 def hand_a(lane):
  # J2's pocket, laid out by hand (a search takes the first lane's shortest way and boxes in the rest): top row west
  # from J2, the layer change past the HDMI runs (staggered), bottom row back east, a 45-degree bundle into the
  # lane's column and due south through the gate. Every lane 0.82 mm from the next (pair pitch with 0.25 spacing).
  y,vx,K=HAND[lane];gx,gy=GATES[lane];head=lane_head(lane);hx,hy=head[-1];w=lambda x_,y_,l:{'route_type':'wire','x':x_,'y':y_,'width':2*W+GAP,'layer':l}
  r=[w(hx,hy,'top')]
  if abs(hy-y)>1e-9:r.append(w(hx-abs(hy-y),y,'top'))
  r+=[w(vx,y,'top'),{'route_type':'via','x':vx,'y':y,'from_layer':'top','to_layer':'bottom','via_diameter':.45,'via_hole_diameter':.3},w(vx,y,'bottom'),
   w(K-y,y,'bottom'),w(gx,K-gx,'bottom'),w(gx,gy,'bottom')]
  return r
 def part_a(lane,no_via):
  if lane in HAND:return hand_a(lane)   # hand-laid whatever the retries exclude (their sites lie further on)
  # J2 -> the lane's place in the bottom gate south of J2 (west to east in J120's order): a 1 mm lead due south
  # through the gate, reached from the north
  k_=(lane,json.dumps(no_via))
  if k_ in memo:return memo[k_]
  head=lane_head(lane);gx,gy=GATES[lane]
  fa=[{'id':'dsi-gate-fence','kind':'wire','net':'DSI_FENCE','layers':{'top','inner2','bottom'},'g':g_}for g_ in
   (box(gx-.75,gy-1.2,gx-.65,GATE_TOP),box(gx+.65,gy-1.2,gx+.75,GATE_TOP),box(gx-.75,gy-1.3,gx+.75,gy-1.2))]
  m=cached(json.dumps(['dsi-a17',lane,GATES[lane],head[-1],FIELD,no_via]),lambda:run(own(lane)+fa+POCKET_FENCE,'PAIR_'+lane,(*head[-1],'top'),(gx,gy,'bottom'),int(os.environ.get('DSI_MAXV','6')),no_via,box(-50.,-13.,-41.9,6.).difference(box(*TURN[lane]))))
  memo[k_]=m;return m
 def hold(lane,m):
  # stand-in for a lane's first half while the others are planned: its two lines with their pair spacing and
  # reference reservations, and its real vias (the spacing less the check's own clearance: the lane's own check,
  # line against the others' spacing reservations, keeps the full spacing)
  c.objects[:]=[o for o in c.objects if o.get('tmp')!=lane]
  for u,v in zip(m,m[1:]):
   if u['route_type']==v['route_type']=='wire'and u['layer']==v['layer']and(u['x'],u['y'])!=(v['x'],v['y']):
    g=LineString([(u['x'],u['y']),(v['x'],v['y'])])
    for L_ in(u['layer'],{'top':'inner1','bottom':'inner2','inner2':'bottom'}[u['layer']]):
     c.objects.append({'id':'dsi-hold','kind':'wire','net':'DSI_HOLD_'+lane,'layers':{L_},'g':g.buffer(OFF+W/2+SPACING-.1),'tmp':lane})
  for i,q in enumerate(m):
   if q['route_type']!='via':continue
   back=next((r for r in reversed(m[:i])if r['route_type']=='wire'and(r['x'],r['y'])!=(q['x'],q['y'])),None)
   if back is None:continue
   n_=normal((back['x'],back['y']),(q['x'],q['y']))
   for s_ in(1,-1):c.objects.append({'id':'dsi-hold','kind':'via','net':'DSI_HOLD_'+lane,'layers':{'top','inner1','inner2','bottom'},'g':Point(q['x']+n_[0]*s_*FIELD,q['y']+n_[1]*s_*FIELD).buffer(.225),'tmp':lane})
 def route_lane(lane):
  if os.environ.get('DSI_DUMP_B')==lane:   # debug: the copper as this lane's second half sees it
   import pickle;pickle.dump([(o['kind'],o['net'],sorted(o['layers']),o['g'])for o in own(lane)if o['g'].intersects(box(-50,-46,42,12))],open(os.environ['DSI_DUMP_FILE'],'wb'))
   print('dsi dump',lane,[P(pin(lane+s_,c_))for s_ in('_P','_N')for c_ in('J2','J120')],flush=True);sys.exit(0)
  Pn,Nn=lane+'_P',lane+'_N';jp,jn=P(pin(Pn,'J2')),P(pin(Nn,'J2'));kp,kn=P(pin(Pn,'J120')),P(pin(Nn,'J120'))
  assert abs(jp[0]-jn[0])<1e-6 and jn[1]>jp[1],('J2 pads',lane)
  head=lane_head(lane)
  xc=round((kp[0]+kn[0])/2,1);   # on the corridor grid (0.1 mm): no stub jog at the corridor's end
  yg=YG.get(lane,YG_GATED.get(lane,-38.6));tail=[(xc,yg+1.0),(xc,yg)]   # 1 mm straight lead into the crossover
  pair='PAIR_'+lane
  # the corridor reaches its end from the north only (fence west, east and south of the lead, search only)
  gx,gy=xc,yg+1.0
  fence=[{'id':'dsi-goal-fence','kind':'wire','net':'DSI_FENCE','layers':{'top','inner2','bottom'},'g':g_}for g_ in
   (box(gx-.75,yg-.2,gx-.65,gy+.1),box(gx+.65,yg-.2,gx+.75,gy+.1),box(gx-.75,yg-.3,gx+.75,yg-.2))]
  # the first lane keeps north of a band west of J120 and comes down to it at 45 degrees: the lanes nested south of it
  # then reach their (more westerly) leads higher up, not along rows below it that would leave no room at the pads
  fence=fence+[{'id':'dsi-band','kind':'wire','net':'DSI_FENCE','layers':{'top','inner2','bottom'},'g':g_}for g_ in BAND.get(lane,())]
  # a via pair whose legs do not clear (a corridor turning hard at a layer change) excludes that via site and the
  # lane is searched again
  no_via=[]
  for attempt in range(int(os.environ.get('DSI_ATTEMPTS','6'))):
   objs=own(lane)
   mv=int(os.environ.get('DSI_MAXV','6'))
   if lane in GATES:
    # second half from the gate, left southwards, to J120
    m1=part_a(lane,no_via);ax,ay=GATES[lane]
    fb=[{'id':'dsi-gate-fence','kind':'wire','net':'DSI_FENCE','layers':{'top','inner2','bottom'},'g':box(ax-.75,ay-.5,ax+.75,ay-.4)}]
    # the lanes leave their gates in gate order: none passes under a gate west of its own (the outer lanes drop there)
    if any(GATES[l][0]<ax for l in GATES):fb.append({'id':'dsi-gate-west','kind':'wire','net':'DSI_FENCE','layers':{'top','inner2','bottom'},'g':box(-50.,-30.,ax-.48,ay-1.2)})
    # the bundle passes east of the NPTH south of the gates (-23.6,-24) as one: lane k (gates counted from the east)
    # keeps to its pitch from the first lane's line there
    # (the first lane far enough east for the others to pass inside the hole at their pitch; they follow it)
    if not any(GATES[l][0]>ax for l in GATES):fb.append({'id':'dsi-hole-side','kind':'wire','net':'DSI_FENCE','layers':{'top','inner2','bottom'},'g':box(-30.,-27.,-18.8,-21.)})
    # below the gates (0.85 mm apart, closer than the pairs' 1.2 mm pitch) each later lane keeps within 1.4 mm of the one
    # before, so the lanes fan out in step and leave the next gate room
    if walls:fb.append({'id':'dsi-hug','kind':'wire','net':'DSI_FENCE','layers':{'top','inner2','bottom'},'g':box(-30.,-23.,-10.,-15.6).difference(walls[-1].buffer(1.4+.475-.2))})
    ww=[{'id':'dsi-wall','kind':'wire','net':'DSI_FENCE','layers':{'top','inner2','bottom'},'g':w_}for w_ in walls]
    m2=cached(json.dumps(['dsi-b17',lane,GATES[lane],tail[0],FIELD,no_via,[g_.bounds for g_ in BAND.get(lane,())]]+([['walls',len(walls),'hug']]if walls else[])),lambda:run(objs+fence+fb+ww,pair,(ax,ay-1.,'bottom'),(*tail[0],'bottom'),mv-sum(q['route_type']=='via'for q in m1),no_via))
    mid=m1+m2
   elif lane in TOP_END:
    d3f=[{'id':'dsi-d3-cluster','kind':'wire','net':'DSI_FENCE','layers':{'top'},'g':D3_CLUSTER}]
    mid=cached(json.dumps(['dsi-d3',lane,D3_START,tail[0],FIELD,no_via,['cluster',D3_CLUSTER.bounds]]),lambda:run(objs+fence+d3f,pair,(*D3_START,'bottom'),(*tail[0],'top'),mv-1,no_via))
   else:mid=cached(json.dumps(['dsi-c13',lane,head[-1],tail[0],FIELD,no_via]),lambda:run(objs+fence,pair,(*head[-1],'top'),(*tail[0],'bottom'),mv,no_via))
   centre=([wire((D3_JOIN,D3_START[1]),'bottom')]if lane in TOP_END else[wire(head[0],'top')])+[q if q['route_type']=='via'else {**q,'width':2*W+GAP}for q in mid]+[wire(tail[1],'top'if lane in TOP_END else'bottom')]
   # a layer change straight on into another at the same point is one via pair
   cc=[]
   for q in centre:
    if q['route_type']=='via':
     j=len(cc)-1
     while j>=0 and cc[j]['route_type']=='wire'and(cc[j]['x'],cc[j]['y'])==(q['x'],q['y']):j-=1
     if j>=0 and cc[j]['route_type']=='via'and(cc[j]['x'],cc[j]['y'])==(q['x'],q['y']):
      cc[j]={**cc[j],'to_layer':q['to_layer']};del cc[j+1:]
      if cc[j]['from_layer']==cc[j]['to_layer']:del cc[j]
      continue
    cc.append(q)
   centre=cc
   if lane in MEANDER:centre=meander(centre,MEANDER[lane])
   groups=[{'layer':'bottom'if lane in TOP_END else'top','coords':[]}];fields=[]
   for q in centre:
    if q['route_type']=='via':fields.append(q);groups.append({'layer':q['to_layer'],'coords':[]})
    else:
     xy=(q['x'],q['y'])
     if not groups[-1]['coords']or math.dist(xy,groups[-1]['coords'][-1])>.05:groups[-1]['coords'].append(xy)
   assert all(len(g['coords'])>=2 for g in groups),('short corridor group',lane)  # fields kept for the retry
   g0=groups[0]['coords'];n0=normal(g0[0],g0[1]);sideP=1 if (jp[0]-g0[0][0])*n0[0]+(jp[1]-g0[0][1])*n0[1]>0 else -1
   if lane in TOP_END:sideP=1 if n0[1]<0 else -1   # P's hand leg joins the pair on its south side
   gl=groups[-1]['coords'];nl=normal(gl[-2],gl[-1]);assert abs(nl[0]-1)<1e-6,('corridor must end heading south',lane,nl)
   # side of each line per group: a corridor that runs straight back out of a layer change swaps its two lines'
   # sides there (each line keeps to its own via)
   flips=[]
   for i,f in enumerate(fields):
    a=normal(*groups[i]['coords'][-2:]);b=normal(*groups[i+1]['coords'][:2]);flips.append(a[0]*b[0]+a[1]*b[1]<0)
   legs={}
   for net,sign0 in((Pn,sideP),(Nn,-sideP)):
    pad=jp if net==Pn else jn
    route=[wire(pad[:2],'top')];sign=sign0
    if lane in TOP_END:
     for h_ in D3_HAND[net]:
      if h_=='via':q_=route[-1];route+=[via((q_['x'],q_['y']),'top','bottom'),wire((q_['x'],q_['y']),'bottom')]
      else:route.append(wire(*h_))
    for i,g in enumerate(groups):
     if i and flips[i-1]:sign=-sign
     off=LineString(g['coords']).simplify(1e-3).offset_curve(sign*OFF,quad_segs=2,join_style='round');assert off.geom_type=='LineString',('offset',lane,net,g['layer'],[(round(x,2),round(y,2))for x,y in g['coords']])
     route+=[wire(p,g['layer'])for p in off.coords]
     if i<len(fields):
      # the corridor runs straight into every layer change (and straight on or straight back out of it): the via
      # pair sits square to the arrival, FIELD either side
      f=fields[i];fn=normal(*g['coords'][-2:]);k=FIELD
      xy=(f['x']+fn[0]*sign*k,f['y']+fn[1]*sign*k);route+=[wire(xy,g['layer']),via(xy,g['layer'],groups[i+1]['layer']),wire(xy,groups[i+1]['layer'])]
    L_=groups[-1]['layer'];east=sign>0   # this line is east of the centre at the corridor's end
    if lane in TOP_END:   # on top into the pads: P must arrive on the west
     assert L_=='top'and east==(net==Nn),('top-end lane polarity',lane,net,L_,east)
     k_=kp if net==Pn else kn;route+=[wire((k_[0],tail[1][1]-.35),'top'),wire((k_[0],J120Y),'top'),wire(k_[:2],'top')]
    elif net==Pn:
     if east:   # crossover: P's via south-east, then south-west to the west pad
      v=(xc+.3,yg-.6);route+=[wire((xc+.15,yg-.45),L_),wire(v,L_),via(v,L_,'top'),wire(v,'top'),wire((kp[0],yg-.6-(v[0]-kp[0])),'top'),wire((kp[0],J120Y),'top'),wire(kp[:2],'top')]
     else:
      v=(xc-.3,yg-.3);route+=[wire(v,L_),via(v,L_,'top'),wire(v,'top'),wire((kp[0],yg-.35),'top'),wire((kp[0],J120Y),'top'),wire(kp[:2],'top')]
    else:
     if not east:   # crossover: N's via north-west, then east over and round P's via to the east pad
      v=(xc-.3,yg-.15);route+=[wire(v,L_),via(v,L_,'top'),wire(v,'top'),wire((xc+.75,yg-.15),'top'),wire((xc+.75,yg-.95),'top'),wire((kn[0],yg-.95-(xc+.75-kn[0])),'top'),wire((kn[0],J120Y),'top'),wire(kn[:2],'top')]
     else:
      v=(xc+.3,yg-.9);route+=[wire((xc+.15,yg-.75),L_),wire(v,L_),via(v,L_,'top'),wire(v,'top'),wire((kn[0],yg-.95),'top'),wire((kn[0],J120Y),'top'),wire(kn[:2],'top')]
    # drop zero-length steps
    clean=[]
    for q in route:
     if clean and q['route_type']=='wire'and clean[-1]['route_type']=='wire'and clean[-1]['layer']==q['layer']and math.dist((q['x'],q['y']),(clean[-1]['x'],clean[-1]['y']))<1e-6:continue
     clean.append(q)
    legs[net]=clean
   bad={}
   for net,route in legs.items():
    mate=[o for m,rr in legs.items()if m!=net for o in objs_of(rr,m,'pair-mate')]
    bad[net]=check(route,net,objs+mate)
   if not any(bad.values()):break
   pts=[(b_[3],b_[4])for v_ in bad.values()for b_ in v_ if b_[0]=='via']+[(b_[3],b_[4])for v_ in bad.values()for b_ in v_ if b_[0]!='via']
   near=[(f['x'],f['y'])for f in fields if any(math.dist((f['x'],f['y']),q)<2.0 for q in pts)]
   print('dsi retry',lane,'excluding via sites',near,{k:v[:3]for k,v in bad.items()},flush=True)
   if not near:break
   no_via+=near
  if any(bad.values()):raise AssertionError(('DSI pair geometry',lane,{k:v[:4]for k,v in bad.items()}))
  c.objects[:]=[o for o in c.objects if o.get('tmp')!=lane]
  if lane in GATES:walls.append(LineString([(q['x'],q['y'])for q in m2 if q['route_type']=='wire']).buffer(.2))
  for net,route in legs.items():
   c.objects.extend(objs_of(route,net,'dsi-'+net))
   paths.append({'net':net,'connection':f'.J2 > .pin{pin(net,"J2")[1]}','width_mm':W,'kind':'dsi','route':route})
   for u,v in zip(route,route[1:]):
    if u['route_type']==v['route_type']=='wire'and u['layer']==v['layer']and(u['x'],u['y'])!=(v['x'],v['y']):
     g=LineString([(u['x'],u['y']),(v['x'],v['y'])])
     # the extra pair spacing stops at J120's crossover zone, where the pads themselves are 0.5 mm apart
     o1={'id':'DSI-spacing','kind':'wire','net':'DSI_SPACING_RESERVATION','layers':{u['layer']},'g':g.buffer(W/2+SPACING).difference(CROSS_ZONE)}
     o2={'id':'DSI-reference','kind':'wire','net':'GND_REFERENCE_RESERVATION','layers':{{'top':'inner1','bottom':'inner2','inner2':'bottom'}[u['layer']]},'g':g.buffer(W/2+.3)}
     c.objects+=[o1,o2];res.extend([o1,o2])
  plen=lambda r:sum(math.dist((u['x'],u['y']),(v['x'],v['y']))for u,v in zip(r,r[1:])if u['route_type']==v['route_type']=='wire'and u['layer']==v['layer'])
  report[lane]={'P_mm':round(plen(legs[Pn]),3),'N_mm':round(plen(legs[Nn]),3),'P_minus_N_mm':round(plen(legs[Pn])-plen(legs[Nn]),3),'layer_changes':len(fields)+1,
   'crossover_at_J120':bool(sideP>0)}
  print('dsi',lane,report[lane],flush=True)
 if os.environ.get('DSI_DUMP'):   # debug: the copper around J2's pocket, for a picture
  import pickle;W_=box(-60,-30,0,10);pickle.dump([(o['kind'],o['net'],sorted(o['layers']),o['g'])for o in c.objects if o['g'].intersects(W_)],open(os.environ['DSI_DUMP'],'wb'));sys.exit(0)
 lanes=json.loads(os.environ.get('DSI_LANES',json.dumps(LANES)))
 gated=[l for l in lanes if l in GATES]
 # J2's pocket: outermost lane first (it takes the gate's east side, the inner lanes turn inside it); from the gate
 # on: east (innermost towards J120) first
 for lane in gated:
  if os.environ.get('DSI_DUMP_AT')==lane:   # debug: the copper as this lane's first half sees it
   import pickle;W_=box(-60,-30,0,10);pickle.dump([(o['kind'],o['net'],sorted(o['layers']),o['g'])for o in own(lane)if o['g'].intersects(W_)],open(os.environ['DSI_DUMP_FILE'],'wb'));sys.exit(0)
  hold(lane,part_a(lane,[]))
 for lane in sorted(gated,key=lambda l:-GATES[l][0]):route_lane(lane)
 for lane in lanes:
  if lane not in GATES:route_lane(lane)
 return{'paths':paths,'report':report,'reservations':[]}
