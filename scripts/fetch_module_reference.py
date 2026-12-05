"""Restore the exact previously audited public module artifact; reject changed contents."""
from pathlib import Path
import urllib.request,json,hashlib
r=Path(__file__).resolve().parents[1];name='abse/rk3566-lpddr4-module@0.1.26';expected='6f8fee300fea33b9c559b555e1edd67e28abf0248dfb34e9e97abe47419008f0'
p=r/'evidence/module-0.1.26.circuit.json'
if p.exists():assert hashlib.sha256(p.read_bytes()).hexdigest()==expected;print('Verified existing module');raise SystemExit
req=urllib.request.Request('https://registry-api.tscircuit.com/package_files/list',data=json.dumps({'package_name_with_version':name}).encode(),headers={'Content-Type':'application/json'},method='POST')
with urllib.request.urlopen(req,timeout=60) as res:files=json.load(res)['package_files']
f=next(f for f in files if f['file_path']=='dist/index/circuit.json')
with urllib.request.urlopen('https://registry-api.tscircuit.com/package_files/download?package_file_id='+f['package_file_id'],timeout=120) as res:b=res.read()
assert hashlib.sha256(b).hexdigest()==expected,'Reference module changed; do not silently substitute'
p.write_bytes(b);print('Restored exact module reference',len(b),'bytes',expected)
