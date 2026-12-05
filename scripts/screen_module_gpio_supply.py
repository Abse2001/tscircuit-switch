"""Static GPIO voltage and SD-limit arithmetic; no complete rail/BSP acceptance."""
from pathlib import Path
import contextlib,hashlib,io,json,runpy,sys
R=Path(__file__).resolve().parents[1];d=R/(sys.argv[1]if len(sys.argv)>1 else'dist/module-3v3')
sys.argv=[sys.argv[0],str(d)]
with contextlib.redirect_stdout(io.StringIO()):a=runpy.run_path(str(R/'scripts/audit_dual_module_controls.py'))
module=a['module'];carrier=a['carrier'];cc=a['cc'];raw=a['raw'];assert module('J1',78)['nets']==['VCCIO6']
for pin,ball in [(58,'AF1'),(56,'AD1')]:assert any(m['component']=='U1'and m['name']==ball for m in module('J1',pin)['members'])
assert any(m['component']=='U1'and m['name']=='1L4' for m in module('J1',78)['members'])
assert any(m['component']=='U1'and m['name']=='1L5' for m in module('J1',78)['members'])
assert [cc[n]['resistance']for n in ['R1401','R1402']]==[47000,12000]
# Verify the real series-resistor topology; changing these nets invalidates this calculation.
assert carrier('U140',5)['nets']==carrier('R1401',2)['nets']==['MICROSD_ILIM']
assert carrier('R1401',1)['nets']==carrier('R1402',2)['nets']==['MICROSD_ILIM_MID']
assert carrier('R1402',1)['nets']==['GND']
cm4_nominal=3.3;cm4_tolerance=.025;cm4_range=[cm4_nominal*(1-cm4_tolerance),cm4_nominal*(1+cm4_tolerance)]
rk_range=[2.97,3.63];assert rk_range[0]<cm4_range[0]<cm4_range[1]<rk_range[1]
# TI SLVS841G section8.5.1 equations1..3, resistance in kohm, result in mA.
rnom=(cc['R1401']['resistance']+cc['R1402']['resistance'])/1000;assumed_tol=.01
limit={'nominal_resistance_kohm':rnom,'assumed_resistor_tolerance_fraction':assumed_tol,'minimum_resistance_kohm':rnom*(1-assumed_tol),'maximum_resistance_kohm':rnom*(1+assumed_tol),'estimated_limit_min_mA':25230/(rnom*(1+assumed_tol))**1.016,'estimated_limit_nom_mA':23950/rnom**.977,'estimated_limit_max_mA':22980/(rnom*(1-assumed_tol))**.94}
limit['600mA_minus_estimated_SD_limit_max_mA']=600-limit['estimated_limit_max_mA']
limit['remaining_value_is_not_a_qualified_budget']=True
sources=[]
for f in ['evidence/cm4/cm4-datasheet.pdf','evidence/sd/RK3566-datasheet-V1.5.pdf','evidence/sd/TPS2553.pdf']:
 b=(R/f).read_bytes();sources.append({'path':f,'sha256':hashlib.sha256(b).hexdigest()})
out={'status':'STATIC_3V3_MODE_COMPATIBLE_COMPLETE_SUPPLY_UNQUALIFIED','input_sha256':hashlib.sha256(raw).hexdigest(),'module_input_sha256':hashlib.sha256(a['module_raw']).hexdigest(),'sources':sources,'CM4_documented_module_3v3_range_V':cm4_range,'RK_VCCIO6_documented_3v3_mode_range_V':rk_range,'CM4_documented_range_inside_RK_3v3_mode_range':True,'RK_module_actual_output_tolerance_and_sequence_qualified':False,'RK_connector_58':{'soc_ball':'AF1','gpio':'GPIO4_B4','function':'I2C2_SDA_M1'},'RK_connector_56':{'soc_ball':'AD1','gpio':'GPIO4_B5','function':'I2C2_SCL_M1'},'SD_limit_conditional_screen':limit,'Linux_binding_source':json.load(open(R/'evidence/module-qualification/linux-io-domain-source.json')),'requirements_remaining':['Configure physical VCCIO6 as3.3V before enabling its IOs; verify bootloader and kernel, not only a DTS label','Use the real3.3V supply phandle for vccio6-supply in the exact module BSP; no placeholder overlay is accepted','Qualify RK regulator output tolerance/sequence, bank load, GPIO switching and all rail loads','Verify resistor tolerance over temperature and the data-sheet formula scope before treating the SD screen as a protection bound','Per-pin300mA CM4 output limits and current sharing require connector/internal-source/copper bounds;600mA aggregate alone is insufficient','Load/inrush/short-circuit overshoot, mux backpower, SD startup, bypass/return/PDN and dynamic voltage margins remain unaccepted'],'manufacturing_ready':False,'electrical_module_compatibility_accepted':False}
folder=R/'evidence/module-qualification';(folder/'gpio-supply-screen.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps({'status':out['status'],'CM4_range_V':cm4_range,'RK_3v3_mode_range_V':rk_range,'SD_conditional_limit_mA':[limit['estimated_limit_min_mA'],limit['estimated_limit_max_mA']],'compatibility_accepted':False},indent=2))
