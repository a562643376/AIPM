from pathlib import Path
from collections import Counter
from urllib.parse import urlparse,unquote
import argparse,hashlib,json,re,xml.etree.ElementTree as ET
from bs4 import BeautifulSoup
p=argparse.ArgumentParser();p.add_argument('--dist',default='dist');a=p.parse_args();R=Path(__file__).resolve().parents[1];D=R/a.dist;data=json.loads((D/'data/build.json').read_text());BASE=data['base_url'];basepath=urlparse(BASE).path;errs=[];warnings=[];titles=[];descs=[];canon=set();indexable=set();counts=Counter();soup_cache={}
def problem(f,m):errs.append(f'{f.relative_to(D)}: {m}')
def local(f,u):
    p=urlparse(u)
    if p.scheme and not u.startswith(BASE):return None
    if p.netloc and p.netloc!=urlparse(BASE).netloc:return None
    if p.scheme and u.startswith(BASE):target=D/unquote(p.path[len(basepath):])
    elif p.path.startswith('/'):
        if not p.path.startswith(basepath):return None
        target=D/unquote(p.path[len(basepath):])
    else:target=f.parent/unquote(p.path) if p.path else f
    target=target.resolve();
    if target.is_dir():target=target/'index.html'
    if not target.is_relative_to(D.resolve()):problem(f,'path outside dist '+u);return None
    if not target.exists():problem(f,'broken link '+u);return None
    if p.fragment and target.suffix=='.html':
        s=soup_cache.get(target)
        if s is None:s=BeautifulSoup(target.read_text(encoding='utf8'),'html.parser');soup_cache[target]=s
        if not s.find(id=unquote(p.fragment)):problem(f,'missing fragment '+u)
    return target
for f in sorted(D.rglob('*.html')):
    s=BeautifulSoup(f.read_text(encoding='utf8'),'html.parser');soup_cache[f.resolve()]=s;counts['html']+=1
    if len(s.find_all('h1'))!=1:problem(f,'H1 count '+str(len(s.find_all('h1'))))
    if not s.find('html',lang='zh-CN') or not s.find('main'):problem(f,'missing semantic root')
    for k in ['description','keywords','robots','viewport']:
        t=s.find_all('meta',attrs={'name':k});
        if len(t)!=1 or not t[0].get('content'):problem(f,'missing/duplicate meta '+k)
    title=s.title.get_text(strip=True) if s.title else '';desc=s.find('meta',attrs={'name':'description'})['content'];titles.append(title);descs.append(desc)
    if len(title)>44:warnings.append(f'{f.relative_to(D)}: title length {len(title)}')
    c=s.find('link',rel='canonical');r=s.find('meta',attrs={'name':'robots'})['content'];
    if c:
        cv=c['href'];canon.add(cv);p0=f.relative_to(D).as_posix();expected=BASE+(p0[:-10] if p0.endswith('index.html') else p0)
        if cv!=expected:problem(f,'canonical mismatch '+cv+' != '+expected)
        if not 'noindex' in r:indexable.add(cv)
    elif f.name!='404.html':problem(f,'canonical missing')
    for k in ['og:title','og:description','og:type','og:url','og:image','og:image:alt','og:site_name','og:locale']:
        if not s.find('meta',property=k):problem(f,'missing '+k)
    for k in ['twitter:card','twitter:title','twitter:description','twitter:image','twitter:image:alt']:
        if not s.find('meta',attrs={'name':k}):problem(f,'missing '+k)
    try:
        j=json.loads(s.find('script',type='application/ld+json').string);assert j['@context']=='https://schema.org';assert len(j['@graph'])>=2;assert len([o['@id'] for o in j['@graph'] if '@id' in o])==len(set(o['@id'] for o in j['@graph'] if '@id' in o))
    except Exception as e:problem(f,'JSON-LD invalid '+repr(e))
    for t in s.select('a[href],link[href],script[src],img[src]'):
        if t.find_parent('dialog') and t.name=='img':continue
        u=t.get('href') or t.get('src');
        if u and not u.startswith(('mailto:','tel:','data:')):local(f,u)
    ids=[t['id'] for t in s.find_all(id=True)];
    if len(ids)!=len(set(ids)):problem(f,'duplicate DOM id')
    for i in s.select('.prose img'):
        counts['article_images']+=1
        if not all(i.get(k) for k in ['alt','width','height','srcset','sizes','title']):problem(f,'missing image SEO attributes')
        for candidate in i['srcset'].split(','):local(f,candidate.strip().split()[0])
    counts['article_tables']+=len(s.select('.prose table'))
    if s.select_one('.prose'):
        levels=[int(x.name[-1]) for x in s.select('.prose h1,.prose h2,.prose h3,.prose h4,.prose h5,.prose h6')];last=1
        for l in levels:
            if l>last+1:problem(f,'heading skipped')
            last=l
