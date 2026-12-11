"""Reject editorial processing language in public pages and machine-readable copy.
Original professional content is not subjected to a blanket technical-word ban.
"""
from pathlib import Path
import json,re,hashlib,yaml
from bs4 import BeautifulSoup
R=Path(__file__).resolve().parents[1];D=R/'dist';P=R/'reports';errors=[]
pattern=re.compile(r'据用户提供|用户提供的(?:微信|课程|正文|供稿|原始)|用户确认(?:供稿|署名|转载)|知识库切片|正文切片|图片OCR|OCR记录|OCR切片|现存切片|本轮未|原图未|原始图片及HTML|供稿原件|来源台账|12月1日采集|2026-12-01采集|可恢复的文字|当前知识库仅保存|用户提供课程知识库|原文未随资料提供')
editorial=re.compile(r'用户提供|用户确认|采集|OCR|切片|供稿原件|来源台账|本轮未|原图未|原始图片及HTML')
def scan(label,text,pat=pattern):
 for m in pat.finditer(text):errors.append({'location':label,'term':m.group()})
html_count=0
for p in D.rglob('*.html'):
 s=BeautifulSoup(p.read_text(encoding='utf8'),'html.parser');html_count+=1
 scan(str(p.relative_to(D)),s.get_text(' ',strip=True))
 for n in s.select('.source'):scan(str(p.relative_to(D))+':source',n.get_text(' ',strip=True),editorial)
 for n in s.select('meta[name=description],meta[property="og:description"],meta[name="twitter:description"]'):scan(str(p.relative_to(D))+':description',n.get('content',''))
 if not p.relative_to(D).as_posix().startswith('articles/'):
  for n in s.select('.prose'):scan(str(p.relative_to(D))+':editorial body',n.get_text(' ',strip=True),editorial)
raw={}
for p in (R/'content').rglob('*.md'):
 _,m,b=re.split(r'^---\s*$',p.read_text(),maxsplit=2,flags=re.M);m=yaml.safe_load(m);raw[m['id']]=b.strip()
article_count=0;content_count=0
for p in (D/'data/content').glob('*.json'):
 x=json.loads(p.read_text());content_count+=1
 scan(x['id']+':source_note',x['source_note'],editorial)
 scan(x['id']+':references',json.dumps(x['references'],ensure_ascii=False),editorial)
 scan(x['id']+':description',x['description'])
 if x['type']=='article':
  article_count+=1
  if raw[x['id']]!=x['body_markdown']:errors.append({'location':x['id'],'term':'article body changed'})
 else:scan(x['id']+':body',x['body_markdown'],editorial)
 if x['type']=='article' and x['attribution']!='转载自言e实验室':errors.append({'location':x['id'],'term':'attribution missing'})
for name in ['sources.json','handbook.json']:
 for x in json.loads((D/'data'/name).read_text()):
  for k in ('note','summary'):scan(name+':'+x.get('id',x.get('source_id',''))+':'+k,x.get(k,''),editorial)
markdown_count=0
for p in D.rglob('*.md'):
 t=p.read_text();markdown_count+=1;scan(str(p.relative_to(D)),t)
 if '\n## 内容来源与说明\n' in t:scan(str(p.relative_to(D))+':source',t.rsplit('\n## 内容来源与说明\n',1)[1],editorial)
for p in D.rglob('llms*.txt'):scan(str(p.relative_to(D)),p.read_text())
report={'passed':not errors,'error_count':len(errors),'html_pages':html_count,'content_records':content_count,'unchanged_article_bodies':article_count,'markdown_pages':markdown_count,'errors':errors,'scope':'Public editorial and source language; technical terms in genuine article text are not removed.'}
(P/'v63-public-copy-audit.json').write_text(json.dumps(report,ensure_ascii=False,indent=2));print(json.dumps(report,ensure_ascii=False,indent=2));raise SystemExit(bool(errors))
