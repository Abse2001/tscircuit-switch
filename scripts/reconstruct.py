#!/usr/bin/env python3
"""Reconstruct a placed circuit from immutable JSON and machine-readable SVG.
No routing, implied mechanical qualification, or silent guessed pin assignments.
"""
from pathlib import Path
from copy import deepcopy
from collections import defaultdict,Counter
import json,math,re,hashlib
import xml.etree.ElementTree as ET
ROOT=Path(__file__).resolve().parents[1]
def read(n):return json.loads((ROOT/'evidence'/n).read_text())
base=read('baseline-183.circuit.json');sch=read('schematic-406.circuit.json')
svg=ET.parse(ROOT/'evidence/v31-layout.svg').getroot()
num=r'-?(?:\d+\.?\d*|\.\d+)(?:[eE][+-]?\d+)?'
def numbers(s):return list(map(float,re.findall(num,s)))
board=next(x for x in base if x['type']=='pcb_board')
boardpath=next(e for e in svg.iter() if e.get('data-type')=='pcb_board')
p=numbers(boardpath.get('d')); outline=board['outline']
sx=(p[4]-p[0])/(outline[2]['x']-outline[0]['x'])
sy=(p[3]-p[1])/(outline[1]['y']-outline[0]['y'])
tx=p[0]-sx*outline[0]['x'];ty=p[1]-sy*outline[0]['y']
assert abs(sx+sy)<1e-10
for i,o in enumerate(outline):
 assert abs((p[i*2]-tx)/sx-o['x'])<1e-8
 assert abs((p[i*2+1]-ty)/sy-o['y'])<1e-8

def geo(e):
 a=e.attrib; tag=e.tag.split('}')[-1]
 if tag=='polygon':
  n=numbers(a['points']); pts=[{'x':(n[i]-tx)/sx,'y':(n[i+1]-ty)/sy} for i in range(0,len(n),2)]
  return {'shape':'polygon','points':pts}
 assert tag=='rect',tag
 w=float(a['width'])/sx;h=float(a['height'])/sx
 x=float(a['x'])+float(a['width'])/2;y=float(a['y'])+float(a['height'])/2
 transform=a.get('transform',''); angle=0
 if transform:
  m=re.fullmatch(r'translate\(([^)]+)\) rotate\(([^)]+)\)',transform);assert m,transform
  tr=numbers(m[1]);angle=-float(m[2]);theta=math.radians(-angle)
  x,y=x*math.cos(theta)-y*math.sin(theta)+tr[0],x*math.sin(theta)+y*math.cos(theta)+tr[1]
 x=(x-tx)/sx;y=(y-ty)/sy
 if round(angle)%180==90:w,h=h,w
 elif round(angle)%180!=0:raise ValueError('Nonorthogonal SVG pad requires explicit conversion')
 r={'shape':'rect','x':round(x,10),'y':round(y,10),'width':round(w,10),'height':round(h,10)}
 if 'rx' in a:r['corner_radius']=float(a['rx'])/sx
 return r

def center(g):
 if 'points' not in g:return g['x'],g['y']
 return ((min(p['x'] for p in g['points'])+max(p['x'] for p in g['points']))/2,(min(p['y'] for p in g['points'])+max(p['y'] for p in g['points']))/2)
def idx(rows,typ):return {r[typ+'_id']:r for r in rows if r['type']==typ}
def netmap(rows):
 nets=idx(rows,'source_net'); out=defaultdict(set)
 for t in rows:
  if t['type']=='source_trace':
   for pid in t.get('connected_source_port_ids',[]):
    out[pid].update(nets[n]['name'] for n in t.get('connected_source_net_ids',[]))
 return out
bn=netmap(base);sn=netmap(sch)
bsc=idx(base,'source_component');bpc=idx(base,'pcb_component');bsp=idx(base,'source_port');bpp=idx(base,'pcb_port')
sc_byname={c['name']:c for c in sch if c['type']=='source_component'}
base_names={c['name'] for c in bsc.values()}
svgpads=defaultdict(list)
for e in svg.iter():
 if e.get('data-type')=='pcb_smtpad':
  name=e.get('data-pad-name');ref,label=name.split('.',1)
  svgpads[ref].append({'label':label,'net':e.get('data-pad-net-name'),**geo(e)})