for vals,kind in [(titles,'title'),(descs,'description')]:
    if any(n>1 for n in Counter(vals).values()):errs.append('Duplicate '+kind+': '+str([s for s,n in Counter(vals).items() if n>1]))
ns={'s':'http://www.sitemaps.org/schemas/sitemap/0.9'};surls=set()
for loc in ET.parse(D/'sitemap.xml').findall('.//s:loc',ns):
    path=local(D/'sitemap.xml',loc.text)
    if path:
        for x in ET.parse(path).findall('.//s:loc',ns):
            local(path,x.text);surls.add(x.text)
if surls!=indexable:errs.append('Sitemap/indexable mismatch '+str(surls^indexable))
for f in D.rglob('llms*.txt'):
    counts['llms_files']+=1
    for u in re.findall(r'\]\((https?://[^\s)]+)\)',f.read_text(encoding='utf8')):
        if u.startswith(BASE):local(f,u)
for f in D.glob('data/content/*.json'):
    x=json.loads(f.read_text());counts['content_records']+=1;target=local(f,x['markdown_url']);
    if target:
        if x['body_markdown'] not in target.read_text(encoding='utf8'):problem(f,'Markdown body mismatch')
    if hashlib.sha256(x['body_markdown'].encode()).hexdigest()!=x['body_sha256']:problem(f,'body hash mismatch')
    local(f,x['url'])
for f in ['taxonomy','entities','facts','sources','relations','index']:
    json.loads((D/'data'/f'{f}.json').read_text())
# Resolve explicit knowledge IDs and source references.
idx={x['id'] for x in json.loads((D/'data/index.json').read_text())};entities={x['id'] for x in json.loads((D/'data/entities.json').read_text())};sources={x['id'] for x in json.loads((D/'data/sources.json').read_text())}
for r in json.loads((D/'data/relations.json').read_text()):
    if r['from'] not in idx|entities or r['to'] not in idx|entities:errs.append('Invalid relation '+str(r))
for x in json.loads((D/'data/facts.json').read_text()):
    if x['entity_id'] not in entities or not set(x['source_ids'])<=sources:errs.append('Invalid fact '+str(x))
if (D/'search').exists() or (D/'admin').exists():errs.append('Forbidden search/admin page')
report={'build':data,'checks':dict(counts),'indexable_urls':len(indexable),'error_count':len(errs),'errors':errs,'warnings':warnings,'not_verified':['public HTTP status, redirects, domain-root robots.txt, real search index, real WebMCP browser, CWV field performance, source publication dates and permissions, external links','JSON-LD syntax and core fields checked, no full Schema.org validator or Rich Results Test']};(R/'reports').mkdir(exist_ok=True);(R/'reports'/'audit.json').write_text(json.dumps(report,ensure_ascii=False,indent=2));print(json.dumps(report,ensure_ascii=False,indent=2));raise SystemExit(bool(errs))
