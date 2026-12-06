"""Batch 1 of the remaining unrouted multi-pad nets: USB-C shield tabs, USB-C VBUS sense, speaker outputs.

Baseline: dist/aon-short-trunk. Same obstacle model as the AON planners (pads, traces, barrels,
enlarged via annuli, NPTH clearance, adjacent-plane reference strips under RF copper); the same-layer
RF keep-out is half width + 0.12 mm + 0.30 mm extra (the 1.25 mm AON value was a DC-trunk choice
and seals in fine-pitch signal pins). Multi-pad nets are chained nearest-pad-first. No part,
pin-net, source or enable change.
"""
from pathlib import Path
import json,hashlib,math,collections
from local_routing_context import Context
from local_copper_router import solve
from shapely.geometry import LineString,Point
R=Path(__file__).resolve().parents[1];D=R/'dist/aon-short-trunk';E=R/'evidence/routing/remaining-nets-batch1'
raw=(D/'circuit.json').read_bytes();sha=hashlib.sha256(raw).hexdigest();assert sha=='267a22066c6bbbdae3a747289d96529737b506c31c20fbd2ee81377eb6b85845';c=Context(D/'circuit.json',sha)
rf={'USB_HOST_N','USB_HOST_P','HUB_UPSTREAM_N','HUB_UPSTREAM_P','CTRL_USB_N','CTRL_USB_P','CTRL_SWITCH_USB_N','CTRL_SWITCH_USB_P','AUDIO_USB_N','AUDIO_USB_P','USB_PORT3_N','USB_PORT3_P','AUDIO_XTI','AUDIO_XTO','HUB_XTAL1','HUB_XTAL2','CTRL_XIN','CTRL_XOUT','CTRL_XTAL_OUT'}
RF_EXTRA=.30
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
 if q['type']=='pcb_hole':
  assert q['hole_shape']=='circle';c.objects.append({'id':q['pcb_hole_id'],'kind':'wire','net':'NPTH_CLEARANCE_RESERVATION','layers':{'top','inner1','inner2','bottom'},'g':Point(q['x'],q['y']).buffer(q['hole_diameter']/2+.08)})
plated=set()
for q in c.j:
 if q['type']=='pcb_plated_hole':
  for k,v in c.ports.items():
   if abs(v[0]-q['x'])<1e-3 and abs(v[1]-q['y'])<1e-3:plated.add(k)
# Keep new copper .45 mm (edge) off ground pads so the regenerated outer pour still reaches them;
# hugging a pad strands it (seen at SW60.3/.4 between a supply trace and a speaker trace).
GND_PAD_MARGIN=.45
for o in list(c.objects):
 if o['kind']=='pad'and o['net']=='GND':c.objects.append({'id':'gnd-pad-margin','kind':'wire','net':'GND_PAD_POUR_RESERVATION','layers':set(o['layers']),'g':o['g'].buffer(GND_PAD_MARGIN-.12)})
netports=collections.defaultdict(list)
for k,v in c.port_nets.items():
 for n in v:netports[n].append(k)
