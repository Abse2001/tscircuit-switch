from pathlib import Path
import gzip,json,hashlib
r=Path(__file__).resolve().parents[1]
m=json.loads((r/'evidence/module-reference-backup.json').read_text())
b=gzip.decompress((r/m['compressed_path']).read_bytes())
assert hashlib.sha256(b).hexdigest()==m['raw_sha256']
p=r/m['raw_path']
if p.exists():assert p.read_bytes()==b,'Refusing to overwrite different module evidence'
else:p.write_bytes(b)
print('Restored exact module evidence:',p.name)
