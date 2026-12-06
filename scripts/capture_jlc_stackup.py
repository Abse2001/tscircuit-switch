"""Capture public physical stackup/calculator parameters, without an account.

No order, quote, user session, stored credentials, or calculation is submitted.
Only geometry/model fields are retained; source response hashes identify the
public snapshots. Reruns deliberately refresh this dated engineering evidence.
"""
from pathlib import Path
import json,hashlib,urllib.request,datetime,sys
from concurrent.futures import ThreadPoolExecutor
R=Path(__file__).resolve().parents[1];D=R/(sys.argv[1]if len(sys.argv)>1 else'evidence/fabrication/usb-stackup');D.mkdir(parents=True,exist_ok=True)
BASE='https://jlcpcb.com/api/jlcTools/impedance/'
requests=[('templates','selectPageImpedanceDefaultTemplate',{'pageNum':1,'pageSize':99999,'plateLayerNumber':4,'plateThickness':1.6,'cuprumThickness':1,'boardType':1,'usePurpose':1,'innerCopperThickness':.5}),('models','selectPageImpedancePicture',{'layerNumber':None,'pageNum':1,'pageSize':999,'usePurpose':1}),('mask','impedance-config/coverlay/list',{}),('copper','impedance-config/copper-trace-width/list',{})]
def fetch(item):
 name,path,data=item;raw=urllib.request.urlopen(urllib.request.Request(BASE+path,data=json.dumps(data).encode(),headers={'Content-Type':'application/json','langType':'en'}),timeout=30).read();j=json.loads(raw)
 assert j.get('result')=='success'or j.get('code')==200,(name,j.get('message'))
 return name,{'url':BASE+path,'method':'POST_READ_ONLY_PUBLIC_QUERY','arguments':data,'raw_response_sha256':hashlib.sha256(raw).hexdigest()},j
with ThreadPoolExecutor(max_workers=4)as e:results=list(e.map(fetch,requests))
receipts={n:r for n,r,j in results};data={n:j for n,r,j in results}
tkeys=['receptionDisplayName','appointName','plateThickness','plateLayerNumber','cuprumThickness','innerCopperThickness','impedanceDefaultTemplateAccessId']
bkeys=['layerName','material','materialName','dielectricThick','dielectricConstant','topConductorThick','botConductorThick']
templates=[]
for t in data['templates']['body']['list']:
 if t['appointName']not in ['JLC04161H-7628','JLC04161H-3313','JLC04161H-1080']and t['receptionDisplayName']!='No requirement':continue
 templates.append({**{k:t.get(k)for k in tkeys},'layers':[{k:b.get(k)for k in bkeys}for b in t['basicDataList']]})
models=[]
for t in data['models']['body']['list']:
 if t['layerNumber']!=1 or t['impedancePattern']!=1:continue
 models.append({k:t[k]for k in ['pictureName','impedanceType','impedancePictureAccessId','layerNumber','impedancePattern']}|{'parameters':[{k:b[k]for k in ['paramName','readme','defaultValue','displayStatus']}for b in t['parameterList']]})
mask=[{k:v for k,v in x.items()if k!='impedanceConfigCoverlayId'}for x in data['mask']['data']]
copper=[{k:v for k,v in x.items()if k!='impedanceConfigCopperTraceWidthId'}for x in data['copper']['data']]
out={'captured_at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'status':'PUBLIC_PARAMETERS_ONLY_NO_IMPEDANCE_RESULT','receipts':receipts,'selected_public_stackups':templates,'outer_differential_models':models,'mask_configuration':mask,'trace_configuration':copper,'current_frontend_selection_rule':'Match systemCopperThickness and layerType; prefer baseCopperThickness0.5 if multiple entries; choose traceThickness/traceWidthDelta and mask C1/C2/C3 from that entry. Observed in current public frontend JS, not an agreed fabrication contract.','guide_discrepancies':{'guide_W1_minus_W2_mil':.7,'API_1oz_outer_preferred_W1_minus_W2_mil':.5,'guide_C1_C3_mil':1.2,'API_1oz_outer_preferred_C1_C3_mil':1.0,'stackup_page_generic_core_Er':4.6,'API_7628_core_Er':4.38},'selected_order_stackup':None,'board_impedance_accepted':False,'hardware_accepted':False}
assert len(templates)==4
standard=next(t for t in templates if t['appointName']=='JLC04161H-7628');assert standard['layers'][1]['dielectricThick']==.2104 and standard['layers'][1]['dielectricConstant']==4.4
(D/'public-parameters.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps({'status':out['status'],'stackups':len(templates),'models':len(models),'standard':standard['receptionDisplayName']},indent=2))
