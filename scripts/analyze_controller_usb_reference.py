"""Measure additive 3V3 bridges; no qualified load allocation, dynamic PDN or USB SI."""
from pathlib import Path
import json,hashlib,math,sys,contextlib,io
R=Path(__file__).resolve().parents[1];d=R/'dist/controller-usb-reference';plan=json.load(open(R/'evidence/controller/usb-reference/paths.json'));paths=[]
for p in plan['power_paths']:
 length=sum(math.dist((u['x'],u['y']),(v['x'],v['y']))for u,v in zip(p['route'],p['route'][1:])if u['route_type']==v['route_type']=='wire'and u['layer']==v['layer']);scenarios=[]
 for name,t,wloss,temp in [('nominal',.0152,0,20),('thin_hot',.012,.02,85)]:
  rho=1.724e-5*(1+.00393*(temp-20));r=rho*length/((p['width_mm']-wloss)*t);scenarios.append({'name':name,'assumed_inner_copper_mm':t,'assumed_etch_width_loss_mm':wloss,'assumed_temperature_C':temp,'partial_wire_R_ohm':r,'hypothetical_comparison_current_A':.1,'comparison_drop_V':r*.1})
 paths.append({'source_existing_via':p['source_existing_via'],'source_parent_trace':p['source_parent_trace'],'length_mm':length,'width_mm':p['width_mm'],'layer':'inner2','scenarios':scenarios})
# Pin the ground graph's input explicitly; it must never overwrite the old ground study.
sys.argv=[sys.argv[0],'dist/controller-usb-reference']
with contextlib.redirect_stdout(io.StringIO()):import analyze_ground_islands as g
main_port=g.out['groups'][0]['ports'][0]['id'];main_root=next(g.find(i)for i,c in enumerate(g.conductors)if c['kind']=='port'and c['id']==main_port);stitches=[]
for p in plan['ground_vias']:
 x,y=p['actual_via'];v=next(c for c in g.j if c['type']=='pcb_via'and abs(c['x']-x)<1e-9 and abs(c['y']-y)<1e-9);root=next(g.find(i)for i,c in enumerate(g.conductors)if c['kind']=='via'and c['id']==v['pcb_via_id']);assert root==main_root,('Floating new GND via',v['pcb_via_id']);stitches.append({'pcb_via_id':v['pcb_via_id'],'xy':[x,y],'connected_to_main_ground_component':True})
out={'status':'CONDITIONAL_WIRE_SCREEN_ONLY','input_sha256':hashlib.sha256((d/'circuit.json').read_bytes()).hexdigest(),'power_paths':paths,'ground_stitches':stitches,'all_five_new_stitches_physically_in_main_GND':True,'limits':['100mA is an arbitrary comparison, not a qualified per-branch or total rail load','Plane/contact/barrel/source/parallel-path impedance and dynamic decoupling are excluded','Changed power-plane outline and eight bridges need full PDN, stability and thermal qualification','Inner2ground under bottom USB and nearby vias alone do not establish90ohm differential impedance or return inductance'],'hardware_accepted':False};(d/'reference-power-screen.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps({'power_bridges':len(paths),'hardware_accepted':False}))
