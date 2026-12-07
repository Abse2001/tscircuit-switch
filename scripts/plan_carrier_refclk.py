"""PCIe reference clock J2 (module, pins 110/112) -> J30 (M.2, pins 55/53), plus USB_HOST_ID (J2 pin 101) to GND,
on top of hub-usb-ports.

Netlist change (carrier fix after the RK3566 module compatibility check): the M.2 REFCLK pins join the module's
PCIE_REFCLK nets (the module sources the 100 MHz HCSL clock; its TX AC-coupling caps are on the module), and the
module's USB OTG ID pin is tied to GND because the carrier uses that port as host into the hub. NVME_PEDET (J30 pin
69) stays unconnected.
Coupled pair: 0.15 mm traces, 0.15 mm gap, as the PCIe data pairs. At each connector the pair drops through an escape via
pair (J30: north of its pins, as TX/RX do; J2: the free pocket north-east of pins 110/112). Obstacle model as hub-usb-ports. Geometry
only: impedance and intra-pair skew are not qualified. USB_HOST_ID gets its ground through the ground-stitch step.
"""
from pathlib import Path
import json,hashlib,math,os
from local_routing_context import Context
from paired_corridor_router import solve as corridor
from shapely.geometry import LineString,Point
R=Path(__file__).resolve().parents[1];D=R/'dist/hub-usb-ports';E=R/'evidence/routing/carrier-refclk'
raw=(D/'circuit.json').read_bytes();sha=hashlib.sha256(raw).hexdigest();c=Context(D/'circuit.json',sha)
# netlist change, applied to the planning context
RENAME={('J30',55):('NVME_REFCLK_P','PCIE_REFCLK_P'),('J30',53):('NVME_REFCLK_N','PCIE_REFCLK_N'),('J2',1):('USB_HOST_ID','GND')}
for k,(o,n) in RENAME.items():
 assert c.port_nets[k]=={o},(k,c.port_nets[k]);c.port_nets[k]={n}
 for ob in c.objects:
  if ob['kind']=='pad'and ob['net']==o and ob['g'].distance(Point(c.ports[k][:2]))<1e-6:ob['net']=n
rf={'USB_HOST_N','USB_HOST_P','HUB_UPSTREAM_N','HUB_UPSTREAM_P','CTRL_USB_N','CTRL_USB_P','CTRL_SWITCH_USB_N','CTRL_SWITCH_USB_P','AUDIO_USB_N','AUDIO_USB_P','USB_PORT3_N','USB_PORT3_P','USB_PORT2_N','USB_PORT2_P','USB_PORT7_N','USB_PORT7_P','AUDIO_XTI','AUDIO_XTO','HUB_XTAL1','HUB_XTAL2','CTRL_XIN','CTRL_XOUT','CTRL_XTAL_OUT'}
RF_EXTRA=.30;GND_PAD_MARGIN=.45;PAIR_RF_RELIEF=.15
for t in c.j:
 if t['type']!='pcb_trace':continue
 n=c.trace_nets[t['pcb_trace_id']]
 if not(n in rf or n.startswith(('MICROSD_','HDMI_','PCIE_','DSI_'))):continue
 for a,b in zip(t['route'],t['route'][1:]):
  if a['route_type']==b['route_type']=='wire'and a['layer']==b['layer']and a['layer']in['top','bottom']:
   L=LineString([(a['x'],a['y']),(b['x'],b['y'])]);w=max(a['width'],b['width'])/2
   c.objects.append({'id':'RF-reservation','kind':'wire','net':'GND_REFERENCE_RESERVATION','layers':{'inner1'if a['layer']=='top'else'inner2'},'g':L.buffer(w+.48)})
   c.objects.append({'id':'RF-same-layer-spacing','kind':'wire','net':'RF_SPACING_RESERVATION','layers':{a['layer']},'g':L.buffer(w+RF_EXTRA)})
for o in c.objects:
 if o['kind']=='via':o['g']=o['g'].buffer(.005)
for q in c.j:
 if q['type']=='pcb_hole':c.objects.append({'id':q['pcb_hole_id'],'kind':'wire','net':'NPTH_CLEARANCE_RESERVATION','layers':{'top','inner1','inner2','bottom'},'g':Point(q['x'],q['y']).buffer(q['hole_diameter']/2+.08)})
