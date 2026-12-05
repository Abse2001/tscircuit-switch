"""Joint full-speed codec USB geometry; no impedance/USB compliance acceptance.

All old copper immutable. Paired bottom section has common bends, fanout and
matching via counts. Top endpoints and ground-return fields checked together.
"""
from pathlib import Path
import itertools,json,math
from shapely.geometry import Point,LineString,Polygon,box
from shapely.strtree import STRtree
from shapely.ops import unary_union
from local_routing_context import Context
R=Path(__file__).resolve().parents[1];D=R/'evidence/controller/audio-usb';D.mkdir(parents=True,exist_ok=True)
c=Context(R/'dist/aon-local-supplies/circuit.json','5ac86f0aaf0bb6359606f9d15ecfeac743eb0eac6d4b883ab9d1d13662540aec')
assert not {'AUDIO_USB_N','AUDIO_USB_P'}&set(c.trace_nets.values())
original=list(c.objects);failures=[];winner=None
ground=json.loads((R/'dist/aon-local-supplies/ground-islands.json').read_text());assert ground['input_sha256']==c.sha
main=set(ground['groups'][0]['pour_ids']);polys=[]
for p in c.j:
    if p['type']=='pcb_copper_pour'and p['layer']=='inner2'and p['pcb_copper_pour_id']in main:
        b=p['brep_shape'];polys.append(Polygon([(v['x'],v['y'])for v in b['outer_ring']['vertices']],
            [[(v['x'],v['y'])for v in h['vertices']]for h in b.get('inner_rings',[])]))
plane=unary_union(polys)

def wire(x,y,layer,width):return {'route_type':'wire','x':x,'y':y,'width':width,'layer':layer}
def via(x,y,a,b):return {'route_type':'via','x':x,'y':y,'from_layer':a,'to_layer':b,'via_diameter':.45,'via_hole_diameter':.3}
def length(route):return sum(math.dist((a['x'],a['y']),(b['x'],b['y']))for a,b in zip(route,route[1:])if a['route_type']==b['route_type']=='wire'and a['layer']==b['layer'])

