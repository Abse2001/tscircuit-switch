"""Tessellate the unmodified Bourns SRN3015 family STEP; no proxy geometry."""
import hashlib,json
from pathlib import Path
from OCP.STEPControl import STEPControl_Reader
from OCP.IFSelect import IFSelect_RetDone
from OCP.BRepCheck import BRepCheck_Analyzer
from OCP.BRepMesh import BRepMesh_IncrementalMesh
from OCP.TopExp import TopExp_Explorer
from OCP.TopAbs import TopAbs_FACE,TopAbs_REVERSED
from OCP.TopoDS import TopoDS
from OCP.BRep import BRep_Tool
from OCP.TopLoc import TopLoc_Location
R=Path(__file__).resolve().parents[1]
p=Path('/workspace/task-private/manufacturer-cad/srn3015.stp');raw=p.read_bytes();reader=STEPControl_Reader();assert reader.ReadFile(str(p))==IFSelect_RetDone;assert reader.TransferRoots()==1;s=reader.OneShape();assert BRepCheck_Analyzer(s).IsValid()
BRepMesh_IncrementalMesh(s,.005,False,.1,False).Perform();it=TopExp_Explorer(s,TopAbs_FACE);vs=[];fs=[];face_count=0
while it.More():
 face=TopoDS.Face(it.Current());loc=TopLoc_Location();tri=BRep_Tool.Triangulation_s(face,loc);assert tri is not None;offset=len(vs)
 for i in range(1,tri.NbNodes()+1):
  v=tri.Node(i).Transformed(loc.Transformation());vs.append((v.X(),v.Z(),v.Y())) # supplier Y is height, mm; map to PCB Z
 for i in range(1,tri.NbTriangles()+1):
  t=tri.Triangle(i);a,b,c=t.Value(1),t.Value(2),t.Value(3)
  if face.Orientation()!=TopAbs_REVERSED:b,c=c,b # axis swap reverses handedness
  fs.append((offset+a,offset+b,offset+c))
 face_count+=1;it.Next()
lo=[min(v[k] for v in vs) for k in range(3)];hi=[max(v[k] for v in vs) for k in range(3)];assert all(abs(hi[k]-lo[k]-n)<.03 for k,n in enumerate([3,3,1.5])),(lo,hi)
output=R/'mechanical/SRN3015-bourns.obj';output.write_text('# Original Bourns SRN3015 STEP; mm; X,Z,Y axis map; no omitted faces\n'+'\n'.join('v '+' '.join(f'{a:.9f}' for a in v) for v in vs)+'\n'+'\n'.join('f '+' '.join(map(str,f)) for f in fs)+'\n')
report={'manufacturer':'Bourns','family':'SRN3015','board_component':'L15','part':'SRN3015-2R2M','source_url':'https://bourns.com/engineering/SRN3015/srn3015.stp','source_listing':'https://bourns.com/resources/design-tools/engineering-files-list?folder=SRN3015','source_sha256':hashlib.sha256(raw).hexdigest(),'mesh_sha256':hashlib.sha256(output.read_bytes()).hexdigest(),'valid_step':True,'source_roots':1,'faces':face_count,'vertices':len(vs),'triangles':len(fs),'bounds_mm':{'min':lo,'max':hi},'axis_mapping':'PCB x,y,z = supplier x,z,y','linear_deflection_mm':.005,'placeholder':False,'placement_accepted':False,'hardware_accepted':False}
(R/'evidence/cad-recovery/bourns-inductor-model.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report))
