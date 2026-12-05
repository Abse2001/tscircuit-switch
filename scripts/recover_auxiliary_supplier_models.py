"""Recover only public geometry referenced by an isolated study; defaults to startup."""
import json,re,hashlib,urllib.request,concurrent.futures,sys,gzip
from pathlib import Path
R=Path(__file__).resolve().parents[1];p=R/(sys.argv[1] if len(sys.argv)>1 else 'dist/auxiliary-startup/pcb.circuit.json');j=json.loads(p.read_bytes());cs={x['source_component_id']:x['name'] for x in j if x['type']=='source_component'};urls={}
for c in j:
 if c['type']=='cad_component' and c.get('model_obj_url'):
  uuid=re.search(r'[?&]uuid=([a-f0-9]+)',c['model_obj_url']).group(1);urls.setdefault(uuid,{'original_url':c['model_obj_url'],'supplier_url':'https://modules.easyeda.com/3dmodel/'+uuid,'instances':[]})['instances'].append(cs[c['source_component_id']])
def fetch(item):
 uuid,entry=item;path=R/'mechanical/supplier-models'/f'{uuid}.obj';previous=path.exists()
 try:
  raw=path.read_bytes() if previous else urllib.request.urlopen(entry['supplier_url'],timeout=35).read()
  if not previous and raw.startswith(b'\x1f\x8b'):raw=gzip.decompress(raw)
  text=raw.decode('utf-8');vertices=[tuple(map(float,l.split()[1:4])) for l in text.splitlines() if l.startswith('v ')];faces=[l for l in text.splitlines() if l.startswith('f ')];assert vertices and faces,'No usable OBJ geometry'
  if not previous:path.write_bytes(raw)
  return {**entry,'uuid':uuid,'path':str(path.relative_to(R)),'sha256':hashlib.sha256(raw).hexdigest(),'bytes':len(raw),'vertices':len(vertices),'faces':len(faces),'bounds_native_mm':{'min':[min(v[i] for v in vertices) for i in range(3)],'max':[max(v[i] for v in vertices) for i in range(3)]},'reused_existing_bundle':previous,'status':'GEOMETRY_RETRIEVED_REQUIRES_PLACED_LOAD_CHECK'}
 except Exception as e:return {**entry,'uuid':uuid,'status':'FAILED','error':str(e)}
with concurrent.futures.ThreadPoolExecutor(max_workers=6) as ex:assets=list(ex.map(fetch,urls.items()))
report={'status':'RETRIEVED_PENDING_PLACED_MESH_CHECK' if all(x['status']!='FAILED' for x in assets) else 'PARTIAL','pcb_input_sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'fixture':sys.argv[3] if len(sys.argv)>3 else 'Existing 17-part auxiliary startup study; not connected to carrier','attribution':'JLCEDA/EasyEDA official library; geometry rights remain with respective owners; https://easyeda.com/ https://lceda.cn/','assets':assets,'hardware_accepted':False};(R/(sys.argv[2] if len(sys.argv)>2 else 'evidence/cad-recovery/auxiliary-supplier-geometry.json')).write_text(json.dumps(report,indent=2)+'\n');print(json.dumps({'status':report['status'],'assets':len(assets),'new_assets':sum(not x.get('reused_existing_bundle',True) and x['status']!='FAILED' for x in assets),'failed':[{k:v for k,v in x.items() if k in ['uuid','error']} for x in assets if x['status']=='FAILED']},indent=2))
