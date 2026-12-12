"""Read-only public release acceptance, run after deploying the exact dist folder.
Never submits URLs or sends credentials. Candidate builds are rejected.
"""
import argparse,concurrent.futures,hashlib,json,time,urllib.request,urllib.error,urllib.robotparser
from pathlib import Path
from urllib.parse import urlsplit,urljoin
from bs4 import BeautifulSoup
R=Path(__file__).resolve().parents[1];D=R/'dist';P=R/'reports'
class NoRedirect(urllib.request.HTTPRedirectHandler):
 def redirect_request(self,*args,**kwargs):return None
OP=urllib.request.build_opener(NoRedirect())
def get(u):
 for attempt in range(3):
  try:
   with OP.open(urllib.request.Request(u,headers={'User-Agent':'AIPM-Release-Audit/1.0','Accept-Encoding':'identity'}),timeout=12) as r:return r.status,r.read(12_000_001),dict(r.headers),None
  except urllib.error.HTTPError as e:
   result=(e.code,b'',dict(e.headers),None)
   if e.code not in (408,429,500,502,503,504) or attempt==2:return result
  except Exception as e:
   result=(None,b'',{},type(e).__name__)
   if attempt==2:return result
  time.sleep(1+attempt)
 return result
def main():
 a=argparse.ArgumentParser();a.add_argument('--all',action='store_true');args=a.parse_args();m=json.loads((D/'data/index-manifest.json').read_text());base=m['base_url'];P.mkdir(exist_ok=True)
 if m['mode']!='release':raise SystemExit('Candidate build: live release check not run.')
 errors=[]; results=[];ns=urlsplit(base);root=ns.scheme+'://'+ns.netloc+'/';
 def check(name,u,expected=None,digest=None):
  status,body,h,e=get(u);ok=status==expected if expected is not None else status==200
  if digest:ok=ok and hashlib.sha256(body).hexdigest()==digest
  row={'name':name,'url':u,'status':status,'passed':ok,'error':e,'content_type':h.get('Content-Type'),'content_encoding':h.get('Content-Encoding'),'cache_control':h.get('Cache-Control')};results.append(row)
  if not ok:errors.append(name+' '+u+' status or digest mismatch')
  return body
 check('release_manifest',base+'data/index-manifest.json',200,hashlib.sha256((D/'data/index-manifest.json').read_bytes()).hexdigest())
 for path in ['sitemap.xml','sitemap-article.xml','sitemap-wiki.xml','sitemap-topic.xml','sitemap-pages.xml','llms.txt','rss.xml','assets/css/site.css','assets/js/webmcp.js','data/site.json']:
  check('resource',base+path,200,hashlib.sha256((D/path).read_bytes()).hexdigest())
 check('missing_page',base+'__aipm_nonexistent_release_probe_6f3ce90e__/',404)
 pages=[]
 for f in sorted(D.rglob('*.html')):
  p=f.relative_to(D).as_posix()
  if p=='404.html':continue
  u=base+(p[:-10] if p.endswith('index.html') else p);pages.append((u,hashlib.sha256(f.read_bytes()).hexdigest()))
 if not args.all:
  paths=['','wiki/yane-lab/','wiki/product-manager/','topics/entry-camp/','topics/advanced-camp/','topics/vibe-coding/','knowledge/','about/']; pages=[(u,h) for u,h in pages if u[len(base):] in paths];article=next(iter(x for x in m['urls'].items() if x[0].startswith(base+'articles/') and x[0].count('/')==base.count('/')+2),None)
  if article:pages.append(article)
 with concurrent.futures.ThreadPoolExecutor(max_workers=4) as ex:list(ex.map(lambda pair:check('page',pair[0],200,pair[1]),pages))
 image_manifest=P/'wechat-media-manifest.json';images=[]
 if args.all and image_manifest.exists():
  images=[(base+path,record['sha256']) for path,record in json.loads(image_manifest.read_text(encoding='utf8'))['assets'].items() if (D/path).is_file()]
  with concurrent.futures.ThreadPoolExecutor(max_workers=6) as ex:list(ex.map(lambda pair:check('article_image',pair[0],200,pair[1]),images))
 retired_manifest=R/'deploy/retired-articles.json'
 if args.all and retired_manifest.is_file():
  retired=json.loads(retired_manifest.read_text(encoding='utf8'))
  with concurrent.futures.ThreadPoolExecutor(max_workers=4) as ex:list(ex.map(lambda path:check('retired_article',base+path,404),retired))
 status,body,h,e=get(root+'robots.txt');robot={'url':root+'robots.txt','status':status,'error':e,'sitemap_declared':False,'sample_crawl_checks':{}}
 if status==200:
  text=body.decode('utf8',errors='replace');rp=urllib.robotparser.RobotFileParser();rp.parse(text.splitlines());robot['sitemap_declared']=base+'sitemap.xml' in (rp.site_maps() or []);robot['sample_crawl_checks']={ua:rp.can_fetch(ua,base) for ua in ['Googlebot','bingbot','Baiduspider','OAI-SearchBot','Claude-SearchBot']}
  if not robot['sitemap_declared'] or not all(robot['sample_crawl_checks'].values()):errors.append('domain-root robots policy needs owner review (basic parser only)')
 else:errors.append('domain-root robots.txt not confirmed; 404 alone does not block crawling')
 report={'passed':not errors,'base':base,'pages_checked':len(pages),'all_pages_requested':args.all,'results':results,'robots':robot,'errors':errors,'limits':['Strict digest comparison against deployed files, no credentials, no submissions.','Basic robots parser and sample URL only; manually verify crawler-specific policies and CDN behavior.','Does not establish Lighthouse, real-user CWV, external source rights, actual indexing or native WebMCP.']};(P/'v60-live-audit.json').write_text(json.dumps(report,ensure_ascii=False,indent=2));print(f'Live acceptance: {len(results)} requests; {len(errors)} blockers');raise SystemExit(bool(errors))
if __name__=='__main__':main()