W=.15;GAP=.15;OFF=(W+GAP)/2;FIELD=.45;LEAD=.5
def wire(q,l,w=W):return{'route_type':'wire','x':round(q[0],6),'y':round(q[1],6),'width':w,'layer':l}
def via(q,f,t):return{'route_type':'via','x':round(q[0],6),'y':round(q[1],6),'from_layer':f,'to_layer':t,'via_diameter':.45,'via_hole_diameter':.3}
def gapfor(o,l,w):return w/2+(.126 if o['kind']=='via'and l in['inner1','inner2']else .121 if o['kind']=='via'else .12001)
def check(route,net,objs,W=W):
 bad=[]
 for u,v in zip(route,route[1:]):
  if u['route_type']==v['route_type']=='wire'and u['layer']==v['layer']:
   g=LineString([(u['x'],u['y']),(v['x'],v['y'])])if(u['x'],u['y'])!=(v['x'],v['y'])else Point(u['x'],u['y'])
   for o in objs:
    if o['net']!=net and u['layer']in o['layers']and g.distance(o['g'])<gapfor(o,u['layer'],max(W,u.get('width',W)))-1e-9:bad.append((u['layer'],o['id'],o['net'],round(u['x'],2),round(u['y'],2),round(v['x'],2),round(v['y'],2)));break
 for q in route:
  if q['route_type']=='via':
   p=Point(q['x'],q['y'])
   for o in objs:
    if o['kind']=='pad':need=.22501 if o['net']==net else .37501
    elif o['kind']=='via':
     if o['net']==net and p.distance(o['g'].centroid)<1e-6:continue
     need=.376
    elif o['net']==net:continue
    else:need=.35001 if{'inner1','inner2'}&o['layers']else .34501
    if p.distance(o['g'])<need-1e-9:bad.append(('via',o['id'],o['net'],round(q['x'],2),round(q['y'],2)));break
 return bad
plen=lambda r:sum(math.dist((u['x'],u['y']),(v['x'],v['y']))for u,v in zip(r,r[1:])if u['route_type']==v['route_type']=='wire'and u['layer']==v['layer'])
def gnd_margin(endp):return[{'id':'gnd-pad-margin','kind':'wire','net':'GND_PAD_POUR_RESERVATION','layers':set(o['layers']),'g':o['g'].buffer(GND_PAD_MARGIN-.12)}for o in c.objects if o['kind']=='pad'and o['net']=='GND'and min(o['g'].distance(p)for p in endp)>2.5]
relieved=lambda objs:[{**o,'g':o['g'].buffer(-PAIR_RF_RELIEF)}if o['net']=='RF_SPACING_RESERVATION'else o for o in objs]
def pin(net,comp):return c.ports[next(k for k,v in c.port_nets.items()if net in v and k[0]==comp)]
pr='PCIE_REFCLK';Pn,Nn=pr+'_P',pr+'_N';SRC,DST='J30','J2'
# 1) escapes at both connectors: straight top stubs to a via pair 0.88-1.0 mm apart (searched on a 0.05 mm grid).
# J30: north of its pins, as TX/RX. J2: the free top pocket north-east of pins 110/112 (between the RX stubs, the
# J2 column and the USB_PORT7 via); a top-only arrival there is sealed in.
BOXES={SRC:tuple(float(v)for v in os.environ.get('ESC_BOX','-70.0,-13.2,-67.2,-11.95').split(',')),DST:tuple(float(v)for v in os.environ.get('ESC_BOX_J2','-20.8,4.85,-19.3,9.2').split(','))}
stub=lambda p,q:[wire(p[:2],'top'),wire(q,'top'),via(q,'top','bottom'),wire(q,'bottom')]
esc={};escape_report={}
for comp,BOX in BOXES.items():
 pP,pN=pin(Pn,comp),pin(Nn,comp)
 grid=[(round(BOX[0]+i*.05,3),round(BOX[1]+k*.05,3))for i in range(int(round((BOX[2]-BOX[0])/.05))+1)for k in range(int(round((BOX[3]-BOX[1])/.05))+1)]
 okP=[(math.dist(pP[:2],q),q)for q in grid if not check(stub(pP,q),Pn,c.objects)];okN=[(math.dist(pN[:2],q),q)for q in grid if not check(stub(pN,q),Nn,c.objects)]
 cand=[]
 for dp,qp in okP:
  for dn,qn in okN:
   if not .88<=math.dist(qp,qn)<=1.0:continue
   sP,sN=LineString([pP[:2],qp]),LineString([pN[:2],qn])
   if sP.distance(sN)<W+.12001 or sP.distance(Point(qn))<W/2+.225+.121 or sN.distance(Point(qp))<W/2+.225+.121:continue
   cand.append((dp+dn,qp,qn))
 assert cand,('no escape',comp,len(okP),len(okN))
 cand.sort();_,qp,qn=cand[0]
 esc[(Pn,comp)]=stub(pP,qp);esc[(Nn,comp)]=stub(pN,qn);escape_report[comp]={'P_via':qp,'N_via':qn}
 for n in(Pn,Nn):c.emit(esc[(n,comp)],n,f'escape-{n}-{comp}')
