from pathlib import Path
import json,math
R=Path(__file__).resolve().parents[1]
p={'units':'mm','source':'evidence/display/ER-TFT070-6_Datasheet.pdf page 8, supplier drawing Nov-30-2024','supplier_cad':'evidence/display/supplier-cad/ER-TFT070-6.x_t','supplier_cad_preserved_unmodified':True,'supplier_cad_imported_or_collision_checked':False,'panel_outline':{'width':164.86,'height':99.96,'assembly_thickness':5.1,'center':[0,0]},'active_area':{'width':154.2144,'height':85.92,'center':[-1.6028,2.27]},'touch_visible_area':{'width':154.88,'height':86.72,'center':[-1.48,2.22]},'bezel_proposal':{'outer_width':240,'outer_height':108,'opening_width':155.2,'opening_height':87,'opening_center':[-1.6028,2.27],'status':'Nominal 2D design only; tolerance stack, glass support and 3D interference not accepted'},'tail_dimensions':{'display_extension':45.5,'display_min_extension':45,'display_tip_center_x':-1.45,'display_contact_length':3.5,'display_width':25.5,'touch_extension_assembly_drawing':71.3,'touch_extension_separate_drawing':71.5,'touch_min_common_bound':70.8,'touch_tip_center_x':71.57,'touch_contact_length':5,'touch_width':5.5},'connectors':json.loads((R/'evidence/display/connector-placement.json').read_text())['components'],'reach_accepted':False,'blockers':['Original Parasolid model needs supported CAD import or faithful STEP conversion before assembly fitting','Confirm model includes selected capacitive-touch variant and actual flexible tails','Confirm bend zones/minimum radius, stiffener clearances, insertion plane, pin-1 and contact face for each folded tail','Check battery/module/controls interference and adhesive/glass tolerances','LCD and touch drawings differ in tail length and coordinate range']}
for c in p['connectors']:
 c.pop('pads');c.pop('pin_nets');c['straight_line_planar_lower_bound_from_panel_edge']=round(math.dist([c['x'],-49.98],[c['x'],c['y']]),4)
 # Necessary-only lower bound: explicitly exclude unknown bends, insertion and z separation.
 c['lower_bound_only']=True
(R/'mechanical/display-fit-review.json').write_text(json.dumps(p,indent=2)+'\n')
# 2D construction drawing. This is an enclosure design drawing, not a fabricated supplier 3D model.
W,H=1200,620;s=4.5;ox,oy=600,280
def rect(cx,cy,w,h,fill,stroke,dash='',radius=0):return f'<rect x="{ox+(cx-w/2)*s}" y="{oy-(cy+h/2)*s}" width="{w*s}" height="{h*s}" rx="{radius*s}" fill="{fill}" stroke="{stroke}" stroke-width="1.5" '+(f'stroke-dasharray="{dash}" ' if dash else '')+'/>'
svg=f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}"><rect width="1200" height="620" fill="#f7f9fc"/>'
svg+=rect(0,0,240,108,'#252d3d','#111',radius=10)+rect(0,0,164.86,99.96,'#5f6b7b','#adb7c8')+rect(-1.6028,2.27,155.2,87,'#cde9fa','#15273a')+rect(-1.6028,2.27,154.2144,85.92,'#e4f5fc','#2e8095')+rect(0,0,236,96,'none','#e1b45d','6 6')
for c in p['connectors']:
 w=31.4 if c['name']=='J120' else 7.5
 svg+=rect(c['x'],c['y'],w,6 if c['name']=='J120' else 4,'#e99a52','#7e481e')
 x=ox+c['x']*s;y=oy-c['y']*s;rooty=oy+49.98*s
 svg+=f'<path d="M {x} {rooty} L {x} {y}" fill="none" stroke="#dc6e34" stroke-width="2" stroke-dasharray="5 4"/><text x="{x}" y="{y-20}" text-anchor="middle" font-family="sans-serif" font-size="14">{c["name"]} {c["layer"]} — provisional</text>'
svg+='<g font-family="sans-serif" fill="#15273a"><text x="40" y="36" font-size="22">tscircuit Switch · selected display / bezel study</text><text x="40" y="552" font-size="17">240 × 108 case proposal · 164.86 × 99.96 glass · 155.2 × 87 aperture</text><text x="40" y="578" font-size="15">Supplier active-area offset retained. Dashed paths are planar reach lower bounds, not folded cable models.</text><text x="40" y="603" font-size="15">Original Parasolid CAD preserved separately. 3D fit, bend radius, contact orientation and tolerances remain unqualified.</text></g></svg>'
(R/'dist/display-mechanical-review.svg').write_text(svg)
print('Saved nominal enclosure aperture and cable reach prerequisites; no 3D acceptance claimed')
