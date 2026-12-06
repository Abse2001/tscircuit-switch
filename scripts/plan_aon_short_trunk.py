"""Short AON trunk replacing the 303 mm perimeter route; same baseline, same clearance reservations.

Joins MCU-tree R934.1 to PD-tree R1900.1 almost directly: pad escape vias at both ends, then a
bounded multi-layer search (bottom/inner2/top, at most four further vias). No source, regulator,
enable or pin-net change.
"""
from pathlib import Path
import json,hashlib,math
from local_routing_context import Context
from local_copper_router import solve
from shapely.geometry import LineString,Point
R=Path(__file__).resolve().parents[1];D=R/'dist/usb-length-tuning';E=R/'evidence/power/aon-short-trunk';raw=(D/'circuit.json').read_bytes();sha=hashlib.sha256(raw).hexdigest();assert sha=='4e3fa9959d523a8a80e58b17eaeee4364f7614ff13c2fc5da7d3b0da0a94067b';c=Context(D/'circuit.json',sha)
# Identical reservations to scripts/plan_aon_global_trunk.py: RF reference strips on the adjacent
# plane, 1.25 mm same-layer RF edge spacing, enlarged foreign via annuli and NPTH clearance.
rf={'USB_HOST_N','USB_HOST_P','HUB_UPSTREAM_N','HUB_UPSTREAM_P','CTRL_USB_N','CTRL_USB_P','CTRL_SWITCH_USB_N','CTRL_SWITCH_USB_P','AUDIO_USB_N','AUDIO_USB_P','USB_PORT3_N','USB_PORT3_P','AUDIO_XTI','AUDIO_XTO','HUB_XTAL1','HUB_XTAL2','CTRL_XIN','CTRL_XOUT','CTRL_XTAL_OUT'}
def isrf(t):n=c.trace_nets[t['pcb_trace_id']];return n in rf or n.startswith(('MICROSD_','HDMI_','PCIE_','DSI_'))
for t in c.j:
 if t['type']!='pcb_trace'or not isrf(t):continue
 for a,b in zip(t['route'],t['route'][1:]):
  if a['route_type']==b['route_type']=='wire'and a['layer']==b['layer']and a['layer']in['top','bottom']:
   L=LineString([(a['x'],a['y']),(b['x'],b['y'])]);w=max(a['width'],b['width'])/2
   c.objects.append({'id':'RF-reservation','kind':'wire','net':'GND_REFERENCE_RESERVATION','layers':{'inner1'if a['layer']=='top'else'inner2'},'g':L.buffer(w+.48)})
   c.objects.append({'id':'RF-same-layer-spacing','kind':'wire','net':'RF_SPACING_RESERVATION','layers':{a['layer']},'g':L.buffer(w+1.13)})
for o in c.objects:
 if o['kind']=='via':o['g']=o['g'].buffer(.005)
for q in c.j:
 if q['type']=='pcb_hole':
  assert q['hole_shape']=='circle'
  c.objects.append({'id':q['pcb_hole_id'],'kind':'wire','net':'NPTH_CLEARANCE_RESERVATION','layers':{'top','inner1','inner2','bottom'},'g':Point(q['x'],q['y']).buffer(q['hole_diameter']/2+.08)})
src=('R934',1);dst=('R1900',1);assert c.port_nets[src]==c.port_nets[dst]=={'AON_3V3'}
def escape(p):
 a=c.ports[p];return solve(c.objects,'AON_3V3',a,(a[0],a[1],'bottom'),['top','bottom'],1,width=.4,bounds=(a[0]-3,a[1]-3,a[0]+3,min(46.5,a[1]+3)),step=.05,goal_is_plane=True)
