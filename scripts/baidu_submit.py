"""Prepare Baidu TXT or explicitly submit new/changed released URLs. No token logging."""
import argparse,json,os,urllib.request,urllib.parse
from pathlib import Path
from indexnow import validate_manifest,diff,get
R=Path(__file__).resolve().parents[1];D=R/'dist';P=R/'reports'
def main():
 p=argparse.ArgumentParser();p.add_argument('--previous',type=Path);p.add_argument('--limit',type=int,default=0);p.add_argument('--submit',action='store_true');a=p.parse_args();m=json.loads((D/'data/index-manifest.json').read_text());old=json.loads(a.previous.read_text()) if a.previous else None
 if old:validate_manifest(old,m['base_url'])
 changes=diff(old,m);urls=sorted(set(changes['added']+changes['changed']));P.mkdir(exist_ok=True)
 if a.limit>0:urls=urls[:a.limit]
 if a.submit:
  validate_manifest(m,m['base_url']);site=os.environ.get('AIPM_BAIDU_SITE','');token=os.environ.get('AIPM_BAIDU_TOKEN','')
  if not site or not token or a.limit<=0:raise ValueError('Verified Baidu site, token and positive console quota limit required')
  if site.rstrip('/') not in (urllib.parse.urlsplit(m['base_url']).netloc,m['base_url'].rstrip('/'),'https://'+urllib.parse.urlsplit(m['base_url']).netloc):raise ValueError('Baidu site does not match deployment')
  if json.loads(get(m['base_url']+'data/index-manifest.json'))!=m:raise ValueError('Live release does not match manifest')
 out=P/('baidu-release-urls.txt' if m['mode']=='release' else 'baidu-candidate-urls-NOT-FOR-SUBMISSION.txt');out.write_text('\n'.join(urls)+'\n',encoding='utf8');print('Prepared URL list:',len(urls),'mode:',m['mode'])
 if not a.submit or not urls:return
 endpoint='https://data.zz.baidu.com/urls?'+urllib.parse.urlencode({'site':site,'token':token});req=urllib.request.Request(endpoint,data='\n'.join(urls).encode(),headers={'Content-Type':'text/plain'},method='POST')
 try:
  with urllib.request.urlopen(req,timeout=20) as r:response=json.loads(r.read(200000))
 except Exception:raise SystemExit('Baidu API request failed; inspect verified console, no token printed')
 report={k:response[k] for k in ('success','remain','error') if k in response};(P/'baidu-submit-result.json').write_text(json.dumps(report));print('Baidu result:',report)
 if 'error' in response or response.get('not_same_site') or response.get('not_valid'):raise SystemExit('Baidu rejected some URLs; inspect console')
if __name__=='__main__':main()
