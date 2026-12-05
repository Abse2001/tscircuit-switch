"""Select only phase nets whose complete historical endpoint sets are placed."""
from pathlib import Path
import json,collections
ROOT=Path(__file__).resolve().parents[1]
def nets(path):
 d=json.loads(path.read_text());cs={c['source_component_id']:c for c in d if c['type']=='source_component'};ps={p['source_port_id']:p for p in d if p['type']=='source_port'};ns={n['source_net_id']:n['name'] for n in d if n['type']=='source_net'};out=collections.defaultdict(set)
 for t in d:
  if t['type']=='source_trace':
   for nid in t.get('connected_source_net_ids',[]):
    for pid in t.get('connected_source_port_ids',[]):
     if pid in ps and ps[pid]['source_component_id'] in cs:
      p=ps[pid];out[ns[nid]].add((cs[p['source_component_id']]['name'],p['pin_number']))
 return d,cs,out
history,hc,hn=nets(ROOT/'evidence/schematic-406.circuit.json')
current,cc,cn=nets(ROOT/'dist/placement-ready/circuit.json' if (ROOT/'dist/placement-ready/circuit.json').exists() else ROOT/'dist/native-roundtrip.circuit.json')
phases=[('hub-straps',[n for n in sorted(cn) if n.startswith('HUB_STRAP_')]+['HUB_RBIAS','HUB_RESET_N']),('local-haptic-control',['HAPTIC_LEFT_REG','HAPTIC_RIGHT_REG','HAPTIC_LEFT_SCL','HAPTIC_LEFT_SDA','HAPTIC_RIGHT_SCL','HAPTIC_RIGHT_SDA']),('headphone-local-feedback',['HP_CN','HP_CP','HP_L_AC','HP_L_NEG','HP_L_OUT','HP_R_AC','HP_R_NEG','HP_R_OUT','HP_UNMUTE','HP_VSS','HP_LDO_EN'])]
buttons=[n for n in sorted(cn) if n.startswith('CTRL_BTN_') and cn[n]==hn.get(n)]
for i in range(0,len(buttons),6):phases.append((f'control-buttons-{i//6+1}',buttons[i:i+6]))
display_path=ROOT/'evidence/display/connector-placement.json'
display_expected={}
if display_path.exists():
 for c in json.loads(display_path.read_text())['components']:
  for pin,net in c['pin_nets'].items():display_expected.setdefault(net,set()).add((c['name'],int(pin)))
 local=['LCD_LED_A','LCD_LED_K','LCD_VCOM','CTP_VDD']
 phases.append(('display-connector-local-ties',local))
plan=[]
for i,(name,selected) in enumerate(phases):
 endpoints=[]
 for net in selected:
  expected=display_expected[net] if net in display_expected else hn[net]
  assert cn[net]==expected and len(cn[net])>=2,('Incomplete endpoint coverage',net)
  # Select every endpoint so all source traces belonging to a named net are assigned.
  endpoints.extend(f'.{ref} > .pin{pin}' for ref,pin in sorted(cn[net]))
 plan.append({'name':name,'phaseIndex':i,'nets':selected,'connections':endpoints})
(ROOT/'evidence/routing-plan.json').write_text(json.dumps({'autorouter':'default; no override','phases':plan,'remaining':'Unselected connections remain explicitly unrouted; no all-board readiness claim'},indent=2)+'\n')
placed={c['name'] for c in cc.values()}
missing=[{'name':c['name'],'mpn':c.get('manufacturer_part_number'),'type':c['ftype']} for c in hc.values() if c['name'] not in placed]
report={'ready_for_complete_routing':False,'historical_missing_components':missing,'missing_count':len(missing),'note':'Historical schematic includes superseded power circuitry: classify and replace it, do not blindly restore it. Selected phases have complete historical pin endpoint coverage, which is not electrical qualification.','selected_net_count':sum(len(p['nets']) for p in plan),'selected_phases':plan,'open_work':['Complete and qualify one-cell power path','Restore missing current-design circuitry and placements','Check imported footprints, module mating and high-speed constraints','Route remaining phases and verify connectivity/clearance on the complete layout']}
(ROOT/'dist/routing-readiness.json').write_text(json.dumps(report,indent=2)+'\n')
s=(ROOT/'index.tsx').read_text();start='    {/* ROUTING_PHASES_BEGIN */}';end='    {/* ROUTING_PHASES_END */}'
if start in s:s=s[:s.index(start)]+s[s.index(end)+len(end):]
block=start+'\n'+'\n'.join('    <autoroutingphase name="'+p['name']+'" phaseIndex={'+str(p['phaseIndex'])+'} connections={'+json.dumps(p['connections'])+'} />' for p in plan)+'\n'+end+'\n'
assert s.count('</board>')==1
s=s.replace('</board>',block+'</board>')
(ROOT/'index.tsx').write_text(s)
print(json.dumps({'phases':len(plan),'selected_nets':report['selected_net_count'],'historical_missing_components':len(missing)}))