head=escape(src);tail=escape(dst)
flip=lambda q:{**q,'from_layer':q['to_layer'],'to_layer':q['from_layer']}if q['route_type']=='via'else q
tail=[flip(q)for q in reversed(tail)]
mid=solve(c.objects,'AON_3V3',(head[-1]['x'],head[-1]['y'],'bottom'),(tail[0]['x'],tail[0]['y'],'bottom'),['bottom','inner2','top'],4,width=.4,bounds=(-30,-44.5,30,46.5),step=.2)
route=head+mid[1:]+tail[1:]
# Octilinear cleanup: replace any same-layer span >5 mm off a 45-degree multiple by a straight+45-degree
# dogleg, accepted only if it meets the router's own clearance (half width + .12/.121/.126 mm).
from shapely.strtree import STRtree
obs=[o for o in c.objects if o['net']!='AON_3V3']
def gapfor(o,l):return .2+(.126 if o['kind']=='via'and l in['inner1','inner2']else .121 if o['kind']=='via'else .12001)
def clear_seg(a,b,l):
 g=LineString([a,b]);return all(g.distance(o['g'])>=gapfor(o,l)for o in obs if l in o['layers']and g.distance(o['g'])<1)
def offangle(u,v):
 ang=math.degrees(math.atan2(v['y']-u['y'],v['x']-u['x']))%45;return min(ang,45-ang)>4 and math.dist((u['x'],u['y']),(v['x'],v['y']))>5
changed=True
while changed:
 changed=False
 for i,(u,v)in enumerate(zip(route,route[1:])):
  if u['route_type']==v['route_type']=='wire'and u['layer']==v['layer']and offangle(u,v):
   dx,dy=v['x']-u['x'],v['y']-u['y'];d=min(abs(dx),abs(dy));sx,sy=math.copysign(1,dx),math.copysign(1,dy)
   # straight run S (along the dominant axis) then 45-degree jog D, the jog placed at fraction t of S
   S=(dx-sx*d,0.)if abs(dx)>abs(dy)else(0.,dy-sy*d);D=(sx*d,sy*d)
   for t in (0,1,.5,.25,.75,.1,.9,.4,.6,.2,.8,.3,.7):
    k1=(round(u['x']+S[0]*t,6),round(u['y']+S[1]*t,6));k2=(round(k1[0]+D[0],6),round(k1[1]+D[1],6));pts=[(u['x'],u['y']),k1,k2,(v['x'],v['y'])]
    pts=[q for j,q in enumerate(pts)if j==0 or math.dist(q,pts[j-1])>1e-6]
    if all(clear_seg(a,b,u['layer'])for a,b in zip(pts,pts[1:])):
     route[i+1:i+1]=[{'route_type':'wire','x':q[0],'y':q[1],'width':.4,'layer':u['layer']}for q in pts[1:-1]];changed=True;break
   if changed:break
vias=sum(q['route_type']=='via'for q in route)
length=sum(math.dist((u['x'],u['y']),(v['x'],v['y']))for u,v in zip(route,route[1:]))
ok=route[0]['x']==c.ports[src][0]and route[0]['y']==c.ports[src][1]and route[-1]['x']==c.ports[dst][0]and route[-1]['y']==c.ports[dst][1]
paths=[{'net':'AON_3V3','source':src,'destination':dst,'connection':'.R934 > .pin1','width_mm':.4,'route':route}]if ok else[]
out={'status':'UNAPPLIED_AON_SHORT_TRUNK_REQUIRES_NATIVE_AND_ALL_PRESERVATION_CHECKS','baseline_sha256':sha,'replaces':'aon-global-trunk 303.009754 mm top-layer perimeter route C934.1->R1903.1','paths':paths,'route_length_mm':round(length,6),'route_vias':vias,'unrouted':not paths,'RF_same_layer_added_edge_spacing_mm':1.25,'RF_adjacent_reference_margin_preservation_mm':.4,'source_regulator_or_enable_added':False,'hardware_accepted':False}
(E/'routing-plan.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps({'routes':len(paths),'length_mm':out['route_length_mm'],'vias':vias}))
