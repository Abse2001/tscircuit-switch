"""Geometric/DC bypass comparison; no extracted capacitor/return inductance or PDN acceptance."""
from pathlib import Path
import json,hashlib,math
R=Path(__file__).resolve().parents[1];d=R/'dist/hub-supply-bypass';place=json.load(open(R/'evidence/power/hub-bypass-placement/placement-plan.json'));clusters=json.load(open(R/'evidence/power/hub-bypass-placement/paths.json'))['clusters'];supply=next(c['paths']for c in clusters if c['net']=='HUB_3V3');ground=next(c['paths']for c in clusters if c['net']=='GND');baseline=json.load(open(R/'dist/hub-3v3/circuit.json'));names={x['source_component_id']:x['name']for x in baseline if x['type']=='source_component'};sp={x['source_port_id']:(names.get(x['source_component_id']),x.get('pin_number'))for x in baseline if x['type']=='source_port'};ports={sp[x['source_port_id']]:(x['x'],x['y'])for x in baseline if x['type']=='pcb_port'};scenarios=[]
for label,copper,barrel,etch,temp in [('nominal',35,25,0,20),('thin_hot',25,18,.02,85)]:
 rho=1.724e-8*(1+.00393*(temp-20));caps=[]
 for m in place['moves']:
  parts=[next(p for p in pp if p['source'][0]==m['name'])for pp in [supply,ground]];legs=[]
  for p in parts:
   rr=ll=0.;nv=0
   for a,b in zip(p['route'],p['route'][1:]):
    if a['route_type']==b['route_type']=='wire'and a['layer']==b['layer']:
     length=math.dist((a['x'],a['y']),(b['x'],b['y']));ll+=length;rr+=rho*length*1e-3/((a['width']-etch)*1e-3*copper*1e-6)
    elif a['route_type']=='via':nv+=1;rr+=rho*.0016/(math.pi*((.00015+barrel*1e-6)**2-.00015**2))
   legs.append({'source':p['source'],'length_mm':ll,'width_mm':p['width_mm'],'full_1_6mm_barrels_charged':nv,'R_ohm':rr})
  nearest=min((math.dist(ports[('U10',m['pin'])],ports[(f'C{n}',1)]),f'C{n}')for n in range(100,107))
  caps.append({'old_nearest_of_seven_capacitors':nearest[1],'old_nearest_cap_pin_straight_distance_mm':nearest[0],'assigned_name_comparison_is_not_prior_electrical_assignment':True,'capacitor':m['name'],'hub_pin':m['pin'],'old_straight_distance_mm':m['old_power_pad_pin_straight_mm'],'new_straight_distance_mm':m['new_power_pad_pin_straight_mm'],'legs':legs,'partial_supply_plus_local_ground_R_ohm':sum(x['R_ohm']for x in legs),'assumed_comparison_current_A':.1,'hypothetical_partial_drop_V':sum(x['R_ohm']for x in legs)*.1})
 scenarios.append({'name':label,'outer_copper_um':copper,'barrel_plating_um':barrel,'etch_loss_mm':etch,'temperature_C':temp,'capacitors':caps})
out={'status':'CONDITIONAL_GEOMETRY_DC_COMPARISON_ONLY','input_sha256':hashlib.sha256((d/'circuit.json').read_bytes()).hexdigest(),'scenarios':scenarios,'nominal_capacitance_each_F':1e-7,'effective_capacitance_ESR_ESL_and_PDN_extracted':False,'no_measured_resonance_or_HF_improvement_claimed':True,'remaining_core_supply_local_1uF_requirement':True,'C102_supply_two_vias_requires_further_escape_review':True,'limits':['Comparison current is arbitrary, not a DC load of a bypass capacitor or accepted pin-current allocation','Ground-plane spreading, actual hub return geometry, parallel existing power routes and source impedance excluded','Full1.6mm via barrels conservatively charged; no fabricated stack acceptance','Shorter pad distance does not establish low HF impedance, effective capacitance, ringing or startup behavior','Manufacturer recommends local1uF plus0.1uF at core supply pin24; distant10uF bulk is not claimed equivalent'],'manufacturer_checklist':'https://ww1.microchip.com/downloads/en/DeviceDoc/USB2517-Hardware-Design-Checklist-00004211.pdf','hardware_accepted':False};(d/'bypass-electrical-screen.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps({'input_sha256':out['input_sha256'],'caps':7,'two_via_core_branch_unqualified':True,'local_core_1uF_pending':True,'hardware_accepted':False}))
