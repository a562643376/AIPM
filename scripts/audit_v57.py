"""Whole-site enhancement regression, accessibility markup and asset budgets (offline)."""
from pathlib import Path
from bs4 import BeautifulSoup
from urllib.parse import urlsplit, urljoin
from collections import Counter,defaultdict
import json,gzip,hashlib,re,xml.etree.ElementTree as ET,csv,argparse
ap=argparse.ArgumentParser();ap.add_argument('--release',action='store_true');args=ap.parse_args()
R=Path(__file__).resolve().parents[1];D=R/'dist';P=R/'reports';P.mkdir(exist_ok=True)
read=lambda p:json.loads((D/p).read_text());base=read('data/build.json')['base_url'];errors=[];warnings=[];counts=Counter();ext=defaultdict(set);sizes=[];old=json.loads((P/'v56-baseline.json').read_text());seen=set();indexable=set();share=set()
# V6.3 intentionally revises the generated navigation and editorial pages, not content detail pages.
copy_baseline=json.loads((P/'v64-copy-baseline.json').read_text()); content_pages={x['url'][len(base):]+'index.html' for x in read('data/index.json')}; copy_records={};word_schema={}
for path,fields in copy_baseline['content_overrides'].items():old[path].update(fields)
def check(ok,msg):
 if not ok:errors.append(msg)
import handbook
lessons=handbook.load(R)
lesson_paths={'handbook/index.html'} | {'handbook/'+k+'/index.html' for k in lessons}
courses=json.loads((R/'content/course-landings/courses.json').read_text(encoding='utf8'))
course_paths={'courses/index.html'} | {f"courses/{course['slug']}/index.html" for course in courses}
for f in sorted(D.rglob('*.html')):
 path=f.relative_to(D).as_posix();seen.add(path);s=BeautifulSoup(f.read_text(),'html.parser');prose=s.select_one('.prose');counts['pages']+=1
 if not s.select_one('main#main') or len(s.select('main'))!=1:errors.append(path+' main landmark')
 check(bool(s.select_one('a.skip[href="#main"]')),path+' skip link');check(s.html.get('lang')=='zh-CN',path+' lang')
 check(all(n.get('aria-label') or n.get('aria-labelledby') for n in s.select('nav')),path+' nav label')
 for t in s.select('a[href],button,summary'):
  counts['controls']+=1
  if not (t.get_text(' ',strip=True) or t.get('aria-label') or t.get('aria-labelledby') or any(i.get('alt') for i in t.select('img'))):errors.append(path+' unnamed control')
  if t.name=='a':
   u=t['href'];p=urlsplit(u)
   if p.scheme in ('http','https') and not u.startswith(base):ext[u.split('#')[0]].add(path)
   if p.scheme and p.scheme not in ('http','https','mailto','tel'):errors.append(path+' dangerous link protocol')
 for im in s.select('img'):
  counts['images']+=1;check(im.has_attr('alt'),path+' img alt')
 for tab in s.select('.prose table'):
  counts['tables']+=1;check(bool(tab.select('th[scope=col]')),path+' table headers')
 for dialog in s.select('dialog'):
  check(bool(dialog.get('aria-label') or (dialog.get('aria-labelledby') and s.find(id=dialog['aria-labelledby']))),path+' dialog name')
 for t in s.select('[aria-labelledby]'):
  check(all(s.find(id=i) for i in t['aria-labelledby'].split()),path+' bad labelledby')
 c=s.select_one('link[rel=canonical]');robots=s.select_one('meta[name=robots]')['content'];
 if c and 'noindex' not in robots:indexable.add(c['href'])
 sh=s.select_one('meta[property="og:image"]')['content'];share.add(sh);check(sh.startswith(base) and (D/sh[len(base):]).is_file(),path+' invalid share image')
 for k in ('og:image:type','og:image:width','og:image:height'):check(bool(s.select_one(f'meta[property="{k}"]')),path+' missing '+k)
 check(bool(s.select_one('link[rel=apple-touch-icon]')),path+' missing touch icon')
 # Preserve V5.6 TDK/schema/visible body, headings, image and table counts.
 h=lambda t:hashlib.sha256(t.encode()).hexdigest()
 rec={'schema':h(str(s.find('script',type='application/ld+json').string)),'tdk':h(str(s.title)+str(s.find('meta',attrs={'name':'description'}))+str(s.find('meta',attrs={'name':'keywords'}))+str(s.find('meta',attrs={'name':'robots'}))+str(c)),'prose_text':h(re.sub(r'\s+','',prose.get_text(' ',strip=True))) if prose else None,'heading_anchors':[(x.get('id'),x.get_text(' ',strip=True)) for x in s.select('.prose h2,.prose h3,.prose h4,.prose h5,.prose h6')],'media_count':len(s.select('.prose img')),'table_count':len(s.select('.prose table'))}
 if path in lesson_paths:
  check(handbook.verify(lessons,path,s),path+' handbook content mismatch')
 elif path in course_paths:
  check(bool(s.select_one('header.site-header') and s.select_one('footer.site-footer')),path+' shared site navigation')
  if path!='courses/index.html':
   check(len(s.select('.course-landing h1'))==1,path+' course title')
   check(bool(s.select_one('.course-landing #outline') and s.select_one('.course-landing #wechat-consultation')),path+' course sections')
 elif path not in content_pages:
  copy_records[path]=rec if not args.release else {k:v for k,v in rec.items() if k in ('prose_text','heading_anchors','media_count','table_count') and not (path=='about/index.html' and k=='prose_text')}
  if args.release and path=='about/index.html':
   operator=read('data/site.json').get('operator'); text=prose.get_text(' ',strip=True) if prose else ''
   check(bool(operator) and ('网站运营主体：'+operator+'。') in text and '经授权转载自言e实验室的历史文章' in text and '网站运营主体尚待正式确认' not in text,path+' approved operator disclosure')
 elif not args.release:
  for k,v in rec.items():
   if k=='schema' and s.select_one('meta[name=author][content="AI产品经理说"]'):word_schema[path]=v;continue
   check(json.dumps(v,ensure_ascii=False)==json.dumps(old.get(path,{}).get(k),ensure_ascii=False),path+' regression '+k)
 else:
  for k in ('prose_text','heading_anchors','media_count','table_count'):
   if path=='about/index.html' and k=='prose_text':
    operator=read('data/site.json').get('operator')
    text=prose.get_text(' ',strip=True) if prose else ''
    check(bool(operator) and ('网站运营主体：'+operator+'。') in text and '经授权转载自言e实验室的历史文章' in text and '网站运营主体尚待正式确认' not in text,path+' approved operator disclosure')
   else:check(json.dumps(rec[k],ensure_ascii=False)==json.dumps(old.get(path,{}).get(k),ensure_ascii=False),path+' regression '+k)
 raw=f.read_bytes();sizes.append((len(raw),len(gzip.compress(raw)),path));check(len(raw)<=150000,path+' HTML exceeds 150 KB budget')
