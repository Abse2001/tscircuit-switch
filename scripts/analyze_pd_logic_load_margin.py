"""Native graph + conditional 500-uA non-rail logic-current candidate screen."""
from pathlib import Path
from itertools import product
import json,hashlib
R=Path(__file__).resolve().parents[1];E=R/'evidence/usb-pd/logic-load-margin';raw=(R/'dist/pd-logic-load-margin/pcb.circuit.json').read_bytes();j=json.loads(raw)
old=json.loads((R/'dist/pd-bias-backup/pcb.circuit.json').read_bytes())
assert not any(x['type'].endswith('_error')for x in j)
cs={c['source_component_id']:c for c in j if c['type']=='source_component'};parts={c['name']:c for c in cs.values()};ns={n['source_net_id']:n['name']for n in j if n['type']=='source_net'}
ports={}
for p in j:
 if p['type']=='source_port':ports[(cs[p['source_component_id']]['name'],p['pin_number'])]={ns[n]for t0 in j if t0['type']=='source_trace'and p['source_port_id']in t0.get('connected_source_port_ids',[])for n in t0.get('connected_source_net_ids',[])}
assert len(parts)==31 and sum(c['type']=='pcb_smtpad'for c in j)==75
for a,b,mid in [('R1980','R1981','INPUT_BIAS_MID_A'),('R1982','R1983','INPUT_BIAS_MID_B'),('R2010','R2011','INPUT_BIAS_MID_C'),('R2030','R2031','INPUT_BIAS_MID_D'),('R2032','R2033','INPUT_BIAS_MID_E')]:
 for ref,pin,net in [(a,1,'RAW_VBUS_BOUNDARY'),(a,2,mid),(b,1,mid),(b,2,'INPUT_BIAS_1V41_REVIEW')]:assert ports[(ref,pin)]=={net}
 assert parts[a]['resistance']==parts[b]['resistance']==4700
assert parts['R1985']['resistance']==4700 and parts['R1984']['resistance']==12000 and parts['R1991']['resistance']==1000
# Every inherited pin/net graph is exact. Only R1985 part/value/mesh/footprint
# records may change, plus fixture board height; carrier remains unchanged.
ocs={c['source_component_id']:c for c in old if c['type']=='source_component'};ons={n['source_net_id']:n['name']for n in old if n['type']=='source_net'}
for p in old:
 if p['type']=='source_port':
  nets={ons[n]for t0 in old if t0['type']=='source_trace'and p['source_port_id']in t0.get('connected_source_port_ids',[])for n in t0.get('connected_source_net_ids',[])}
  assert ports[(ocs[p['source_component_id']]['name'],p['pin_number'])]==nets
assert {r for r,p in ports if 'INPUT_OV_SENSE'in ports[(r,p)]}=={'U198','R2002','R2003'}
rid=next(c['source_component_id']for c in old if c['type']=='source_component'and c['name']=='R1985')
rpcb=next(c['pcb_component_id']for c in old if c['type']=='pcb_component'and c['source_component_id']==rid)
for typ in ['source_component','source_port','source_net','source_trace','pcb_component','pcb_port','pcb_smtpad','cad_component']:
 current={c[typ+'_id']:c for c in j if c['type']==typ}
 for c in old:
  if c['type']!=typ:continue
  if c.get('source_component_id')==rid or c.get('pcb_component_id')==rpcb:continue
  assert current.get(c[typ+'_id'])==c,(typ,c[typ+'_id'],'unintended inherited record change')

t=.0165
span=lambda v:[v*(1-t),v*(1+t)]
bias=[v*(1+(ra+rb+rc)/rbot)+i*(ra+rb+rc)for v,ra,rb,rc,rbot,i in product([1.205,1.275],span(12000),span(4700),span(1000),span(100000),[0,.9e-6])];vbounds=[min(bias),max(bias)]
ranges={k:[float('inf'),-float('inf')]for k in ['logic_VCC_V','EN_high_V','VIL_margin_V','VIH_margin_V','EN_load_A','primary_cathode_A','one_feed_resistor_W']}
def put(k,v):ranges[k]=[min(ranges[k][0],v),max(ranges[k][1],v)]
for vb,rs,rpd,icc,ien,rpull,ipd,ii,rbias,vin,pdvol in product(vbounds,span(100),span(100000),[.9e-6,500.9e-6],[-.1e-6,.1e-6],span(4700*10000/14700),[0,10e-6],[-.5e-6,.5e-6],span(4700),[4.1,22],[0,.4]):
 load=vb/rpd+max(ien,0);vcc=vb-rs*(icc+load)
 for k,v in [('logic_VCC_V',vcc),('EN_high_V',vcc-.1),('VIL_margin_V',.35*vcc-.4),('VIH_margin_V',vb-(ipd+ii)*rpull-.65*vcc),('EN_load_A',load)]:put(k,v)
 incoming=2.5*(vin-vb)/rbias;feedback=1.275/min(span(100000))+.9e-6;backup_load=vb/(2*min(span(100000)))+10e-6
 for pd_load in [(vb-pdvol)/rpull,ipd+ii]:put('primary_cathode_A',incoming-feedback-backup_load-icc-load-pd_load)
 put('one_feed_resistor_W',(vin-vb)**2/(4*rbias))
checks={'conditional_VCC_table_range':1.1<ranges['logic_VCC_V'][0]<ranges['logic_VCC_V'][1]<1.95,'EN_high_min_exceeds_1p223':ranges['EN_high_V'][0]>1.223,'VIL_margin_positive':ranges['VIL_margin_V'][0]>0,'VIH_margin_positive':ranges['VIH_margin_V'][0]>0,'output_load_below_20uA':ranges['EN_load_A'][1]<20e-6,'primary_cathode_100uA_to_15mA':.0001<ranges['primary_cathode_A'][0]<ranges['primary_cathode_A'][1]<.015}
assert all(checks.values()),(checks,ranges)
parent=json.loads((R/'evidence/usb-pd/independent-control/dc-review.json').read_text());old_min=parent['ranges']['logic_VCC_V'][0]-.1-max(span(100))*(500e-6-100e-6)
assert old_min<1.223
sim=json.loads((E/'spice-review.json').read_text());assert sim['input_sha256']==hashlib.sha256(raw).hexdigest() and len(sim['cases'])==9
out={'status':'CONDITIONAL_FIVE_BRANCH_500uA_SCREEN_PASS_NOT_HARDWARE_QUALIFIED','input_sha256':hashlib.sha256(raw).hexdigest(),'parts':31,'pads':75,'inherited_pin_net_graph_exact':True,'deliberately_changed_inherited_part':'R1985 1k to 4.7k; primary total feedback 14k to17.7k','bias_net_name_is_historical_not_new_nominal_voltage':True,'bias_V':vbounds,'ranges':ranges,'checks':checks,'old_14k_feedback_EN_high_lower_bound_at_new_current_hypothesis_V':old_min,'new_nonrail_logic_current_allowance_A':.0005,'allowance_is_manufacturer_guarantee':False,'extra_backup_off_leakage_hypothesis_A':10e-6,'one_feed_resistor_rating_temperature_derating_accepted':False,'logic_model_source':'https://www.ti.com/lit/zip/scem692','carrier_installed':False,'partial_supply_and_full_power_path_accepted':False,'order_ready':False,'goal_status':'ACTIVE'}
(E/'dc-review.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