newrefs=sorted(set(svgpads)-base_names);assert len(newrefs)==73
# Exact physical pin sequences cross-checked against published component reports.
sequences={
 'U110':[5,4,3,2,1],'U112':[5,4,3,2,1],'U113':list(range(1,11)),
 'U61':[1,2,3,4,8,7,6,5],'U63':list(range(1,15)),
 'U64':list(range(1,11)),'U65':list(range(1,11)),
 'U66':list(range(1,8)),'U67':[1,2,3,4,8,7,6,5],'U68':[1,2,3,4,8,7,6,5],
 'U69':list(range(1,7)),'U97':list(range(1,49)),'Y60':[1,2,3,4]}
chip_codes={'U110':'C24593','U112':'C7835','U113':'C129313','U61':'C2922792','U63':'C481766','U64':'C527464','U65':'C527464','U66':'C2861750','U67':'C2677364','U68':'C2677364','U69':'C9382','U97':'C465977','Y60':'C20625731'}
# These values are recovered historical selections, not fresh stock claims.
passive_codes={('C',1e-7):'C1525',('C',1e-6):'C15849',('C',2.2e-6):'C23630',('C',1e-8):'C15195',('C',15e-12):'C1548',('C',1e-5):'C15850',('R',1000):'C11702',('R',4700):'C25900',('R',10000):'C25744',('R',47000):'C25792',('R',100000):'C25741',('R',75000):'C25779',('R',1000000):'C26083',('R',49900):'C25819',('R',43000):'C25790',('R',150000):'C25752',('R',20000):'C25765',('R',51000):'C25794'}
# Prefer exact archived sourcing records for passives, avoiding guessed codes.
for f in [ROOT/'evidence/power-mcu-placement.json']:
 for rec in json.loads(f.read_text()):chip_codes[rec['ref']]=rec['jlc']
result=deepcopy(base)
# Remove old diagnostics: they are not results of a fresh validation of this reconstruction.
result=[r for r in result if not r['type'].endswith(('_warning','_error'))]
sub=board['subcircuit_id'];group=sub.removeprefix('subcircuit_')
# Apply the only recorded old copper move, R602, using the exact SVG geometry.
r602sc=next(c for c in bsc.values() if c['name']=='R602');r602pc=next(c for c in bpc.values() if c['source_component_id']==r602sc['source_component_id'])
old=r602pc.get('footprint_origin',r602pc['center']);ang=math.radians(270-r602pc.get('rotation',0))
def move(pt):
 x,y=pt['x']-old['x'],pt['y']-old['y'];return {'x':-2.8+x*math.cos(ang)-y*math.sin(ang),'y':-23.2+x*math.sin(ang)+y*math.cos(ang)}
for r in result:
 if r.get('pcb_component_id')!=r602pc['pcb_component_id']:continue
 if 'x' in r and 'y' in r:r.update(move(r))
 for k in ['center','footprint_origin']:
  if k in r:r[k]=move(r[k])
 for k in ['points','route','outline']:
  if isinstance(r.get(k),list):r[k]=[dict(v,**move(v)) for v in r[k]]
 for k in ['rotation','ccw_rotation']:
  if k in r and isinstance(r[k],(int,float)):r[k]=(r[k]+math.degrees(ang))%360
 if r['type']=='pcb_smtpad':
  sp=bsp[bpp[r['pcb_port_id']]['source_port_id']];g=next(g for g in svgpads['R602'] if g['label']==sp['name'])
  for key in ['shape','x','y','width','height','corner_radius']:
   if key in g:r[key]=g[key]
