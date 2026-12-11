"""Offline P0 structural cross-format audit. Not an external Schema validator or editorial approval."""
from pathlib import Path
from collections import Counter,deque,defaultdict
from urllib.parse import urljoin,urlparse,unquote
import re,json,hashlib,yaml,csv
from bs4 import BeautifulSoup
from public_copy import public_body, public_description
R=Path(__file__).resolve().parents[1];D=R/'dist';P=R/'reports';data=lambda n:json.loads((D/'data'/n).read_text());base=data('build.json')['base_url'];basepath=urlparse(base).path
E={x['id']:x for x in data('entities.json')};S={x['id']:x for x in data('sources.json')};F=data('facts.json');I={x['id']:x for x in data('index.json')};relations=data('relations.json');errors=[];warnings=[];metrics=Counter();graph=defaultdict(set);htmls={};source_review=[]
def err(id,msg):errors.append({'id':id,'issue':msg})
def load_doc(p):
 _,h,b=re.split(r'^---\s*$',p.read_text(encoding='utf8'),maxsplit=2,flags=re.M);x=yaml.safe_load(h);x['description']=public_description(x);return x,public_body(x['id'],b.strip())
raw={x['id']:(x,b) for p in (R/'content').rglob('*.md') for x,b in [load_doc(p)]}
for f in D.rglob('*.html'):
 path=f.relative_to(D).as_posix();u=base+(path[:-10] if path.endswith('index.html') else path);s=BeautifulSoup(f.read_text(encoding='utf8'),'html.parser');htmls[u]=s
 for a in s.select('a[href]'):
  v=urljoin(u,a['href']).split('#')[0].split('?')[0]
  if v.startswith(base):graph[u].add(v)
# Reachability via actual HTML links, not sitemap XML or JSON.
q=deque([(base,0)]);depth={base:0}
while q:
 a,n=q.popleft()
 for b in graph[a]:
  if b in htmls and b not in depth:depth[b]=n+1;q.append((b,n+1))
for u in htmls:
 if u not in depth and not u.endswith('404.html'):err(u,'unreachable via HTML links')
