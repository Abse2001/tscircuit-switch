"""Publish prebuilt dist with bounded uploads, byte verification and no cloud fallback.

Credentials stay in ~/.config/tscircuit-switch-publisher/session.json, outside
this repository. --dry-run needs no credentials and performs no network writes.
Re-running a completed version verifies it without creating another local build.
"""
from pathlib import Path
import urllib.request,urllib.error,json,gzip,base64,hashlib,concurrent.futures,argparse,time,subprocess,zipfile,io
r=Path(__file__).resolve().parents[1]
parser=argparse.ArgumentParser();parser.add_argument('--dry-run',action='store_true');parser.add_argument('--session-file',type=Path,help='Private CLI-session JSON outside the repository');args=parser.parse_args()
version=json.loads((r/'package.json').read_text())['version'];name='abse/tscircuit-switch@'+version
manifest=json.loads((r/'SHA256-MANIFEST.json').read_text());paths=list(manifest['files'])+['SHA256-MANIFEST.json'];files=[];omitted={}
def payload(group):return {'package_name_with_version':name,'archive_base64':base64.b64encode(gzip.compress(json.dumps({'files':group},ensure_ascii=False,separators=(',',':')).encode(),compresslevel=9,mtime=0)).decode(),'skip_cloud_build':True}
external_reference_path=r/'evidence/registry-external-archives.json'
external_references=json.loads(external_reference_path.read_text()) if external_reference_path.exists() else {}
for p in paths:
 b=(r/p).read_bytes()
 if p in manifest['files']:assert hashlib.sha256(b).hexdigest()==manifest['files'][p],('Stale manifest',p)
 try:record={'file_path':p,'content_text':b.decode('utf8')}
 except UnicodeDecodeError:record={'file_path':p,'content_base64':base64.b64encode(b).decode()}
 if len(json.dumps(payload([record])))>=2900000:
  if p.endswith('.zip'):
   with zipfile.ZipFile(io.BytesIO(b)) as archive:
    members={n:hashlib.sha256(archive.read(n)).hexdigest() for n in archive.namelist() if not n.endswith('/')}
   assert members,('Empty historical archive',p)
   if all(manifest['files'].get(n)==digest for n,digest in members.items()):
    omitted[p]={'reason':'Redundant ZIP exceeds registry upload; every member is separately uploaded and byte-verified; exact ZIP preserved on GitHub','sha256':hashlib.sha256(b).hexdigest(),'separately_preserved_members':members}
   else:
    reference=external_references.get(p);assert reference,('Archive needs an explicit immutable public backup reference',p)
    assert reference['sha256']==hashlib.sha256(b).hexdigest(),('Stale archive backup reference',p)
    url=reference['url'];prefix='https://raw.githubusercontent.com/Abse2001/tscircuit-switch/'
    assert url.startswith(prefix) and len(url[len(prefix):].split('/')[0])==40,('Backup must pin a Git commit',p)
    with urllib.request.urlopen(url,timeout=120) as response:remote_archive=response.read()
    assert hashlib.sha256(remote_archive).hexdigest()==reference['sha256'],('Public historical archive hash mismatch',p)
    omitted[p]={'reason':reference['reason'],'sha256':reference['sha256'],'immutable_public_backup':url,'remote_archive_hash_verified':True,'preserved_members':len(members)}
  else:
   assert p.endswith('.pdf'),('Source/build file too large; do not silently omit',p)
   omitted[p]={'reason':'Reference PDF exceeds bounded registry upload; preserve exact PDF on GitHub','sha256':hashlib.sha256(b).hexdigest()}
 else:files.append(record)
paths=[x['file_path'] for x in files]
for p,info in omitted.items():
 assert set(info.get('separately_preserved_members',{})).issubset(paths),('Redundant archive member also omitted',p)
def batches(group):
 p=payload(group)
 if len(json.dumps(p))<2900000:yield p;return
 assert len(group)>1
 mid=len(group)//2;yield from batches(group[:mid]);yield from batches(group[mid:])
groups=list(batches(files));print(json.dumps({'release':name,'files':len(files),'batches':len(groups),'registry_reference_omissions':omitted}),flush=True)
if args.dry_run:raise SystemExit(0)
# Refuse to overwrite a version already verified from different bytes.
receipt=r/'publication-receipts'/f'{version}.json'
if receipt.exists():
 previous=json.loads(receipt.read_text());oldhash=previous.get('manifest_sha256');assert oldhash is None or oldhash==hashlib.sha256((r/'SHA256-MANIFEST.json').read_bytes()).hexdigest(),'Bump version before changing a verified release'
