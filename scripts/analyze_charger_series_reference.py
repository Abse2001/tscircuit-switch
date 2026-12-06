"""Native pin/BOM proof and explicitly conditional startup-reference arithmetic."""
from pathlib import Path
from itertools import product
import json,hashlib,collections,math
R=Path(__file__).resolve().parents[1];D=R/'dist/charger-series-reference';E=R/'evidence/power/charger-series-reference';checks={};parts={}
expected={('U2040',1):'CHG_REGN_BOUNDARY',('U2040',2):'CHG_LIMIT_1V25_REVIEW',('U2040',3):'GND',('C2040',1):'CHG_REGN_BOUNDARY',('C2040',2):'GND',('C2041',1):'CHG_LIMIT_1V25_REVIEW',('C2041',2):'GND',('R2041',1):'CHG_LIMIT_1V25_REVIEW',('R2041',2):'CHG_LIMIT_MID_REVIEW',('R2042',1):'CHG_LIMIT_MID_REVIEW',('R2042',2):'CHG_ILIM_HIZ_REVIEW',('R2043',1):'CHG_LIMIT_1V25_REVIEW',('R2043',2):'CHG_ILIM_HIZ_REVIEW',('R2044',1):'CHG_ILIM_HIZ_REVIEW',('R2044',2):'GND'}
for mode in ['schematic','pcb']:
 raw=(D/(mode+'.circuit.json')).read_bytes();j=json.loads(raw);cs={q['source_component_id']:q for q in j if q['type']=='source_component'};ns={q['source_net_id']:q['name']for q in j if q['type']=='source_net'};actual={}
 for p in [q for q in j if q['type']=='source_port']:
  nets={ns[n]for q in j if q['type']=='source_trace'and p['source_port_id']in q.get('connected_source_port_ids',[])for n in q.get('connected_source_net_ids',[])};actual[(cs[p['source_component_id']]['name'],p['pin_number'])]=nets
 assert actual=={p:{n}for p,n in expected.items()};parts={q['name']:q for q in cs.values()};assert len(parts)==7 and parts['U2040']['manufacturer_part_number']=='REF3312AIDBZR'and parts['U2040']['supplier_part_numbers']['jlcpcb']==['C183104'];assert not[q for q in j if q['type'].endswith('_error')]
 for ref,val,sku in [('R2041',1000,'C11702'),('R2042',1000,'C11702'),('R2043',47000,'C25792'),('R2044',10000,'C25744')]:assert parts[ref]['resistance']==val and parts[ref]['supplier_part_numbers']['jlcpcb']==[sku]
 for ref in ['C2040','C2041']:assert parts[ref]['capacitance']==1e-6 and parts[ref]['supplier_part_numbers']['jlcpcb']==['C15849']
 if mode=='pcb':assert sum(q['type']=='pcb_smtpad'for q in j)==15 and sum(q['type']=='cad_component'for q in j)==7
 checks[mode]={'input_sha256':hashlib.sha256(raw).hexdigest(),'native_errors':0}
sha=checks['pcb']['input_sha256'];cad=json.loads((E/'placed-meshes.json').read_text());assert cad['input_sha256']==sha and cad['actual_placed_meshes_loaded']==7 and cad['failed_mesh_loads']==0
vals=[parts[n]['resistance']for n in ['R2041','R2042','R2043','R2044']]
def dc(vref,r,leak):
 top=1/(1/(r[0]+r[1])+1/r[2]);bottom=r[3];req=1/(1/top+1/bottom);return (vref/top-leak)*req,top,req
nominal,top,req=dc(1.25,vals,0)
# Full-span box-drift allowance, not an assumed local 30ppm/degree slope.
# Line/load bounds are specified at25C; their reuse at full temperature below
# is a design allowance, not a published full-temperature maximum.
initial=.0015;box_drift=165*30e-6;line_allowance=3.8*50e-6;load_allowance=.2*50e-6
screens={}
for name,error in [('25C_static',initial+line_allowance+load_allowance),('full_temperature_conditional',initial+box_drift+line_allowance+load_allowance)]:
 rows=[]
 for res_signs,ref_sign,leak in product(product([-.01,.01],repeat=4),[-1,1],[-1.5e-6,1.5e-6]):
  rr=[r*(1+s)for r,s in zip(vals,res_signs)];vref=1.25*(1+error*ref_sign);v,t,z=dc(vref,rr,leak);rows.append({'ILIM_V':v,'reference_V':vref,'divider_input_A':(vref-v)/t,'R_signs':res_signs,'pin_leakage_A':leak})
 low=min(rows,key=lambda q:q['ILIM_V']);high=max(rows,key=lambda q:q['ILIM_V']);assert low['ILIM_V']>1 and high['ILIM_V']<1.08
 screens[name]={'corners':len(rows),'reference_fractional_error_allowance':error,'ILIM_min_V':low['ILIM_V'],'ILIM_max_V':high['ILIM_V'],'maximum_divider_input_A':max(q['divider_input_A']for q in rows),'minimum_margin_to_1V_V':low['ILIM_V']-1,'minimum_margin_to_1p08V_V':1.08-high['ILIM_V'],'unqualified_reference_positive_error_headroom_V':(1.08-high['ILIM_V'])*(top+vals[3])/vals[3],'low_corner':low,'high_corner':high,'full_hardware_guarantee':False}