for width,gap,center,pitch,ys,ye in itertools.product([.3,.25,.2],[.15],[28.55,28.65,28.75,28.95,29.15],[1.,.9,.8,.7],[-5.4,-5.25],[-8.8,-8.6]):
    h=(width+gap)/2;core_center=center-.15
    routes=[];c.objects=list(original);vias=[]
    for sign,side,source,dest in [(1,'N',('R700',2),('U70',3)),(-1,'P',('R701',2),('U70',4))]:
        net='AUDIO_USB_'+side;assert c.port_nets[source]==c.port_nets[dest]=={net}
        a=c.ports[source];b=c.ports[dest];x=center+sign*pitch/2
        route=[wire(*a[:2],'top',width),wire(x,ys,'top',width),via(x,ys,'top','bottom'),
               wire(x,ys,'bottom',width),wire(core_center+sign*h,ys-.65,'bottom',width),
               wire(core_center+sign*h,ye+.65,'bottom',width),wire(x,ye,'bottom',width),
               via(x,ye,'bottom','top'),wire(x,ye,'top',width)]
        if side=='P':
            elbow=center+pitch/2-.6
            if elbow>x:route.append(wire(elbow,ye,'top',width))
            route.append(wire(max(x,elbow),b[1],'top',width))
        route.append(wire(*b[:2],'top',width))
        path={'net':net,'source':source,'destination':dest,'connection':f'.{source[0]} > .pin{source[1]}',
              'width_mm':width,'route':route,'wire_length_mm':length(route)}
        routes.append(path)
        vias.extend((net,v['x'],v['y'])for v in route if v['route_type']=='via')
    # Use a simple source fanout. Do not manufacture a numerical length match
    # with a tiny loop that overlaps the source pad or its own trace copper.
    n=routes[0];a=c.ports[('R700',2)];nv=n['route'][2]
    base=[wire(*a[:2],'top',width),wire(nv['x'],a[1],'top',width),wire(nv['x'],nv['y'],'top',width)]+n['route'][2:]
    detour=0.;n['route']=base;n['wire_length_mm']=length(base)
    for path in routes:c.emit(path['route'],path['net'],'audio-pair-'+path['net'][-1])
    # Two tented, explicit through-GND vias; actual main-pour attachment checked natively later.
    returns=[(27.3,-5.2),(27.6,-7.1)]
    for i,(x,y)in enumerate(returns):
        c.objects.append({'kind':'via','id':'audio-return-'+str(i),'g':Point(x,y).buffer(.225),'layers':{'top','inner1','inner2','bottom'},'net':'GND'})
        vias.append(('GND',x,y))
    problem=None
    for path in routes:
        for a,b in zip(path['route'],path['route'][1:]):
            if a['route_type']!=b['route_type']or a['route_type']!='wire'or a['layer']!=b['layer']or(a['x'],a['y'])==(b['x'],b['y']):continue
            line=LineString([(a['x'],a['y']),(b['x'],b['y'])]);obs=[o for o in c.objects if o['net']!=path['net']and a['layer']in o['layers']]
            tree=STRtree([o['g']for o in obs])
            for k in tree.query(line.buffer(width/2+.14)):
                o=obs[int(k)];need=width/2+(.126 if o['kind']=='via'and a['layer']in ['inner1','inner2']else .121 if o['kind']=='via'else .12001)
                if line.distance(o['g'])<need-1e-8:problem='wire:'+path['net']+':'+str(o['id']);break
            if problem:break
        if problem:break
    if not problem:
        tree=STRtree([o['g']for o in c.objects])
        for net,x,y in vias:
            q=Point(x,y)
            for k in tree.query(q.buffer(.62)):
                o=c.objects[int(k)]
                if o['kind']=='via'and o['id'].startswith(('audio-pair-','audio-return-'))and q.distance(o['g'].centroid)<1e-8 and o['net']==net:continue
                if o['kind']=='pad':need=.22501 if o['net']==net else .37501
                elif o['kind']=='via':need=.376
                elif o['net']==net:continue
                else:need=.35001 if {'inner1','inner2'}&o['layers']else .34501
                if q.distance(o['g'])<need-1e-8:problem='via:'+net+':'+str(o['id']);break
            if problem:break
    skew=abs(routes[0]['wire_length_mm']-routes[1]['wire_length_mm'])
    if not problem and skew>1:problem='provisional_wire_skew_above_1mm'
    # Lateral reference margin over the straight coupled section. Via fanouts
    # are audited separately; a round buffer would incorrectly extend this
    # straight-section requirement into each signal via's own antipad.
    core=unary_union([box(core_center+sign*h-width/2-.15,ye+.65,
                          core_center+sign*h+width/2+.15,ys-.65)for sign in [-1,1]])
    # A proposed local inner2 GND patch replaces only CTRL3V3 pour area here.
    # Actual native pour shape, all CTRL supply ports and main GND attachment
    # must pass after rendering; this projection is not accepted copper.
    patch_bounds=[26.9,-10.2,30.,-4.1]
    proposed=box(27.2,-9.9,29.7,-4.4)
    for o in c.objects:
        if o['net']!='GND'and 'inner2'in o['layers']and o['id']!='known-reference-reservation':
            if o['g'].bounds[0]<30 and o['g'].bounds[2]>26.9 and o['g'].bounds[1]<-4.1 and o['g'].bounds[3]>-10.2:
                proposed=proposed.difference(o['g'].buffer(.2))
    if not problem and not proposed.covers(core):problem='projected_GND_patch_cannot_cover_coupled_section_plus_0p15mm'
    if problem:
        failures.append({'width_mm':width,'gap_mm':gap,'center_x_mm':center,'via_pitch_mm':pitch,'source_y_mm':ys,'end_y_mm':ye,'reason':problem});continue
    winner={'paths':routes,'ground_vias':[{'x':x,'y':y}for x,y in returns],
       'pair_width_mm':width,'coupled_gap_mm':gap,'coupled_center_pitch_mm':width+gap,
       'via_field_pitch_mm':pitch,'core_center_x_mm':core_center,'coupled_core_y_mm':[ye+.65,ys-.65],
       'wire_skew_mm':skew,'N_source_detour_mm':detour,'skew_limit_is_engineering_trial_not_USB_spec':True,
       'matched_signal_via_count_per_leg':2,'reference_layer':'inner2',
       'proposed_GND_patch_bounds_mm':patch_bounds,'CTRL_pour_cutout_gap_mm':.2,
       'baseline_reference_is_CTRL_3V3_not_GND':True,'native_GND_and_power_partition_proof_required':True}
    winner['baseline_main_GND_missing_coupled_margin_area_mm2']=core.difference(plane).area
    break
out={'status':'JOINT_PLAN_REQUIRES_NATIVE_REFERENCE_AND_IMPEDANCE_CHECKS'if winner else'NO_PAIR_PLAN_NO_COPPER_APPLIED',
     'baseline_sha256':c.sha,'candidate':winner,'rejected_candidates':failures,'all_old_copper_preserved':True,
     'impedance_or_USB_compliance_accepted':False,'hardware_accepted':False}
(D/'pair-plan.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({'found':bool(winner),'rejected':len(failures),'candidate':winner},indent=2))
