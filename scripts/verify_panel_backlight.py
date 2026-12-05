"""Verify isolated topology and conditional current/power margins, not acceptance."""
from pathlib import Path
import hashlib, itertools, json, math

R = Path(__file__).resolve().parents[1]
D = R/'evidence/display/backlight-driver'
raw = (R/'dist/panel-backlight/circuit.json').read_bytes()
j = json.loads(raw)
assert hashlib.sha256((R/'dist/hub-control-escape/circuit.json').read_bytes()).hexdigest() == 'e77e41647b79cbe31c50716bfba84aad48ca7a3ec3538bb9aa1fb19a025fed19'
assert not [x for x in j if x['type'].endswith('_error') or x['type'] in ['pcb_trace','pcb_via']]
components = {x['source_component_id']:x for x in j if x['type']=='source_component'}
by_name = {x['name']:x for x in components.values()}
assert len(components)==8
for ref,mpn in {'U196':'TPS61165DBVR','L196':'SWPA6045S220MT',
 'D196':'SS16-PEC','C1960':'GRM31CR71H475KA12L','C1961':'GRM31CR71H475KA12L',
 'C1962':'TCC0603X7R224K500CT','R1960':'RC0603FR-071R5L'}.items():
    assert by_name[ref]['manufacturer_part_number']==mpn
assert math.isclose(by_name['R1960']['resistance'],1.5)
ns={x['source_net_id']:x['name'] for x in j if x['type']=='source_net'}
ports={x['source_port_id']:(components[x['source_component_id']]['name'],x['pin_number'])
       for x in j if x['type']=='source_port'}
members={}
for t in j:
    if t['type']=='source_trace':
        for n in t.get('connected_source_net_ids',[]):
            members.setdefault(ns[n],set()).update(ports[p] for p in t.get('connected_source_port_ids',[]))
expected={
 'BL_PROTECTED_5V_BOUNDARY':{('U196',1),('L196',1),('C1960',1)},
 'BL_CTRL_DISABLED':{('U196',2),('R1961',1)},
 'BL_SW':{('U196',3),('L196',2),('D196',2)},
 'BL_COMP':{('U196',5),('C1962',1)},
 'BL_LED_A_BOUNDARY':{('D196',1),('C1961',1)},
 'BL_LED_K_SENSE_BOUNDARY':{('U196',6),('R1960',1)},
 'GND':{('U196',4),('C1960',2),('C1961',2),('C1962',2),('R1960',2),('R1961',2)}}
assert members==expected,(members,expected)
current=[]
for vref,tolerance,temp,tc_sign in itertools.product([.196,.204],[-.01,.01],[-40,25,125],[-1,1]):
    resistor=1.5*(1+tolerance)*(1+tc_sign*.0002*abs(temp-25))
    current.append({'Vref_V':vref,'resistor_tolerance':tolerance,'assumed_local_resistor_C':temp,
                    'resistance_ohm':resistor,'sense_current_A':vref/resistor,
                    'sense_power_W':vref*vref/resistor})
imax=max(x['sense_current_A'] for x in current)
assert imax<.180
corners=[]
for vin,vled,vf,eff,L,fs in itertools.product([4.75,5.25],[9,10.2],[.3,.7],
                                             [.75,.9],[22e-6*.8*.7,22e-6*1.2],[1e6,1.5e6]):
    vout=vled+.204
    duty=1-vin/(vout+vf)
    ripple=vin*duty/(L*fs)
    il=vout*imax/(vin*eff)
    peak=il+ripple/2
    # Efficiency is assumed, not derived from the selected diode/FET/inductor.
    corners.append({'Vin_V':vin,'assumed_LED_V':vled,'assumed_diode_V':vf,
                    'assumed_efficiency':eff,'assumed_effective_L_H':L,'frequency_Hz':fs,
                    'idealized_duty':duty,'ripple_A':ripple,'average_inductor_A':il,
                    'peak_inductor_A':peak,'below_0p96A_minimum_switch_limit':peak<.96})
assert all(x['below_0p96A_minimum_switch_limit'] and x['idealized_duty']<.90 for x in corners)
cad=json.loads((D/'placed-meshes.json').read_text())
assert cad['input_sha256']==hashlib.sha256(raw).hexdigest() and cad['actual_placed_meshes_loaded']==8
out={'status':'ISOLATED_DEFAULT_OFF_TOPOLOGY_AND_CONDITIONAL_SCREEN_PASS',
 'input_sha256':hashlib.sha256(raw).hexdigest(),'parts':8,'tracks':0,'vias':0,
 'exact_endpoint_sets_checked':True,'CTRL_only_pull_down_no_MCU_driver':True,
 'LED_K_only_FB_and_sense_resistor':True,'nominal_sense_A':.2/1.5,
 'conditional_sense_min_A':min(x['sense_current_A'] for x in current),
 'conditional_sense_max_A':imax,'conditional_resistor_power_max_W':max(x['sense_power_W'] for x in current),
 'feedback_bias_maximum_qualified':False,'resistor_thermal_derating_qualified':False,
 'sense_corners':current,'boost_corners':corners,
 'boost_corner_count':len(corners),'maximum_conditional_peak_A':max(x['peak_inductor_A'] for x in corners),
 'inductor_bias_curve_efficiency_and_stability_qualified':False,
 'shutdown_is_output_isolation':False,'open_LED_SW_trip_range_V':[37,39],
 'open_LED_and_short_panel_fault_safety_qualified':False,
 'effective_capacitance_and_transients_qualified':False,
 'carrier_modified':False,'hardware_accepted':False,'order_ready':False}
(D/'review.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({k:v for k,v in out.items() if k not in ['sense_corners','boost_corners']},indent=2))