# Verify all earlier pad locations and nets against independent latest SVG data.
old_checks=[]
for r in result:
 if r['type']!='pcb_smtpad':continue
 ref=bsc[bpc[r['pcb_component_id']]['source_component_id']]['name'];sp=bsp[bpp[r['pcb_port_id']]['source_port_id']]
 expected=bn[sp['source_port_id']]; candidates=[g for g in svgpads[ref] if g['label']==sp['name'] or g['label'] in sp.get('port_hints',[])]
 if not candidates:candidates=svgpads[ref]
 xy=center(r);g=min(candidates,key=lambda g:math.dist(center(g),xy));err=math.dist(center(g),xy)
 assert err<1e-7,(ref,sp['name'],'coordinate difference',err)
 assert ({g['net']} if g['net'] else set())==expected,(ref,sp['name'],expected,g['net'])
 old_checks.append(err)
newnets={r['name']:r for r in result if r['type']=='source_net'}
placements=[];pin_checks=[]
for ref in newrefs:
 if ref in ['C646','C647']:
  source={'type':'source_component','ftype':'simple_capacitor','name':ref,'capacitance':1e-7,'display_capacitance':'100nF','are_pins_interchangeable':True}
  sourceports=[{'type':'source_port','name':'pin'+str(i),'pin_number':i,'port_hints':['pin'+str(i),str(i)]} for i in (1,2)]
 else:
  source=deepcopy(sc_byname[ref]);sourceports=[deepcopy(p) for p in sch if p['type']=='source_port' and p['source_component_id']==source['source_component_id']]
 scid='recovered_source_component_'+ref;pcid='recovered_pcb_component_'+ref
 remap={p.get('source_port_id',''):f'recovered_source_port_{ref}_{p["pin_number"]}' for p in sourceports}
 source.update(source_component_id=scid,source_group_id=group)
 if 'internally_connected_source_port_ids' in source:source['internally_connected_source_port_ids']=[[remap[v] for v in row] for row in source['internally_connected_source_port_ids']]
 if ref=='U61':source['manufacturer_part_number']='GD25Q16ESIGR'
 if ref=='Y60':source['manufacturer_part_number']='ABM8-272-T3'
 code=chip_codes.get(ref)
 if not code:code=passive_codes.get((ref[0],source.get('capacitance',source.get('resistance'))))
 assert code,('Unresolved supplier code',ref,source)
 source['supplier_part_numbers']={'jlcpcb':[code]};result.append(source)
 padseq=sequences.get(ref)
 if padseq is None:padseq=[int(g['label'].removeprefix('pin')) for g in svgpads[ref]]
 assert len(padseq)==len(svgpads[ref])==len(sourceports),(ref,'pin count mismatch')
 bypin={p['pin_number']:p for p in sourceports}
 assert set(padseq)==set(bypin),(ref,'pin coverage')
 for pin,g in zip(padseq,svgpads[ref]):
  sp=bypin[pin];expected=sn[sp.get('source_port_id','')] if ref not in ['C646','C647'] else ({'HAPTIC_3V3'} if pin==1 else {'GND'})
  actual={g['net']} if g['net'] else set()
  assert actual==expected,('Net disagreement',ref,pin,g['label'],actual,expected)
  sp.update(source_port_id=f'recovered_source_port_{ref}_{pin}',source_component_id=scid,subcircuit_id=sub)
  sp.pop('subcircuit_connectivity_map_key',None)
  result.append(sp);ppid=f'recovered_pcb_port_{ref}_{pin}';x,y=center(g)
  result.append(dict(type='pcb_port',pcb_port_id=ppid,pcb_component_id=pcid,layers=['top'],subcircuit_id=sub,x=x,y=y,source_port_id=sp['source_port_id']))
  pad={k:v for k,v in g.items() if k not in ['label','net']};pad.update(type='pcb_smtpad',pcb_smtpad_id=f'recovered_pcb_smtpad_{ref}_{pin}',pcb_component_id=pcid,pcb_port_id=ppid,layer='top',port_hints=[f'pin{pin}'],is_covered_with_solder_mask=False,subcircuit_id=sub);result.append(pad)
  if g['net']:
   n=g['net']
   if n not in newnets:
    nr=dict(type='source_net',source_net_id='recovered_source_net_'+n,name=n,member_source_group_ids=[],subcircuit_id=sub,is_ground=n=='GND');newnets[n]=nr;result.append(nr)
   result.append(dict(type='source_trace',source_trace_id=f'recovered_source_trace_{ref}_{pin}',connected_source_port_ids=[sp['source_port_id']],connected_source_net_ids=[newnets[n]['source_net_id']],subcircuit_id=sub))
  pin_checks.append({'ref':ref,'pin':pin,'svg_label':g['label'],'schematic_label':sp['name'],'net':g['net'],'x':x,'y':y})
 pts=[]
 for g in svgpads[ref]:
  if g['shape']=='polygon':pts.extend((p['x'],p['y']) for p in g['points'])
  else:pts.extend([(g['x']-g['width']/2,g['y']-g['height']/2),(g['x']+g['width']/2,g['y']+g['height']/2)])
 left,right=min(x for x,y in pts),max(x for x,y in pts);bottom,top=min(y for x,y in pts),max(y for x,y in pts)
 cx,cy=(left+right)/2,(bottom+top)/2
 result.append(dict(type='pcb_component',pcb_component_id=pcid,source_component_id=scid,subcircuit_id=sub,layer='top',center={'x':cx,'y':cy},footprint_origin={'x':cx,'y':cy},width=right-left,height=top-bottom,rotation=0,do_not_place=False,obstructs_within_bounds=True,is_allowed_to_be_off_board=False))
 # Explicit conservative reconstruction boundary, NOT a recovered manufacturer's courtyard.
 result.append(dict(type='pcb_courtyard_rect',pcb_courtyard_rect_id='reconstructed_court_'+ref,pcb_component_id=pcid,layer='top',center={'x':cx,'y':cy},width=right-left+.5,height=top-bottom+.5,ccw_rotation=0,subcircuit_id=sub))
 result.append(dict(type='pcb_silkscreen_text',pcb_silkscreen_text_id='recovered_label_'+ref,pcb_component_id=pcid,layer='top',anchor_position={'x':cx,'y':top+1},anchor_alignment='center',font_size=.65,text=ref,ccw_rotation=0,subcircuit_id=sub))
 placements.append({'ref':ref,'supplier_code':code,'footprint_origin':{'x':cx,'y':cy},'geometry_origin':'v31-layout.svg','courtyard_status':'provisional pad-envelope +0.25mm, requires package review','cad_status':'not recovered'})
