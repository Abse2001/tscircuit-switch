"""Require full preservation of1.0.12 copper and pins in the PD MCU candidate."""
from pathlib import Path
import runpy,sys,json,collections,hashlib
r=Path(__file__).resolve().parents[1]
if len(sys.argv)==1:sys.argv.append('dist/usb-pd-mcu-ground')
n=runpy.run_path(str(r/'scripts/verify_usb_pd_candidate.py'));read=n['read'];clean=n['clean'];traces=n['traces'];d=r/sys.argv[1]
before,a,ac,bsha=read(r/'evidence/usb-pd/pre-mcu-1.0.12.circuit.json.gz');after,b,bc,asha=read(d/'circuit.json')
assert bsha=='4b0beee7dec0543614c58596d03207d42ef6cf9fa13de485958b4f419b5c02f7'
assert a.keys()==b.keys() and ac.keys()==bc.keys()
for key,(pad,nets,pc) in a.items():
 new,nn,npc=b[key];assert clean(pad)==clean(new) and nets==nn,(key,'prior geometry/net')
for ref,c in ac.items():
 for k in ['ftype','resistance','capacitance','inductance','manufacturer_part_number','supplier_part_numbers']:assert c.get(k)==bc[ref].get(k),(ref,k)
from audio_rework_allowances import allowed_trace_counts,allowed_via_counts
allowed_audio=allowed_trace_counts(before,'--audio-rework' in sys.argv)
assert not (traces(before)-allowed_audio)-traces(after),'Unapproved prior trace copper changed'
def vias(j):return collections.Counter(json.dumps({k:x[k] for k in ['x','y','hole_diameter','outer_diameter','layers']},sort_keys=True) for x in j if x['type']=='pcb_via')
allowed_audio_vias=allowed_via_counts(before,'--audio-rework' in sys.argv)
assert not (vias(before)-allowed_audio_vias)-vias(after),'Unapproved prior via copper changed'
from reconstructed_selection_gate import selected_count
accept=json.loads((d/'acceptance.json').read_text());assert accept['phase_candidate_passes'] and accept['selected_nets']==selected_count(141 if '--audio-rework' in sys.argv else 136,d,'--reconstructed-controls' in sys.argv)
out={'status':'PASS','baseline_sha256':bsha,'candidate_sha256':asha,'unchanged_pad_shapes_and_pin_nets':len(a),'prior_traces_preserved':sum((traces(before)-allowed_audio).values()),'prior_vias_preserved':sum((vias(before)-allowed_audio_vias).values()),'exclusive_audio_vias_allowed_to_change':sum(allowed_audio_vias.values()),'added_traces':sum(traces(after).values())-sum((traces(before)-allowed_audio).values()),'added_vias':sum(vias(after).values())-sum(vias(before).values()),'ground_repair':{'name':'VG12','x':7.1,'y':42.8499,'drill_mm':.3,'pad_mm':.45},'intentionally_reworked_audio_branches':sum(allowed_audio.values()),'hardware_accepted':False,'remaining':['Canonical promotion in a newversion, never change immutable1.0.12','PD input power/current-limit/ESD/discharge and AON integration','I2C capacitance/rise-time, firmware, NVM and cold-start qualification','All other board electrical/mechanical/manufacturing blockers']}
(d/'mcu-preservation-verification.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
