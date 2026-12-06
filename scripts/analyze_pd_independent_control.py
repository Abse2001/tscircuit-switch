"""Native graph and conditional DC logic/independent OVLO bounds."""
from pathlib import Path
from itertools import product
import json,hashlib
R=Path(__file__).resolve().parents[1];D=R/'dist/pd-independent-control';E=R/'evidence/usb-pd/independent-control'
raw=(D/'pcb.circuit.json').read_bytes();j=json.loads(raw);sha=hashlib.sha256(raw).hexdigest()
cs={x['source_component_id']:x for x in j if x['type']=='source_component'};ns={x['source_net_id']:x['name']for x in j if x['type']=='source_net'};sp={x['source_port_id']:x for x in j if x['type']=='source_port'}
pn={pid:{ns[n]for t in j if t['type']=='source_trace'and pid in t.get('connected_source_port_ids',[])for n in t.get('connected_source_net_ids',[])}for pid in sp}
ports={(cs[p['source_component_id']]['name'],p['pin_number']):pn[pid]for pid,p in sp.items()};byname={c['name']:c for c in cs.values()}
# The reference/bias/current/slew graph remains the checked parent graph.
parent=json.loads((R/'dist/pd-input-enable/pcb.circuit.json').read_bytes());pcs={x['source_component_id']:x['name']for x in parent if x['type']=='source_component'};pns={x['source_net_id']:x['name']for x in parent if x['type']=='source_net'}
for q in parent:
 if q['type']!='source_port':continue
 ref,pin=pcs[q['source_component_id']],q['pin_number']
 if ref in ['R1987','R1988']or(ref=='U198'and pin in [1,2]):continue
 nets={pns[n]for t0 in parent if t0['type']=='source_trace'and q['source_port_id']in t0.get('connected_source_port_ids',[])for n in t0.get('connected_source_net_ids',[])}
 assert ports[(ref,pin)]==nets,(ref,pin,'parent graph changed')
def check(ref,pin,net):assert ports[(ref,pin)]==({net}if net else set()),(ref,pin,net)
for pin,net in {1:'INPUT_CONTROL_EN',2:'INPUT_OV_SENSE',3:'INPUT_AUXOFF_BOUNDARY',4:'INPUT_FAULT_N_BOUNDARY',5:'RAW_VBUS_BOUNDARY',6:'SWITCHED_VBUS_REVIEW',7:'INPUT_DVDT',8:'GND',9:'INPUT_ILM',10:'INPUT_ITIMER_OPEN'}.items():check('U198',pin,net)
for pin,net in {1:None,2:'PD_SINK_GATE_N_BOUNDARY',3:'GND',4:'INPUT_CONTROL_EN',5:'INPUT_LOGIC_VCC'}.items():check('U200',pin,net)
for ref,a,b in [('R2000','INPUT_BIAS_1V41_REVIEW','INPUT_LOGIC_VCC'),('C2000','INPUT_LOGIC_VCC','GND'),('R2001','INPUT_CONTROL_EN','GND'),('R2002','RAW_VBUS_BOUNDARY','INPUT_OV_SENSE'),('R2003','INPUT_OV_SENSE','GND'),('R1989','INPUT_BIAS_1V41_REVIEW','PD_SINK_GATE_N_BOUNDARY'),('R2010','RAW_VBUS_BOUNDARY','INPUT_BIAS_MID_C'),('R2011','INPUT_BIAS_MID_C','INPUT_BIAS_1V41_REVIEW'),('R2012','INPUT_BIAS_1V41_REVIEW','PD_SINK_GATE_N_BOUNDARY')]:check(ref,1,a);check(ref,2,b)
assert not {'R1987','R1988'}&byname.keys();assert len(cs)==24 and sum(x['type']=='pcb_smtpad'for x in j)==60
assert not any(x['type'].endswith('_error')for x in j)
assert {ref for ref,pin in ports if 'INPUT_OV_SENSE'in ports[(ref,pin)]}=={'U198','R2002','R2003'}
for ref,mpn in {'U198':'TPS259470ARPWR','U199':'TLV431AIDBZR','U200':'SN74AUP1G04DBVR','R2002':'ARG03BTC1004','R2003':'RT0603BRD0757K6L'}.items():assert byname[ref]['manufacturer_part_number']==mpn
for ref,value in {'R1980':4700,'R1981':4700,'R1982':4700,'R1983':4700,'R1984':12000,'R1985':1000,'R1991':1000,'R1986':100000,'R1989':4700,'R1990':6200,'R2000':100,'R2001':100000,'R2002':1000000,'R2003':57600,'R2010':4700,'R2011':4700,'R2012':10000}.items():assert byname[ref]['resistance']==value
def span(v,t):return[v*(1-t),v*(1+t)]
# Resistor temperature coefficients are catalog assumptions, not a completed
# temperature/aging qualification. Reference allowances remain hypothetical.
t=.01+65*100e-6;tp=.001+65*25e-6
bias=[v*(1+(r1+r2+r3)/rb)+iref*(r1+r2+r3)for v,r1,r2,r3,rb,iref in product([1.215-.010,1.265+.010],span(12000,t),span(1000,t),span(1000,t),span(100000,t),[0,.9e-6])]
vbounds=[min(bias),max(bias)]
ranges={k:[float('inf'),-float('inf')]for k in ['logic_VCC_V','EN_high_V','VIL_margin_V','VIH_margin_V','EN_load_A','reference_cathode_A','OV_trip_V','OV_release_V']}
def put(k,v):ranges[k]=[min(ranges[k][0],v),max(ranges[k][1],v)]
cases=0
for vb,rs,rpd,icc,ien,rpull,ipd,ii in product(vbounds,span(100,t),span(100000,t),[.9e-6,100.9e-6],[-.1e-6,.1e-6],span(4700*10000/(4700+10000),t),[0,10e-6],[-.5e-6,.5e-6]):
 load=vb/rpd+max(ien,0);vcc=vb-rs*(icc+load);voh=vcc-.1;high=vb-(ipd+ii)*rpull
 for k,v in [('logic_VCC_V',vcc),('EN_high_V',voh),('VIL_margin_V',.35*vcc-.4),('VIH_margin_V',high-.65*vcc),('EN_load_A',load)]:put(k,v)
 for rbias,vin,pdvol in product(span(4700,t),[4.1,22],[0,.4]):
  # Three equal 9.4k branches in parallel. Bounds put every arm at the same
  # conservative tolerance endpoint; other arm combinations lie within them.
  incoming=1.5*(vin-vb)/rbias;feedback=(1.265+.010)/min(span(100000,t))+.9e-6
  put('reference_cathode_A',incoming-feedback-icc-load-(vb-pdvol)/rpull)
  put('reference_cathode_A',incoming-feedback-icc-load-ipd-ii)
 cases+=1