# Remove stale R602 CAD orientation after physical move; preserve original model reference in evidence.
result=[r for r in result if not (r['type']=='cad_component' and r.get('pcb_component_id')==r602pc['pcb_component_id'])]
# Validate structural links, component count, board invariants and source battery isolation.
assert len([r for r in result if r['type']=='pcb_component'])==256
assert next(r for r in result if r['type']=='pcb_board')==board
ids={v for r in result for k,v in r.items() if k==r['type']+'_id'}
for r in result:
 for k in ['pcb_component_id','pcb_port_id','source_component_id','source_port_id']:
  if k in r:assert r[k] in ids,(r['type'],k,r[k])
net_by_port=netmap(result)
for sp in [r for r in result if r['type']=='source_port' and r['source_component_id']==next(c for c in bsc.values() if c['name']=='J98')['source_component_id']]:
 assert 'GND' not in net_by_port[sp['source_port_id']]
report={'status':'reconstructed placement draft; original TSX not recovered','PCB_components':256,'existing_smt_pads_checked_against_latest_SVG':len(old_checks),'added_smt_pads_checked_against_schematic':len(pin_checks),'max_existing_pad_center_difference_mm':max(old_checks),'new_components':placements,'pin_correspondence':pin_checks,'source_hashes':{p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in (ROOT/'evidence').iterdir()},'limitations':['No routing or functional acceptance','New component courtyards provisional, CAD models not recovered','Old full schematic has406 components; C646/C647 source connections reconstructed separately','No claim of exact original TSX or all latest label positions','Stock observations historical; no order','Full manufacturer pad-number/geometry and native rendering roundtrip validation required']}
(ROOT/'dist/reconstructed.circuit.json').write_text(json.dumps(result,indent=2)+'\n')
(ROOT/'dist/reconstruction-report.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps({k:report[k] for k in ['status','PCB_components','existing_smt_pads_checked_against_latest_SVG','added_smt_pads_checked_against_schematic','max_existing_pad_center_difference_mm']},indent=2))
