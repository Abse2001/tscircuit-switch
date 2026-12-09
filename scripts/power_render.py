"""Render the battery-system site (placement + planned routes + existing copper) to a PNG for review."""
import json,sys,hashlib
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from PIL import Image,ImageDraw
import power_place as pp
def render(out,routes=(),box=(-67.5,27,-18.5,48.3),K=34,ctx=None,labels=True):
 x0,y0,x1,y1=box;W=int((x1-x0)*K);H=int((y1-y0)*K);im=Image.new('RGB',(W,H),(255,255,255));d=ImageDraw.Draw(im,'RGBA')
 P=lambda x,y:((x-x0)*K,(y1-y)*K)
 poly=lambda g,**k:d.polygon([P(*q) for q in g.exterior.coords],**k)
 for gx in range(int(x0),int(x1)+1):
  d.line([P(gx,y0),P(gx,y1)],fill=(225,225,225) if gx%5 else (170,170,170));
  if gx%5==0:d.text(P(gx+.1,y1-.1),str(gx),fill=(90,90,90))
 for gy in range(int(y0),int(y1)+1):
  d.line([P(x0,gy),P(x1,gy)],fill=(225,225,225) if gy%5 else (170,170,170));
  if gy%5==0:d.text(P(x0+.1,gy+.4),str(gy),fill=(90,90,90))
 d.line([P(x0,48),P(x1,48)],fill=(0,0,0),width=3)
 COL={'top':(200,40,40,150),'bottom':(40,60,200,110),'inner1':(40,160,40,90),'inner2':(200,140,0,90)}
 if ctx:
  B=__import__('shapely.geometry',fromlist=['box']).box(*box)
  for o in ctx.objects:
   if not o['g'].intersects(B):continue
   for l in o['layers']:
    if o['g'].geom_type=='Polygon':poly(o['g'],fill=(120,120,120,120) if o['kind']=='pad' else COL[l])
 for n in pp.PLACE:
  poly(pp.body(n),outline=(0,130,0,255))
  for pin,g,kind in pp.pads(n):
   poly(g,fill=(90,90,90,255) if kind!='pcb_hole' else (0,0,0,255))
   if labels and pin is not None:
    c=g.centroid;net=pp.NL['parts'][n]['nets'].get(str(pin),'')
    d.text(P(c.x-.25,c.y+.2),str(pin),fill=(255,255,0,255))
  c=pp.body(n).centroid;d.text(P(c.x-.6,c.y+.25),n,fill=(0,90,0,255))
 for r in routes:
  pts=r['pts'];w=r.get('w',.2);l=r.get('layer','top')
  for a,b in zip(pts,pts[1:]):
   if len(a)>2 or len(b)>2:continue
   d.line([P(*a[:2]),P(*b[:2])],fill=COL[l],width=max(1,int(w*K)))
  for v in r.get('vias',[]):
   p=P(*v);d.ellipse([p[0]-.225*K,p[1]-.225*K,p[0]+.225*K,p[1]+.225*K],fill=(0,0,0,255))
 im.save(out)
