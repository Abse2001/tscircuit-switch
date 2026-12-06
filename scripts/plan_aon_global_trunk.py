"""Bounded additive AON trunk; no regulator, source, enable or pin-net changes."""
from pathlib import Path
import json,hashlib
from local_routing_context import Context
from local_copper_router import solve
from shapely.geometry import LineString,Point
R=Path(__file__).resolve().parents[1];D=R/'dist/usb-length-tuning';E=R/'evidence/power/aon-global-trunk';raw=(D/'circuit.json').read_bytes();sha=hashlib.sha256(raw).hexdigest();assert sha=='4e3fa9959d523a8a80e58b17eaeee4364f7614ff13c2fc5da7d3b0da0a94067b';c=Context(D/'circuit.json',sha)
# Preserve every RF strip, including the most recent module/hub tuning sections.
rf={'USB_HOST_N','USB_HOST_P','HUB_UPSTREAM_N','HUB_UPSTREAM_P','CTRL_USB_N','CTRL_USB_P','CTRL_SWITCH_USB_N','CTRL_SWITCH_USB_P','AUDIO_USB_N','AUDIO_USB_P','USB_PORT3_N','USB_PORT3_P','AUDIO_XTI','AUDIO_XTO','HUB_XTAL1','HUB_XTAL2','CTRL_XIN','CTRL_XOUT','CTRL_XTAL_OUT'}
for t in c.j:
 if t['type']!='pcb_trace'or not(c.trace_nets[t['pcb_trace_id']]in rf or c.trace_nets[t['pcb_trace_id']].startswith(('MICROSD_','HDMI_','PCIE_','DSI_'))):continue
 for a,b in zip(t['route'],t['route'][1:]):
  if a['route_type']==b['route_type']=='wire'and a['layer']==b['layer']and a['layer']in ['top','bottom']:
   c.objects.append({'id':'RF-reservation','kind':'wire','net':'GND_REFERENCE_RESERVATION','layers':{'inner1'if a['layer']=='top'else'inner2'},'g':LineString([(a['x'],a['y']),(b['x'],b['y'])]).buffer(max(a['width'],b['width'])/2+.48)})
# Enlarge foreign via annuli .005mm so the outer .121 search gap meets the
# independent .125mm annulus-gap equivalent of .2mm drill-to-wire.
for o in c.objects:
 if o['kind']=='via':o['g']=o['g'].buffer(.005)
for q in c.j:
 if q['type']=='pcb_hole':
  assert q['hole_shape']=='circle'
  c.objects.append({'id':q['pcb_hole_id'],'kind':'wire','net':'NPTH_CLEARANCE_RESERVATION','layers':{'top','inner1','inner2','bottom'},'g':Point(q['x'],q['y']).buffer(q['hole_diameter']/2+.08)})
from shapely.strtree import STRtree
from shapely.geometry import Polygon
board=next(q for q in c.j if q['type']=='pcb_board');outline=Polygon([(q['x'],q['y'])for q in board['outline']])
# Also keep the new DC trunk well away from existing RF on the same layer.
for t in c.j:
 if t['type']!='pcb_trace'or not(c.trace_nets[t['pcb_trace_id']]in rf or c.trace_nets[t['pcb_trace_id']].startswith(('MICROSD_','HDMI_','PCIE_','DSI_'))):continue
 for a,b in zip(t['route'],t['route'][1:]):
  if a['route_type']==b['route_type']=='wire'and a['layer']==b['layer']and a['layer']in ['top','bottom']:
   c.objects.append({'id':'RF-same-layer-spacing','kind':'wire','net':'RF_SPACING_RESERVATION','layers':{a['layer']},'g':LineString([(a['x'],a['y']),(b['x'],b['y'])]).buffer(max(a['width'],b['width'])/2+1.13)})
def wire(q):return {'route_type':'wire','x':q[0],'y':q[1],'layer':q[2],'width':.4}
def clear(a,b):
 if a[2]!=b[2]:return False
 line=LineString([a[:2],b[:2]]);shape=line.buffer(.2)
 if not outline.buffer(-.2).covers(shape):return False
 return all(shape.distance(o['g'])>=(.125 if o['kind']=='via'else .12)for o in c.objects if o['net']!='AON_3V3'and a[2]in o['layers'])
src=('C934',1);dst=('R1903',1);assert c.port_nets[src]==c.port_nets[dst]=={'AON_3V3'}
waypoints=[c.ports[src],(-112,-43,'top'),(-112,46,'top'),(-80,46,'top'),(-40,46,'top'),(-2,46,'top'),c.ports[dst]];route=[];attempts=[]
for i,(a,b)in enumerate(zip(waypoints,waypoints[1:])):
 leg=None
 if clear(a,b):leg=[wire(a),wire(b)];print('DIRECT',i,flush=True)
 else:
  for layers,count in [(['top'],0),(['top','bottom'],2),(['top','inner1','inner2','bottom'],2)]:
   bounds=(min(a[0],b[0])-4,max(-44.5,min(a[1],b[1])-5),max(a[0],b[0])+4,min(46.5,max(a[1],b[1])+5))
   try:leg=solve(c.objects,'AON_3V3',a,b,layers,count,width=.4,bounds=bounds,step=.1);break
   except RuntimeError as e:attempts.append({'leg':i,'layers':layers,'reason':str(e)});print('REJECT',attempts[-1],flush=True)
 if leg is None:break
 route+=leg if not route else leg[1:]
paths=[{'net':'AON_3V3','source':src,'destination':dst,'connection':'.C934 > .pin1','width_mm':.4,'route':route}]if len(route)>1 and route[-1]['x']==waypoints[-1][0]and route[-1]['y']==waypoints[-1][1]else[]
out={'status':'UNAPPLIED_AON_TRUNK_REQUIRES_NATIVE_AND_ALL_PRESERVATION_CHECKS','baseline_sha256':sha,'paths':paths,'attempts':attempts,'waypoints':waypoints,'unrouted':not bool(paths),'RF_same_layer_added_edge_spacing_mm':1.25,'RF_adjacent_reference_margin_preservation_mm':.4,'source_regulator_or_enable_added':False,'hardware_accepted':False};(E/'routing-plan.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps({'routes':len(paths),'attempts':attempts},indent=2))
