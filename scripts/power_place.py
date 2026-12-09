"""Battery-system placement (top side, the free strip north of the module): part -> (x, y, ccw rotation)."""
import json,math
from pathlib import Path
from shapely.geometry import Polygon,box,Point
from shapely.affinity import rotate,translate
R=Path(__file__).resolve().parents[1];E=R/'evidence/power/battery-system'
FP=json.loads((E/'footprints.json').read_text());NL=json.loads((E/'netlist.json').read_text())
NL['parts']={**NL['parts'],**NL.get('swap',{})}   # swapped parts (J98) are placed and routed like new ones
PLACE={}
def rot(x,y,a):
 a=math.radians(a);return (x*math.cos(a)-y*math.sin(a),x*math.sin(a)+y*math.cos(a))
def pads(name):
 """[(pin, shapely polygon in board coordinates, kind)] of a placed part"""
 key=NL['parts'][name]['key'];x0,y0,a=PLACE[name];out=[]
 for p in FP[key]['pads']:
  if p['shape']=='polygon':g=Polygon(p['points'])
  elif p['shape']=='circle':g=Point(p['x'],p['y']).buffer(p['w']/2,quad_segs=32)
  else:g=box(p['x']-p['w']/2,p['y']-p['h']/2,p['x']+p['w']/2,p['y']+p['h']/2)
  out.append((p['pin'],translate(rotate(g,a,origin=(0,0)),x0,y0),p.get('type','pcb_smtpad')))
 return out
def body(name):
 key=NL['parts'][name]['key'];x0,y0,a=PLACE[name];cy=FP[key]['courtyard']
 if cy and len(cy[0])>2:g=Polygon(cy[0])
 elif cy:g=box(cy[0][0][0],cy[0][0][1],cy[0][1][0],cy[0][1][1])
 else:w,h=FP[key]['size'];g=box(-w/2,-h/2,w/2,h/2)
 return translate(rotate(g,a,origin=(0,0)),x0,y0)
def pin(name,n):
 for p,g,_ in pads(name):
  if p==n:c=g.centroid;return (round(c.x,4),round(c.y,4))
 raise KeyError((name,n))