print('escapes',escape_report,flush=True)
viaxy=lambda n,comp:next((q['x'],q['y'])for q in esc[(n,comp)]if q['route_type']=='via')
def lead(comp):
 a,b=viaxy(Pn,comp),viaxy(Nn,comp);m=((a[0]+b[0])/2,(a[1]+b[1])/2);dd=(b[0]-a[0],b[1]-a[1]);L=math.hypot(*dd);return m,(-dd[1]/L,dd[0]/L)
def normal(a,b):dx,dy=b[0]-a[0],b[1]-a[1];L=math.hypot(dx,dy);return(-dy/L,dx/L)
# 2) corridor between the two via pairs, leaving each square to its via axis; both lead directions at each end
pair='PAIR_'+pr;BIG=dict(max_nodes=8_000_000,max_seconds=900,straight_vias=True);B=(-76,-22,-12,12);cands_=[]
mS,nS=lead(SRC);mD,nD=lead(DST)
objs=[{**o,'net':pair}if o['net']in(Pn,Nn)else o for o in c.objects]+gnd_margin([Point(mS),Point(mD)])
objs=relieved(objs)
objs=[{**o,'net':'PAIR_ESCAPE_KEEPOUT'}if str(o['id']).startswith(('escape-'+Pn,'escape-'+Nn))else o for o in objs]
ALL=['top','inner1','inner2','bottom']
for dS in(nS,(-nS[0],-nS[1])):
 for dD in(nD,(-nD[0],-nD[1])):
  s1=(mS[0]+dS[0]*LEAD,mS[1]+dS[1]*LEAD);e1=(mD[0]+dD[0]*LEAD,mD[1]+dD[1]*LEAD)
  for L0,L1,LS in(('bottom','bottom',['bottom','top']),('inner2','inner2',ALL),('bottom','inner2',ALL),('inner2','bottom',ALL)):
   if any(not k[3]for k in cands_)and len(LS)>2:continue
   try:mid=corridor(objs,pair,(*s1,L0),(*e1,L1),LS,4,width=2*W+GAP,bounds=B,step=.1,**BIG)
   except RuntimeError as ex:print('leads',tuple(round(v,2)for v in dS),tuple(round(v,2)for v in dD),L0,L1,'failed',str(ex)[-40:],flush=True);continue
   inner=any(q['route_type']=='wire'and q['layer']in('inner1','inner2')for q in mid)
   print('leads',tuple(round(v,2)for v in dS),tuple(round(v,2)for v in dD),L0,L1,'corridor',round(plen(mid),1),'mm inner',inner,flush=True)
   cands_.append((plen(mid)+(10 if inner else 0),dS,dD,mid,inner,L0,L1))
  if cands_:break
 if cands_:break
assert cands_,'no corridor'
paths=[];report={};chosen=False
def stubs(comp,L):
 out={}
 for n_ in(Pn,Nn):
  e_=list(esc[(n_,comp)])
  if L!='bottom':q_=(e_[-2]['x'],e_[-2]['y']);e_=e_[:-2]+[via(q_,'top',L),wire(q_,L)]
  out[n_]=e_
 return out
