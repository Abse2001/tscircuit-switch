"""Bounded exceptions for the four documented AUDIO_DAC_R branch replacements.
Historical checks remain strict unless the caller explicitly enables this rework.
"""
from pathlib import Path
import collections,json,hashlib
r=Path(__file__).resolve().parents[1]
def trace_counts(j):
 return collections.Counter(json.dumps([{k:v for k,v in p.items() if k not in ['start_pcb_port_id','end_pcb_port_id']} for p in t['route']],sort_keys=True) for t in j if t['type']=='pcb_trace')
def via_counts(j):
 return collections.Counter(json.dumps({k:x[k] for k in ['x','y','hole_diameter','outer_diameter','layers']},sort_keys=True) for x in j if x['type']=='pcb_via')
def specification():
 raw=(r/'evidence/audio/intentional-dac-r-rework.json').read_bytes()
 assert hashlib.sha256(raw).hexdigest()=='395671e4135c52929243d927c1a606a9211f1fa4a4fcc43b9f74ea2c20635444','Audio rework exception was changed'
 spec=json.loads(raw);assert spec['baseline_sha256']=='7807b9d4101cf95278bfb1d18cddd64a1369d17b71711f732b505c83e50a4f49'
 return spec
def allowed_trace_counts(before,enabled=False):
 if not enabled:return collections.Counter()
 spec=specification();allowed=collections.Counter(json.dumps(route,sort_keys=True) for route in spec['prior_trace_routes'])
 assert sum(allowed.values())==4 and not allowed-trace_counts(before),'Only the exact four baseline audio branches may change'
 return allowed
def allowed_via_counts(before,enabled=False):
 if not enabled:return collections.Counter()
 allowed=allowed_trace_counts(before,True);spec=specification()
 positions={(p['x'],p['y']) for route in spec['prior_trace_routes'] for p in route if p['route_type']=='via'}
 for t in before:
  if t['type']=='pcb_trace' and json.dumps([{k:v for k,v in p.items() if k not in ['start_pcb_port_id','end_pcb_port_id']} for p in t['route']],sort_keys=True) not in allowed:
   positions-={(p['x'],p['y']) for p in t['route'] if p['route_type']=='via'}
 return via_counts([v for v in before if v['type']=='pcb_via' and (v['x'],v['y']) in positions])
