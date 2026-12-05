"""Nominal bulk addition and conditional branch resistance, not hardware acceptance."""
from pathlib import Path
import json,hashlib,math
R=Path(__file__).resolve().parents[1];d=R/'dist/hub-local-bulk';plan=json.load(open(R/'evidence/power/hub-local-bulk/paths.json'));power=next(c['paths']for c in plan['clusters']if c['net']=='HUB_3V3');ground=next(c['paths']for c in plan['clusters']if c['net']=='GND');assert power[0]['destination']==['U10',24]
scenarios=[]
for name,copper,barrel,etch,temp in [('nominal',35,25,0,20),('thin_hot',25,18,.02,85)]:
 rho=1.724e-8*(1+.00393*(temp-20));caps=[]
 for part in ['C112','C113']:
  legs=[]
  for pp in [power,ground]:
   p=next(p for p in pp if p['source'][0]==part);length=rr=0.;nv=0
   for a,b in zip(p['route'],p['route'][1:]):
    if a['route_type']==b['route_type']=='wire'and a['layer']==b['layer']:
     ll=math.dist((a['x'],a['y']),(b['x'],b['y']));length+=ll;rr+=rho*ll*1e-3/((a['width']-etch)*1e-3*copper*1e-6)
    elif a['route_type']=='via':nv+=1;rr+=rho*.0016/(math.pi*((.00015+barrel*1e-6)**2-.00015**2))
   legs.append({'source':p['source'],'destination':p['destination'],'wire_length_mm':length,'width_mm':p['width_mm'],'full_1_6mm_barrels_charged':nv,'R_ohm':rr})
  caps.append({'part':part,'nominal_F':1e-6,'legs':legs,'partial_series_R_ohm':sum(p['R_ohm']for p in legs),'hypothetical_comparison_current_A':.1,'comparison_drop_V':sum(p['R_ohm']for p in legs)*.1})
 scenarios.append({'name':name,'outer_copper_um':copper,'barrel_plating_um':barrel,'etch_loss_mm':etch,'temperature_C':temp,'capacitors':caps})
out={'status':'NOMINAL_CAPACITANCE_AND_CONDITIONAL_DC_ONLY','input_sha256':hashlib.sha256((d/'circuit.json').read_bytes()).hexdigest(),'supplier_part':'CL10A105KB8NNNC C15849 1uF50V X5R0603 +/-10%','core_target':'C112 directly routed to U10pin24, in parallel with existing100nF C102 through HUB3V3','analog_shared_bulk':'C113 on HUB3V3 near left VDDA33 bypass group','nominal_one_uF_parts_added':2,'effective_C_over_DC_bias_temperature_aging_frequency_verified':False,'core_power_branch_two_vias_unqualified':True,'scenarios':scenarios,'limits':['Arbitrary100mA comparison is not a capacitor DC load or accepted transient allocation','Ground-plane/hub return, source impedance, existing parallel copper and capacitor ESR/ESL excluded','Full1.6mm barrel charge is conservative; fabricated stack/plating unaccepted','Local part placement and nominal1uF do not prove PDN impedance, regulator stability, startup or hardware operation','Supplier stock/assembly availability and final BOM acceptance remain open'],'hardware_accepted':False};(d/'bulk-electrical-screen.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps({'input_sha256':out['input_sha256'],'nominal_added':2,'effective_C_PDN_hardware_accepted':False}))
