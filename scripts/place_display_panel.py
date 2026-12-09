"""Greedy top-side placement of the carrier DSI panel parts (display_panel_netlist) on carrier-hdmi: J120 at its fixed
spot on the south edge, then each part at the nearest legal spot (0.25 mm grid, 4 rotations) to its anchor without
touching existing top copper, vias, holes, top courtyards or the parts already placed. Single-sided assembly: every
part is on the top layer. Writes evidence/display/dsi-panel/placement.json and netlist.json (read by the study)."""
import json,hashlib,math,sys
from pathlib import Path
from shapely.geometry import box,Point,Polygon
from shapely.ops import unary_union
from shapely.strtree import STRtree
sys.path.insert(0,str(Path(__file__).parent))
from local_routing_context import Context
import display_panel_netlist as N
R=Path(__file__).resolve().parents[1];B=R/'dist/carrier-hdmi/circuit.json';sha=hashlib.sha256(B.read_bytes()).hexdigest();c=Context(B,sha)
# copper the new parts replace or that leaves the board in the same build: the old 50-pin J120 (bottom) and its ties,
# C602's bottom pads and its supply stub (C602 moves to the top side, see studies/carrier-display.tsx)
# ... and CTRL_BTN_HOME_N's top-layer run along y -36.5 (re-laid on an inner layer by the planner)
GONE=('completed_ctrl_3v3_1','saved_phase_null_6_1','saved_phase_null_6_2','saved_phase_null_68_0','saved_phase_null_4_2')
obs=[o['g'] for o in c.objects if('top' in o['layers'] or o['kind']=='via')and not str(o['id']).startswith(GONE)]
cy=[]   # existing top courtyards (bodies)
for q in c.j:
 if q['type']=='pcb_courtyard_outline'and q['layer']=='top':cy.append(Polygon([(v['x'],v['y'])for v in q['outline']]).buffer(0))
 if q['type']=='pcb_courtyard_rect'and q['layer']=='top':cy.append(box(q['center']['x']-q['width']/2,q['center']['y']-q['height']/2,q['center']['x']+q['width']/2,q['center']['y']+q['height']/2))
for q in c.j:
 if q['type']=='pcb_hole':obs.append(Point(q['x'],q['y']).buffer(q['hole_diameter']/2+.3))
# C602's new top-side spot (pads and its two plane vias) stays free
C602=(5.0,-22.83)
# routing room kept free of parts: the DSI approach north of J120's lane pins (11-25), and the band along J120's
# pad row where the panel rails and the backlight leave the west-end pins
# DSI1_D3's column from its bottom -> top change at y -30 down to J120's west pads: east of L231's courtyard (1.5 mm clear of
# its LCD_BL_SW pad), west of the other lanes' vias
# J120's west pins' approach (LED_A/K, VGH, VGL, 3V3, AVDD drops and vias)
RES=[box(28.0,-43.0,38.0,-36.8),box(24.6,-41.3,29.8,-38.4),box(31.5,-36.8,33.4,-29.3),box(23.5,-43.2,40.5,-42.6),box(C602[0]-1.4,C602[1]-.8,C602[0]+1.6,C602[1]+.8)]
def world(part,x,y,rot):
 out={}
 a=math.radians(rot)
 for pin,lx,ly,w,h in N.pads(part):
  rx,ry=lx*math.cos(a)-ly*math.sin(a),lx*math.sin(a)+ly*math.cos(a)
  if rot%180:w,h=h,w
  out[pin]=(x+rx,y+ry,w,h)   # top side: counter-clockwise rotation, no mirror
 return out
def court(part,x,y,rot):
 a=math.radians(rot);return Polygon([(x+lx*math.cos(a)-ly*math.sin(a),y+lx*math.sin(a)+ly*math.cos(a))for lx,ly in N.courtyard(part)]).buffer(0)
def shapes(p):return [box(x-w/2,y-h/2,x+w/2,y+h/2) for x,y,w,h in p.values()]
placed={};outl=[];pinpos={k:v[:2] for k,v in c.ports.items()}
tree=STRtree(obs)
def legal(p,cg,res=True):
 ss=shapes(p);o=unary_union(ss);hull=cg.buffer(.05)
 if any(s.buffer(.17).intersects(g) for s in ss for g in tree.geometries.take(tree.query(s.buffer(.17)))):return False
 if any(hull.intersects(q) for q in outl+cy+(RES if res else[])):return False
 b=hull.bounds;return b[1]>-47.7 and b[0]>-117.7 and b[2]<117.7
FIRST=['J120','U231','L230','D230','C2310','C2312','C2313','U232','C2309','U233','L231','D232','C2329','C2330']   # power loops first
for name in FIRST+[k for k in N.P if k not in FIRST]:
 part,nets,anc=N.P[name]
 tx,ty=(anc[1],anc[2]) if anc[0] in('xy','fix') else pinpos[anc]
 best=None
 if anc[0]=='fix':   # placed as given: a spot checked by hand (a round test pad the box test here is too coarse for)
  p=world(part,tx,ty,anc[3]);best=(0,tx,ty,anc[3],p,court(part,tx,ty,anc[3]))
 for r in range(0,80 if best is None else 0):
  rad=r*.25;n=max(1,int(2*math.pi*rad/.25))
  for i in range(n):
   x=round(tx+rad*math.cos(2*math.pi*i/n),2);y=round(ty+rad*math.sin(2*math.pi*i/n),2)
   for rot in ((0,) if name=='J120' else (anc[3],) if len(anc)>3 else (0,90,180,270)):   # J120: pads north, cable from the south edge; fixed rotations from the netlist
    p=world(part,x,y,rot);cg=court(part,x,y,rot)
    if legal(p,cg,name!='J120'):
     cost=rad if anc[0]=='xy' else min(math.dist(pinpos[anc],q[:2]) for q in p.values())
     if best is None or cost<best[0]:best=(cost,x,y,rot,p,cg)
  if best and (name=='J120' or len(anc)>3 or rad>best[0]+1.5):break
 assert best,name
 _,x,y,rot,p,cg=best;placed[name]={'part':N.LIB[part][3],'key':part,'x':x,'y':y,'rot':rot,'pads':{str(k):[round(v[0],4),round(v[1],4)]for k,v in p.items()}}
 outl.append(cg.buffer(.05))
 for k,v in p.items():pinpos[(name,k)]=v[:2]
 print(name,part,x,y,rot,round(best[0],2),flush=True)
out=Path(R/'evidence/display/dsi-panel');out.mkdir(parents=True,exist_ok=True)
(out/'placement.json').write_text(json.dumps({'baseline_sha256':sha,'side':'top','c602':{'x':C602[0],'y':C602[1],'rot':0},'placement':placed},indent=1)+'\n')
(out/'netlist.json').write_text(json.dumps({'parts':{k:{'key':v[0],'jlcpcb':N.LIB[v[0]][3],'basic':N.LIB[v[0]][4],'nets':{str(p):n for p,n in v[1].items()}}for k,v in N.P.items()},'joins':N.JOINS,'remap':{k:{str(a):b for a,b in v.items()}for k,v in N.REMAP.items()}},indent=1)+'\n')
