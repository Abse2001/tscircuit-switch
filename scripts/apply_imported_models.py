"""Restore JLC CAD references without replacing validated lands or electrical nets."""
from pathlib import Path
import json,re,math
r=Path(__file__).resolve().parents[1];j=json.loads((r/'dist/index/circuit.json').read_text());models={x['part']:x for x in json.loads((r/'evidence/model-imports.json').read_text()) if x.get('model')};targets=json.loads((r/'evidence/model-targets.json').read_text());s=(r/'index.tsx').read_text();report=[];missing=[]
sp={p['source_port_id']:p for p in j if p['type']=='source_port'};pp={p['pcb_port_id']:p for p in j if p['type']=='pcb_port'}
for target in targets:
 name,part=target['name'],target['part'];c=next(x for x in j if x['type']=='source_component' and x['name']==name)
 if not part or part not in models:missing.append(target);continue
 prefix=re.search(r'<(?:chip|capacitor|resistor|inductor) name="'+re.escape(name)+r'"',s);assert prefix,name
 # The original file keeps each component's properties on one line. Idempotently preserve existing assignment.
 head=s[prefix.end():s.find('\n',prefix.end())]
 if re.search(r'\bcadModel=',head):continue
 d=models[part];model=d['model'].copy();text=(r/'imports/models'/f'{part}.tsx').read_text();pads=[]
 for m in re.finditer(r'<smtpad\s+[^>]*?/>',text):
  tag=m[0];h=re.search(r'portHints=\{(\[[^\]]+\])\}',tag);x=re.search(r'pcbX="([-0-9.e]+)mm"',tag);y=re.search(r'pcbY="([-0-9.e]+)mm"',tag)
  if h and x and y:
   pin=next((int(v[3:]) for v in json.loads(h[1]) if re.fullmatch(r'pin\d+',v)),None)
   if pin:pads.append((pin,float(x[1]),float(y[1])))
 pc=next(x for x in j if x['type']=='pcb_component' and x['source_component_id']==c['source_component_id']);ang=-math.radians(pc.get('rotation',0));co,si=math.cos(ang),math.sin(ang);local={}
 for p in j:
  if p['type']=='pcb_smtpad' and p['pcb_component_id']==pc['pcb_component_id']:
   pin=sp[pp[p['pcb_port_id']]['source_port_id']]['pin_number'];dx,dy=p['x']-pc['center']['x'],p['y']-pc['center']['y'];local[pin]=(co*dx-si*dy,si*dx+co*dy)
 pairs=[(pin,x,y) for pin,x,y in pads if pin in local];assert pairs,(name,part)
 fits=[]
 for rot in [0,90,180,270]:
  a=math.radians(rot);cc,ss=math.cos(a),math.sin(a);diff=[(local[p][0]-(cc*x-ss*y),local[p][1]-(ss*x+cc*y)) for p,x,y in pairs];tx=sum(d[0] for d in diff)/len(diff);ty=sum(d[1] for d in diff)/len(diff);error=max(math.hypot(dx-tx,dy-ty) for dx,dy in diff);fits.append((error,rot,tx,ty))
 err,rot,tx,ty=min(fits);alignment='Library pad-number alignment; land pattern qualification remains separate'
 if name in ['J1','J2']:
  rot=0;tx=0;ty=0;alignment='Body aligned to footprint axes. CM4 logical pin numbering differs from supplier library numbering; contact mapping remains unqualified.'
 else:assert err<.25,(name,err,'Review alignment before assignment')
 model['pcbRotationOffset']=model.get('pcbRotationOffset',0)+rot
 if abs(tx)>1e-6 or abs(ty)>1e-6:model['positionOffset']={'x':tx,'y':ty,'z':0}
 attrs=' cadModel={'+json.dumps(model,separators=(',',':'))+'}'
 if not c.get('supplier_part_numbers') and 'supplierPartNumbers=' not in head:attrs+=' supplierPartNumbers={{"jlcpcb":["'+part+'"]}}'
 if not c.get('manufacturer_part_number') and 'manufacturerPartNumber=' not in head:attrs+=' manufacturerPartNumber='+json.dumps(d['title'])
 s=s[:prefix.end()]+attrs+s[prefix.end():];report.append({'name':name,'jlcpcb':part,'model':model,'pin_fit_max_residual_mm':err,'alignment_status':alignment,'footprint_replaced':False})
(r/'index.tsx').write_text(s)
p=r/'evidence/model-assignments.json';old=json.loads(p.read_text())['assignments'] if p.exists() else []
merged={x['name']:x for x in old+report};p.write_text(json.dumps({'assignments':list(merged.values()),'remaining':missing,'limitation':'Added CAD references do not qualify component electrical suitability or connector mating'},indent=2)+'\n')
print('Added',len(report),'models; missing:',missing)
