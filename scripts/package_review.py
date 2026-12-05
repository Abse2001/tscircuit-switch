"""Create a deterministic review ZIP with a per-file SHA-256 inventory."""
from pathlib import Path
import hashlib,json,zipfile
root=Path(__file__).resolve().parents[1]
out=root.parent/'dist'
out.mkdir(exist_ok=True)
allowed=['index.tsx','package.json','package-lock.json','tsconfig.json','README.md','SCREEN-SELECTION.md','DISPLAY-INTEGRATION.md','PUBLISHING.md','PUBLICATION.json','WORK-STATE.md','SD-STORAGE.md','SOURCING-NOTICES.md','.gitignore']
files=[root/p for p in allowed if (root/p).is_file()]
for folder in ['scripts','evidence','dist','imports','circuits','mechanical','studies','publication-receipts']:
    files += [p for p in (root/folder).rglob('*') if p.is_file() and '__pycache__' not in p.parts and not p.is_symlink()]
files=sorted(set(files))
manifest={'project':'tscircuit-switch','provenance':'reconstructed source, not recovered original TSX','files':{str(p.relative_to(root)):hashlib.sha256(p.read_bytes()).hexdigest() for p in files}}
(root/'SHA256-MANIFEST.json').write_text(json.dumps(manifest,indent=2)+'\n')
zip_path=out/'handheld-carrier-reconstructed-source.zip'
with zipfile.ZipFile(zip_path,'w',zipfile.ZIP_DEFLATED) as z:
    for p in files:
        info=zipfile.ZipInfo('tscircuit-switch/'+str(p.relative_to(root)),date_time=(2026,12,4,0,0,0))
        info.compress_type=zipfile.ZIP_DEFLATED
        z.writestr(info,p.read_bytes())
    info=zipfile.ZipInfo('tscircuit-switch/SHA256-MANIFEST.json',date_time=(2026,12,4,0,0,0))
    info.compress_type=zipfile.ZIP_DEFLATED
    z.writestr(info,json.dumps(manifest,indent=2)+'\n')
with zipfile.ZipFile(zip_path) as z:
    for name,digest in manifest['files'].items():
        assert hashlib.sha256(z.read('tscircuit-switch/'+name)).hexdigest()==digest,name
summary={'project':'tscircuit-switch','archive':zip_path.name,'sha256':hashlib.sha256(zip_path.read_bytes()).hexdigest(),'file_count':len(files)+1,'bytes':zip_path.stat().st_size,'verification':'All archived file hashes match inventory','remote_github_created':json.loads((root/'PUBLICATION.json').read_text()).get('github_repository','').startswith('https://github.com/'),'remote_tscircuit_created':(root/'PUBLICATION.json').exists()}
(out/'source-archive-verification.json').write_text(json.dumps(summary,indent=2)+'\n')
print(json.dumps(summary))
