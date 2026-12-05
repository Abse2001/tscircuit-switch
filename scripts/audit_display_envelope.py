"""Reproducible 2D envelope screen; never a folded-flex or enclosure approval."""
from pathlib import Path
import hashlib,json,math
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
R=Path(__file__).resolve().parents[1]
D=R/'dist/display-envelope-audit'; D.mkdir(exist_ok=True)
def sha(p):return hashlib.sha256((R/p).read_bytes()).hexdigest()
carrier='dist/usb-audio-supply-clock/circuit.json'
assert sha(carrier)=='ce519b6fb57a7d844fc315e541d5659c3950225c8a68b8992f36a57876ab766e'
j=json.loads((R/carrier).read_bytes()); cs={x['source_component_id']:x['name'] for x in j if x['type']=='source_component'}
pcs={cs[x['source_component_id']]:x for x in j if x['type']=='pcb_component' and x.get('source_component_id') in cs}
b=next(x for x in j if x['type']=='pcb_board')
# Page 8: datum is nominal LCM outline centre. Independent dimension extremes
# deliberately overbound correlations; do not infer tighter manufacturing statistics.
W,H=164.86,99.96
regions={
 'LCD active':dict(left=3.72,top=4.75,w=154.2144,h=85.92,wt=0,ht=0),
 'Touch visible/active':dict(left=3.51,top=4.4,w=154.88,h=86.72,wt=.2,ht=.2)}
for s in regions.values():
 x=-W/2+s['left']; y=H/2-s['top']
 s['nominal_bounds']=[x,y-s['h'],x+s['w'],y]
 # Each edge-offset +/- .3; LCM overall W/H +/- .3 => half uncertainty .15.
 s['independent_dimension_envelope']=[x-.45,y-s['h']-.45-s['ht'],x+s['w']+.45+s['wt'],y+.45]
a=np.array([v['independent_dimension_envelope'] for v in regions.values()]); u=[min(a[:,0]),min(a[:,1]),max(a[:,2]),max(a[:,3])]
# Explicit study assumptions, not supplier requirements or production tolerances.
registration=.25; opening_edge=.10; margin=registration+opening_edge
opening=[u[0]-margin,u[1]-margin,u[2]+margin,u[3]+margin]
old=[-1.6028-155.2/2,2.27-87/2,-1.6028+155.2/2,2.27+87/2]
old_margins=[u[0]-old[0],u[1]-old[1],old[2]-u[2],old[3]-u[3]]
# Independently re-read all supplier mesh vertices and actual body groups.
verts=[]; groups={}; body=None
for line in (R/'mechanical/ER-TFT070-6-supplier.obj').read_text().splitlines():
 if line.startswith('g body_'):body=line.split()[1].split('_face_')[0]
 elif line.startswith('v '):
  p=list(map(float,line.split()[1:4]));verts.append(p);groups.setdefault(body,[]).append(p)
arr=np.array(verts); bodybounds={k:dict(min=np.min(v,axis=0).tolist(),max=np.max(v,axis=0).tolist()) for k,v in groups.items()}
assert len(groups)==34
assert sha('mechanical/ER-TFT070-6-supplier.obj')=='b17b03859d2e5fba035bffed45c096eb635d0d5cba03cf52faf36fe7cdbe93dc'
reach=[]
for name,root,minimum,contact in [('J120',[-1.45,-49.98],45,3.8),('J121',[71.57,-49.98],70.8,5.3)]:
 p=pcs[name];xy=[p['center']['x'],p['center']['y']];lower=math.dist(root,xy)
 reach.append(dict(connector=name,actual_pcb_centre=xy,layer=p['layer'],rotation=p['rotation'],provisional_tail_root_xy=root,planar_distance_to_component_origin_mm=lower,minimum_documented_tail_extension_mm=minimum,conservatively_reserved_max_contact_length_mm=contact,extension_less_contact_less_planar_mm=minimum-contact-lower,accepted=False,limitations=['Component origin is not the cable insertion plane','J121 lateral root inherited from drawing interpretation; exact root and datum not independently established','Tail extension is a drawing projection, not a guaranteed usable flex arclength','No height, bend radius, insertion, stiffener, pin order, contact face, slack or collision proof']))
