from pathlib import Path
from collections import Counter
import argparse, hashlib, json, re, shutil, posixpath, html, math, csv, os, xml.etree.ElementTree as ET
from urllib.parse import urlparse
import yaml,mistune
from bs4 import BeautifulSoup
from jinja2 import Environment, FileSystemLoader, select_autoescape
from PIL import Image,ImageDraw,ImageFont
from public_copy import public_body, source_note, public_reference, public_source, public_handbook, public_description
from growth_content import COURSE_CHOICES, PRACTICE_REFERENCES
from editorial_v64 import editorial_author, is_word, is_editorial, brand_context, brand_markdown, SITE_DESCRIPTION
R=Path(__file__).resolve().parents[1]
P=argparse.ArgumentParser();P.add_argument('--base',default='https://a562643376.github.io/AIPM/');P.add_argument('--out',default='dist');P.add_argument('--release',action='store_true');args=P.parse_args();BASE=args.base.rstrip('/')+'/';OUT=R/args.out
if OUT.resolve() in (R.resolve(),R.parent.resolve()):raise ValueError('unsafe output')
if urlparse(BASE).scheme!='https':raise ValueError('HTTPS base required')
operator=os.environ.get('AIPM_OPERATOR_NAME','').strip()
if args.release and (not operator or len(operator)>120 or '\n' in operator or '\r' in operator or os.environ.get('AIPM_PUBLICATION_APPROVED')!='true'):raise ValueError('Release requires verified operator and explicit publication approval')
if args.release:
    approval=json.loads((R/'deploy/approval.json').read_text(encoding='utf8'))
    assert approval['operator']==operator and approval['public_republication_authorized'] is True, 'approval mismatch'
    actual={p.relative_to(R).as_posix():hashlib.sha256(p.read_bytes()).hexdigest() for d in ['content','knowledge','assets'] for p in sorted((R/d).rglob('*')) if p.is_file()}
    assert actual==approval['files_sha256'], 'Public content or resources changed after approval; review and renew approval manifest.'
load=lambda p:yaml.safe_load(p.read_text(encoding='utf8'))
DOM=load(R/'knowledge/taxonomy.yaml');ENT=load(R/'knowledge/entities.yaml');SRC=[public_source(x) for x in load(R/'knowledge/sources.yaml')];FACT=load(R/'knowledge/facts.yaml');dmap={x['id']:x for x in DOM};emap={x['id']:x for x in ENT};smap={x['id']:x for x in SRC}; items=[]
for f in sorted((R/'content').rglob('*.md')):
    raw=f.read_text(encoding='utf8'); _,front,body=re.split(r'^---\s*$',raw,maxsplit=2,flags=re.M); x=editorial_author(yaml.safe_load(front)); x['body']=public_body(x['id'],body.strip());x['description']=public_description(x);
    if x['status'] not in ('candidate','published'):continue
    if args.release and not x.get('published_at'):
        if x['type']=='article' or not (x.get('date_kind')=='approved_pending_site_release' and x.get('scheduled_at')):
            raise ValueError(f'Published content needs a publication date: {x["id"]}')
    if args.release and (x['status']!='published' or x.get('publication_review')!='approved' or x.get('canonical_strategy') != ('archive_approved' if x.get('archive_only') else 'self_approved')):raise ValueError(f'Unapproved content: {x["id"]}; review and change status to published first')
    for k in ['id','title','description','slug','type','category','keywords','revision']:
        assert x.get(k), (f,k)
    assert re.fullmatch('[a-z0-9]+(?:-[a-z0-9]+)*',x['slug']),x['slug'];assert x['category'] in dmap
    assert x['subcategory'] in {y['id'] for y in dmap[x['category']]['children']},x['id']
    x['category_name']=dmap[x['category']]['name'];x['path']={'article':'articles','wiki':'wiki','topic':'topics'}[x['type']]+'/'+x['slug']+'/'; x['url']=BASE+x['path']; x['markdown_url']=x['url']+'index.md';x['author']=x.get('author') or '';x['references']=[public_reference(v) for v in (x.get('references') or [])];x['source_note']=source_note(x);x['images']=x.get('images') or [];x['attributes']=x.get('attributes') or {}; x['related_ids']=x.get('related_ids') or []
    x['entity_refs']=x.get('entities',[]);assert all(e in emap for e in x['entity_refs']);assert all(s in smap for s in x.get('source_ids',[]));items.append(x)
byid={x['id']:x for x in items};assert len(byid)==len(items);assert len({x['path'] for x in items})==len(items)
for x in items:assert all(y in byid for y in x['related_ids']),x['id']
for e in ENT:
    target=e.get('wiki_id') or e.get('content_id')
    assert not target or target in byid
    assert all(s in smap for s in e.get('source_ids',[]))
for f in FACT:assert f['entity_id'] in emap and all(s in smap for s in f['source_ids'])
import handbook
reprints=handbook.cards(R,DOM,BASE)
catalog=items+reprints
for d in DOM:
    d['count']=sum(x['category']==d['id'] for x in catalog)
    d['indexable_count']=sum(x['category']==d['id'] and not x.get('archive_only') for x in catalog)
    d['path']='knowledge/'+d['id']+'/'
    for c in d['children']:
        ls=[x for x in catalog if x['category']==d['id'] and x['subcategory']==c['id']]
        c['count']=len(ls);c['indexable_count']=sum(not x.get('archive_only') for x in ls);c['path']=d['path']+c['id']+'/' if ls else None
HAND=[public_handbook(x) for x in load(R/'knowledge/handbook.yaml')];INTENTS=load(R/'knowledge/intents.yaml');ER=load(R/'knowledge/entity-relations.yaml');REVISIONS=load(R/'knowledge/revisions.yaml')
for r in REVISIONS:r['body_sha256']=hashlib.sha256(byid[r['content_id']]['body'].encode()).hexdigest()
for h in HAND:assert h['source_id'] in smap and h['content_id'] in byid
for i in INTENTS:assert all(c in byid for c in i['content_ids'])
for r in ER:assert r['from'] in emap and r['to'] in emap and all(s in smap for s in r['source_ids'])

