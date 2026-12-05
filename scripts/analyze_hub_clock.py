"""Conditional oscillator screen; no extracted parasitics or oscillator simulation."""
from pathlib import Path
import json,hashlib,math,itertools
from shapely.geometry import Polygon,LineString
from shapely.ops import unary_union
R=Path(__file__).resolve().parents[1];d=R/'dist/hub-clock';raw=(d/'circuit.json').read_bytes();plan=json.load(open(R/'evidence/clock/hub/paths.json'));paths=[]
j=json.loads(raw);ns={x['source_net_id']:x['name']for x in j if x['type']=='source_net'};polys=[]
for x in j:
 if x['type']=='pcb_copper_pour'and x['layer']=='inner1'and ns.get(x.get('source_net_id'))=='GND':
  b=x['brep_shape'];polys.append(Polygon([(v['x'],v['y'])for v in b['outer_ring']['vertices']], [[(v['x'],v['y'])for v in h['vertices']]for h in b.get('inner_rings',[])]))
ground=unary_union(polys)
for c in plan['clusters']:
 for p in c['paths']:
  length=sum(math.dist((u['x'],u['y']),(v['x'],v['y']))for u,v in zip(p['route'],p['route'][1:])if u['route_type']==v['route_type']=='wire'and u['layer']==v['layer'])
  unsupported=LineString([(v['x'],v['y'])for v in p['route']]).difference(ground).length if c['net']!='GND'else None
  if unsupported is not None:assert unsupported<1e-8,(p['source'],unsupported)
  paths.append({'inner1_ground_under_signal_centerline_uncovered_mm':unsupported,'net':c['net'],'source':p['source'],'destination':p['destination'],'length_mm':length,'width_mm':p['width_mm'],'vias':sum(q['route_type']=='via'for q in p['route'])})
# CS is per-arm board + hub input/output capacitance. C0 is NOT CS.
loads=[]
for c1,c2,s1,s2 in itertools.product([33*.95,33*1.05], [33*.95,33*1.05], [1,5],[1,5]):loads.append((c1+s1)*(c2+s2)/(c1+s1+c2+s2))
out={'status':'CONDITIONAL_SCREEN_NOT_HARDWARE_ACCEPTANCE','input_sha256':hashlib.sha256(raw).hexdigest(),'clock_hz':24000000,'crystal':'ABM8-24.000MHZ-B2-T C596897','required_parallel_load_pf':18,'load_caps_nominal_pf_each':33,'assumed_cap_tolerance_fraction':.05,'required_symmetric_CS_pf_each_at_nominal_caps':2*18-33,'per_arm_CS_hypothesis_pf':[1,5],'hypothesis_effective_load_min_pf':min(loads),'hypothesis_effective_load_max_pf':max(loads),'all_six_signal_centerlines_over_retained_inner1_ground':True,'plane_projection_is_not_HF_return_or_field_acceptance':True,'parasitics_extracted':False,'crystal_shunt_C0_is_not_per_arm_CS':True,'initial_tolerance_ppm':20,'temperature_stability_ppm':50,'first_year_aging_ppm_at_25C':2,'conditional_sum_ppm':72,'hub_limit_ppm':350,'conditional_remaining_ppm_before_load_drive_and_other_errors':278,'crystal_temperature_option_C':[-20,70],'industrial_temperature_accepted':False,'required_bias_resistor_ohm':1000000,'routes':paths,'capacitor_MPNs':{'legacy_source':'500R07N330JV4T','current_catalog_and_converted_export':'TFCF500G330J1GV001T','supplier_code':'C431659','supplier_raw_title':'500R07N330JV4T','supplier_explicit_legacy_alias_verified':True,'exact_manufacturer_PCN_retrieved':False},'source_cap_values_and_MPN_preserved':True,'required_before_hardware_acceptance':['Normalize release BOM to documented C431659 supplier legacy/current alias; confirm exact manufacturer part specification','Extract board and hub-pin parasitic load; select capacitors using measured/extracted load','Verify negative resistance, startup across supply/temp and crystal drive within manufacturer limits','Measure total frequency error and USB operation on powered prototype'],'hardware_accepted':False};(d/'clock-electrical-screen.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps({k:v for k,v in out.items()if k!='routes'},indent=2))
