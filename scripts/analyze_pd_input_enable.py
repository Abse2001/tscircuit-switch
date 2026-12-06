"""Conditional DC bounds and native pin graph, not transient qualification."""
from pathlib import Path
from itertools import product
import json,hashlib
R=Path(__file__).resolve().parents[1];D=R/'dist/pd-input-enable';E=R/'evidence/usb-pd/input-enable';E.mkdir(exist_ok=True)
raw=(D/'pcb.circuit.json').read_bytes();j=json.loads(raw);sha=hashlib.sha256(raw).hexdigest()
cs={x['source_component_id']:x for x in j if x['type']=='source_component'};ns={x['source_net_id']:x['name']for x in j if x['type']=='source_net'};sp={x['source_port_id']:x for x in j if x['type']=='source_port'}
pn={pid:{ns[n]for t in j if t['type']=='source_trace'and pid in t.get('connected_source_port_ids',[])for n in t.get('connected_source_net_ids',[])}for pid in sp}
ports={(cs[p['source_component_id']]['name'],p['pin_number']):pn[pid]for pid,p in sp.items()}
expected={1:'INPUT_EN_BIAS',2:'PD_SINK_GATE_N_BOUNDARY',3:'INPUT_AUXOFF_BOUNDARY',4:'INPUT_FAULT_N_BOUNDARY',5:'RAW_VBUS_BOUNDARY',6:'SWITCHED_VBUS_REVIEW',7:'INPUT_DVDT',8:'GND',9:'INPUT_ILM',10:'INPUT_ITIMER_OPEN'}
for pin,net in expected.items():assert ports[('U198',pin)]=={net}
for pin,net in {1:'INPUT_REF_SENSE',2:'INPUT_BIAS_1V41_REVIEW',3:'GND'}.items():assert ports[('U199',pin)]=={net}
assert len(cs)==17 and len([x for x in j if x['type']=='pcb_smtpad'])==43
assert not any(x['type'].endswith('_error')for x in j)
def ends(ref,a,b):assert ports[(ref,1)]=={a}and ports[(ref,2)]=={b},ref
for k in range(2):
 ends('R'+str(1980+2*k),'RAW_VBUS_BOUNDARY','INPUT_BIAS_MID_'+('A'if k==0 else'B'));ends('R'+str(1981+2*k),'INPUT_BIAS_MID_'+('A'if k==0 else'B'),'INPUT_BIAS_1V41_REVIEW')