if OUT.exists():shutil.rmtree(OUT)
wechat_dir = R/'assets/wechat'
published_wechat_images = {
    Path(image[key]).name
    for item in items
    for image in item['images']
    for key in ('path','small_path')
    if image.get(key,'').startswith('assets/wechat/')
}

def unused_wechat_images(directory, names):
    return set(names)-published_wechat_images if Path(directory) == wechat_dir else set()

OUT.mkdir(parents=True)
shutil.copytree(R/'assets',OUT/'assets',ignore=unused_wechat_images)
(OUT/'.nojekyll').touch()
# Lightweight default share image, English brand mark to avoid requiring external fonts.
share=Image.new('RGB',(1200,630),'#142d57');dr=ImageDraw.Draw(share);dr.rectangle((0,0,20,630),fill='#1757d5'); font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'; dr.text((80,150),'AIPM.',font=ImageFont.truetype(font,130),fill='white');dr.text((85,340),'AI PRODUCT MANAGEMENT',font=ImageFont.truetype(font,38),fill='#b9d5ff');dr.text((85,408),'KNOWLEDGE BASE',font=ImageFont.truetype(font,38),fill='#b9d5ff');share.save(OUT/'assets/share.png'); share.crop((285,0,915,630)).resize((180,180)).save(OUT/'assets/apple-touch-icon.png')
md=mistune.create_markdown(escape=True,plugins=['table','strikethrough','url'])
env=Environment(loader=FileSystemLoader(R/'templates'),autoescape=select_autoescape(['html']),trim_blocks=True,lstrip_blocks=True)
LABELS={'行业与职业认知':'行业与岗位','AI产品专业方法':'产品方法','AI技术知识':'AI技术','AI产品架构':'产品架构','业务场景与应用':'行业应用','项目与工程实践':'项目实战','职业成长与学习':'职业发展','行业研究与趋势':'行业趋势','职业体系':'岗位方向','知识技术':'知识库与检索','工程机制':'AI工程','实践工具':'开发工具','求职发展':'求职与面试','在职进阶':'能力进阶'}
def display_label(name):return LABELS.get(name,name)
env.globals['label']=display_label
env.globals['brand_entries']=json.loads((R/'deploy/brand-entries.json').read_text(encoding='utf8'))
nav=[('首页',''),('百科','wiki/'),('文章','articles/'),('专题','topics/'),('关于','about/')];siteid=BASE+'#website';registered=[]
write=lambda p,t: (p.parent.mkdir(parents=True,exist_ok=True),p.write_text(t,encoding='utf8'))
def dump(p,o):write(OUT/p,json.dumps(o,ensure_ascii=False,separators=(',',':')))
def url(p):return BASE+p
def breadcrumb(crumbs):
    ll=[{'@type':'ListItem','position':1,'name':'首页','item':BASE}];
    for c in crumbs:
        v={'@type':'ListItem','position':len(ll)+1,'name':c['name']};
        if c['path'] is not None:v['item']=url(c['path'])
        ll.append(v)
    return {'@type':'BreadcrumbList','itemListElement':ll}
def enturi(e):
    v=emap[e];target=v.get('wiki_id') or v.get('content_id')
    return byid[target]['url']+('#entity' if v.get('wiki_id') else '#content') if target else BASE+'#'+e
def entnode(e):
    v=emap[e];typ={'brand':'Brand','organization':'Organization','course':'Course','person':'Person'}.get(v['type'],'DefinedTerm')
    o={'@id':enturi(e),'@type':typ,'name':v['name']}
    if v.get('aliases'):o['alternateName']=v['aliases']
    if v.get('description'):o['description']=v['description']
    if e=='entity-operator-yanyi':o['brand']={'@id':enturi('entity-yane-lab')}
    if v.get('content_id') and typ=='Course':o['provider']={'@id':enturi('entity-operator-yanyi')}
    if v.get('wiki_id') and typ=='DefinedTerm':o['inDefinedTermSet']={'@id':BASE+'wiki/#termset'}
    if v.get('wiki_id') or v.get('content_id'):o['url']=byid[v.get('wiki_id') or v.get('content_id')]['url']
    return o