for rt,rb,leak in product(span(1e6,tp),span(57600,tp),[-.1e-6,.1e-6]):
 for threshold in [1.183,1.223]:put('OV_trip_V',threshold*(1+rt/rb)+leak*rt)
 for threshold in [1.076,1.116]:put('OV_release_V',threshold*(1+rt/rb)+leak*rt)
checks={'logic_supply_within_1p1_to_1p95V_threshold_table':ranges['logic_VCC_V'][0]>=1.1 and ranges['logic_VCC_V'][1]<=1.95,'EN_high_exceeds_1p223V':ranges['EN_high_V'][0]>1.223,'output_load_within_20uA_VOH_spec':ranges['EN_load_A'][1]<20e-6,'PD_low_meets_logic_VIL':ranges['VIL_margin_V'][0]>0,'PD_released_meets_logic_VIH':ranges['VIH_margin_V'][0]>0,'off_EN_0p1V_below_shutdown':.1<.45,'power_off_EN_leakage_below_shutdown':(.6e-6+.1e-6)*max(span(100000,t))<.45,'conditional_reference_cathode_100uA_to_15mA':ranges['reference_cathode_A'][0]>=.0001 and ranges['reference_cathode_A'][1]<=.015,'independent_OVLO_trip_above_21V_hypothesis':ranges['OV_trip_V'][0]>21,'independent_OVLO_trip_below_23V_operating_ceiling':ranges['OV_trip_V'][1]<23}
assert all(checks.values()),(checks,ranges)
# Edge-rate budget is conditional on a local total input capacitance budget.
edge_ns_per_V=max(span(4700*10000/(4700+10000),t))*20e-12/(.35*ranges['logic_VCC_V'][0])*1e9
assert edge_ns_per_V<200,'Conditional 20pF edge budget fails'
out={'status':'CONDITIONAL_DC_INDEPENDENT_EN_AND_OVLO_PASS_TRANSIENTS_UNQUALIFIED','input_sha256':sha,'source_sha256':hashlib.sha256((R/'studies/pd-independent-control.tsx').read_bytes()).hexdigest(),'parts':24,'pads':60,'logic_corner_cases':cases,'bias_V':vbounds,'ranges':ranges,'checks':checks,'basic_resistor_tolerance_plus_TCR_hypothesis':t,'precision_resistor_tolerance_plus_TCR_hypothesis':tp,'unqualified_PD_off_leakage_hypothesis_A':10e-6,'unqualified_nonrail_logic_ICC_allowance_A':100e-6,'unqualified_reference_extra_error_V':.010,'input_capacitance_layout_hypothesis_F':20e-12,'conditional_input_rise_rate_ns_per_V':edge_ns_per_V,'input_transition_rate_max_ns_per_V':200,'input_edge_rate_accepted':False,'partial_supply_0p2_to_0p8V_behavior_qualified':False,'independent_OVLO_unchanged_by_PD_state':True,'bias_reference_open_short_fault_protection_accepted':False,'reference_loop_and_filter_stability_accepted':False,'current_inrush_thermal_clamps_discharge_accepted':False,'nominal_current_limit_formula_A':3334/6200,'USB_contract_current_limit_accepted':False,'carrier_installed':False,'order_ready':False,'hardware_accepted':False,'primary_sources':{'logic':'https://www.ti.com/lit/ds/symlink/sn74aup1g04.pdf','eFuse':'https://www.ti.com/lit/ds/symlink/tps25947.pdf','reference':'https://www.ti.com/lit/ds/symlink/tlv431a.pdf','PD':'https://www.st.com/resource/en/datasheet/stusb4500.pdf'}}
(E/'dc-review.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
