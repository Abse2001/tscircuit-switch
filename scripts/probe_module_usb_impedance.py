"""Read-only anonymous JLC calculator probe, never a quote or order.

Requires websocket-client. Public geometry parameters are rechecked against a
separate dated stackup capture. No account/session data is used. Transport IDs are not committed.
"""
from pathlib import Path
import datetime, hashlib, json, urllib.request, uuid, sys
import websocket
R=Path(__file__).resolve().parents[1];E=R/'evidence/controller/usb-channel-review';p=E/'stackup-refresh/public-parameters.json';raw=p.read_bytes();j=json.loads(raw)
stack=sys.argv[1]if len(sys.argv)>1 else'JLC04161H-7628';width=float(sys.argv[2])if len(sys.argv)>2 else .25;assert stack in ['JLC04161H-7628','JLC04161H-3313','JLC04161H-1080']and width in [.225,.25,.275];s=next(s for s in j['selected_public_stackups']if s['appointName']==stack);h=s['layers'][1]
c=next(c for c in j['trace_configuration']if c['layerType']==1 and c['systemCopperThickness']==1 and c['baseCopperThickness']==.5)
m=next(c for c in j['mask_configuration']if c['layerType']==1 and c['systemCopperThickness']==1 and c['baseCopperThickness']==.5)
a={'dCalculateMode':3,'H1':h['dielectricThick']/.0254,'Er1':h['dielectricConstant'],'W1':width/.0254,'W2':width/.0254-c['traceWidthDelta'],'S1':.15/.0254,'T1':c['traceCopperThickness'],'C1':m['coatingAboveSubstrate'],'C2':m['coatingAboveTrace'],'C3':m['coatingBetweenTraces'],'CEr':3.8,'isLinkComputingMode':False,'W2LinkW1Incr':c['traceWidthDelta'],'ZoTol':.5}
o={'captured_at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'public_parameter_sha256':hashlib.sha256(raw).hexdigest(),'stackup':stack,'width_mm':width,'gap_mm':.15,'calculator_model':'DiffEdgeCoupledCoatedMicrostrip1B','arguments_in_mil_except_Er_and_modes':a,'result_channel_connected':False,'calculation_post_submitted':False,'impedance_ohm':None,'accepted':False,'status':'NOT_STARTED'}
w=None
try:
 u=str(uuid.uuid4());w=websocket.create_connection('wss://tools.jlc.com/jlcTools/webSocket/'+u,timeout=25,origin='https://jlcpcb.com');o['result_channel_connected']=True
 payload={'accessId':str(uuid.uuid4()),'impedance_calc_mark':o['calculator_model'],'paramMd5':hashlib.md5(json.dumps(a,separators=(',',':')).encode()).hexdigest(),'impedance_calc_arg':a,'uuid':u}
 req=urllib.request.Request('https://jlcpcb.com/api/jlcTools/impedance/calc',data=json.dumps(payload).encode(),headers={'Content-Type':'application/json','langType':'en'})
 o['calculation_post_submitted']=True
 response=urllib.request.urlopen(req,timeout=25).read();o['response_sha256']=hashlib.sha256(response).hexdigest()
 result=w.recv();o['result_message_sha256']=hashlib.sha256(result.encode()).hexdigest()
 # Keep raw result private; commit only physical fields and correlation booleans.
 private=Path('/workspace/task-private/module-channel');private.mkdir(parents=True,exist_ok=True);(private/('jlc-result-'+stack+'-'+str(width)+'.txt')).write_text(result)
 result_json=json.loads(result)
 o['correlation_checks']={'model':result_json['impedance_calc_mark']==o['calculator_model'],'argument_hash':result_json['paramMd5']==payload['paramMd5'],'request_id':result_json['accessId']==payload['accessId'],'result_channel_id':result_json['uuid']==u}
 # Current public frontend correlates results by accessId and model. Also
 # require our dedicated result-channel UUID; the server hash is recorded
 # as a separate observation because it may be recomputed server-side.
 assert all(o['correlation_checks'][k]for k in ['model','request_id','result_channel_id']),'Result request/channel correlation mismatch'
 assert result_json['impedance_calc_status']==0 and not result_json['impedance_calc_error_msg']
 values=result_json['impedance_calc_result'];assert values['dResultValid']==1 and 0<values['dImpedance']<1000
 o['impedance_ohm']=values['dImpedance'];o['effective_relative_permittivity']=values['dErEff']
 o['status']='NOMINAL_UNIFORM_PAIR_CALCULATION_ONLY_NOT_BOARD_ACCEPTANCE'
except Exception as e:
 o['status']='RESULT_VALIDATION_FAILED_NO_ACCEPTED_NUMBER'if isinstance(e,AssertionError)else'CALCULATOR_UNAVAILABLE_NO_IMPEDANCE_RESULT'
 o['error_class']=type(e).__name__
 # Do not persist arbitrary server headers, echoed URLs or response bodies.
 o['http_status']=getattr(e,'status_code',getattr(e,'code',None))
 o['failed_stage']='result_channel_connection'if not o['result_channel_connected']else'calculation_or_result_delivery'
finally:
 if w:w.close()
(E/('calculator-'+stack+'-'+str(width).replace('.','p')+'.json')).write_text(json.dumps(o,indent=2)+'\n');print(json.dumps({k:o[k]for k in ['status','result_channel_connected','calculation_post_submitted','impedance_ohm']},indent=2))