for ref,a,b in [('R1991','INPUT_REF_TOP_MID_2','INPUT_REF_SENSE'),('R1984','INPUT_BIAS_1V41_REVIEW','INPUT_REF_TOP_MID'),('R1985','INPUT_REF_TOP_MID','INPUT_REF_TOP_MID_2'),('R1986','INPUT_REF_SENSE','GND'),('R1987','INPUT_BIAS_1V41_REVIEW','INPUT_EN_BIAS'),('R1988','INPUT_EN_BIAS','GND'),('R1989','INPUT_BIAS_1V41_REVIEW','PD_SINK_GATE_N_BOUNDARY'),('R1990','INPUT_ILM','GND'),('C1980','INPUT_DVDT','GND'),('C1981','RAW_VBUS_BOUNDARY','GND'),('C1982','SWITCHED_VBUS_REVIEW','GND')]:ends(ref,a,b)
byname={x['name']:x for x in cs.values()}
assert byname['U198']['manufacturer_part_number']=='TPS259470ARPWR'and byname['U199']['manufacturer_part_number']=='TLV431AIDBZR'
for ref,value in {'R1980':4700,'R1981':4700,'R1982':4700,'R1983':4700,'R1984':12000,'R1985':1000,'R1986':100000,'R1987':10000,'R1988':100000,'R1989':4700,'R1990':6200,'R1991':1000}.items():assert byname[ref]['resistance']==value,(ref,value)
for ref,value in {'C1980':1e-8,'C1981':1e-7,'C1982':1e-7}.items():assert abs(byname[ref]['capacitance']-value)<1e-15,(ref,value)
def rr(v):return[v*.99,v*1.01]
ranges={k:[float('inf'),-float('inf')]for k in ['bias_V','EN_on_V','OVLO_off_V','cathode_A','bias_resistor_W','earliest_EN_rise_bias_V','latest_EN_fall_bias_V','OVLO_margin_when_EN_rises_V','OVLO_margin_until_EN_falls_V']}
def put(k,v):ranges[k]=[min(ranges[k][0],v),max(ranges[k][1],v)]
count=0
# Reference/current allowances and ST off-leakage below are deliberately
# hypotheses. Enumerating their corners does not establish manufacturer bounds.
for rt1,rt2,rt3,rb,vref,iref in product(rr(12000),rr(1000),rr(1000),rr(100000),[1.215-.010,1.265+.010],[0,.9e-6]):
 top=rt1+rt2+rt3;vb=vref*(1+top/rb)+iref*top
 for re_top,re_bottom,rov,ien,iov,ipd in product(rr(10000),rr(100000),rr(4700),[-.1e-6,.1e-6],[-.1e-6,.1e-6],[0,10e-6]):
  alpha=re_bottom/(re_top+re_bottom);rth=re_top*re_bottom/(re_top+re_bottom)
  ven=alpha*vb-ien*rth;ov=vb-(iov+ipd)*rov
  rise=(1.183+ien*rth)/alpha;fall=(1.076+ien*rth)/alpha
  for k,v in [('bias_V',vb),('EN_on_V',ven),('OVLO_off_V',ov),('earliest_EN_rise_bias_V',rise),('latest_EN_fall_bias_V',fall),('OVLO_margin_when_EN_rises_V',rise-(iov+ipd)*rov-1.223),('OVLO_margin_until_EN_falls_V',fall-(iov+ipd)*rov-1.116)]:put(k,v)
  for r1,r2,r3,r4,vin,vol in product(rr(4700),rr(4700),rr(4700),rr(4700),[4.1,22],[0,.4]):
   ia=(vin-vb)/(r1+r2);ib=(vin-vb)/(r3+r4)
   feedback=vref/rb+iref;enload=(vb-ven)/re_top;pdload=(vb-vol)/rov
   put('cathode_A',ia+ib-feedback-enload-pdload)
   put('cathode_A',ia+ib-feedback-enload-ipd-iov) # PD output released/Hi-Z
   put('bias_resistor_W',max(ia*ia*r1,ia*ia*r2,ib*ib*r3,ib*ib*r4));count+=1
checks={'steady_bias_within_OVLO_1p5V_recommended_ceiling':ranges['bias_V'][1]<=1.5,'EN_asserts_above_worst_rising_threshold':ranges['EN_on_V'][0]>1.223,'unasserted_PD_keeps_OVLO_off':ranges['OVLO_off_V'][0]>1.223,'no_quasistatic_startup_enable_window':ranges['OVLO_margin_when_EN_rises_V'][0]>0,'EN_disables_before_OVLO_can_release_on_brownout':ranges['OVLO_margin_until_EN_falls_V'][0]>0,'cathode_above_100uA_recommended_min':ranges['cathode_A'][0]>=.0001,'cathode_below_15mA_recommended_max':ranges['cathode_A'][1]<=.015}
assert all(checks.values()),(checks,ranges)
out={'status':'CONDITIONAL_DC_CORNERS_PASS_UNVERIFIED_ALLOWANCES_REMAIN','input_sha256':sha,'source_sha256':hashlib.sha256((R/'studies/pd-input-enable.tsx').read_bytes()).hexdigest(),'native_parts':17,'native_pads':43,'corner_cases':count,'resistor_tolerance':.01,'raw_VBUS_hypothesis_V':[4.1,22],'unverified_ST_open_drain_off_leakage_hypothesis_A':[0,10e-6],'unverified_reference_current_and_voltage_allowance_V':.010,'reference_input_current_envelope_hypothesis_A':[0,.9e-6],'ranges':ranges,'checks':checks,'PD_asserted_low_hypothesis_V':[0,.4],'nominal_ILIM_formula_A':3334/6200,'ILIM_is_USB_contract_limit':False,'nominal_10nF_output_slew_V_per_ms':.2,'unknown_downstream_capacitance_and_load_not_accepted':True,'regulation_stability_load_transient_and_all_state_behavior_accepted':False,'independent_OVLO_when_PD_asserts_low':False,'carrier_installed':False,'order_ready':False,'hardware_accepted':False,'primary_sources':{'eFuse':'https://www.ti.com/lit/ds/symlink/tps25947.pdf','reference':'https://www.ti.com/lit/ds/symlink/tlv431a.pdf','PD':'https://www.st.com/resource/en/datasheet/stusb4500.pdf'}}
(E/'dc-review.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
