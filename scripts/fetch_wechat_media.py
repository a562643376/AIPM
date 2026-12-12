"""Restore the versioned article assets before building; verify every downloaded byte."""
from pathlib import Path, PurePosixPath
import hashlib, json, shutil, subprocess, tempfile, time, zipfile
R=Path(__file__).resolve().parents[1]

def digest(path):
 with path.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()

def extract_part(archive, expected, root):
 with zipfile.ZipFile(archive) as z:
  seen=set()
  for info in z.infolist():
   name=info.filename;p=PurePosixPath(name)
   if name not in expected or name in seen or p.is_absolute() or '..' in p.parts or info.is_dir() or (info.external_attr>>16)&0o170000==0o120000:raise ValueError('Unexpected media archive entry: '+name)
   seen.add(name);record=expected[name];target=(root/name).resolve()
   if not target.is_relative_to((root/'assets/wechat').resolve()) or info.file_size!=record['bytes']:raise ValueError('Invalid media destination or size: '+name)
   target.parent.mkdir(parents=True,exist_ok=True);temp=target.with_suffix(target.suffix+'.part')
   with z.open(info) as source,temp.open('wb') as destination:shutil.copyfileobj(source,destination)
   if digest(temp)!=record['sha256']:temp.unlink();raise ValueError('Media digest mismatch: '+name)
   temp.replace(target)
  return seen

def main():
 manifest=json.loads((R/'reports/wechat-media-manifest.json').read_text(encoding='utf8'));expected=manifest['assets'];bundle=json.loads((R/'deploy/wechat-media-bundles.json').read_text(encoding='utf8'))
 missing=[name for name,data in expected.items() if not (R/name).is_file() or digest(R/name)!=data['sha256']]
 if not missing:print('Verified existing WeChat media:',len(expected));return
 with tempfile.TemporaryDirectory(prefix='aipm-wechat-') as directory:
  directory=Path(directory);seen=set()
  for part in bundle['parts']:
   for attempt in range(3):
    result=subprocess.run(['gh','release','download',bundle['tag'],'--repo',bundle['repository'],'--pattern',part['name'],'--dir',str(directory),'--clobber'],capture_output=True,text=True)
    if result.returncode==0:break
    if attempt==2:raise RuntimeError('Could not download '+part['name']+': '+result.stderr[:300])
    time.sleep(1+attempt)
   archive=directory/part['name']
   if digest(archive)!=part['sha256']:raise ValueError('Bundle checksum mismatch: '+part['name'])
   found=extract_part(archive,expected,R)
   if seen&found or len(found)!=part['files']:raise ValueError('Duplicate or unexpected bundle inventory')
   seen|=found;archive.unlink();print('Restored',part['name'],flush=True)
  if seen!=set(expected):raise ValueError('Incomplete article media bundle')
 print('Restored and verified WeChat media:',len(expected))

if __name__=='__main__':main()
