"""Restore saved 47k button pull-ups using the imported C25792 footprint."""
from pathlib import Path
import json,re
ROOT=Path(__file__).resolve().parents[1]
d=json.loads((ROOT/'evidence/schematic-406.circuit.json').read_text());cs={x['source_component_id']:x for x in d if x['type']=='source_component'};ps={x['source_port_id']:x for x in d if x['type']=='source_port'};ns={x['source_net_id']:x['name'] for x in d if x['type']=='source_net'};pn={}
for t in d:
 if t['type']=='source_trace':
  for p in t.get('connected_source_port_ids',[]):pn.setdefault(p,set()).update(ns[n] for n in t.get('connected_source_net_ids',[]))
positions=[(-94,-5.5),(-94,-24.5),(-109.5,-9),(-90.5,-21),(109.5,25),(94,9.5),(94,28.5),(84.5,19),(-106,36),(106,36),(-94,36),(94,36),(-94,19),(94,-15),(82,34),(-88,28),(98,-36),(-98,-36),(46,40.5),(58,40.5)]
part=(ROOT/'imports/0402WGF4702TCE.tsx').read_text();footprint=part.split('footprint={',1)[1].split('      cadModel=',1)[0].strip();assert footprint.endswith('}');footprint=footprint[:-1]
additions=[];rows=[]
for k,c in cs.items():
 name=c['name']
 if not re.fullmatch(r'R6[56][0-9]',name):continue
 assert c['resistance']==47000
 x,y=positions[int(name[1:])-650]
 nets={str(p['pin_number']):next(iter(pn[i])) for i,p in ps.items() if p['source_component_id']==k and len(pn.get(i,[]))==1}
 assert nets['1']=='CTRL_3V3' and nets['2'].startswith('CTRL_BTN_')
 additions.append({'name':name,'resistance':47000,'mpn':'0402WGF4702TCE','jlcpcb':'C25792','x':x,'y':y,'pin_nets':nets,'pin_centers':{'1':[x-0.432816,y],'2':[x+0.432816,y]},'pad_width':0.565658,'pad_height':0.540004})
 rows.append(f'<resistor name="{name}" resistance="47kohm" manufacturerPartNumber="0402WGF4702TCE" supplierPartNumbers={{{{"jlcpcb":["C25792"]}}}} pcbX={{{x}}} pcbY={{{y}}} connections={{{{"pin1":"net.{nets["1"]}","pin2":"net.{nets["2"]}"}}}} footprint={{{footprint}}} />')
assert len(additions)==20
(ROOT/'evidence/carrier-additions.json').write_text(json.dumps({'source':'schematic-406.circuit.json; physical pads from C25792 supplier import','components':additions,'mechanical_status':'nominal placement; independent overlap checks required'},indent=2)+'\n')
s=(ROOT/'index.tsx').read_text();start='    {/* RESTORED_BUTTON_PULLUPS_BEGIN */}';end='    {/* RESTORED_BUTTON_PULLUPS_END */}'
if start in s:s=s[:s.index(start)]+s[s.index(end)+len(end):]
block=start+'\n'+'\n'.join(rows)+'\n'+end+'\n'
s=s.replace('    {/* ROUTING_PHASES_BEGIN */}',block+'    {/* ROUTING_PHASES_BEGIN */}')
(ROOT/'index.tsx').write_text(s)
print('Restored 20 historical 47k pull-ups with JLCPCB C25792 pads')
