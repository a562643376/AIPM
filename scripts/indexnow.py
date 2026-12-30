"""Opt-in IndexNow notification. No network writes unless explicit --submit on a release.
Capture previous deployed manifest before deploying, then compare after deployment.
"""
import argparse,json,os,re,time,urllib.request,urllib.error
from pathlib import Path
from urllib.parse import urlsplit
R=Path(__file__).resolve().parents[1];D=R/'dist';P=R/'reports'

def diff(old,new):
 if old and old['base_url']!=new['base_url']:raise ValueError('previous manifest base mismatch')
 a=(old or {}).get('urls',{});b=new['urls']
 return {'added':sorted(b.keys()-a.keys()),'changed':sorted(k for k in a.keys()&b.keys() if a[k]!=b[k]),'removed':sorted(a.keys()-b.keys())}

def validate_manifest(m,base):
 if m.get('mode')!='release' or m.get('base_url')!=base:raise ValueError('not a release manifest for this base')
 for u,h in m['urls'].items():
  if not u.startswith(base) or urlsplit(u).query or urlsplit(u).fragment or not re.fullmatch('[0-9a-f]{64}',h):raise ValueError('invalid manifest entry')
 return m

def previous_for_base(manifest, base, initial=False):
 # The first deployment on a new domain can still serve the old site's artifact.
 if initial and manifest.get('base_url') != base:
  old_base=manifest.get('base_url')
  if not isinstance(old_base,str) or urlsplit(old_base).scheme!='https' or not urlsplit(old_base).netloc:
   raise ValueError('invalid previous release base')
  validate_manifest(manifest,old_base)
  return None
 return validate_manifest(manifest,base)

def get(url):
 with urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':'AIPM-Publisher/1.0'}),timeout=15) as r:
  if r.geturl()!=url:raise ValueError('unexpected redirect')
  return r.read(5000000)

def main():
 ap=argparse.ArgumentParser();ap.add_argument('command',choices=['capture','plan','submit']);ap.add_argument('--previous',type=Path,default=P/'previous-release.json');ap.add_argument('--initial',action='store_true');a=ap.parse_args();new=json.loads((D/'data/index-manifest.json').read_text());base=new['base_url'];endpoint=base+'data/index-manifest.json';P.mkdir(exist_ok=True)
 if a.command=='capture':
  validate_manifest(new,base)
  try:old=previous_for_base(json.loads(get(endpoint)),base,a.initial)
  except urllib.error.HTTPError as e:
   if e.code!=404 or not a.initial:raise
   old=None
  a.previous.write_text(json.dumps(old));print('Previous manifest captured',len(old['urls']) if old else 0);return
 if not a.previous.exists() and not a.initial:raise ValueError('Missing previous release snapshot; use --initial only for a verified first release')
 old=json.loads(a.previous.read_text()) if a.previous.exists() else None
 if old:validate_manifest(old,base)
 changes=diff(old,new);report={'mode':new['mode'],'changes':changes,'submitted':False};out=P/'v57-indexnow-report.json';out.write_text(json.dumps(report,indent=2))
 if a.command=='plan':print({k:len(v) for k,v in changes.items()});return
 validate_manifest(new,base)
 if old is None and not a.initial:raise ValueError('Initial submit requires explicit --initial')
 key=os.environ.get('AIPM_INDEXNOW_KEY','');assert re.fullmatch(r'[A-Za-z0-9-]{8,128}',key),'IndexNow key required'
 # Verify the exact deployed manifest and key before sending anything.
 for attempt in range(6):
  try:
   if json.loads(get(endpoint))==new and get(base+key+'.txt').decode().strip()==key:break
  except (urllib.error.URLError,ValueError):pass
  if attempt==5:raise RuntimeError('Live release manifest/key not verified; no notifications sent')
  time.sleep(10)
 urls=sorted(set(sum(changes.values(),[])));responses=[]
 for i in range(0,len(urls),10000):
  chunk=urls[i:i+10000];payload={'host':urlsplit(base).netloc,'key':key,'keyLocation':base+key+'.txt','urlList':chunk}
  req=urllib.request.Request('https://www.bing.com/indexnow',data=json.dumps(payload).encode(),headers={'Content-Type':'application/json'},method='POST')
  with urllib.request.urlopen(req,timeout=30) as r:
   if r.status not in (200,202):raise RuntimeError('unexpected IndexNow status '+str(r.status))
   responses.append({'status':r.status,'urls':len(chunk)})
 report.update(submitted=bool(urls),responses=responses);out.write_text(json.dumps(report,indent=2));print('IndexNow notifications:',len(urls))
if __name__=='__main__':main()
