"""Audit exact codec/crystal/MCU topology and conditional values; no functional pass."""
from pathlib import Path
import hashlib,json,sys
R=Path(__file__).resolve().parents[1];d=R/(sys.argv[1]if len(sys.argv)>1 else'dist/usb-audio-supply-clock');raw=(d/'circuit.json').read_bytes();j=json.loads(raw)
cc={x['name']:x for x in j if x['type']=='source_component'};cs={x['source_component_id']:x['name']for x in j if x['type']=='source_component'};sp={(cs.get(x['source_component_id']),x.get('pin_number')):x['source_port_id']for x in j if x['type']=='source_port'};ns={x['source_net_id']:x['name']for x in j if x['type']=='source_net'};pn={}
for t in j:
 if t['type']=='source_trace':
  for p in t.get('connected_source_port_ids',[]):pn.setdefault(p,set()).update(ns[n]for n in t.get('connected_source_net_ids',[]))
def net(ref,pin):return pn.get(sp[(ref,pin)],set())
assert cc['U70']['manufacturer_part_number']=='PCM2912APJTR'
assert cc['Y70']['manufacturer_part_number']=='ABLS2-6.000MHZ-D4Y-T'
assert cc['R703']['resistance']==1000000
assert net('U70',8)==net('Y70',2)==net('R703',2)==net('C711',1)=={'AUDIO_XTI'}
assert net('U70',7)==net('Y70',1)==net('R703',1)==net('C710',1)=={'AUDIO_XTO'}
assert net('C710',2)==net('C711',2)==net('U70',28)=={'GND'}
assert net('U70',24)==net('U70',27)==net('U70',26)=={'AUDIO_VCCP'}
assert cc['U97']['manufacturer_part_number']=='STM32L072CBT6'
assert cc['R2520']['resistance']==33000 and cc['R2521']['resistance']==82000
assert net('R2520',1)=={'USB_PORT7_VBUS'}
assert net('R2520',2)==net('R2521',1)==net('U97',31)=={'POWER_USB_VBUS_SENSE'} and net('R2521',2)=={'GND'}
c1,c2=cc['C710']['capacitance'],cc['C711']['capacitance'];assert abs(c1-22e-12)<1e-20 and abs(c2-22e-12)<1e-20
series_pf=1e12*c1*c2/(c1+c2);tol=.05;series_range=[series_pf*(1-tol),series_pf*(1+tol)]
r1,r2=cc['R2520']['resistance'],cc['R2521']['resistance'];rtol=.01;vbus=[4.75,5.25];node=[vbus[0]*r2*(1-rtol)/(r1*(1+rtol)+r2*(1-rtol)),vbus[1]*r2*(1+rtol)/(r1*(1-rtol)+r2*(1+rtol))]
report={'status':'TOPOLOGY_CONFIRMED_HARDWARE_AND_FIRMWARE_UNQUALIFIED','input_sha256':hashlib.sha256(raw).hexdigest(),'clock':{'mpn':cc['Y70']['manufacturer_part_number'],'nominal_Hz':6000000,'codec_required_clock_tolerance_ppm':500,'manufacturer_crystal_CL_pF':18,'manufacturer_series_ESR_max_ohms_at6MHz':100,'feedback_resistor_ohms':1000000,'C710_C711_nominal_pF':[c1*1e12,c2*1e12],'simple_series_load_pF':series_pf,'assumed_capacitor_tolerance_fraction':tol,'series_load_range_pF':series_range,'additional_effective_parasitic_load_needed_for18pF_range_pF':[18-series_range[1],18-series_range[0]],'interpretation':'A simple two-capacitor comparison only; pin/board stray is not measured, crystal shunt capacitance is not automatically an extra load term','startup_drive_ESR_load_pulling_aging_and_frequency_accepted':False},'codec_straps':{'POWER_pin24':'HIGH from internal VCCP;500mA declaration','TEST1_pin27':'HIGH from internal VCCP','TEST0_pin28':'GND','USB_enumeration_audio_operation_and_total_port_budget_accepted':False},'VBUS_sense':{'receiver':'U97 STM32L072CBT6 PA10/pin31,FTf','upper_resistor_ohms':r1,'lower_resistor_ohms':r2,'assumed_resistor_tolerance_fraction':rtol,'assumed_VBUS_window_V':vbus,'conditional_node_window_V':node,'normal_powered_FTf_input_max_V':5.5,'normal_powered_condition_VDD_V':[2,3.6],'requires_internal_pullup_and_pulldown_disabled_above_VDD_plus0p3':True,'unpowered_operation_brownout_transients_injection_leakage_and_firmware_accepted':False},'sources':{'codec':'https://www.ti.com/lit/ds/symlink/pcm2912a.pdf','crystal':'https://abracon.com/Resonators/ABLS2.pdf','exact_crystal':'https://abracon.com/parametric/crystals/ABLS2-6.000MHZ-D4Y-T','MCU':'https://www.st.com/resource/en/datasheet/stm32l072cb.pdf'},'manufacturing_ready':False}
(d/'interface-review.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps({'clock_series_load_pF':series_pf,'additional_load_needed_pF':report['clock']['additional_effective_parasitic_load_needed_for18pF_range_pF'],'conditional_VBUS_sense_V':node,'hardware_accepted':False},indent=2))
