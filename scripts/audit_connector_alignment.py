"""Check longitudinal pin ordering, not cross-manufacturer mechanical mating."""
import json,hashlib,math
from pathlib import Path
from audit_module_interface import extract
r=Path(__file__).resolve().parents[1];module=extract(r/'evidence/module-0.1.26.circuit.json');carrier=extract(r/'dist/index/circuit.json');dx,dy=-40.,0.;rows=[]
for n,m in module['pins'].items():
 c=carrier['pins'][n];row={'global_pin':n,'longitudinal_delta_mm':c['y']-(m['y']+dy),'solder_row_offset_mm':c['x']-(m['x']+dx)}
 assert abs(row['longitudinal_delta_mm'])<1e-9
 assert abs(row['solder_row_offset_mm']-(-.185 if n%2 else .185))<1e-9
 rows.append(row)
for name,m in module['connectors'].items():
 c=carrier['connectors'][name];assert math.hypot(c['center']['x']-(m['center']['x']+dx),c['center']['y']-(m['center']['y']+dy))<1e-9
out={'scope':'Nominal 200-pin ordering/center check only; no mating/contact/height acceptance','module_sha256':module['sha256'],'carrier_sha256':carrier['sha256'],'module_translation_mm':[dx,dy],'connectors':{'module':module['connectors'],'carrier':carrier['connectors']},'pin_count':200,'max_longitudinal_delta_mm':max(abs(x['longitudinal_delta_mm']) for x in rows),'odd_solder_row_delta_mm':-.185,'even_solder_row_delta_mm':.185,'pin_ordering_check':'PASS','hardware_accepted':False,'manufacturer_reference':{'carrier':'https://www.hirose.com/en/product/p/CL0684-4151-0-51','listed_mate':'DF40C-100DP-0.4V(51)','nominal_mated_height_mm':3,'module_library':'https://jlcpcb.com/partdetail/XYECONN-XY_100DPDF40C/C53200820','module_catalog_fit_height_mm':1.5},'remaining':['Cross-manufacturer XYECONN/Hirose mating is not established by matching pitch/name','Catalog fit-height difference is unresolved, not proof either of compatibility or incompatibility','Obtain exact XY plug contact geometry/tolerances, insertion depth and compatible receptacle confirmation','Use actual package CAD for module underside, board spacers and thermal/enclosure collision checks','Solder pad row offsets are expected for different land patterns; do not force them to coincide']}
(r/'dist/connector-alignment-review.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps({k:v for k,v in out.items() if k!='connectors'},indent=2))