# (net, width mm). Speaker pair R is routed N-first: P-first boxes N in at the U71 QFN.
jobs=[('USB_C_SHIELD',.5),('USB_C_INPUT_VBUS',.4),('SPEAKER_R_N',.25),('SPEAKER_R_P',.25),('SPEAKER_L_P',.25),('SPEAKER_L_N',.25)]
plen=lambda r:sum(math.dist((u['x'],u['y']),(v['x'],v['y']))for u,v in zip(r,r[1:]))
# Existing traces that wrap around a needed pin are ripped up first and rerouted between their
# original endpoints afterwards (same net and width; vias allowed). The study substitutes the new
# geometry under the same trace id, so logical connectivity is unchanged.
ripups={'SPEAKER_R_N':['system_local_5v_5']}
oldtracks={t['pcb_trace_id']:t for t in c.j if t['type']=='pcb_trace'}
paths=[];failures=[];replacements=[];pending=[]
for net,w in jobs:
 for tid in ripups.get(net,[]):
  c.objects=[o for o in c.objects if not str(o['id']).startswith(tid+':')];pending.append(tid)
 ps=sorted(netports[net]);done=[ps[0]];todo=ps[1:]
 while todo:
  a,b=min(((a,b)for a in todo for b in done),key=lambda ab:math.dist(c.ports[ab[0]][:2],c.ports[ab[1]][:2]));A=c.ports[a];B=c.ports[b];r=None
  # Plated through-hole pairs (e.g. USB-C shell tabs) span every layer: join them on one outer
  # layer without vias first, so no via lands on a plated pad.
  pth=a in plated and b in plated
  tries=[(['top'],0,.1),(['bottom'],0,.1)]if pth else[(['top'],0,.1),(['top','bottom'],2,.2),(['top','bottom','inner2'],4,.25)]
  for layers,mv,step in tries:
   bx=(max(-117,min(A[0],B[0])-8),max(-47,min(A[1],B[1])-8),min(117,max(A[0],B[0])+8),min(47.5,max(A[1],B[1])+8))
   # The ground-pad margin does not apply next to this path's own endpoints (fine-pitch connectors).
   ends=[Point(A[:2]),Point(B[:2])];objs=[o for o in c.objects if o['net']!='GND_PAD_POUR_RESERVATION'or min(o['g'].distance(e)for e in ends)>2.5]
   try:r=solve(objs,net,(A[0],A[1],layers[0]),(B[0],B[1],layers[0]),layers,mv,width=w,bounds=bx,step=step);break
   except RuntimeError as e:failures.append({'net':net,'from':a,'to':b,'layers':layers,'reason':str(e)})
  if r is None:break
  c.emit(r,net,'batch1-'+net);paths.append({'net':net,'source':a,'destination':b,'connection':f'.{a[0]} > .pin{a[1]}','width_mm':w,'route':r,'length_mm':round(plen(r),6),'vias':sum(q['route_type']=='via'for q in r)});done.append(a);todo.remove(a)
for tid in pending:
 t=oldtracks[tid];r0=t['route'];net=c.trace_nets[tid];w=r0[0]['width'];a=(r0[0]['x'],r0[0]['y'],r0[0]['layer']);b=(r0[-1]['x'],r0[-1]['y'],r0[-1]['layer']);nr=None
 for layers,mv in((['top'],0),(['top','bottom'],2),(['top','inner2','bottom'],2)):
  ends=[Point(a[:2]),Point(b[:2])];objs=[o for o in c.objects if o['net']!='GND_PAD_POUR_RESERVATION'or min(o['g'].distance(e)for e in ends)>2.5]
  try:nr=solve(objs,net,a,b,layers,mv,width=w,bounds=(min(a[0],b[0])-5,min(a[1],b[1])-5,max(a[0],b[0])+5,max(a[1],b[1])+5),step=.05);break
  except RuntimeError as e:failures.append({'replaces_track':tid,'layers':layers,'reason':str(e)})
 if nr is None:continue
 c.emit(nr,net,'reroute-'+tid);replacements.append({'replaces_track':tid,'net':net,'width_mm':w,'route':nr,'length_mm':round(plen(nr),6),'vias':sum(q['route_type']=='via'for q in nr)})
routed={p['net']for p in paths};complete=[n for n,_ in jobs if n in routed and sum(p['net']==n for p in paths)==len(netports[n])-1]
out={'status':'UNAPPLIED_BATCH1_REQUIRES_NATIVE_AND_ALL_PRESERVATION_CHECKS','baseline_sha256':sha,'nets':[n for n,_ in jobs],'complete_nets':complete,'incomplete':len(complete)!=len(jobs)or len(replacements)!=len(pending),'replacements':replacements,'paths':paths,'failures':failures,'connections':sorted({p['connection']for p in paths}|{f'.{p["destination"][0]} > .pin{p["destination"][1]}'for p in paths}),'RF_same_layer_extra_keepout_mm':RF_EXTRA,'GND_pad_edge_margin_mm':GND_PAD_MARGIN,'plated_points':sorted({tuple(c.ports[k][:2])for k in plated if any(k in(p['source'],p['destination'])for p in paths)}),'hardware_accepted':False}
(E/'routing-plan.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps({'complete':complete,'paths':len(paths),'lengths':{p['net']:p['length_mm']for p in paths}}))