report=dict(status='UNQUALIFIED MECHANICAL SCREEN',units='mm',inputs={p:sha(p) for p in [carrier,'evidence/display/ER-TFT070-6_Datasheet.pdf','evidence/display/ER-TPC070-6_Drawing.pdf','evidence/display/supplier-cad/ER-TFT070-6.x_t','mechanical/ER-TFT070-6-supplier.obj']},supplier_basis='Display datasheet page 8 Nov-30-2024 capacitive drawing; separate touch drawing has older 800x480 coordinate annotation and 71.5 tail vs 71.3 assembly, neither resolves exact ordered revision',board=dict(width=b['width'],height=b['height'],thickness=b['thickness']),target_outer=dict(width=242,height=102),panel=dict(nominal_width=W,nominal_height=H,width_tolerance=.3,height_tolerance=.3,capacitive_thickness=5.1,thickness_tolerance=.2,maximum_height=H+.3,remaining_per_side_inside_102=(102-H-.3)/2),illustrative_enclosure_screen=[dict(wall_each=w,assembly_clearance_each=c,minimum_outer_height=H+.3+2*(w+c)) for w,c in [(1,.25),(1.2,.25),(1.5,.25)]],regions=regions,old_opening=dict(bounds=old,margins_to_dimension_envelope_left_bottom_right_top=old_margins,passes=all(m>=0 for m in old_margins)),new_opening_study=dict(bounds=opening,width=opening[2]-opening[0],height=opening[3]-opening[1],centre=[(opening[0]+opening[2])/2,(opening[1]+opening[3])/2],assumed_registration_each_axis=registration,assumed_aperture_edge_tolerance=opening_edge,production_accepted=False),mesh=dict(body_count=len(groups),vertex_count=len(verts),min=arr.min(axis=0).tolist(),max=arr.max(axis=0).tolist(),body_bounds=bodybounds,bare_rigid_bounds=bodybounds['body_31'],touch_overlay_confirmed=False,flat_tail=True,fit_accepted=False),ribbon_screens=reach,carrier_modified=False,remaining=['3D touch assembly and enclosure support/tolerance/structure','Connector insertion planes/contact orientation and actual folded flex proof','STEP surface-area roundtrip still unaccepted','Battery, controls, modules, cooling and flex collision assembly'])
(D/'audit.json').write_text(json.dumps(report,indent=2)+'\n')
fig,axs=plt.subplots(1,2,figsize=(14,6),layout='constrained')
for ax in axs:
 def rect(bounds,color,label,**kw):
  x0,y0,x1,y1=bounds;ax.add_patch(Rectangle((x0,y0),x1-x0,y1-y0,fill=False,edgecolor=color,label=label,**kw))
 rect([-121,-51,121,51],'black','242 × 102 target',lw=1.5)
 rect([-118,-48,118,48],'#888','236 × 96 PCB',ls='--')
 rect([-W/2,-H/2,W/2,H/2],'#e69025','Panel outline')
 rect(regions['Touch visible/active']['nominal_bounds'],'#189e93','Touch visible area')
 rect(old,'#c73d48','Old 155.2 × 87 opening',ls=':')
 rect(opening,'#325bb8','Studied opening incl. assumed margins',lw=1.4)
 ax.set_aspect('equal');ax.set_xlabel('x / mm');ax.set_ylabel('y / mm');ax.grid(alpha=.2)
axs[0].set(xlim=(-123,123),ylim=(-54,54),title='Nominal 2D plan — no enclosure or folded-flex approval')
axs[0].legend(loc='upper center',bbox_to_anchor=(.5,-.22),fontsize=8,ncol=2)
axs[1].set(xlim=(-85,85),ylim=(38,53),title='Upper edge detail: tight 102 mm outer-height target')
fig.savefig(D/'envelope.png',dpi=180);plt.close(fig)
print(json.dumps({k:report[k] for k in ['panel','old_opening','new_opening_study','ribbon_screens']},indent=2))
