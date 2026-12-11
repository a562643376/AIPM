from pathlib import Path
from playwright.sync_api import sync_playwright
from bs4 import BeautifulSoup
import json,base64,mimetypes
R=Path(__file__).resolve().parents[1];D=R/'dist';report=[]
paths={'home':'','wiki':'wiki/yane-lab/','article':'articles/career-transition-blockers/','topic':'topics/entry-camp/','archive':'articles/','domain':'knowledge/career/'}
def inline(path,webmcp=False):
 f=D/path/'index.html'; s=BeautifulSoup(f.read_text(encoding='utf8'),'html.parser')
 for l in s.select('link[rel=stylesheet]'):
  st=s.new_tag('style');st.string=(f.parent/l['href']).resolve().read_text();l.replace_with(st)
 for im in s.select('.prose img'):
  t=(f.parent/im['src']).resolve();im['src']='data:'+mimetypes.guess_type(t.name)[0]+';base64,'+base64.b64encode(t.read_bytes()).decode();im.attrs.pop('srcset',None)
 for l in s.select('script[src]'):
  t=(f.parent/l['src']).resolve()
  if t.name=='webmcp.js':l.decompose();continue
  script=s.new_tag('script');script.string=t.read_text();s.body.append(script);l.decompose()
 # Make DOM links clickable in local test without attempting remote navigation.
 return str(s)
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox','--disable-dev-shm-usage']);
 for device,w,h in [('desktop',1440,1000),('mobile',390,844)]:
  page=b.new_page(viewport={'width':w,'height':h}); errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
  for key,path in paths.items():
   page.set_content(inline(path),wait_until='load');page.evaluate('document.fonts.ready');page.wait_for_timeout(120);overflow=page.evaluate('document.documentElement.scrollWidth>innerWidth+1');title=page.locator('h1').inner_text();report.append({'device':device,'path':path,'overflow':overflow,'h1':title,'errors':list(errors)});errors.clear()
   if key in ('home','wiki','article','topic'):page.screenshot(path=str(R.parent/f'AIPM-{key}-{device}.png'),full_page=False)
  page.set_content(inline('articles/career-transition-blockers/'),wait_until='load')
  if device=='mobile':
   page.locator('.mobile-nav summary').click();assert page.locator('.mobile-nav nav').is_visible();page.locator('.mobile-nav summary').click();toc=page.locator('.mobile-toc a').first
  else:toc=page.locator('.toc a').first
  href=toc.get_attribute('href');assert page.locator(href).count()==1
  toc.click();page.wait_for_timeout(300);page.locator('.prose img').first.click();assert page.locator('#image-dialog').is_visible();page.keyboard.press('Escape');assert not page.locator('#image-dialog').is_visible();report.append({'device':device,'toc_target':True,'image_dialog':True,'navigation':True,'errors':list(errors)});page.close()
 # Mock tool API and fetch separately: verifies tool registration, input validation and data reads, not actual browser support.
 pg=b.new_page();pg.set_content('<html><body></body></html>'); code=(D/'assets/js/webmcp.js').read_text(); data={f.relative_to(D).as_posix():json.loads(f.read_text()) for f in (D/'data').rglob('*.json')};
 pg.evaluate('''data=>{window.__tools={};Object.defineProperty(document,'modelContext',{value:{registerTool(t){window.__tools[t.name]=t}}});window.__data=data;window.__realURL=URL;window.URL=class extends window.__realURL{constructor(p,b){super(p,b==='about:blank'?'https://aipm.test/AIPM/':b)}};window.fetch=async u=>{let path=u.pathname.replace('/AIPM/','');return{ok:path in window.__data,json:async()=>window.__data[path]}}}''',data)
 # Directly test the same registration body, substituting the synthetic origin for about:blank only.
 code=code.replace('new URL(document.currentScript.dataset.base,location.href)','new URL("https://aipm.test/AIPM/")').replace('u.origin!==location.origin','u.origin!=="https://aipm.test"')
 pg.add_script_tag(content=code)
 res=pg.evaluate('''async()=>{let x=window.__tools;let checks={count:Object.keys(x).length};for(const [k,t] of Object.entries(x)){let input=k==='get_domain'?{id:'career'}:k==='get_entity'||k==='get_entity_relations'||k==='get_entity_facts'?{id:'entity-yane-lab'}:k==='get_wiki_entry'?{id:'wiki-yane-lab'}:k==='get_topic'?{id:'topic-entry-camp'}:k==='search_knowledge'?{query:'产品经理'}:k==='get_article'||k==='get_related_content'||k==='get_citations'||k==='get_revision'?{id:'article-career-transition-blockers'}:{};let out=await t.execute(input,{});checks[k]=!out.isError;}checks.invalidId=(await x.get_article.execute({id:'../../private'},{})).isError===true;checks.badLimit=(await x.list_articles.execute({limit:9999},{})).isError===true;return checks}''');report.append({'webmcp_mock':res});b.close()
out={'checks':report,'passed':all(not r.get('overflow') and not r.get('errors') for r in report) and res['count']==18 and all(v is True for k,v in res.items() if k!='count'),'limitations':'Browser loaded inline local HTML due to navigation restriction. WebMCP tool registration and data reads tested with a mock document.modelContext, synthetic origin and mocked fetch, not native WebMCP.'};(R/'reports'/'browser-check.json').write_text(json.dumps(out,ensure_ascii=False,indent=2));print(json.dumps(out,ensure_ascii=False,indent=2));assert out['passed']