session_path=args.session_file or Path.home()/'.config/tscircuit-switch-publisher/session.json'
assert not session_path.resolve().is_relative_to(r.resolve()),'Publishing credentials must remain outside the repository'
session=json.loads(session_path.read_text());token=session['session']['token']
def api(endpoint,data=None):
 req=urllib.request.Request('https://registry-api.tscircuit.com/'+endpoint,data=None if data is None else json.dumps(data).encode(),headers={'Content-Type':'application/json','Authorization':'Bearer '+token},method='GET' if data is None else 'POST')
 with urllib.request.urlopen(req,timeout=120) as res:return json.load(res)
try:existing=api('package_releases/get',{'package_name_with_version':name})
except urllib.error.HTTPError as e:
 if e.code!=404:raise
 existing=api('package_releases/create',{'package_name_with_version':name})
if not receipt.exists():
 # Resume an interrupted upload only after comparing remote bytes. Never infer
 # success from a filename or overwrite a verified release with different bytes.
 present=api('package_files/list',{'package_name_with_version':name})['package_files']
 present={x['file_path']:x for x in present if x['file_path'] in paths}
 def already_current(p):
  req=urllib.request.Request('https://registry-api.tscircuit.com/package_files/download?package_file_id='+present[p]['package_file_id'],headers={'Authorization':'Bearer '+token})
  try:
   with urllib.request.urlopen(req,timeout=120) as res:b=res.read()
   return p if hashlib.sha256(b).digest()==hashlib.sha256((r/p).read_bytes()).digest() else None
  except (TimeoutError,urllib.error.URLError):return None
 with concurrent.futures.ThreadPoolExecutor(max_workers=8) as pool:current={p for p in pool.map(already_current,present) if p}
 pending=[x for x in files if x['file_path'] not in current]
 groups=list(batches(pending)) if pending else []
 print('Resuming verified files',len(current),'pending',len(pending),'batches',len(groups),flush=True)
 for i,p in enumerate(groups):
  api('package_files/upload_archive',p);print('Uploaded bounded batch',i+1,'of',len(groups),flush=True)
remote=api('package_files/list',{'package_name_with_version':name})['package_files'];by={x['file_path']:x for x in remote};assert set(by)==set(paths),(set(paths)-set(by),set(by)-set(paths))
def verify(p):
 for attempt in range(3):
  try:
   req=urllib.request.Request('https://registry-api.tscircuit.com/package_files/download?package_file_id='+by[p]['package_file_id'],headers={'Authorization':'Bearer '+token})
   with urllib.request.urlopen(req,timeout=120) as res:b=res.read()
   assert hashlib.sha256(b).digest()==hashlib.sha256((r/p).read_bytes()).digest(),p
   return p
  except (TimeoutError,urllib.error.URLError):
   if attempt==2:raise
   time.sleep(1+attempt)
with concurrent.futures.ThreadPoolExecutor(max_workers=8) as pool:
 checked=[]
 for p in pool.map(verify,paths):
  checked.append(p)
  if len(checked)%20==0:print('Verified remote hashes',len(checked),'/',len(paths),flush=True)
release=api('package_releases/get',{'package_name_with_version':name});state=release['package_release']
if state.get('build_source')=='local' and state.get('latest_package_build_id'):
 build={'already_registered_build_id':state['latest_package_build_id']}
else:build=api('package_builds/create_local',{'package_name_with_version':name})
release=api('package_releases/get',{'package_name_with_version':name});assert release['package_release']['build_source']=='local'
out={'release':name,'verified_remote_files':len(checked),'hash_verification':'PASS','manifest_sha256':hashlib.sha256((r/'SHA256-MANIFEST.json').read_bytes()).hexdigest(),'cloud_build_requested':False,'local_build_response':build,'release_response':release,'registry_omissions':omitted,'hardware_accepted':False}
receipt.parent.mkdir(exist_ok=True);receipt.write_text(json.dumps(out,indent=2)+'\n');print('CHECKPOINT_PUBLISHED',name,flush=True)
