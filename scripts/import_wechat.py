from pathlib import Path
import zipfile,json,collections,re,hashlib,csv,yaml,sys,unicodedata
from urllib.parse import urlparse
R=Path(__file__).resolve().parents[1]
Z=Path(sys.argv[1]); z=zipfile.ZipFile(Z)
rows=[json.loads(l) for l in z.read(next(n for n in z.namelist() if n.endswith('/chunks.jsonl'))).splitlines()]
groups=collections.defaultdict(list)
for r in rows:
 if r['source']=='wechat':groups[r['document_id']].append(r)
def norm(s):return re.sub(r'[\s\u200b\ufeff]+','',unicodedata.normalize('NFKC',s)).lower()
def exclude(t):
 t=norm(t)
 if '求职诊断服务' in t:return '求职诊断服务'
 if '研习社官网精彩上线' in t:return '旧官网上线'
 if re.search(r'\d+天.*aigc产品经理.*(?:项目实战营|快速转行|快速入行)|\d+天.*快速入行aigc产品经理',t):return '限时AIGC项目/转行营'
 if '招生' in t:return '招生推广'
 if re.search(r'新课低至|课程限时优惠|课程首发价',t):return '课程价格推广'
 if re.search(r'招募中|火热招募|开始招募|零基础可报',t) and re.search(r'课程|训练营|破局营|入局营|aigc产品经理|快速入行',t):return '课程招募'
 if re.search(r'开课|开营|开班|截止报名|开始报名|首期专属福利',t) and re.search(r'实战营|训练营|求职陪跑|入局营|破局营|课程体系|拿到ai行业心动的offer',t):return '课程开班/报名推广'
 if re.search(r'aigc产品经理(?:求职陪跑|项目实战营)',t) and re.search(r'全程护航|超高性价比|直通入职',t):return '旧课程推广'
 if 'vibecoding实战营' in t and re.search(r'北京首站|上海站来了|开营',t):return '实战营报名推广'
 return ''
def assemble(rs):
 out=''; removed=0
 for r in sorted(rs,key=lambda r:r['ordinal']):
  s=r['text'].strip('\n\r ')
  if not s.strip():continue
  overlap=next((k for k in range(min(len(out),len(s),1500),19,-1) if out[-k:]==s[:k]),0)
  if overlap:out+=s[overlap:];removed+=overlap
  else:out+= ('\n\n' if out else '')+s
 return out,removed
# Preserve original content, redact contact strings (no personal information is needed for archival reading).
def redact(s):
 s,n1=re.subn(r'(?<!\d)1[3-9]\d{9}(?!\d)','[联系方式已省略]',s)
 s,n2=re.subn(r'(?<![\w/])[A-Za-z0-9_.+%-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}(?![\w/])','[邮箱已省略]',s)
 return s,n1+n2
# Use explicit title signals rather than guessing classification from repeated article footers.
rules=[('career','job-search',r'招聘|校招|求职资讯|面试|简历|背调|offer喜报|学员喜报|内推'),('career','transition',r'offer攻略|转行|转型|入行|入职|成长之路|求职经验'),('practice','cases',r'学员作品|学员作业|讲师作品|路演|项目复盘|结营|学员分享|实践分享'),('research','trends',r'周报|一周新闻|年度总结|热点报告|行业.*速览|资讯'),('practice','implementation',r'coding|编程|开发|上线|代码|实操|教程|搭建|共学|打卡'),('technology','retrieval',r'\brag\b|知识库|检索|搜索'),('technology','agents',r'agent|mcp|workflow|智能体|工作流|harness|langchain|langgraph'),('technology','applications',r'prompt|提示词|微调|fine.?tun|生成|作图|绘画|语音|视频'),('technology','models',r'大模型|模型|deepseek|chatgpt|gpt|claude|sora|智能涌现|具身智能'),('scenarios','marketing',r'营销|出海|运营|小红书|增长|创作'),('product','evaluation',r'评测|测评|评估'),('product','value',r'商业|创业|成本|生意|roi'),('product','design',r'交互|设计|产品方法|需求|方案|原型|产品感'),('research','jobs',r'岗位|城市画像|人才|洗牌'),('industry','organization',r'组织|协作'),('career','learning',r'学习|入门|知识|公开课|手册|指南|能力'),('research','industry',r'行业|产业|市场|趋势|报告'),('industry','roles',r'产品经理|职业')]
def classify(t):
 for a,b,p in rules:
  if re.search(p,t,re.I):return a,b
 return 'industry','development'
