"""Validate the actual emitted Schema.org subset using a local domain/range profile.
Not a remote validator or a rich-result eligibility test."""
from pathlib import Path
from urllib.parse import urlparse
from datetime import date
from collections import Counter
import json,re
from bs4 import BeautifulSoup
R=Path(__file__).resolve().parents[1];D=R/'dist';P=R/'reports';errors=[];counts=Counter();types=Counter();entity_consistency={};base=json.loads((D/'data/build.json').read_text())['base_url']
common={'@type','@id','name','description','url','alternateName'}
creative=common|{'inLanguage','author','creditText','about','mentions','isPartOf','citation','datePublished','dateModified','image','keywords','isBasedOn','mainEntityOfPage','headline','provider','mainEntity','publisher'}
profile={
 'WebSite':creative,'WebPage':creative|{'breadcrumb','isAccessibleForFree'},'CollectionPage':creative|{'breadcrumb','isAccessibleForFree'},'Article':creative|{'articleSection'},'Course':creative,'CreativeWork':creative,'DefinedTermSet':creative,
 'Organization':common|{'brand'},'Person':common,'Brand':common,'DefinedTerm':common|{'inDefinedTermSet'},
 'BreadcrumbList':common|{'itemListElement'},'ItemList':common|{'itemListElement'},'ListItem':common|{'item','position'},'ImageObject':creative|{'caption','width','height'}}
E={e['@id']:e for e in json.loads((D/'data/entities.json').read_text())}
for p in sorted(D.rglob('*.html')):
 counts['pages']+=1;page=str(p.relative_to(D));s=BeautifulSoup(p.read_text(),'html.parser');g=json.loads(s.find('script',type='application/ld+json').string)['@graph'];nodes={o['@id']:o for o in g if '@id' in o}
 def err(msg):errors.append({'page':page,'issue':msg})
 def absolute(v):return isinstance(v,str) and urlparse(v).scheme in ('http','https') and bool(urlparse(v).netloc)
 def ref(o,expected=None):
  if not isinstance(o,dict) or '@id' not in o:err('expected ID reference');return
  target=nodes.get(o['@id']);
  if not target:err('unresolved ref '+str(o['@id']));return
  if expected and target.get('@type') not in expected:err('invalid range '+str(o['@id']))
 def node(o):
  t=o.get('@type');types[t]+=1;counts['nodes_checked']+=1
  if t not in profile:err('unrecognized type '+str(t));return
  extra=set(o)-profile[t]
  if extra:err('out-of-profile properties '+str(extra)+' on '+t)
  for k in ('@id','url'):
   if k in o and not absolute(o[k]):err('invalid URL '+k)
  if t not in ('BreadcrumbList','ItemList','ListItem','ImageObject') and not o.get('name'):err('missing name on '+t)
  for k in ('name','description','headline','creditText','caption','inLanguage'):
   if k in o and not isinstance(o[k],str):err('non-text '+k)
  for k in ('datePublished','dateModified'):
   if k in o:
    try:date.fromisoformat(o[k][:10])
    except Exception:err('invalid date '+k)
  for k,ts in [('mainEntityOfPage',{'WebPage','CollectionPage'}),('isPartOf',{'WebSite','WebPage','CollectionPage'}),('provider',{'Organization','Person'}),('publisher',{'Organization','Person'}),('brand',{'Brand','Organization'}),('inDefinedTermSet',{'DefinedTermSet'}),('mainEntity',None),('breadcrumb',{'BreadcrumbList'})]:
   if k in o:ref(o[k],ts)
  for k in ('about','mentions'):
   for v in o.get(k,[]):ref(v)
  if 'author' in o:
   a=o['author'];ref(a,{'Organization','Person'});
   if a.get('name') not in ('言e实验室','AI产品经理说') or a.get('@type')!='Organization':err('author attribution mismatch')
  if t in ('ItemList','BreadcrumbList'):
   for i,v in enumerate(o.get('itemListElement',[]),1):
    if v.get('@type')!='ListItem' or v.get('position')!=i:err('list order/type mismatch')
    if 'item' in v and not absolute(v['item']):err('invalid breadcrumb URL')
    node(v)
  if t=='Article':
   if not o.get('headline') or not o.get('author') or not o.get('mainEntityOfPage') or o.get('creditText')!=('AI产品经理说' if o.get('author',{}).get('name')=='AI产品经理说' else '转载自言e实验室'):err('article required local fields missing')
   for k in ('citation','isBasedOn'):
    if k in o and not all(absolute(v) for v in (o[k] if isinstance(o[k],list) else [o[k]])):err('invalid provenance URL')
   for v in o.get('image',[]):node(v)
  if t=='ImageObject' and not all(isinstance(o.get(k),int) and o[k]>0 for k in ('width','height')):err('image dimensions invalid')
  if o.get('@id') in E:
   e=E[o['@id']]
   if o.get('name')!=e['name'] or o.get('description')!=e.get('description'):err('cross-page entity identity mismatch '+e['id'])
 for o in g:node(o)
 canonical=s.select_one('link[rel=canonical]')
 if canonical:
  web=nodes.get(canonical['href']+'#webpage',{})
  if web.get('inLanguage')!='zh-CN' or web.get('url')!=canonical['href']:err('page identity mismatch')
  if web.get('description')!=s.select_one('meta[name=description]')['content']:err('summary mismatch')
 if s.select_one('article.lesson-copy'):
  record=json.loads((p.parent/'source.json').read_text(encoding='utf8'))
  article=nodes.get(record['url']+'#content',{})
  if article.get('isBasedOn')!=record['source'] or record['source']!=s.select_one('.source a')['href']:err('reprint source mismatch')
  if not record['text'] or record['text']!=s.select_one('article.lesson-copy').get_text(' ',strip=True):err('machine-readable text mismatch')
  if article.get('datePublished')!=record['datePublished'] or article.get('articleSection')!=record['section']:err('reprint metadata mismatch')
 # Same visible attribution and publication date across formats, no fake scheduled datePublished.
 if s.select_one('.prose') and any(o.get('@type')=='Article' for o in g):
  o=next(o for o in g if o.get('@type')=='Article');meta=s.select_one('.meta').get_text(' ',strip=True)
  if '作者：'+o['author']['name'] not in meta or o['creditText'] not in s.select_one('.source').get_text():err('visible attribution absent')
  if 'datePublished'in o and o['datePublished'] not in meta:err('date not visible')
  if '拟发布日期' in meta and 'datePublished'in o:err('editorial schedule emitted as actual date')
report={'checks':dict(counts),'types':dict(types),'error_count':len(errors),'errors':errors,'limits':['Local profile covering emitted types and properties; checks references, value ranges, dates, identity consistency, visible attribution.','Not the official Schema.org validator or Google Rich Results Test; live crawling eligibility not tested.'],'reference_docs':['https://schema.org/Article','https://schema.org/Course','https://schema.org/DefinedTerm','https://schema.org/DefinedTermSet','https://developers.google.com/search/docs/appearance/structured-data/article']}
(P/'v54-schema-audit.json').write_text(json.dumps(report,ensure_ascii=False,indent=2));print(json.dumps(report,ensure_ascii=False,indent=2));raise SystemExit(bool(errors))
