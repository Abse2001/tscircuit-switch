"""Opposite-layer fences require a real intermediate via; endpoints are clear."""
from shapely.geometry import Point,LineString
from local_copper_router_via_endpoints import solve
objects=[{'kind':'wire','id':'inner1-fence','g':LineString([(-.6,-1.5),(-.6,1.5)]).buffer(.05),'layers':{'inner1'},'net':'OTHER'}, {'kind':'wire','id':'bottom-fence','g':LineString([(.6,-1.5),(.6,1.5)]).buffer(.05),'layers':{'bottom'},'net':'OTHER'}]
args=dict(objects=objects,n='SIGNAL',start=(-1.5,0,'bottom'),goal=(1.5,0,'bottom'),layers=['inner1','bottom'],width=.1,bounds=(-2,-1,2,1),step=.1,start_layers=['inner1','bottom'],goal_layers=['inner1','bottom'])
try:solve(**args,maxvias=0)
except RuntimeError:pass
else:raise AssertionError('Crossed both fences without a physical via')
route=solve(**args,maxvias=1)
assert route[0]['layer']=='bottom' and route[-1]['layer']=='inner1'
vias=[v for v in route if v['route_type']=='via'];assert len(vias)==1
v=vias[0];assert v['via_diameter']==.45 and v['via_hole_diameter']==.3
for o in objects:assert Point(v['x'],v['y']).distance(o['g'])>=(.35001 if 'inner1'in o['layers']else .34501)
for a,b in zip(route,route[1:]):
 if a['route_type']==b['route_type']=='wire':assert a['layer']==b['layer']
print('PASS: opposite-layer fences require one actual via; endpoint layer choice preserved')
