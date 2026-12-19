"""Render the authorized handbook snapshot and verify its page inventory."""
import html,json,lzma,re
from collections import defaultdict
from bs4 import BeautifulSoup

def load(root):
    with lzma.open(root/'content/handbook.json.xz') as f:
        docs=json.load(f)
    assert len(docs)==1887 and len({v[1] for v in docs.values()})==1887
    return docs

def render(root,page,domains):
    docs=load(root)
    children=defaultdict(list)
    paths={v[1]:'/handbook/'+k+'/' for k,v in docs.items()}
    for key in docs:
        parent,sep,_=key.partition('/')
        children[parent if sep else ''].append(key)
    assert len(children[''])==260
    name='言e实验室课程与延伸阅读'
    def links(k):
        return '<ol>'+''.join('<li><a rel="bookmark" title="{}" href="{}/">{}</a></li>'.format(html.escape(docs[c][0]),c.split('/')[-1],html.escape(docs[c][0])) for c in children[k])+'</ol>'
    page('handbook/',name,'言e实验室的 260 篇课程文章与 1,627 篇延伸阅读，按课程整理。','page.html',body=links(''),directory=[(k,docs[k][0]) for k in children['']])
    labels={d['id']+'/'+c['id']:c['name'] for d in domains for c in d['children']}
    mapping=json.loads((root/'scripts/lesson_categories.json').read_text())
    summaries=set()
    for k,(title,url,desc,body) in docs.items():
        parent,sep,_=k.partition('/')
        crumbs=[dict(name='全部文章',path='articles/'),dict(name=labels[mapping[parent]],path='knowledge/'+mapping[parent]+'/')]
        if sep:
            crumbs.append(dict(name=docs[parent][0],path='handbook/'+parent+'/'))
        s=BeautifulSoup(body,'html.parser')
        for th in s.select('th'):
            th['scope']='col'
        for a in s.select('a[href]'):
            target=paths.get(a['href'])
            if target:
                a['href']=('../'*(2 if sep else 1))+target[len('/handbook/'):]
            if not a.get_text(strip=True):a['aria-label']=a.get('title') or title
        # Keep complete sentences from the introduction, without navigation text.
        paragraphs=[' '.join(p.stripped_strings) for p in s.select('p') if not p.find_parent('details')]
        lead=' '.join(paragraphs).strip()
        sentences=re.findall(r'[^。！？]+[。！？][”’]?',lead)
        summary=''
        for sentence in sentences:
            if len(summary+sentence)>150:break
            summary+=sentence
            if len(summary)>=78:break
        if summary.strip():
            desc=summary.strip()
        elif lead:
            desc=lead if len(lead)<=150 else lead[:149]+'…'
        if desc in summaries:
            desc=title+'｜'+desc
        summaries.add(desc)
        section=labels[mapping[parent]]
        lesson=dict(source=url,section=section,course=docs[parent][0],published='2026-12-19')
        credit=f'<p class="meta">作者：言e实验室　转载日期：<time datetime="{lesson["published"]}">{lesson["published"]}</time>　<span class="source"><a href="{html.escape(url)}" title="查看言e实验室原文" rel="external noopener">转载自言e实验室官网</a></span></p>'
        more='<h2>延伸阅读</h2>'+links(k) if children[k] else ''
        page('handbook/'+k+'/',title,desc,'page.html',section='articles/',crumbs=crumbs,lesson=lesson,body=credit+'<article class="lesson-copy">'+str(s)+'</article>'+more)

def verify(docs,path,soup):
    key=path[len('handbook/'):-len('/index.html')]
    if not key:
        return len(soup.select('.prose ol a'))==260
    title,url,_,body=docs[key]
    text=lambda s:re.sub(r'\s+','',s.get_text())
    return (soup.h1.get_text(strip=True)==title and soup.find('a',href=url)
            and text(soup.select_one('.lesson-copy'))==text(BeautifulSoup(body,'html.parser')))

def cards(root,domains,base):
    labels={d['id']+'/'+c['id']:c['name'] for d in domains for c in d['children']}
    mapping=json.loads((root/'scripts/lesson_categories.json').read_text())
    docs=load(root)
    assert set(mapping)=={k for k in docs if '/' not in k}
    valid={(d['id'],c['id']):d['name'] for d in domains for c in d['children']}
    result=[]
    for key,(title,source,description,_) in docs.items():
        domain,sub=mapping[key.split('/')[0]].split('/')
        path='handbook/'+key+'/'
        result.append(dict(type='article',category=domain,subcategory=sub,
                           category_name=valid[domain,sub],title=title,path=path,
                           url=base+path,description=description,original_publisher='言e实验室'))
    return result