def page(path,title,desc,template,section='',crumbs=None,item=None,listing=None,indexable=True,**kw):
    crumbs=crumbs or []; canonical=BASE+path if path!='404.html' else None; key=canonical+'#webpage' if canonical else BASE+'404.html#webpage'; seo_title=(item.get('seo_title') if item else title)+' - AI产品经理说' if path else 'AI产品经理说 AIPM - AI产品经理专业内容与行业研究';
    if listing and kw.get('current_page',1)>1:
        desc=f"{title}，本页收录{len(listing)}篇内容，包括"+'、'.join(x['title'] for x in listing[:2])+'等。'
    schema=[{'@type':'WebSite','@id':siteid,'name':'AI产品经理说','alternateName':'AIPM','url':BASE,'inLanguage':'zh-CN'}, {'@type':'CollectionPage' if listing is not None or template in ('home.html','archive.html') else 'WebPage','@id':key,'name':title,'description':desc,'url':canonical or BASE+'404.html','inLanguage':'zh-CN','isPartOf':{'@id':siteid}}]
    if args.release:
        publisher_id=BASE+'#site-operator'
        schema[0]['publisher']={'@id':publisher_id}
        schema.append({'@type':'Organization','@id':publisher_id,'name':operator})
    if template == 'course-landing.html':
        course_id=canonical+'#course'
        provider_id='https://aipmclass.com/#org'
        schema.append({'@type':'Organization','@id':provider_id,'name':'言e实验室','url':'https://aipmclass.com/'})
        schema.append({'@type':'Course','@id':course_id,'name':title,'description':desc,
                       'url':canonical,'provider':{'@id':provider_id}})
        schema[1]['mainEntity']={'@id':course_id}
    if crumbs:schema.append(breadcrumb(crumbs))
    if listing:
        schema.append({'@type':'ItemList','itemListElement':[{'@type':'ListItem','position':i+1,'url':c['url'],'name':c['title']} for i,c in enumerate(listing)]})
    if item:
        x=item; obj={'@id':x['url']+('#entity' if x['type']=='wiki' else '#content'),'name':x['title'],'url':x['url'],'description':x['description']}
        if x['type']=='wiki':
            e=next((e for e in ENT if e.get('wiki_id')==x['id']),None);obj['@type']='Brand' if e and e['type']=='brand' else 'DefinedTerm';
            if obj['@type']=='DefinedTerm':obj['inDefinedTermSet']={'@id':BASE+'wiki/#termset'}
            if x.get('english_name'):obj['alternateName']=x['english_name']
        elif x['type']=='topic':
            obj['@type']='Course' if x.get('topic_type')=='course' else 'CreativeWork';obj['provider']={'@type':'Organization','name':x['provider']} if x.get('provider') else None
            # Brand is not a legal organization. Use verified operator name only as provider described by source; no fictional Organization publisher.
            if x.get('provider')=='言e实验室':obj['provider']={'@id':enturi('entity-operator-yanyi')}
            obj['inLanguage']='zh-CN'
        else:
            obj.update({'@type':'Article','headline':x['title'],'inLanguage':'zh-CN','mainEntityOfPage':{'@id':key},'isPartOf':{'@id':siteid},'keywords':x['keywords']})
            if args.release:obj['publisher']={'@id':BASE+'#site-operator'}
            if x['author'] and x.get('author_kind') in ('Person','Organization'):obj['author']={'@type':x['author_kind'],'name':x['author'],**({'@id':enturi(x['author_entity'])} if x.get('author_entity') else {})}
            if is_editorial(x):
                obj['author']['@id']=BASE+'#editorial-team'
                schema.append({'@type':'Organization','@id':BASE+'#editorial-team','name':'AI产品经理说','url':BASE+'about/'})
            if x.get('attribution'):obj['creditText']=x['attribution']
            if x.get('published_at'):obj['datePublished']=str(x['published_at'])
            if x.get('updated_at'):obj['dateModified']=str(x['updated_at'])
            if x['images']:obj['image']=[{'@type':'ImageObject','url':BASE+i['path'],'width':i['width'],'height':i['height'],'caption':i['alt']} for i in x['images']]
            refs=[r['url'] for r in x['references'] if r.get('url')];
            if refs:obj['citation']=refs
        if x['type']!='wiki':
            about=[{'@id':enturi(e)} for e in x.get('about_entities',[]) if enturi(e)!=obj['@id']]
            mentions=[{'@id':enturi(e)} for e in x.get('mention_entities',[]) if enturi(e)!=obj['@id'] and not (e=='entity-community-aigc' and x.get('original_publisher'))]
            if about:obj['about']=about
            if mentions:obj['mentions']=mentions
        # Original account is provenance, not a verified legal publisher or author.
        if x.get('provider'):obj['provider']={'@id':enturi('entity-operator-yanyi')}
        if x['type']=='article' and x.get('references') and x['references'][0].get('url') and x['id'].startswith('article-wx-'):obj['isBasedOn']=x['references'][0]['url']
        if x['type'] in ('wiki','topic'):
            main_e=next((e for e in ENT if (e.get('wiki_id') or e.get('content_id'))==x['id']),None)
            if main_e:
                obj['name']=main_e['name']
                if main_e.get('description'):obj['description']=main_e['description']
                aliases=list(main_e.get('aliases',[]))
                if x['title']!=obj['name']:aliases.append(x['title'])
                if x.get('english_name'):aliases.append(x['english_name'])
                if aliases:obj['alternateName']=list(dict.fromkeys(aliases))
            # CreativeWork accepts authorship; Brand and DefinedTerm do not, use the page-level authorship instead.
            if x.get('author_entity'):
                target=obj if x['type']=='topic' else schema[1]
                target['author']={'@type':'Organization','@id':enturi(x['author_entity']),'name':x['author']}
                target['creditText']=x['attribution']
        schema[1]['mainEntity']={'@id':obj['@id']};schema.append({k:v for k,v in obj.items() if v is not None})
        ids={o.get('@id') for o in schema}
        for e in dict.fromkeys(x['entity_refs']+(['entity-operator-yanyi'] if x.get('provider') or any(emap[e]['type']=='course' for e in x['entity_refs']) else [])+([x['author_entity']] if x.get('author_entity') else [])):
            node=entnode(e)
            if node['@id'] not in ids:schema.append(node);ids.add(node['@id'])
    if any(o.get('brand') for o in schema) and not any(o.get('@id')==enturi('entity-yane-lab') for o in schema):schema.append(entnode('entity-yane-lab'))
    if path=='wiki/' or any(o.get('inDefinedTermSet') for o in schema):schema.append({'@type':'DefinedTermSet','@id':BASE+'wiki/#termset','name':'AIPM百科知识','url':BASE+'wiki/'})
    d=path.rstrip('/') if path.endswith('/') else posixpath.dirname(path)
    def rel(p):
        if p.startswith(('http://','https://','#')):return p
        if path=='404.html':return BASE+p
        out=posixpath.relpath(p or '.',d or '.')
        return out+'/' if not p or p.endswith('/') else out
    out=OUT/(path+'index.html' if path.endswith('/') or not path else path)
    robots='index, follow, max-image-preview:large' if indexable else 'noindex, follow'
    ctx=dict(base=BASE,title=title,description=desc,seo_title=seo_title,keywords=item['keywords'] if item else ['AI产品经理','行业知识库',title],robots=robots,canonical=canonical,author=item['author'] if item else '',schema={'@context':'https://schema.org','@graph':schema},item=item,nav=nav,section=section,crumbs=crumbs,rel=rel,listing=listing or [],domains=[],children=[],pages=[],current_path=path,total_items=0,current_page=1,previous_page=None,next_page=None,faq_anchor=None);ctx.update(kw);ctx['brand']=brand_context();ctx['course_choice']=COURSE_CHOICES.get(item['id']) if item else None;ctx['practice_references']=PRACTICE_REFERENCES
    ctx['verification']={name:os.environ[key] for name,key in [('google-site-verification','AIPM_GOOGLE_VERIFICATION'),('baidu-site-verification','AIPM_BAIDU_VERIFICATION'),('msvalidate.01','AIPM_BING_VERIFICATION')] if args.release and os.environ.get(key)}
    ctx['share_path']='assets/share.png';ctx['share_alt']='AIPM AI产品经理说品牌标识'
    if item and item['images'] and not item.get('wechat_media_restored'):
        first=item['images'][0]; image=Image.open(OUT/first['path']).convert('RGB');image.thumbnail((1200,630));canvas=Image.new('RGB',(1200,630),'#f4f8ff');canvas.paste(image,((1200-image.width)//2,(630-image.height)//2));ctx['share_path']='assets/share/'+item['slug']+'.jpg';(OUT/ctx['share_path']).parent.mkdir(exist_ok=True);canvas.save(OUT/ctx['share_path'],quality=85,optimize=True);ctx['share_alt']=first['alt']
    # Link the visible page, its navigation and the primary entity in one graph.
    web=schema[1]
    web['inLanguage']='zh-CN'
    lesson=kw.get('lesson')
    if lesson:
        author=entnode('entity-yane-editorial')
        tags=list(dict.fromkeys(['AI产品经理',lesson['section'],lesson['course']]))
        ctx.update(author=author['name'],keywords=tags)
        article={'@type':'Article','@id':canonical+'#content','name':title,'headline':title,
                 'description':desc,'url':canonical,'mainEntityOfPage':{'@id':key},
                 'inLanguage':'zh-CN','articleSection':lesson['section'],'keywords':tags,
                 'datePublished':lesson['published'],'isBasedOn':lesson['source'],
                 'creditText':'转载自言e实验室','author':{k:author[k] for k in ('@type','@id','name')}}
        if args.release:article['publisher']={'@id':publisher_id}
        web['mainEntity']={'@id':article['@id']}
        schema.extend([author,article])
        write(OUT/path/'source.json',json.dumps(dict(title=title,url=canonical,author=ctx['author'],
              datePublished=lesson['published'],source=lesson['source'],section=lesson['section'],
              course=lesson['course'],text=BeautifulSoup(kw['body'],'html.parser').select_one('.lesson-copy').get_text(' ',strip=True)),ensure_ascii=False))
    if kw.get('directory'):
        web['@type']='CollectionPage'
        schema.append({'@type':'ItemList','itemListElement':[
            {'@type':'ListItem','position':i,'name':name,'url':BASE+'handbook/'+slug+'/'}
            for i,(slug,name) in enumerate(kw['directory'],1)]})
    for node in schema:
        kind=node['@type']
        if kind=='BreadcrumbList':
            node['@id']=(canonical or BASE+'404.html')+'#breadcrumb'
            trail=node['itemListElement']
            if trail[-1].get('item') and trail[-1]['item']!=canonical:
                trail.append({'@type':'ListItem','position':len(trail)+1,'name':title})
            trail[-1]['item']=canonical
            web['breadcrumb']={'@id':node['@id']}
        if kind=='ItemList':
            node['@id']=canonical+'#list'
            web['mainEntity']={'@id':node['@id']}
        if kind=='Article' and item:node['articleSection']=display_label(item['category_name'])
    if canonical:
        web['keywords']=ctx['keywords']
        web['isAccessibleForFree']=True
    rendered=env.get_template(template).render(**ctx)
    if template in ('course-landing.html','course-directory.html'):
        soup=BeautifulSoup(rendered,'html.parser')
        for link in soup.select('a[href]'):
            if not link.get('title'):
                link['title']=link.get_text(' ',strip=True)
            if not link.get('rel'):
                link['rel']='bookmark'
        rendered=str(soup)
    write(out,rendered);registered.append({'path':path,'url':canonical,'indexable':indexable,'group':item['type'] if item else 'pages','title':title,'description':desc,'updated':str(item['updated_at']) if item and item.get('updated_at') else None})

def render_body(x):
    soup=BeautifulSoup(md(x['body']),'html.parser');toc=[];used=set();last_level=1
    for h in soup.find_all(re.compile('^h[1-6]$')):
        level=max(2,min(int(h.name[1]),last_level+1));h.name='h'+str(level);last_level=level
        txt=h.get_text(' ',strip=True);hid='section-'+hashlib.sha256(re.sub(r'^\s*(?:Part\.?\s*)?\d+[.、\s]*','',txt,flags=re.I).encode()).hexdigest()[:12];base=hid;n=2
        while hid in used:hid=base+'-'+str(n);n+=1
        used.add(hid);h['id']=hid
        if not txt:
            h['hidden']='';h['aria-hidden']='true' # preserve original anchors but omit empty headings from navigation
        else:toc.append(dict(id=hid,text=txt,level=int(h.name[1])))
    for tab in soup.find_all('table'):
        wrapper=soup.new_tag('div',attrs={'class':'table-scroll','tabindex':'0','role':'region','aria-label':'数据表格'});tab.wrap(wrapper)
        for th in tab.find_all('th'):th['scope']='col'
    for img in soup.find_all('img'):
        data=next((i for i in x['images'] if img['src'].endswith(i['path'])),None)
        if not data:raise ValueError(f'Unregistered image {img["src"]}')
        img['alt']=data['alt'];img['title']=data['alt'];img['width']=str(data['width']);img['height']=str(data['height']);img['loading']='lazy';img['decoding']='async'
        if data['small_path']!=data['path']:
            img['srcset']='../../'+data['small_path']+' '+str(data['small_width'])+'w, ../../'+data['path']+' '+str(data['width'])+'w';img['sizes']='(max-width: 800px) 100vw, 800px'
        else:
            img['srcset']='../../'+data['path']+' '+str(data['width'])+'w';img['sizes']='(max-width: 800px) 100vw, 800px'
        parent=img.parent
        if parent.name=='p' and parent.get_text(strip=True)=='' and len(parent.find_all('img'))==1:
            parent.name='figure'
            if data.get('caption',True):
                cap=soup.new_tag('figcaption');cap.string=data['alt'];parent.append(cap)
    if x['type']=='topic':
        # Group existing H2 sections into semantic modules without changing source Markdown.
        module=None; question=None; faq=False; qcount=0
        for node in list(soup.contents):
            if getattr(node,'name',None)=='h2':
                label=node.get_text(' ',strip=True);faq=bool(re.match(r'^[一二三四五六七八九十]+、',label)) and bool(x.get('qa_count'))
                module=soup.new_tag('section',attrs={'class':'topic-module'+(' faq-module' if faq else ''),'aria-labelledby':node['id']});node.insert_before(module);module.append(node.extract());question=None
            elif module is not None:
                if faq and getattr(node,'name',None)=='p' and node.strong and node.get_text(strip=True)==node.strong.get_text(strip=True) and re.match(r'^\d+\.\s',node.get_text(strip=True)):
                    qcount+=1;question=soup.new_tag('details',attrs={'class':'faq-item'});summary=soup.new_tag('summary');summary.append(node.strong.extract());question.append(summary);node.extract();module.append(question)
                    continue
                (question if question is not None else module).append(node.extract())
        if x.get('qa_count'):assert qcount==x['qa_count'],(x['id'],qcount)
    return str(soup),toc

def related(x):
    scores=[]
    for c in items:
        if c['id']==x['id']:continue
        # Explicit relations first; otherwise shared topical category and entities, never unrelated fill.
        score=100 if c['id'] in x['related_ids'] else 70 if x['id'] in c['related_ids'] else 0
        if x['category']==c['category']:score+=15
        if x['category']==c['category'] and x['subcategory']==c['subcategory']:score+=12
        score+=min(45,5*len((set(x['entity_refs'])&set(c['entity_refs']))-{'entity-community-aigc','entity-yane-editorial','entity-yane-lab','entity-operator-yanyi'}))
        if c['type']=='wiki' and ((set(x['entity_refs'])&set(c['entity_refs']))-{'entity-community-aigc','entity-yane-editorial','entity-yane-lab','entity-operator-yanyi'}):score+=35
        if c.get('archive_only') and not x.get('archive_only'):continue
        if score:scores.append((score,c['id'],c))
    return [v[2] for v in sorted(scores,key=lambda z:(-z[0],z[1]))[:6]]
articles=sorted([x for x in items if x['type']=='article'],key=lambda x:(x.get('author')=='AI产品经理说',str(x.get('published_at') or x.get('scheduled_at') or ''),x['id']),reverse=True);wiki=[x for x in items if x['type']=='wiki'];topics=[x for x in items if x['type']=='topic']
for x in items:
    b,toc=render_body(x); x['related']=related(x);section={'article':'articles/','wiki':'wiki/','topic':'topics/'}[x['type']];label={'article':'文章','wiki':'百科','topic':'专题'}[x['type']]
    page(x['path'],x['title'],x['description'],'topic.html' if x['type']=='topic' else ('wiki.html' if x['type']=='wiki' else 'detail.html'),section=section,crumbs=[{'name':label,'path':section},{'name':x['title'],'path':None}],item=x,body=b,toc=toc,related=x['related'],faq_anchor=next((h['id'] for h in toc if h['text']=='课程问答阅读说明'),None),indexable=not x.get('archive_only',False),citation=f'{x["author"]+". " if x["author"] else ""}{x["title"]}。AI产品经理说。{x["url"]}')
    # Markdown is generated from the same source; add actual public metadata and reference notes.
    txt=f'# {x["title"]}\n\n- 规范页面：{x["url"]}\n- 内容类型：{label}\n';
    if x.get('original_publisher'):txt+=f'- 原发布账号：{x["original_publisher"]}\n'
    if x['author']:txt+=f'- 作者：{x["author"]}\n'
    if x.get('published_at'):txt+=f'- 发布日期：{x["published_at"]}\n'
    elif x.get('scheduled_at'):txt+=f'- 发布日期：{x["scheduled_at"]}\n'
    if x.get('attribution'):txt+=f'- 来源：{x["attribution"]}\n'
    if x.get('provider'):txt+=f'- 课程提供品牌：{x["provider"]}\n'
    txt+='\n> '+x['description']+'\n\n'
    if x['attributes']:txt+='\n'.join(f'- {k}：{v}' for k,v in x['attributes'].items())+'\n\n'
    if x['id'] in COURSE_CHOICES:
        choice=COURSE_CHOICES[x['id']];txt+='\n## 这门课是否适合你\n\n'+'\n\n'.join('**'+label+'**：'+choice[key] for key,label in [('fit','适合人群'),('focus','学习重点'),('outputs','项目成果'),('participation','参与要求')])+'\n\n'+choice['alternative']+'\n\n['+choice['compare_title']+']('+BASE+choice['compare_path']+') · [学习指南]('+BASE+'knowledge/guide/)\n\n'
    if x['id'] in COURSE_CHOICES:txt+='\n### 实践参考\n\n'+'\n'.join('- ['+e['title']+']('+BASE+e['path']+')：'+e['note'] for e in PRACTICE_REFERENCES)+'\n\n'
    txt+=x['body']+'\n\n## 内容来源与说明\n\n'+x['source_note']+'\n'
    for s in x['references']:txt+='\n- '+(f'[{s["title"]}]({s["url"]})' if s.get('url') else s['title'])+(' — '+s['note'] if s.get('note') else '')
    if x['type']=='article':txt+=brand_markdown()
    write(OUT/x['path']/'index.md',txt+'\n')
    full={k:x[k] for k in ['id','type','title','description','category','subcategory','keywords','author','published_at','updated_at','revision','source_note','url','markdown_url','attributes','references']};full.update({'language':'zh-CN','body_markdown':x['body'],'body_sha256':hashlib.sha256(x['body'].encode()).hexdigest(),'entities':x['entity_refs'],'related_content':[c['id'] for c in x['related']],'status':'published' if args.release else 'candidate'}); 
    if x.get('provider'):full['provider']=x['provider']
    if x.get('wechat_media_restored'):full.update(images=x['images'],wechat_media_restored=True)
    if x['id'] in COURSE_CHOICES:full.update(course_choice=COURSE_CHOICES[x['id']],practice_references=PRACTICE_REFERENCES)
    full.update({'scheduled_at':x.get('scheduled_at'),'date_kind':x.get('date_kind'),'source_published_at':x.get('source_published_at'),'attribution':x.get('attribution'),'author_kind':x.get('author_kind'),'author_entity':x.get('author_entity'),'seo_title':x.get('seo_title'),'canonical_strategy':x.get('canonical_strategy'),'original_publisher':x.get('original_publisher'),'source_ids':x.get('source_ids',[]),'about_entities':x.get('about_entities',[]),'mention_entities':x.get('mention_entities',[]),'index_policy':'archive_noindex' if x.get('archive_only') else 'self_canonical','publication_review':x.get('publication_review','pending'),'body_html_sha256':hashlib.sha256(b.encode()).hexdigest()})
    dump('data/content/'+x['id']+'.json',full)
page('', 'AI产品经理说',SITE_DESCRIPTION,'home.html',domains=DOM,counts=Counter(x['type'] for x in items),wiki=wiki,articles=articles,topics=topics)
for path,title,desc,listing in [('wiki/','百科','产品经理相关职业、品牌与专业概念介绍。',wiki),('articles/','文章','AI产品经理文章：行业动态、产品方法、技术解析、项目实践与职业发展。',reprints+articles),('topics/','课程与专题','AI产品经理课程介绍、学习指南与实践专题。',topics)]:
    chunks=[listing[i:i+12] for i in range(0,len(listing),12)] or [[]]
    pages=[{'label':str(j+1),'path':path if j==0 else path+'page/'+str(j+1)+'/','current':False} for j in range(len(chunks))]
    for i,chunk in enumerate(chunks):
        p=pages[i]['path'];label=title+(f' · 第{i+1}页' if i else '');description=desc+(f' 第{i+1}页收录{len(chunk)}篇内容。' if i else '')
        page(p,label,description,'archive.html',section=path,crumbs=[{'name':label,'path':None}],listing=chunk,pages=[{**q,'current':j==i} for j,q in enumerate(pages)] if len(pages)>1 else [],domains=DOM if path=='articles/' else [],total_items=len(listing),current_page=i+1,previous_page=pages[i-1]['path'] if i else None,next_page=pages[i+1]['path'] if i+1<len(pages) else None)
archive_file=R/'knowledge/wechat-source-only.yaml'
if archive_file.exists():
    archived=load(archive_file)
    archive_body='点击文章标题查看公众号原文。\n\n'+'\n'.join(f'- [{v["title"]}]({v["url"]})（{v["published_at"][:10]}）' for v in archived)
    page('articles/source-archive/','往期公众号文章','部分往期文章未收录全文，可通过这里查看原文。','page.html',section='articles/',crumbs=[{'name':'文章','path':'articles/'},{'name':'往期公众号文章','path':None}],body=md(archive_body),indexable=False)
page('knowledge/','主题分类','按行业、产品方法、AI技术、产品架构、应用、项目实战、职业发展与行业趋势分类浏览。','archive.html',crumbs=[{'name':'主题分类','path':None}],children=DOM)
def category_pages(path,title,desc,template,listing,**kw):
    pages=[dict(path=path if not i else f'{path}page/{i+1}/',label=str(i+1)) for i in range((len(listing)+23)//24)]
    for i,q in enumerate(pages):
        suffix=f' · 第{i+1}页' if i else ''
        page(q['path'],title+suffix,desc+suffix,template,listing=listing[i*24:i*24+24],
             total_items=len(listing),current_page=i+1,
             pages=[dict(v,current=i==j) for j,v in enumerate(pages)] if len(pages)>1 else [],
             previous_page=pages[i-1]['path'] if i else None,
             next_page=pages[i+1]['path'] if i+1<len(pages) else None,**kw)
for d in DOM:
    ls=sorted([x for x in items if x['category']==d['id']],key=lambda x:(str(x.get('published_at') or x.get('scheduled_at') or ''),x['id']),reverse=True)
    ls=[x for x in reprints if x['category']==d['id']]+ls
    category_pages(d['path'],display_label(d['name']),d['description']+'。','archive.html',crumbs=[{'name':'主题分类','path':'knowledge/'},{'name':display_label(d['name']),'path':None}],listing=ls,indexable=bool(d['indexable_count']),domains=DOM,children=d['children'])
    for c in d['children']:
        if not c['path']:continue
        child=[x for x in ls if x['subcategory']==c['id']]
        category_pages(c['path'],display_label(c['name']),c['description']+'。','archive.html',crumbs=[{'name':'主题分类','path':'knowledge/'},{'name':display_label(d['name']),'path':d['path']},{'name':display_label(c['name']),'path':None}],listing=child,indexable=bool(c['indexable_count']))
# Standalone editorial knowledge navigation, not an additional content model or inflated article count.
hand_body='## 阅读说明\n\n本手册整理自言e实验室的13份资料。岗位研究基于2026年7月18日北上深杭公开招聘信息，仅反映当时情况。2199条为去重岗位样本，其中主表有1704条有效薪资样本；月薪采用招聘薪资区间中点统计，并非实际收入。文中学员经历仅供参考。\n'
for h in HAND:
    c=byid[h['content_id']];hand_body+='\n\n## '+h['title']+'\n\n'+h['summary']+'\n\n[来源文档]('+h['url']+') · [相关阅读：'+c['title']+']('+BASE+c['path']+')。'
page('knowledge/handbook/','AI产品经理学习手册','从行业观察、城市岗位画像到转行与学习，了解AI产品经理的职业发展方向。','page.html',crumbs=[{'name':'主题分类','path':'knowledge/'},{'name':'学习手册','path':None}],body=md(hand_body))
write(OUT/'knowledge/handbook/index.md','# AI产品经理学习手册\n\n'+hand_body+'\n')
intent_body='从自己的经验与目标出发，先明确要补足的能力，再选择学习内容和实践方式。以下概括常见问题，并链接到相关长文与课程。\n'
for i in INTENTS:
    intent_body+='\n\n## '+i['question']+'\n\n'+i['answer']+'\n\n'+'\n'.join('- ['+byid[c]['title']+']('+BASE+byid[c]['path']+')' for c in i['content_ids'])
page('knowledge/guide/','AI产品经理学习指南','从岗位职责、核心能力到项目实践，按零基础转型与在职进阶梳理AI产品经理学习路径，比较入局营和破局营的适合人群。','page.html',crumbs=[{'name':'主题分类','path':'knowledge/'},{'name':'学习指南','path':None}],body=md(intent_body))
write(OUT/'knowledge/guide/index.md','# AI产品经理学习指南\n\n'+intent_body+'\n')
page('about/','关于AI产品经理说','了解AI产品经理说的内容方向、运营方及文章来源。','page.html',section='about/',crumbs=[{'name':'关于','path':None}],body=md('AI产品经理说（AIPM）是聚焦AI产品经理的专业内容与行业研究平台，围绕岗位发展、产品方法、AI技术、系统架构与项目实践，持续整理和发布有出处、可查阅的专业内容。\n\n## 内容方向与编辑原则\n\n以行业观察、方法解析和项目案例为主要内容，重视事实出处、研究时点及实践适用条件。区分行业研究、从业者经验与品牌课程介绍，为读者提供可追溯的学习与工作参考。\n\n## 运营与文章来源\n\n'+('网站运营主体：'+operator+'。' if args.release else '网站运营主体尚待正式确认。')+'文章包括AI产品经理说署名内容及经授权转载自言e实验室的历史文章，具体署名与来源见各篇说明。课程介绍来自相关提供方，本站不直接提供课程。'+('' if args.release else '公开转载授权及网站运营主体仍须确认。')))
page('editorial/','内容与版权','了解本站的文章来源、引用方式、内容更新和版权说明。','page.html',crumbs=[{'name':'内容与版权','path':None}],body=md('## 文章来源\n\n本站发布AI产品经理说署名内容及经授权转载的文章，保留相应资料来源与原文出处。相关版权归权利人所有。\n\n## 内容引用\n\n引用时请注明文章标题、作者及原文链接。转载或其他使用请遵守相关版权规定。\n\n## 信息时效\n\n往期文章中的活动、招聘、课程、价格及个人经历仅反映原文发布时的情况。课程信息以提供方最新说明及正式约定为准。\n\n## 版权与隐私\n\n本站尊重知识产权及个人隐私；如对内容或版权有疑问，请通过原发布方或本站运营方反馈。'))
page('sitemap/','网站地图','浏览本站全部分类、百科、文章及专题。','page.html',crumbs=[{'name':'网站地图','path':None}],body=md('## 主题分类\n\n'+'\n'.join(f'- [{display_label(d["name"])}](../knowledge/{d["id"]}/)' for d in DOM)+'\n\n## 全部内容\n\n'+'\n'.join(f'- [{x["title"]}](../{x["path"]})' for x in items)))
page('404.html','页面未找到','这个页面不存在或已移动，你可以返回首页继续浏览。','page.html',indexable=False,body=md(f'[返回首页]({BASE}) · [百科]({BASE}wiki/) · [文章]({BASE}articles/) · [专题]({BASE}topics/)'))
# Public index and knowledge relations from published/candidate content only.
idx=lambda x:{k:x[k] for k in ['id','type','title','description','category','subcategory','url','markdown_url','keywords','revision']} | {'index_policy':'archive_noindex' if x.get('archive_only') else 'self_canonical','status':'published' if args.release else 'candidate'}
for name,ls in [('wiki',wiki),('articles',articles),('topics',topics)]:dump('data/'+name+'.json',[idx(x) for x in ls])
dump('data/site.json',{'name':'AI产品经理说','alternate_name':'AIPM','description':SITE_DESCRIPTION,'url':BASE,'language':'zh-CN','operator':operator if args.release else None,'mode':'release' if args.release else 'candidate','counts':dict(Counter(x['type'] for x in items)),'site_deployment_timestamp':None,'date_policy':'历史原文日期与编辑排期独立，实际部署完成时间另行记录。','note':'课程介绍与课程提供品牌区分。' if args.release else '运营主体待确认；课程介绍与课程提供品牌区分。'})
dump('data/taxonomy.json',DOM);dump('data/entities.json',[{**e,'url':byid[e.get('wiki_id') or e.get('content_id')]['url'] if e.get('wiki_id') or e.get('content_id') else None,'@id':enturi(e['id'])} for e in ENT]);dump('data/facts.json',FACT);dump('data/sources.json',SRC)
relations=[]
for x in items:
    for e in x['entity_refs']:relations.append({'from':x['id'],'type':'about' if e in x.get('about_entities',[]) else ('original_publisher' if e=='entity-community-aigc' and x.get('original_publisher') else 'mentions'),'to':e})
    for c in x['related']:relations.append({'from':x['id'],'type':'related','to':c['id']})
relations.extend(ER)
dump('data/relations.json',relations)
inverse={}
for r in relations:
    inverse.setdefault(r['from'],{'outgoing':[],'incoming':[]})['outgoing'].append(r)
    inverse.setdefault(r['to'],{'outgoing':[],'incoming':[]})['incoming'].append(r)
dump('data/relation-index.json',inverse);dump('data/relation-keys.json',sorted(inverse));
for rid,record in inverse.items():
    assert re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*',rid),rid
    dump('data/relations-by-id/'+rid+'.json',record)
dump('data/intents.json',INTENTS);dump('data/handbook.json',HAND);dump('data/revisions.json',REVISIONS)
dump('data/index.json',[idx(x) for x in items])
handbook.render(R,page,DOM)
course_source=R/'content/course-landings'
courses=json.loads((course_source/'courses.json').read_text(encoding='utf8'))
page('courses/','言e实验室实战课程','查看言e入局营与言e破局营的适合人群、课程大纲及学习安排。',
     'course-directory.html',courses=courses)
for course in courses:
    slug=course['slug']
    page(f'courses/{slug}/',course['title'],course['description'],'course-landing.html',
         course_body=(course_source/f'{slug}.html').read_text(encoding='utf8'))
# XML sitemaps: indexable canonical HTML only; partition by content type.
NS='http://www.sitemaps.org/schemas/sitemap/0.9';ET.register_namespace('',NS);IM='http://www.google.com/schemas/sitemap-image/1.1';ET.register_namespace('image',IM);byurl={x['url']:x for x in items}
files=[]
for group in ['wiki','article','topic','pages']:
    ls=[v for v in registered if v['indexable'] and v['group']==group and v['url']];name='sitemap-'+group+'.xml';files.append(name);root=ET.Element('{'+NS+'}urlset')
    for v in ls:
        el=ET.SubElement(root,'{'+NS+'}url');ET.SubElement(el,'{'+NS+'}loc').text=v['url']
        if v['updated']:ET.SubElement(el,'{'+NS+'}lastmod').text=v['updated']
        for im in byurl.get(v['url'],{}).get('images',[]):ET.SubElement(ET.SubElement(el,'{'+IM+'}image'),'{'+IM+'}loc').text=BASE+im['path']
    ET.ElementTree(root).write(OUT/name,encoding='utf-8',xml_declaration=True)
root=ET.Element('{'+NS+'}sitemapindex')
for name in files:ET.SubElement(ET.SubElement(root,'{'+NS+'}sitemap'),'{'+NS+'}loc').text=BASE+name
ET.ElementTree(root).write(OUT/'sitemap.xml',encoding='utf-8',xml_declaration=True)
write(OUT/'robots.txt','User-agent: *\nAllow: /\n\nSitemap: '+BASE+'sitemap.xml\n')
# RSS without fake publication dates.
rss=ET.Element('rss',version='2.0');ch=ET.SubElement(rss,'channel')
for k,v in [('title','AI产品经理说'),('link',BASE),('description','AI产品经理行业研究、产品方法、技术解析与项目实践')]:ET.SubElement(ch,k).text=v
from email.utils import format_datetime
from datetime import datetime, timezone, timedelta
for a in articles:
    if a.get('archive_only'):continue
    i=ET.SubElement(ch,'item')
    if a.get('published_at'):ET.SubElement(i,'pubDate').text=format_datetime(datetime.fromisoformat(str(a['published_at'])).replace(tzinfo=timezone(timedelta(hours=8))))
    for k,v in [('title',a['title']),('link',a['url']),('guid',a['url']),('description',a['description'])]:ET.SubElement(i,k).text=v
ET.ElementTree(rss).write(OUT/'rss.xml',encoding='utf-8',xml_declaration=True)
def llm_lines(ls):return '\n'.join(f'- [{x["title"]}]({x["markdown_url"]}): {x["description"]}' for x in ls if not x.get('archive_only'))
for path,title,ls in [('wiki/','百科知识',wiki),('articles/','专业文章',articles),('topics/','课程与知识专题',topics),('knowledge/','主题分类',items)]:
    content=f'# {title} | AIPM\n\n> AI产品经理说知识导航。\n\n## 内容\n\n'+llm_lines(ls)+'\n';write(OUT/path/'llms.txt',content)
for d in DOM:
    ls=sorted([x for x in items if x['category']==d['id']],key=lambda x:(str(x.get('published_at') or x.get('scheduled_at') or ''),x['id']),reverse=True)
    child_links='\n'.join(f'- [{c["name"]}]({BASE}{c["path"]}llms.txt): {c["description"]}' for c in d['children'] if c['indexable_count'])
    write(OUT/'knowledge'/d['id']/'llms.txt',f'# {d["name"]}\n\n> {d["description"]}\n\n## 二级知识领域\n\n'+child_links+'\n\n## 知识资源\n\n'+llm_lines(ls)+'\n')
    for c in d['children']:
        if c['indexable_count']:write(OUT/c['path']/'llms.txt',f'# {c["name"]}\n\n> {c["description"]}\n\n## 知识资源\n\n'+llm_lines([x for x in ls if x['subcategory']==c['id']])+'\n')
write(OUT/'llms.txt','# AI产品经理说（AIPM）\n\n> AI产品经理领域的职业、产品方法、AI技术与实践知识库。\n\n## 知识领域\n\n'+'\n'.join(f'- [{d["name"]}]({BASE}knowledge/{d["id"]}/llms.txt): {d["description"]}' for d in DOM)+'\n\n## 百科\n\n'+llm_lines(wiki)+'\n\n## 专业文章\n\n'+llm_lines([x for x in articles if not x.get('archive_only')][:12])+'\n\n## 专题\n\n'+llm_lines(topics)+'\n\n## Optional\n\n'+ '\n'.join(f'- [{t}]({BASE}{p}): 分模型知识导航' for t,p in [('百科索引','wiki/llms.txt'),('文章索引','articles/llms.txt'),('专题索引','topics/llms.txt'),('完整精选知识','llms-full.txt'),('内容与版权','editorial/'),('学习手册','knowledge/handbook/index.md'),('学习指南','knowledge/guide/index.md')])+'\n')
write(OUT/'llms-full.txt','# AIPM 核心知识全文\n\n'+'\n\n---\n\n'.join(re.sub(r'\]\(([^)]+)\)',lambda m:']('+__import__('urllib.parse',fromlist=['urljoin']).urljoin(x['url'],m.group(1))+')',(OUT/x['path']/'index.md').read_text(encoding='utf8')) for x in wiki+topics))
for name,p in [('wiki','wiki/llms.txt'),('articles','articles/llms.txt'),('topics','topics/llms.txt')]:write(OUT/f'llms-{name}.txt',(OUT/p).read_text(encoding='utf8'))
dump('data/build.json',{'mode':'release' if args.release else 'candidate','base_url':BASE,'pages':len(registered),'indexable_pages':sum(x['indexable'] for x in registered),'content_counts':dict(Counter(x['type'] for x in items)),'domains':len(DOM),'subdomains':sum(len(x['children']) for x in DOM),'relations':len(relations),'scope':'root robots.txt requires root deployment or independent domain; GitHub project path robots file is not authoritative'})
print('Build:',len(items),'content;',len(registered),'HTML pages;',sum(v['indexable'] for v in registered),'indexable candidates')

# Stable per-URL fingerprint for post-deployment incremental notification.
manifest={'mode':'release' if args.release else 'candidate','base_url':BASE,'urls':{}}
for r in registered:
    if not r['indexable'] or not r['url']:continue
    f=OUT/(r['path']+'index.html' if not r['path'] or r['path'].endswith('/') else r['path'])
    manifest['urls'][r['url']]=hashlib.sha256(f.read_bytes()).hexdigest()
dump('data/index-manifest.json',manifest)
key=os.environ.get('AIPM_INDEXNOW_KEY','')
if args.release and key:
    if not re.fullmatch(r'[A-Za-z0-9-]{8,128}',key):raise ValueError('Invalid IndexNow key')
    write(OUT/(key+'.txt'),key)
