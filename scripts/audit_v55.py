"""Offline knowledge expansion regression checks; editorial/source rights not validated."""
import json,re,hashlib,yaml
from pathlib import Path
from collections import Counter
from public_copy import public_body
R=Path(__file__).resolve().parents[1]; D=R/'dist'; P=R/'reports'
def read(n):return json.loads((D/'data'/n).read_text())
def y(n):return yaml.safe_load((R/'knowledge'/n).read_text())
def h(s):return hashlib.sha256(s.encode()).hexdigest()
raw={}
for p in (R/'content').rglob('*.md'):
 _,m,b=re.split(r'^---\s*$',p.read_text(),maxsplit=2,flags=re.M);m=yaml.safe_load(m);raw[m['id']]=(m,b.strip())
errors=[]
def check(ok,msg):
 if not ok:errors.append(msg)
base=json.loads((P/'v55-article-baseline.json').read_text()); check(len(base)==274,'baseline count')
for i,digest in base.items():check(i in raw and h(raw[i][1])==digest,'article changed: '+i)
qa=json.loads((P/'v55-qa-coverage.json').read_text());check(Counter(x['content_id'] for x in qa)=={'topic-entry-camp':38,'topic-advanced-camp':35},'QA count')
for x in qa:
 body=raw[x['content_id']][1];question=x['question'] if x['handling']!='historical_price_summary' else '33. 报名前怎样咨询，咨询费用如何确认？';check(question in body and x['citation_url'] in body,'missing QA '+x['question'])
E={x['id'] for x in read('entities.json')};S={x['id'] for x in read('sources.json')};rels=read('relations.json');idx=read('relation-index.json')
for x in y('entity-relations.yaml'):
 check(x['from'] in E and x['to'] in E and set(x['source_ids'])<=S,'invalid typed relation '+str(x));check(x in rels,'missing typed relation '+str(x))
for x in rels:check(x in idx.get(x['from'],{}).get('outgoing',[]) and x in idx.get(x['to'],{}).get('incoming',[]),'missing reverse relation '+str(x))
for x in read('intents.json'):check(set(x['content_ids'])<=raw.keys(),'intent ref '+x['id'])
for x in read('handbook.json'):check(x['source_id'] in S and x['content_id'] in raw,'handbook ref '+x['source_id'])
for x in read('revisions.json'):check(x['content_id'] in raw and x['body_sha256']==h(public_body(x['content_id'],raw[x['content_id']][1])) and x['revision']==raw[x['content_id']][0]['revision'],'revision mismatch '+x['content_id'])
import handbook
children=[c for d in read('taxonomy.json') for c in d['children']];check(len(children)==33 and sum(c['count'] for c in children)==len(raw)+len(handbook.load(R)),'taxonomy count')
for c in children:
 if c['count']:check(bool(c['path']) and (D/c['path']/'index.html').is_file(),'missing subdomain '+c['id'])
 else:check(not c.get('path'),'empty subdomain has URL '+c['id'])
report={'preserved_article_bodies':len(base),'qa_questions':len(qa),'handbook_sources':len(read('handbook.json')),'typed_relations':len(y('entity-relations.yaml')),'relations_with_reverse_index':len(rels),'intent_mappings':len(read('intents.json')),'revision_records':len(read('revisions.json')),'subdomains_with_content':sum(bool(c['count']) for c in children),'empty_subdomains':[c['name'] for c in children if not c['count']],'errors':errors,'error_count':len(errors),'limits':['Source quotes and classifications require editorial review; hashes verify regression, not source accuracy or publication rights.','Baseline regression intentionally covers this V5.5 batch; future edits require approved baseline/revision updates.']}
(P/'v55-audit.json').write_text(json.dumps(report,ensure_ascii=False,indent=2));print(json.dumps(report,ensure_ascii=False,indent=2));raise SystemExit(bool(errors))
