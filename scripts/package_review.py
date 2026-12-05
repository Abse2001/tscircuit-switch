"""Create a deterministic review ZIP with a per-file SHA-256 inventory."""
from pathlib import Path
import hashlib,json,zipfile,argparse,subprocess
root=Path(__file__).resolve().parents[1]
parser=argparse.ArgumentParser();parser.add_argument('--tracked-only',action='store_true',help='Publish tracked source/build files and committed diagnostic archives; omit loose archived study copies');parser.add_argument('--exclude-publication-status',action='store_true',help='Keep mutable publication status and the current receipt outside the immutable engineering inventory');args=parser.parse_args()
out=root.parent/'dist'
out.mkdir(exist_ok=True)
allowed=['index.tsx','package.json','package-lock.json','tsconfig.json','README.md','SCREEN-SELECTION.md','DISPLAY-INTEGRATION.md','PUBLISHING.md','PUBLICATION.json','WORK-STATE.md','HANDOFF.md','SD-STORAGE.md','SOURCING-NOTICES.md','.gitignore']
files=[root/p for p in allowed if (root/p).is_file()]
for folder in ['scripts','evidence','dist','imports','circuits','mechanical','studies','publication-receipts']:
    files += [p for p in (root/folder).rglob('*') if p.is_file() and '__pycache__' not in p.parts and not p.is_symlink()]
if args.tracked_only:
    tracked=set(subprocess.check_output(['git','ls-files','-z'],cwd=root).decode().split('\0'))
    loose=subprocess.check_output(['git','ls-files','--others','--exclude-standard','-z'],cwd=root).decode().split('\0')
    missing_code=[n for n in loose if n and Path(n).suffix in {'.tsx','.ts','.js','.mjs','.py'} and Path(n).parts[0] in {'circuits','imports','scripts','studies'}]
    assert not missing_code,('Commit source files before packaging',missing_code)
    files=[p for p in files if str(p.relative_to(root)) in tracked]
    assert all(root/p in files for p in ['index.tsx','dist/index.js','dist/index/circuit.json','dist/native-build-inputs.json']), 'Missing required current build'
excluded=[]
if args.exclude_publication_status:
    version=json.loads((root/'package.json').read_text())['version']
    excluded=['PUBLICATION.json',f'publication-receipts/{version}.json']
    files=[p for p in files if str(p.relative_to(root)) not in excluded]
files=sorted(set(files))
manifest={'project':'tscircuit-switch','provenance':'reconstructed source, not recovered original TSX','inventory_scope':'Git-tracked engineering source/build files and diagnostic archives; publication status exclusions listed explicitly' if args.tracked_only else 'All workspace source/build/review files','excluded_mutable_publication_metadata':excluded,'files':{str(p.relative_to(root)):hashlib.sha256(p.read_bytes()).hexdigest() for p in files}}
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