metrics['reachable_pages']=len(depth);metrics['max_click_depth']=max(depth.values());metrics['content_depth_over_3']=sum(depth.get(x['url'],999)>3 for x in I.values())
# Structural Schema graph integrity, source/body and metadata equality for each page.
uri_to_entity={x['@id']:x for x in E.values()};assert len(uri_to_entity)==len(E)
valid_types={'Article','DefinedTerm','Brand','Course','CreativeWork'}
for id,x in I.items():
 j=data('content/'+id+'.json');src,b=raw[id];s=htmls[x['url']];m=(D/unquote(urlparse(j['markdown_url']).path[len(basepath):])).read_text(encoding='utf8');prose=s.select_one('.prose');
 if not prose or hashlib.sha256(prose.decode_contents().encode()).hexdigest()!=j['body_html_sha256']:
  # Jinja and parser may serialize void tags differently; compare parsed serialized DOM.
  if not prose:err(id,'missing HTML body')
  else:
   # digest compared with the canonical renderer's normalized BeautifulSoup output
   if hashlib.sha256(str(BeautifulSoup(prose.decode_contents(),'html.parser')).encode()).hexdigest()!=j['body_html_sha256']:err(id,'HTML body digest mismatch')
 if j['body_markdown']!=b or b not in m:err(id,'source/Markdown/JSON body mismatch')
 if j['title']!=src['title'] or j['description']!=src['description'] or j['revision']!=src['revision']:err(id,'source/JSON metadata mismatch')
 if s.h1.get_text(strip=True)!=j['title'] or s.find('meta',attrs={'name':'description'})['content']!=j['description']:err(id,'HTML metadata mismatch')
 if not set(j['source_ids'])<=S.keys():err(id,'invalid source reference')
 if not j['source_ids'] and src['type']!='wiki':err(id,'no provenance record')
 if not set(j['entities'])<=E.keys():err(id,'unresolved entity')
 if set(j['entities'])!=set(src['entities']):err(id,'entity mismatch')
 if set(j['about_entities'])&set(j['mention_entities']):err(id,'about and mentions overlap')
 if not set(j['related_content'])<=I.keys():err(id,'related content ID missing')
 for rel in j['related_content']:
  if I[rel]['url'] not in graph[x['url']]:err(id,'related JSON not linked in HTML')
 if set(j['related_content'])!={v['to'] for v in relations if v['from']==id and v['type']=='related'}:err(id,'related graph mismatch')
 for k in ('published_at','updated_at'):
  if j[k] and str(j[k]) not in m:err(id,k+' missing from Markdown')
 if j.get('original_publisher') and (j['original_publisher'] not in m or j['original_publisher'] not in s.select_one('.source').get_text()):err(id,'original publisher provenance mismatch')
 g=json.loads(s.find('script',type='application/ld+json').string)['@graph'];nodes={o['@id']:o for o in g if '@id' in o};page=nodes.get(x['url']+'#webpage');o=nodes.get(page.get('mainEntity',{}).get('@id')) if page else None
 if not o or o.get('@type') not in valid_types or o.get('name')!=(next((e['name'] for e in E.values() if (e.get('wiki_id') or e.get('content_id'))==id),j['title'])) or o.get('description')!=j['description']:err(id,'Schema primary entity mismatch')
 else:
  if src['type']=='article' and (o.get('headline')!=j['title'] or o.get('mainEntityOfPage',{}).get('@id')!=page['@id']):err(id,'Article headline/page mismatch')
  if src['type']=='topic' and src.get('topic_type')=='course':
   if o.get('@type')!='Course' or nodes.get(o.get('provider',{}).get('@id'),{}).get('@type')!='Organization':err(id,'Course provider type mismatch')
  for k in ('about','mentions'):
   for ref in o.get(k,[]):
    if ref.get('@id') not in nodes:err(id,'unresolved Schema '+k)
  if o.get('author') and o['author']['name']!=j['author']:err(id,'author mismatch')
  if src['type']=='article' and (o.get('author',{}).get('@type')!='Organization' or o.get('author',{}).get('name')!=j['author']):err(id,'missing collective author')
  if j.get('scheduled_at') and not j['published_at'] and 'datePublished' in o:err(id,'schedule falsely marked published')
  for k,field in [('datePublished','published_at'),('dateModified','updated_at')]:
   if o.get(k) and str(o[k])!=str(j.get(field)):err(id,'date mismatch')
 if 'noindex' in s.find('meta',attrs={'name':'robots'})['content'] and not src.get('archive_only'):err(id,'unexpected noindex')
 if src.get('archive_only') and 'noindex' not in s.find('meta',attrs={'name':'robots'})['content']:err(id,'archive indexed')
 if not j['author']:metrics['unknown_author']+=1
 if not j['published_at']:metrics['unknown_original_date']+=1
 if not j['about_entities'] and not [e for e in j['mention_entities'] if e!='entity-community-aigc']:metrics['provenance_only_entities']+=1
 if len(src['seo_title'])>35:metrics['seo_title_over35']+=1
 if len(src['description'])<70:metrics['short_description']+=1
 if len(src['description'])>120:metrics['long_description']+=1
 if src['description']!=j['description']:err(id,'description mismatch')
 if j.get('publication_review')!='approved':metrics['pending_publication_review']+=1
 if src['type']=='article' and src['id'].startswith('article-wx-'):metrics['historical_articles']+=1
 metrics['content_cross_checked']+=1
 # Potential PII flags only, not claims. Report IDs not actual personal data.
 flags=[]
 if re.search(r'(?<!\d)1[3-9]\d{9}(?!\d)',b):flags.append('possible_phone')
 if re.search(r'[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}',b):flags.append('possible_email')
 if re.search(r'(身份证号|身份证号码|身份证编号|家庭住址|个人微信号)',b):flags.append('sensitive_text_keyword')
 if flags:source_review.append({'id':id,'flags':flags})
for f in F:
 if f['entity_id'] not in E or not set(f['source_ids'])<=S.keys():err(f['id'],'fact reference unresolved')
 if not f.get('source_version') or not f.get('verification_status'):err(f['id'],'missing fact provenance')
# Course fact values verified from exact provided source in upgrade, audit their presentation.
for id in ['topic-entry-camp','topic-advanced-camp']:
 j=data('content/'+id+'.json');t=htmls[j['url']].select_one('article').get_text(' ',strip=True);need=['一年','开始观看录播','6次','30–60','按个人需要','一次免费延期','长期有效']
 for v in need:
  if v not in t:err(id,'course fact display missing '+v)
metrics['facts']=len(F);metrics['entities']=len(E);metrics['relations']=len(relations);metrics['source_records']=len(S);metrics['potential_pii_review_pages']=len(source_review)
report={'metrics':dict(metrics),'errors':errors,'error_count':len(errors),'potential_pii_review':source_review,'limits':['Editorial accuracy, authorization, personal information and actual original authors still require human confirmation.','Schema local profile validates primary types, properties, consistency and references, not all Schema.org domain/range or rich results eligibility.','Similarity flags and archive decisions based on text; original images unavailable.','No live HTTP, root robots or native WebMCP acceptance.']}
(P/'p0-audit.json').write_text(json.dumps(report,ensure_ascii=False,indent=2));print(json.dumps(report,ensure_ascii=False,indent=2));raise SystemExit(bool(errors))