for sc,dS,dD,mid,inner,L0,L1 in sorted(cands_,key=lambda k:k[0]):
 head,tailr=stubs(SRC,L0),stubs(DST,L1)
 center=[wire(mS,L0,2*W+GAP)]+mid+[wire(mD,L1,2*W+GAP)]
 groups=[{'layer':L0,'coords':[]}];fields=[]
 for q in center:
  if q['route_type']=='via':fields.append(q);groups.append({'layer':q['to_layer'],'coords':[]})
  else:
   xy=(q['x'],q['y'])
   if not groups[-1]['coords']or math.dist(xy,groups[-1]['coords'][-1])>1e-9:groups[-1]['coords'].append(xy)
 groups=[g for g in groups if len(g['coords'])>=2]
 g0,g1=groups[0]['coords'],groups[-1]['coords'];n0=normal(g0[0],g0[1]);n1=normal(g1[-2],g1[-1])
 sP0=1 if(viaxy(Pn,SRC)[0]-mS[0])*n0[0]+(viaxy(Pn,SRC)[1]-mS[1])*n0[1]>0 else -1
 sP1=1 if(viaxy(Pn,DST)[0]-mD[0])*n1[0]+(viaxy(Pn,DST)[1]-mD[1])*n1[1]>0 else -1
 if sP0!=sP1:print('candidate',round(sc,1),'pair would cross');continue
 def fieldfn(i,sp):
  cs,ns,f=groups[i]['coords'],groups[i+1]['coords'],fields[i];a=normal(*cs[-2:]);b=normal(*ns[:2]);F=(f['x'],f['y'])
  add=lambda p,v,k:(p[0]+v[0]*k,p[1]+v[1]*k);base=math.atan2(a[1]+b[1],a[0]+b[0])
  for dth in[0]+[s_*k for k in range(5,90,5)for s_ in(1,-1)]:
   fn=(math.cos(base+math.radians(dth)),math.sin(base+math.radians(dth)));sides={}
   for sg in(sp,-sp):
    v=add(F,fn,sg*FIELD);sides[sg]=(v,[LineString([add(cs[-2],a,sg*OFF),add(cs[-1],a,sg*OFF),v]),LineString([v,add(ns[0],b,sg*OFF),add(ns[1],b,sg*OFF)])])
   ok=all(min(Point(sides[sg][0]).distance(g)for g in sides[-sg][1])>=.225+W/2+.13 for sg in(sp,-sp))
   ok=ok and sides[sp][1][0].distance(sides[-sp][1][0])>=W+.125 and sides[sp][1][1].distance(sides[-sp][1][1])>=W+.125
   if ok:return fn
  dd=(a[0]+b[0],a[1]+b[1]);LL=math.hypot(*dd);return(dd[0]/LL,dd[1]/LL)
 legs={}
 for net,sign in((Pn,sP0),(Nn,-sP0)):
  route=list(head[net])
  for i,g in enumerate(groups):
   off=LineString(g['coords']).offset_curve(sign*OFF,join_style='mitre',mitre_limit=3)
   route+=[wire(q,g['layer'])for q in off.coords]
   if i<len(fields):
    f=fields[i];fn=fieldfn(i,sign if net==Pn else -sign)
    xy=(f['x']+fn[0]*sign*FIELD,f['y']+fn[1]*sign*FIELD);route+=[wire(xy,g['layer']),via(xy,g['layer'],groups[i+1]['layer']),wire(xy,groups[i+1]['layer'])]
  t_=[dict(q)for q in reversed(tailr[net])]
  for q in t_:
   if q['route_type']=='via':q['from_layer'],q['to_layer']=q['to_layer'],q['from_layer']
  route+=t_;legs[net]=route
 tot=[]
 for net,route in legs.items():
  mate=[{'id':'pair-mate','kind':'via'if q['route_type']=='via'else'wire','net':mm,'layers':{'top','inner1','inner2','bottom'}if q['route_type']=='via'else{q['layer']},'g':Point(q['x'],q['y']).buffer(.225)if q['route_type']=='via'else LineString([(q['x'],q['y']),(r['x'],r['y'])]).buffer(W/2)}for mm,rr in legs.items()if mm!=net for q,r in zip(rr,rr[1:])if(q['route_type']=='via')or(q['route_type']==r['route_type']=='wire'and q['layer']==r['layer']and(q['x'],q['y'])!=(r['x'],r['y']))]
  bad=check(route,net,relieved([o for o in c.objects if not str(o['id']).startswith('escape-'+net)])+mate);tot+=bad
  report[net]={'length_mm':round(plen(route),4),'vias':sum(q['route_type']=='via'for q in route),'violations':bad[:10],'violation_count':len(bad)}
 print('candidate',round(sc,1),L0,L1,'violations',len(tot),tot[:3],flush=True)
 if not tot:chosen=True;break
assert chosen,'no clean refclk candidate'
for net,route in legs.items():
 src=next(k for k,v in c.port_nets.items()if net in v and k[0]==SRC);dst=next(k for k,v in c.port_nets.items()if net in v and k[0]==DST)
 paths.append({'net':net,'source':list(src),'destination':list(dst),'connection':f'.{SRC} > .pin{src[1]}','width_mm':W,'route':route})
report[pr]={'center_length_mm':round(plen(center),3),'P_minus_N_mm':round(report[Pn]['length_mm']-report[Nn]['length_mm'],4),'corridor_layer_changes':len(fields),'inner_layer_section':inner,'corridor_layers':sorted({q['layer']for q in center if q['route_type']=='wire'})}
ok=all(v.get('violation_count',0)==0 for v in report.values())
out={'status':'UNAPPLIED_CARRIER_REFCLK_REQUIRES_NATIVE_AND_ALL_CHECKS','baseline_sha256':sha,
 'netlist_changes':[{'component':k[0],'pin':k[1],'old_net':o,'new_net':n}for k,(o,n)in RENAME.items()],
 'escapes':escape_report,'connections':sorted({p['connection']for p in paths}|{f'.{p["destination"][0]} > .pin{p["destination"][1]}'for p in paths}),
 'paths':paths if ok else[],'replacements':[],'report':report,'incomplete':not ok,'pair_width_mm':W,'pair_gap_mm':GAP,'schematic_changed':True,'impedance_skew_accepted':False}
E.mkdir(parents=True,exist_ok=True);(E/'routing-plan.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(report,indent=1))
