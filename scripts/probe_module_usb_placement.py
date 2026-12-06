"""Unapplied resistor relocation/corridor diagnostic, not a native board edit."""
from pathlib import Path
import json
from shapely.affinity import translate
from local_routing_context import Context
from paired_corridor_router import solve
R=Path(__file__).resolve().parents[1];E=R/'evidence/controller/module-usb-pair';SHA='70dd660a036fb033ce55cc48ecf9d6e1fa9fc05767c6501cbf3ff1640b4d829b'
removed=['module_3v3_8','saved_phase_null_40_0','saved_phase_null_41_0'];variants=[{'R500':(-13,6.5),'R501':(-13,11.5)},{'R500':(-11.5,7.5),'R501':(-11.5,10.5)},{'R500':(-11.5,6.5),'R501':(-11.5,11.5)}];out={'status':'UNAPPLIED_PLACEMENT_AND_CENTERLINE_ONLY_REQUIRES_ROUTE_RESTORATION_NATIVE_REFERENCE_CAD_CHECKS','baseline_sha256':SHA,'removed_for_diagnostic_only':removed,'variants':[]}
for targets in variants:
 c=Context(R/'dist/outer-drill-repair/circuit.json',SHA);cs={x['source_component_id']:x['name']for x in c.j if x['type']=='source_component'};pcs={x['pcb_component_id']:cs.get(x.get('source_component_id'))for x in c.j if x['type']=='pcb_component'};padrefs={x.get('pcb_smtpad_id',x.get('pcb_plated_hole_id')):pcs.get(x.get('pcb_component_id'))for x in c.j if x['type']in ['pcb_smtpad','pcb_plated_hole']}
 delta={ref:(xy[0]+13,xy[1]-(7.5 if ref=='R500'else 10.5))for ref,xy in targets.items()};c.objects=[o for o in c.objects if not any(o['id'].startswith(t+':')for t in removed)]
 for o in c.objects:
  ref=padrefs.get(o['id'])
  if ref in delta:o['g']=translate(o['g'],*delta[ref])
 bad=[]
 for o in c.objects:
  if padrefs.get(o['id'])not in targets:continue
  for b in c.objects:
   if o is b or o['net']==b['net']or not o['layers']&b['layers']:continue
   gap=o['g'].distance(b['g']);need=.15 if b['kind']=='pad'else .12
   if gap<need-1e-8:bad.append({'pad':o['id'],'obstacle':b['id'],'gap_mm':gap})
 row={'proposed_centers_mm':targets,'pad_clearance_failures':bad,'paths':[],'failures':[]};print('VARIANT',targets,'pad_failures',len(bad),flush=True)
 if not bad:
  for y in [12.4,13.6]:
   try:
    r=solve(c.objects,'PAIR_CORRIDOR',(-20.4,y,'top'),(-12.8,9,'top'),['top'],0,width=.65,bounds=(-22,5,-9,17),step=.05)
    row['paths'].append({'start_y':y,'center_route':r});print('CORRIDOR FOUND',len(r),flush=True)
   except Exception as e:row['failures'].append({'start_y':y,'error':str(e)})
 out['variants'].append(row);(E/'placement-corridor-diagnostic.json').write_text(json.dumps(out,indent=2)+'\n')
