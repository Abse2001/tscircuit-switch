"""Greedy bottom-side placement of the display bridge / LCD bias parts on the carrier-hdmi board: each part goes to the
nearest legal spot (0.25 mm grid, 4 rotations) to its anchor without touching existing bottom copper, vias, holes or the
other new parts. Writes evidence/display/bridge-bias/placement.json (centre, rotation, predicted pad centres)."""
import json,hashlib,math,sys
from pathlib import Path
from shapely.geometry import box,Point
from shapely.ops import unary_union
from shapely.strtree import STRtree
sys.path.insert(0,str(Path(__file__).parent))
from local_routing_context import Context
import display_bridge_netlist as N
R=Path(__file__).resolve().parents[1];B=R/'dist/carrier-hdmi/circuit.json';sha=hashlib.sha256(B.read_bytes()).hexdigest();c=Context(B,sha)
from shapely.geometry import Polygon
obs=[o['g'] for o in c.objects if 'bottom' in o['layers'] or o['kind']=='via']
cy=[]   # existing bottom courtyards
for q in c.j:
 if q['type']=='pcb_courtyard_outline'and q['layer']=='bottom':cy.append(Polygon([(v['x'],v['y'])for v in q['outline']]).buffer(0))
 if q['type']=='pcb_courtyard_rect'and q['layer']=='bottom':cy.append(box(q['center']['x']-q['width']/2,q['center']['y']-q['height']/2,q['center']['x']+q['width']/2,q['center']['y']+q['height']/2))
for q in c.j:
 if q['type']=='pcb_hole':obs.append(Point(q['x'],q['y']).buffer(q['hole_diameter']/2+.3))
# routing room stays free of parts: the RGB bundle from J120 west of U230, the band north of U230 that its B lines
# follow to the north face, the band south of it that the R lines and DCLK follow to the south face (and the sync vias
# between them), and the band east of it for the DSI stub vias
# ... and the corridor north of its I2C and enable pins (9-11), which leave the north face straight up to their
# pull-ups north of U230
RES=[box(-6,-28.6,24.0,-17.2),box(22.0,-19.5,27.9,-17.2),box(23.5,-28.8,30.2,-25.95),box(30.25,-23.4,31.7,-20.2),box(27.9,-19.55,29.0,-16.9),box(29.0,-19.6,29.75,-18.75)]
def world(part,x,y,rot):
 out={}
 for pin,lx,ly,w,h in N.pads(part):
  a=math.radians(-rot);rx,ry=lx*math.cos(a)-ly*math.sin(a),lx*math.sin(a)+ly*math.cos(a)
  if rot%180:w,h=h,w
  out[pin]=(x-rx,y+ry,w,h)   # bottom side: mirrored in x
 return out
def court(part,x,y,rot):
 a=math.radians(-rot);return Polygon([(x-(lx*math.cos(a)-ly*math.sin(a)),y+(lx*math.sin(a)+ly*math.cos(a)))for lx,ly in N.courtyard(part)]).buffer(0)
def shapes(p):return [box(x-w/2,y-h/2,x+w/2,y+h/2) for x,y,w,h in p.values()]
placed={};outl=[];pinpos={}
for k,v in c.ports.items():pinpos[k]=v[:2]
tree=STRtree(obs)
def legal(p,cg,res=True):
 ss=shapes(p);o=unary_union(ss);hull=cg.buffer(.05)
 if any(s.buffer(.17).intersects(g) for s in ss for g in tree.geometries.take(tree.query(s.buffer(.17)))):return False
 if any(hull.intersects(q) for q in outl+cy+(RES if res else[])):return False
 b=o.bounds;return b[1]>-47.3
FIRST=['U230','U231','L230','D230','C2312','C2313','C2310','C2311','C2315','U232','C2301','C2302','C2303','C2305','C2304']   # power loops first
for name in FIRST+[k for k in N.P if k not in FIRST]:
 part,nets,anc=N.P[name]
 tx,ty=(anc[1],anc[2]) if anc[0]=='xy' else pinpos[anc]
 best=None
 for r in range(0,64):
  rad=r*.25;n=max(1,int(2*math.pi*rad/.25))
  for i in range(n):
   x=round(tx+rad*math.cos(2*math.pi*i/n)*1,2);y=round(ty+rad*math.sin(2*math.pi*i/n),2)
   for rot in ((90,) if name=='U230' else (0,90,180,270)):   # U230: RGB west face (11 lines) toward J120, DSI face east
    p=world(part,x,y,rot);cg=court(part,x,y,rot)
    if legal(p,cg,name!='U230'):   # the reserved bands are U230's own surroundings
     cost=rad if anc[0]=='xy' else min(math.dist(pinpos[anc],q[:2]) for q in p.values())
     if best is None or cost<best[0]:best=(cost,x,y,rot,p,cg)
  if best and rad>best[0]+1.5:break
 assert best,name
 _,x,y,rot,p,cg=best;placed[name]={'part':part,'x':x,'y':y,'rot':rot,'pads':{str(k):[round(v[0],4),round(v[1],4)]for k,v in p.items()}}
 outl.append(cg.buffer(.05))
 for k,v in p.items():pinpos[(name,k)]=v[:2]
 print(name,part,x,y,rot,round(best[0],2),flush=True)
out=Path(R/'evidence/display/bridge-bias');out.mkdir(parents=True,exist_ok=True)
(out/'placement.json').write_text(json.dumps({'baseline_sha256':sha,'side':'bottom','placement':placed},indent=1)+'\n')