check(seen==set(old)|lesson_paths|course_paths,'URL inventory changed')
if not args.release:check(len(word_schema)==copy_baseline.get('editorial_article_count',29) and hashlib.sha256(json.dumps(word_schema,sort_keys=True,separators=(',',':')).encode()).hexdigest()==copy_baseline['word_schema_sha256'],'Word article schema regression')
check(len(copy_records)==copy_baseline['page_count'],'public copy page count')
copy_digest=hashlib.sha256(json.dumps(copy_records,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()).hexdigest()
check(copy_digest==copy_baseline['release_sha256' if args.release else 'candidate_sha256'],'V6.4 public copy regression')
manifest=read('data/index-manifest.json');check(set(manifest['urls'])==indexable,'manifest URL coverage')
for u,digest in manifest['urls'].items():
 path=u[len(base):];f=D/(path+'index.html' if path.endswith('/') or not path else path);check(hashlib.sha256(f.read_bytes()).hexdigest()==digest,'manifest digest '+path)
r=read('data/relation-index.json');keys=read('data/relation-keys.json');check(set(keys)==set(r),'relation keys')
for k in keys:check(read('data/relations-by-id/'+k+'.json')==r[k],'relation shard '+k)
for x in read('data/index.json'):
 f=read('data/content/'+x['id']+'.json');check(x['status']==f['status'] and x['index_policy']==f['index_policy'],'index policy '+x['id'])
assets={}
for f in sorted((D/'assets').rglob('*')):
 if f.is_file() and f.suffix in ('.js','.css'):
  raw=f.read_bytes();g=len(gzip.compress(raw));assets[f.relative_to(D).as_posix()]={'raw':len(raw),'gzip':g};check(g<= (40000 if f.suffix=='.css' else 30000),'asset budget '+str(f))
ns={'s':'http://www.sitemaps.org/schemas/sitemap/0.9','i':'http://www.google.com/schemas/sitemap-image/1.1'};images=[]
for f in D.glob('sitemap-*.xml'):
 root=ET.parse(f);urls=root.findall('s:url',ns);check(len(urls)<=10000 and f.stat().st_size<=5000000,'sitemap size '+f.name)
 for node in root.findall('.//i:loc',ns):
  u=node.text;check(u.startswith(base) and (D/u[len(base):]).is_file(),'invalid image sitemap URL');images.append(u)
with (P/'v57-external-links.csv').open('w',encoding='utf-8-sig',newline='') as f:
 w=csv.writer(f);w.writerow(['url','page_count','pages','status']);w.writerows((u,len(paths),' | '.join(sorted(paths)),'not_network_checked') for u,paths in sorted(ext.items()))
report={'passed':not errors,'error_count':len(errors),'errors':errors,'warnings':warnings,'counts':dict(counts),'index_manifest_urls':len(indexable),'relation_shards':len(keys),'distinct_share_images':len(share),'image_sitemap_entries':len(images),'external_unique_urls':len(ext),'external_domains':len({urlsplit(u).netloc for u in ext}),'assets_bytes':assets,'html_max_bytes':max(sizes)[0],'html_max_gzip_bytes':max(x[1] for x in sizes),'largest_html_pages':sorted(sizes,reverse=True)[:5],'limitations':['Offline accessibility markup checks only, not WCAG certification.','External URL inventory not a network status check.','gzip estimates do not establish actual HTTP compression or Core Web Vitals.']}
(P/'v57-tech-audit.json').write_text(json.dumps(report,ensure_ascii=False,indent=2));print(json.dumps(report,ensure_ascii=False,indent=2));raise SystemExit(bool(errors))