# Native-derived resistor-fault arithmetic with ideal settled reference only.
faults=[]
for name,rr,vref in [('R2041_open',[math.inf,*vals[1:]],1.25),('R2042_open',[vals[0],math.inf,*vals[2:]],1.25),('R2043_open',[*vals[:2],math.inf,vals[3]],1.25),('R2041_short',[0,*vals[1:]],1.25),('R2042_short',[vals[0],0,*vals[2:]],1.25),('R2044_open',[*vals[:3],math.inf],1.25)]:
 v,_,_=dc(vref,rr,0);faults.append({'fault':name,'ideal_settled_ILIM_V':v,'classification':'HiZ_expected'if v<.75 else'100mA_ADC_bin_nominal'if 1<v<1.08 else'UNSAFE_OR_UNQUALIFIED_above_bootstrap_window'})
faults += [{'fault':'R2043_short_or_REF_output_high_at1p25V','ideal_settled_ILIM_V':1.25,'classification':'UNSAFE_above_bootstrap_window'},{'fault':'R2044_short_or_REF_output_grounded','ideal_settled_ILIM_V':0,'classification':'HiZ_expected'},{'fault':'REF_IN_to_OUT_short','ideal_ILIM_range_at_REGN4p6_to5p2V':[dc(v,vals,0)[0]for v in [4.6,5.2]],'classification':'UNSAFE_above_bootstrap_window_and_partly_outside4V_regulation_range'}]
spice=json.loads((E/'spice-review.json').read_text());assert spice['input_sha256']==sha and len(spice['cases'])==11 and spice['unmodified_vendor_model']
carrier=(R/'dist/usb-length-tuning/circuit.json').read_bytes();carrier_sha=hashlib.sha256(carrier).hexdigest();assert carrier_sha=='4e3fa9959d523a8a80e58b17eaeee4364f7614ff13c2fc5da7d3b0da0a94067b'
out={'status':'PASS_ISOLATED_GRAPH_MESHES_AND_CONDITIONAL_REFERENCE_SCREENS_NOT_CHARGER_STARTUP_ACCEPTANCE','checks':checks,'components':7,'conductive_pads':15,'actual_meshes_loaded':7,'top_equivalent_ohm':top,'ILIM_thevenin_ohm':req,'nominal_ILIM_V':nominal,'nominal_divider_current_A':1.25/(top+vals[3]),'full_temp_max_reference_IQ_A':8.5e-6,'screens':screens,'ideal_settled_fault_screens':faults,'fault_safe':False,'nominal_model_cases_solved_without_monitored_warnings':sum(q['status']=='NOMINAL_MODEL_SOLVED_NOT_HARDWARE_ACCEPTANCE'for q in spice['cases']),'unaccepted_model_cases':[q['name']for q in spice['cases']if q['status']=='MODEL_RUN_NOT_ACCEPTED_CONVERGENCE_FAILURE'],'carrier_baseline_sha256':carrier_sha,'carrier_changed':False,'limits':['REGN4.6–5.2V envelope is two datasheet test cases, not a full operating/load guarantee.','REF33 maximum line/load regulation at25C is used as an allowance at temperature; full-temperature entries are typical, not maximum.','1% resistor corners exclude TCR/aging and matched temperature behavior.','BQ25798 ±1.5uA pin leakage is specified at4V, not specifically1.05V; reuse here is a design allowance.','No BQ ILIM ADC error, sample aperture, converter current accuracy at100mA, actual startup timing or system load transient is modeled.','100mA is the minimum programmed ADC/current setting, not guaranteed whole-device or whole-carrier input consumption.','Reference power-up, available REGN gate-drive budget, output/input cap effective values, reverse current, faults and watchdog/current-ramp hardware remain unqualified.','The2011 vendor nominal model predates the2026 reference datasheet; temperature runs are not process-corner acceptance.'],'hardware_accepted':False,'order_ready':False,'goal_status':'ACTIVE'}
(E/'dc-and-graph-review.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps({'native':checks,'nominal_ILIM_V':nominal,'screens':{k:{x:v[x]for x in ['corners','ILIM_min_V','ILIM_max_V']}for k,v in screens.items()},'fault_safe':False,'carrier_changed':False},indent=2))
