"""Strictly enumerated rigid placement changes; all other geometry stays invariant."""
import json,math
from pathlib import Path
path=Path(__file__).resolve().parents[1]/'evidence/controller-cap-placement.json'
record=json.loads(path.read_text()) if path.exists() else {}
moves={m['name']:m for m in record.get('moves',[])} if record.get('status')=='ACCEPTED_LAYOUT_CHANGE' else {}
def expected_center(key,xy):
 name,pin=key
 if name not in moves:return xy
 m=moves[name];p=next(p for p in m['pins'] if p['pin']==pin);assert math.dist(xy,p['old_center'])<1e-6,('Unexpected prior placement',key)
 return tuple(p['new_center'])
def expected_geometry(key,g):
 typ,name,pin=key[:3]
 if name not in moves:return g
 assert typ=='pcb_smtpad' and g['shape']=='rect' and g['rotation']==0,('Unqualified geometry change',key)
 q=(moves[name]['new_rotation']-moves[name]['old_rotation'])/90;assert q==int(q)
 out=dict(g);out['x'],out['y']=[round(v,7) for v in expected_center((name,pin),(g['x'],g['y']))]
 if int(q)%2:out['width'],out['height']=g['height'],g['width']
 return out