source_file=R/'knowledge/sources.yaml'; sources=yaml.safe_load(source_file.read_text()); known={x['id'] for x in sources}; ledger=[]; imported={}; byfinger={}; bytitle=collections.defaultdict(list)
for v in sorted(groups.values(),key=lambda v:(v[0]['published_at'],v[0]['document_id']),reverse=True):
 r=v[0];id=r['document_id'];title=r['title'].strip();bodyrows=[a for a in v if a['source_kind']=='body'];ocr=[a for a in v if a['source_kind']=='image_ocr'];body,overlap=assemble(bodyrows);reason=exclude(title);rec=dict(id=id,title=title,url=r['url'],published_at=r['published_at'],body_chunks=len(bodyrows),ocr_chunks=len(ocr),body_chars=len(body),overlap_removed=overlap,status='',reason='',target='',redactions=0)
 if reason:rec.update(status='excluded',reason=reason);ledger.append(rec);continue
 # OCR-only originals are unavailable: create source-only archival pages, not false full-text articles.
 if not body.strip():rec.update(status='source_only',reason='仅有图片OCR；缺原图及正文，保留来源入口，不作为全文索引');ledger.append(rec);continue
 fp=hashlib.sha256(norm(body).encode()).hexdigest(); key=fp if len(norm(body))>=300 and '求职资讯' not in title else norm(title)+'|'+fp
 if key in byfinger:
  main=byfinger[key];rec.update(status='duplicate',reason='归一化正文相同；合并来源',target=main['id']);main['references'].append({'title':title,'url':r['url'],'note':'同正文的另一个历史来源；'+r['published_at']});ledger.append(rec);continue
 body,redactions=redact(body);rec['redactions']=redactions
 slug=id.replace('_','-');cid='article-'+slug;category,sub=classify(title);date=r['published_at'][:10] or None
 # Keep title exactly for content; disambiguate only duplicate titles via SEO title and date/source identifier.
 plain=re.sub(r'[*_`#]+','',body).strip();plain=re.sub(r'\s+',' ',plain); desc=plain[:105].strip(' ，。；：、')+'。' if len(plain)>105 else plain
 if len(desc)<25:desc=title+'。'+desc
 # Historical source context shown in metadata; source-derived description not invented.
 note='据用户提供的微信公众号知识库正文切片按顺序重组，保留历史原文。原始图片及HTML未随资料提供，图片文字未冒充正文；历史活动、招聘、价格、课程权益及个人经历仅代表原文当时信息，不是当前有效承诺。'
 if redactions:note+='已省略联系方式。'
 ref={'title':title,'url':r['url'],'note':'微信公众号原文；'+r['published_at']}
 sid='source-'+slug
 if sid not in known:sources.append({'id':sid,'title':title,'url':r['url'],'type':'wechat','published_at':date,'note':'历史公众号来源；用户提供的正文切片'});known.add(sid)
 x={'id':cid,'type':'article','slug':slug,'title':title,'seo_title':title,'description':desc,'keywords':list(dict.fromkeys(['AI产品经理', {'career':'职业成长','technology':'AI技术','research':'行业研究','practice':'项目实践','industry':'行业认知','product':'产品方法','scenarios':'业务场景'}[category]])), 'category':category,'subcategory':sub,'author':'','published_at':date,'updated_at':None,'status':'candidate','revision':1,'entities':(['entity-product-manager'] if re.search(r'产品经理|产品管理|\bpm\b',title,re.I) else [])+(['entity-yane-lab'] if re.search(r'言\s*e\s*实验室|AIGC产品经理研习社',title,re.I) else []),'related_ids':[],'source_note':note,'references':[ref],'source_ids':[sid],'images':[],'source_file':Z.name+'/'+id,'body':body}
 imported[cid]=x;byfinger[key]=x;bytitle[norm(title)].append(x);rec.update(status='imported',target=cid);ledger.append(rec)
# Disambiguate duplicates by original date and source ID, preserving the actual displayed title.
for l in bytitle.values():
 if len(l)>1:
  for x in l:x['seo_title']=x['title']+'（'+(x['published_at'] or '历史')+' · '+x['slug'].split('-')[-2]+'）'
# Unique descriptions vs existing content, with factual date/source identifier when needed.
seen_desc=set();seen_title=set()
for f in (R/'content').rglob('*.md'):
 x=yaml.safe_load(re.split(r'^---\s*$',f.read_text(),maxsplit=2,flags=re.M)[1]);seen_desc.add(x['description']);seen_title.add(x.get('seo_title',x['title']))
for x in imported.values():
 if x['seo_title'] in seen_title:x['seo_title']+='（'+x['slug']+'）'
 seen_title.add(x['seo_title'])
 if x['description'] in seen_desc:x['description']=x['title']+'：'+x['description']+'（'+(x['published_at'] or '')+'）'
 if x['description'] in seen_desc:x['description']+='（来源 '+x['slug']+'）'
 seen_desc.add(x['description'])
 # Normalize Markdown headings only when already present; raw source blocks remain unabridged.
 body=x.pop('body');
 if '求职资讯' in x['title'] and '求职咨询栏已上线' in body[:150]:
  x['archive_only']=True; x['source_note']+=' 该历史招聘信息的实质内容可能主要在原图中，本页仅保留可恢复的文字，不作为完整招聘指南或当前招聘信息。'
 (R/'content/articles'/f'{x["slug"]}.md').write_text('---\n'+yaml.safe_dump(x,allow_unicode=True,sort_keys=False,width=100000)+'---\n\n'+body+'\n',encoding='utf8')
source_file.write_text(yaml.safe_dump(sources,allow_unicode=True,sort_keys=False,width=100000),encoding='utf8')
reports=R/'reports';reports.mkdir(exist_ok=True)
with (reports/'wechat-import-ledger.csv').open('w',encoding='utf-8-sig',newline='') as f:
 w=csv.DictWriter(f,fieldnames=list(ledger[0]));w.writeheader();w.writerows(ledger)
# Source-only records remain private to the import report; no misleading empty indexable article pages.
counts=collections.Counter(x['status'] for x in ledger); stats={'source_documents':len(ledger),'status_counts':dict(counts),'excluded_reasons':dict(collections.Counter(x['reason'] for x in ledger if x['status']=='excluded')),'overlap_chars_removed':sum(x['overlap_removed'] for x in ledger if x['status']=='imported'),'body_chunks_imported':sum(x['body_chunks'] for x in ledger if x['status']=='imported'),'redactions':sum(x['redactions'] for x in ledger),'categories':dict(collections.Counter(x['category'] for x in imported.values()))}
(reports/'wechat-import.json').write_text(json.dumps(stats,ensure_ascii=False,indent=2));print(json.dumps(stats,ensure_ascii=False,indent=2))
