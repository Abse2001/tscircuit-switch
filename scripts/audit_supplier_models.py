"""Verify original supplier OBJ bytes against the surviving CDN audit.

Meshes stay in a private task cache, outside the public repository. A URL-only
repair is permitted only when its SHA256 matches the previous verified asset.
"""
import concurrent.futures
import hashlib
import json
import math
import os
import re
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CACHE = Path('/workspace/task-private/supplier-models')
CACHE.mkdir(parents=True, exist_ok=True)
os.chmod(CACHE, 0o700)
previous = json.loads((ROOT / 'dist/model-asset-audit.json').read_text())

def audit(asset):
    original = asset['url']
    uuid = urllib.parse.parse_qs(urllib.parse.urlparse(original).query)['uuid'][0]
    url = 'https://modules.easyeda.com/3dmodel/' + uuid
    row = {'original_url': original, 'supplier_url': url, 'previous_sha256': asset.get('sha256')}
    try:
        path = CACHE / (uuid + '.obj')
        if path.exists():
            data = path.read_bytes()
        else:
            with urllib.request.urlopen(url, timeout=45) as response:
                data = response.read()
            path.write_bytes(data)
            os.chmod(path, 0o600)
        vertices = []
        faces = 0
        for line in data.decode().splitlines():
            if line.startswith('v '):
                vertex = [float(x) for x in line.split()[1:4]]
                assert len(vertex) == 3 and all(math.isfinite(x) for x in vertex)
                vertices.append(vertex)
            elif line.startswith('f '):
                faces += 1
        assert vertices and faces, 'Empty mesh'
        digest = hashlib.sha256(data).hexdigest()
        row.update(ok=True, sha256=digest, matches_previous=digest == asset.get('sha256'),
                   vertices=len(vertices), faces=faces,
                   bounds={'min': [min(v[k] for v in vertices) for k in range(3)],
                           'max': [max(v[k] for v in vertices) for k in range(3)]})
    except Exception as error:
        row.update(ok=False, error=str(error))
    return row

with concurrent.futures.ThreadPoolExecutor(max_workers=6) as pool:
    rows = list(pool.map(audit, previous['assets']))
report = {'method': 'Download supplier OBJ; parse finite vertices and faces; compare full-file SHA256',
          'unique_assets': len(rows), 'loaded': sum(x['ok'] for x in rows),
          'matching_previous': sum(x.get('matches_previous', False) for x in rows),
          'failed': [x for x in rows if not x['ok']], 'assets': rows,
          'mechanical_fit_accepted': False, 'missing_exact_models': ['J30/C841645', 'L15/C2041716']}
out = ROOT / 'evidence/cad-recovery'
out.mkdir(exist_ok=True)
(out / 'supplier-load-verification.json').write_text(json.dumps(report, indent=2) + '\n')
print(json.dumps({k: v for k, v in report.items() if k != 'assets'}))
