"""Battery-system placement in the free strip south-west of the module (x -96..-22.5, y -47.3..-31.7, top side).
West to east: charger U300 (power pads east) | its inductor L300 | boost inductor L301 | boost U301, output capacitors,
load switches U302/U305 | reverse-polarity FET Q300, gauge U304 | battery connector J98 (opening to the south edge, beside
the board's cable notch) | always-on LDO U303."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
import power_place as pp
CY=-39.3            # axis of the two inductors and both converters
CX=-91.5            # charger U300 (rotated 270: PMID/SW1/GND/SW2/SYS face east, VBUS north, BAT south, logic west)
LX0=-76.5           # L300 centre (pin 1 west = SW1)
LX1=-58.5           # L301 centre (pin 1 west = BAT_SYS, pin 2 east = BOOST_SW)
UX1=-48.75          # U301 centre (rotated 90: SW west, VOUT/PGND east)
P=pp.PLACE
CAPX=[-46.1,-44.2,-42.3,-40.4]
P.update({
 'U300':(CX,CY,270),'L300':(LX0,CY-.05,0),
 # north of the chip: VBUS capacitor on the pin column, REGN capacitor, BTST1 capacitor
 'C300':(-91.5,-33.15,180),'C302':(-94.85,-33.15,180),'C309':(-93.05,-35.75,180),'C307':(-95.6,-35.3,90),
 # PMID capacitors in the north channel over L300
 'C303':(-87.25,-33.15,0),'C304':(-83.3,-33.15,0),'C305':(-79.35,-33.15,0),'C306':(-76.0,-33.15,0),
 # south of the chip: SYS and BAT capacitors, SDRV, PROG, BTST2, BATP
 'C310':(-87.95,-44.6,270),'C311':(-86.0,-44.6,270),'C314':(-91.5,-46.2,180),'C316':(-89.69,-42.75,270),
 'R301':(-91.3,-43.2,270),'C308':(-92.4,-44.7,180),'R300':(-93.1,-43.1,270),
 # west column: REGN dividers (ILIM, TS), NTC, charge LED
 'R306':(-52.5,-45.6,0),'D300':(-47.9,-46.85,0),
 'R304':(-95.4,-38.0,270),'R305':(-95.4,-39.95,270),'TH300':(-95.4,-41.9,90),
 'R302':(-95.4,-44.1,270),'R303':(-95.4,-46.05,270),
 # boost
 'L301':(LX1,CY-.05,0),'U301':(UX1,CY,90),
 'C312':(-67.5,-37.6,270),'C313':(-67.5,-41.6,270),'C320':(-67.5,-33.6,0),'C321':(-49.45,-35.75,0),'C322':(-50.2,-42.75,0),'C323':(-51.0,-36.9,90),
 **{f'C{324+i}':(CAPX[i],CY,270)for i in range(4)},**{f'C{328+i}':(CAPX[i],CY+3.95,90)for i in range(4)},
 'R320':(-47.85,-42.9,0),'R321':(-47.85,-44.0,0),'R322':(-47.85,-45.1,0),'R323':(-50.4,-44.6,0),'C334':(-50.4,-45.7,0),'C335':(-50.4,-46.8,0),
 'U302':(-37.6,-36.9,0),'U305':(-37.6,-39.45,0),'C337':(-37.5,-34.5,0),'C341':(-39.2,-42.25,0),
 'C336':(-42.5,-42.4,0),'C340':(-42.5,-43.5,0),'R324':(-44.5,-42.4,0),
 # battery
 'J98':(-27.1,-40.0,0),'Q300':(-33.25,-34.3,0),'SP301':(-29.2,-32.9,0),'SP302':(-24.4,-32.9,0),
 'C315':(-33.6,-37.5,0),
 'U303':(-33.6,-40.5,0),'C338':(-32.9,-43.0,0),'C339':(-36.5,-44.0,0),
 # fuel gauge beside the charger's I2C pins, south of L300 (its cell pin senses the pack trunk right below it)
 'U304':(-82.6,-46.05,90),'C317':(-79.9,-46.3,0)})
if __name__=='__main__':
 import hashlib,json
 from local_routing_context import Context
 from power_render import render
 from shapely.geometry import box
 p=pp.R/'dist/carrier-display/circuit.json';c=Context(p,hashlib.sha256(p.read_bytes()).hexdigest())
 miss=set(pp.NL['parts'])-set(P);print('unplaced',sorted(miss))
 names=[n for n in P if n in pp.NL['parts']]
 for i,a in enumerate(names):
  ga=pp.body(a)
  if ga.bounds[3]>-31.5 or ga.bounds[1]<-47.95 or ga.bounds[0]<-96.6:print('outside',a,[round(q,2)for q in ga.bounds])
  for b in names[i+1:]:
   if ga.intersects(pp.body(b)) and ga.intersection(pp.body(b)).area>.01:print('overlap',a,b,round(ga.intersection(pp.body(b)).area,2))
 out=sys.argv[1] if len(sys.argv)>1 else '/tmp/power.png'
 render(out,box=(-97.5,-48.3,-21,-27.5),K=26,ctx=c)
 render(out.replace('.png','-w.png'),box=(-97.5,-48.3,-72,-31),K=60,ctx=c)
 render(out.replace('.png','-m.png'),box=(-72,-48.3,-39,-31),K=50,ctx=c)
 (pp.E/'placement.json').write_text(json.dumps({'placement':{n:{'x':P[n][0],'y':P[n][1],'rot':P[n][2]}for n in names}},indent=1)+'\n')
