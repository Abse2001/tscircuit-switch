"""Check exact connector translation and preservation of all other accepted copper."""
import collections,hashlib,json,sys
from pathlib import Path
R=Path(__file__).resolve().parents[1];d=R/(sys.argv[1] if len(sys.argv)>1 else 'dist/display-connector-relocation');baseline=R/'dist/fabrication-via-rework/circuit.json';old=json.loads(baseline.read_bytes());raw=(d/'circuit.json').read_bytes();new=json.loads(raw);plan=json.load(open(R/'evidence/display-relocation/placement-plan.json'));dx,dy=[b-a for a,b in zip(plan['old_xy'],plan['new_xy'])]
# IDs are not trusted for pin/net equivalence.
def view(rows):
 cs={x['source_component_id']:x for x in rows if x['type']=='source_component'};ns={x['source_net_id']:x['name'] for x in rows if x['type']=='source_net'};sp={x['source_port_id']:(cs.get(x['source_component_id'],{'name':x['source_component_id']})['name'],str(x.get('pin_number', x.get('name')))) for x in rows if x['type']=='source_port'};pp={x['pcb_port_id']:sp[x['source_port_id']] for x in rows if x['type']=='pcb_port'};st={x['source_trace_id']:x for x in rows if x['type']=='source_trace'};tn={}
 def names(t):
  s=t.get('source_trace_id');return tuple(sorted(ns[n] for n in st.get(s,{}).get('connected_source_net_ids',[]))) if s not in ns else (ns[s],)
 traces=collections.Counter();vias=collections.Counter();excluded=[]
 for t in rows:
  if t['type']!='pcb_trace':continue
  n=names(t);assert n;tn[t['pcb_trace_id']]=n
  if n in [('LCD_VCOM',),('LCD_LED_A',),('LCD_LED_K',)]:excluded.append((n,t));continue
  for a,b in zip(t['route'],t['route'][1:]):
   if a['route_type']==b['route_type']=='wire' and a['layer']==b['layer'] and (a['x'],a['y'])!=(b['x'],b['y']):
    traces[(n,a['layer'],a['width'],b['width'],*sorted(((a['x'],a['y']),(b['x'],b['y']))))]+=1
 for v in rows:
  if v['type']=='pcb_via':
   n=tn.get(v.get('pcb_trace_id'),(ns.get(v.get('source_net_id')),));assert n!=(None,)
   if n in [('LCD_VCOM',),('LCD_LED_A',),('LCD_LED_K',)]:continue
   vias[(n,v['x'],v['y'],v['hole_diameter'],v['outer_diameter'],tuple(v['layers']))]+=1
 pads={};components={};ports={};netlist=collections.Counter()
 for x in rows:
  if x['type'] in ['pcb_smtpad','pcb_plated_hole']:
   key=pp.get(x.get('pcb_port_id'),(cs[next(c['source_component_id'] for c in rows if c['type']=='pcb_component' and c['pcb_component_id']==x['pcb_component_id'])]['name'],x.get('pcb_smtpad_id',x.get('pcb_plated_hole_id'))))
   q={k:v for k,v in x.items() if not k.endswith('_id')};pads[key]=q
  if x['type']=='pcb_component':components[cs.get(x['source_component_id'],{'name':x['source_component_id']})['name']]={k:v for k,v in x.items() if not k.endswith('_id') and k not in ['display_offset_x','display_offset_y']}
  if x['type']=='source_port':ports[sp[x['source_port_id']]]={k:v for k,v in x.items() if not k.endswith('_id')}
  if x['type']=='source_trace':netlist[(tuple(sorted(sp[p] for p in x.get('connected_source_port_ids',[]))),tuple(sorted(ns[n] for n in x.get('connected_source_net_ids',[]))))]+=1
 return pads,components,ports,netlist,traces,vias,excluded
def specs(rows):
 return {x['name']:{k:v for k,v in x.items() if not k.endswith('_id')} for x in rows if x['type']=='source_component'}
def board_spec(rows):
 return [{k:v for k,v in x.items() if not k.endswith('_id')} for x in rows if x['type']=='pcb_board']
def equal(a,b):
 if isinstance(a,dict):return a.keys()==b.keys() and all(equal(a[k],b[k]) for k in a)
 if isinstance(a,(list,tuple)):return len(a)==len(b) and all(equal(x,y) for x,y in zip(a,b))
 if isinstance(a,(int,float)) and isinstance(b,(int,float)):return abs(a-b)<1e-10
 return a==b
if __name__=='__main__':
 assert specs(old)==specs(new) and board_spec(old)==board_spec(new),'Changed real part specifications or board'
 A,B=view(old),view(new);assert A[2:6]==B[2:6],'Changed pinout/netlist or non-display copper';assert A[0].keys()==B[0].keys();count=0
 for key,pad in A[0].items():
  expected=pad.copy()
  if key[0]=='J120':expected['x']+=dx;expected['y']+=dy;count+=1
  assert equal(expected,B[0][key]),('Unexpected pad change',key)
 assert count==52
 for name,pc in A[1].items():
  expected=pc.copy()
  if name=='J120':
   for k in ['center','footprint_origin']:expected[k]={'x':pc[k]['x']+dx,'y':pc[k]['y']+dy}
  assert equal(expected,B[1][name]),('Unexpected component change',name)
 assert collections.Counter(n for n,t in A[6])==collections.Counter(n for n,t in B[6])==collections.Counter({('LCD_VCOM',):1,('LCD_LED_A',):1,('LCD_LED_K',):1})
 sha=hashlib.sha256(raw).hexdigest();checks=json.load(open(d/'independent-checks.json'));ground=json.load(open(d/'ground-islands.json'));audit=json.load(open(d/'inner-via-clearance.json'));accept=json.load(open(d/'acceptance.json'));assert all(x['input_sha256']==sha for x in [checks,ground,audit]);assert accept['selected_nets']==149 and accept['selected_pcb_ports']==740 and accept['phase_candidate_passes'];assert ground['ground_ports']==343 and ground['disconnected_ground_ports']==0 and audit['below_requirement_pairs']==0
 report={'status':'PASS','input_sha256':sha,'baseline_sha256':hashlib.sha256(baseline.read_bytes()).hexdigest(),'pads_rigidly_translated':count,'connector':'J120','translation_mm':[dx,dy],'changed_trace_nets':['LCD_LED_A','LCD_LED_K','LCD_VCOM'],'other_copper_exactly_preserved':True,'source_pinout_netlist_unchanged':True,'ground_ports_connected':343,'below_inner_drill_clearance_requirement':0,'mechanical_fit_accepted':False,'hardware_accepted':False}
 (d/'bounded-relocation-verification.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report))
