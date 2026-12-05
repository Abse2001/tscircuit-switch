"""Tessellate the original Parasolid assembly locally; preserve all faces and placements.
First run parasolid-kit viewer with --assembly --source-unit m --target-unit mm,
--linear-deflection .02 --angular-deflection .1 --no-edges --write-only.
"""
from pathlib import Path
import struct,json,hashlib,collections
r=Path(__file__).resolve().parents[1];preview=r.parent/'display-supplier-preview';b=(preview/'preview.glb').read_bytes();n=struct.unpack_from('<I',b,12)[0];g=json.loads(b[20:20+n]);binary=b[28+n:];m=json.loads((preview/'preview.manifest.json').read_text());assert m['conversion']['complete'] and m['conversion']['occt_valid'] and not m['preview']['partial'] and not m['missing_entities'];occ={x['body_id']:x['matrix'] for x in m['occurrences']};assert len(occ)==34

def data(idx):
 a=g['accessors'][idx];v=g['bufferViews'][a['bufferView']];fmt={5126:'f',5125:'I',5123:'H'}[a['componentType']];cnt={'VEC3':3,'SCALAR':1}[a['type']];stride=v.get('byteStride',struct.calcsize(fmt)*cnt);off=v.get('byteOffset',0)+a.get('byteOffset',0);return [struct.unpack_from('<'+fmt*cnt,binary,off+i*stride) for i in range(a['count'])]
rows=['# Original BuyDisplay ER-TFT070-6 CAD. Local tessellation 0.02 mm; original assembly transforms applied.','# Source m, output mm; no omitted bodies or substitute panel.'];offset=1;coords=collections.defaultdict(list)
for i,p in enumerate(g['meshes'][0]['primitives']):
 meta=m['primitives'][i];assert len(meta['body_ids'])==1;body=meta['body_ids'][0];matrix=occ[body];vertices=data(p['attributes']['POSITION']);points=[tuple(sum(matrix[k][a]*v[a] for a in range(3))+matrix[k][3] for k in range(3)) for v in vertices];coords[body]+=points
 rows.append(f'g body_{body:02d}_face_{i:03d}');rows += ['v '+' '.join(f'{v:.8f}' for v in point) for point in points];indices=[x[0] for x in data(p['indices'])];assert len(indices)%3==0;rows += ['f '+' '.join(str(indices[k+a]+offset) for a in range(3)) for k in range(0,len(indices),3)];offset+=len(points)
out=r/'mechanical/ER-TFT070-6-supplier.obj';out.write_text('\n'.join(rows)+'\n')
bounds={body:{'min':[min(v[k] for v in vs) for k in range(3)],'max':[max(v[k] for v in vs) for k in range(3)]} for body,vs in coords.items()}
allpts=[v for vs in coords.values() for v in vs];assembly={'min':[min(v[k] for v in allpts) for k in range(3)],'max':[max(v[k] for v in allpts) for k in range(3)]}
assert abs(assembly['max'][0]-assembly['min'][0]-164.86)<.001
assert abs(assembly['max'][1]-assembly['min'][1]-145.46)<.001
report={'source_sha256':hashlib.sha256((r/'evidence/display/supplier-cad/ER-TFT070-6.x_t').read_bytes()).hexdigest(),'mesh_sha256':hashlib.sha256(out.read_bytes()).hexdigest(),'converter':'parasolid-kit 0.4.1 / cadquery-ocp-novtk 7.9.3.1.1','source_complete':True,'conversion_complete':True,'occt_valid':True,'missing_faces':m['preview']['counts']['missing_faces'],'face_count':len(m['primitives']),'body_count':len(coords),'linear_deflection_mm':.02,'units':'mm','assembly_bounds':assembly,'body_bounds':bounds,'fit_accepted':False,'limitations':['Original supplier model with flat LCD tail; no cable folding or connector insertion accepted','Capacitive touch overlay/tail is not confirmed in this 3.5 mm-thick supplier model','STEP export is not accepted; earlier conversion failed its surface-area roundtrip check']}
(r/'mechanical/display-mesh-import.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps({k:v for k,v in report.items() if k!='body_bounds'}))
