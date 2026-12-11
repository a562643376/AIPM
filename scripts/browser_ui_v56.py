from pathlib import Path
from playwright.sync_api import sync_playwright
from bs4 import BeautifulSoup
import json,base64,mimetypes,sys
R=Path(__file__).resolve().parents[1];D=R/'dist';P=R/'reports';css=(D/'assets/css/site.css').read_text();js=(D/'assets/js/site.js').read_text();results=[];errors=[];screens=R.parent/'AIPM-v5.6-previews';screens.mkdir(exist_ok=True)
files=sorted(D.rglob('*.html'));paths={'home':'index.html','knowledge':'knowledge/index.html','domain':'knowledge/career/index.html','subdomain':'knowledge/technology/agents/index.html','archive':'articles/index.html','pagination':'articles/page/15/index.html','wiki':'wiki/yane-lab/index.html','wiki-product':'wiki/product-manager/index.html','article':'articles/career-transition-blockers/index.html','entry':'topics/entry-camp/index.html','advanced':'topics/advanced-camp/index.html','vibe':'topics/vibe-coding/index.html','guide':'knowledge/guide/index.html','handbook':'knowledge/handbook/index.html','404':'404.html'}
article_files=list((D/'articles').glob('*/index.html'));paths['long-article']=max(article_files,key=lambda x:x.stat().st_size).relative_to(D).as_posix();paths['table-article']=next(f for f in article_files if '<table>' in f.read_text()).relative_to(D).as_posix();paths={k:v for k,v in paths.items() if (D/v).exists()}
def inline(f,interactive=False,images=False):
 s=BeautifulSoup(f.read_text(),'html.parser')
 for l in s.select('link[rel=stylesheet]'):
  st=s.new_tag('style');st.string=css;l.replace_with(st)
 for l in s.select('script[src]'):l.decompose()
 for im in s.select('.prose img'):
  p=(f.parent/im['src']).resolve();im.attrs.pop('srcset',None)
  if images and p.is_file():im['src']='data:'+mimetypes.guess_type(p.name)[0]+';base64,'+base64.b64encode(p.read_bytes()).decode()
  else:im['src']='data:image/gif;base64,R0lGODlhAQABAIAAAAAAAP///yH5BAEAAAAALAAAAAABAAEAAAIBRAA7'
 if interactive:
  t=s.new_tag('script');t.string=js;s.body.append(t)
 return str(s)
def measure(pg):return pg.evaluate('''()=>({overflow:document.documentElement.scrollWidth>innerWidth+1,scrollWidth:document.documentElement.scrollWidth,innerWidth,h1:document.querySelectorAll('h1').length})''')
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox','--disable-dev-shm-usage']);pg=b.new_page(viewport={'width':390,'height':844},reduced_motion='reduce');pe=[];pg.on('pageerror',lambda e:pe.append(str(e)));pg.set_default_timeout(5000)
 for width in (390,1440):
  pg.set_viewport_size({'width':width,'height':900})
  for i,f in enumerate(files):
   pg.set_content(inline(f),wait_until='domcontentloaded');m=measure(pg)
   if m['overflow'] or m['h1']!=1:errors.append({'page':f.relative_to(D).as_posix(),'width':width,**m})
   if (i+1)%100==0:print(f'Layout {width}: {i+1}/{len(files)}',flush=True)
  results.append({'kind':'full_site_layout','width':width,'pages':len(files)})
 for width in (320,390,600,768,1024,1440,1920):
  pg.set_viewport_size({'width':width,'height':950 if width>=1024 else 844})
  for k,path in paths.items():
   pe.clear();pg.set_content(inline(D/path,True,True),wait_until='load');pg.evaluate('document.fonts.ready');m=measure(pg)
   if m['overflow'] or m['h1']!=1 or pe:errors.append({'page':path,'width':width,**m,'js_errors':list(pe)})
   if width in (390,1440) and k in ('home','knowledge','archive','wiki','article','entry'):pg.screenshot(path=str(screens/f'{k}-{width}.png'),full_page=False,animations='disabled')
  results.append({'kind':'representative_layout_js','width':width,'pages':len(paths)})
 def check(label,fn):
  try:fn();results.append({'kind':'interaction','test':label,'passed':True})
  except Exception as e:errors.append({'test':label,'error':str(e)[:800]});results.append({'kind':'interaction','test':label,'passed':False})
  print(label,results[-1]['passed'],flush=True)
 def load(path,w=390,interactive=True):
  pe.clear();pg.set_viewport_size({'width':w,'height':844 if w<768 else 950});pg.set_content(inline(D/path,interactive,True),wait_until='load');pg.evaluate('window.scrollTo(0,0)')
 def mobile_menu():
  load(paths['home']);s=pg.locator('.mobile-nav summary');s.click();assert pg.locator('.mobile-nav nav').is_visible();pg.keyboard.press('Escape');assert not pg.locator('.mobile-nav nav').is_visible();assert s.evaluate('e=>e===document.activeElement');s.click();menu=pg.locator('.mobile-nav nav').bounding_box();pg.mouse.click(12,min(820,menu['y']+menu['height']+30));assert not pg.locator('.mobile-nav nav').is_visible()
 check('mobile menu ESC focus and outside click',mobile_menu)
 def toc(w):
  load(paths['article'],w);nav=pg.locator('.toc' if w>=1024 else '.mobile-toc');
  if w<1024:nav.locator('summary').click()
  a=nav.locator('a').first;href=a.get_attribute('href');a.click();pg.wait_for_timeout(250);target=pg.locator(href);assert target.count()==1;assert abs(target.bounding_box()['y']-pg.locator('.site-header').bounding_box()['height'])<150,(target.bounding_box(),href);assert pg.locator('.toc a.current' if w>=1024 else '.mobile-toc a.current').count()>=1;assert not pe,pe
 check('desktop TOC anchor and current section',lambda:toc(1440));check('mobile TOC anchor and current section',lambda:toc(390))
 def image():
  load(paths['article']);i=pg.locator('.prose img').first;i.scroll_into_view_if_needed();i.focus();i.press('Enter');assert pg.locator('#image-dialog').is_visible();pg.locator('#image-dialog img').evaluate('e=>e.decode()');assert pg.locator('#image-dialog img').evaluate('e=>e.complete&&e.naturalWidth>0');pg.keyboard.press('Escape');assert not pg.locator('#image-dialog').is_visible();assert i.evaluate('e=>e===document.activeElement');i.click();pg.locator('#image-dialog button').click();assert not pg.locator('#image-dialog').is_visible()
 check('image preview keyboard mouse ESC and focus return',image)
 def clipboard():
  load(paths['article']);pg.evaluate('Object.defineProperty(navigator,"clipboard",{configurable:true,value:{writeText:async t=>window.__copied=t}})');btn=pg.locator('[data-copy]').first;btn.click();assert pg.evaluate('window.__copied')==btn.get_attribute('data-copy');assert '已复制' in pg.locator('.copy-status').inner_text();btn=pg.locator('[data-copy]').last;btn.click();assert pg.evaluate('window.__copied')==btn.get_attribute('data-copy')
 check('citation and URL copying (mock clipboard)',clipboard)
 def faq(path,n):
  load(path);items=pg.locator('.faq-item');assert items.count()==n;assert pg.locator('.faq-item[open]').count()==0;items.first.locator('summary').click();assert items.first.evaluate('e=>e.open');pg.locator('#faq-toggle').click();assert pg.locator('.faq-item[open]').count()==n;pg.locator('#faq-toggle').click();assert pg.locator('.faq-item[open]').count()==0
 check('entry 38 FAQs / expand and collapse all',lambda:faq(paths['entry'],38));check('advanced 35 FAQs / expand and collapse all',lambda:faq(paths['advanced'],35))
 def progress():
  load(paths['article']);pg.evaluate('window.scrollTo(0,document.body.scrollHeight/2)');pg.wait_for_timeout(150);assert pg.locator('#top').is_visible();assert float(pg.locator('#progress').evaluate('e=>parseFloat(e.style.width)'))>0;pg.locator('#top').click();pg.wait_for_timeout(200);assert pg.evaluate('scrollY')<5;assert not pg.locator('#top').is_visible()
 check('reading progress and back-to-top',progress)
 def pages():
  load(paths['pagination']);assert pg.locator('.pagination [aria-current=page]').count()==1;assert pg.locator('.pagination a[rel=prev]').count()==1;assert pg.locator('.pagination a[rel=next]').count()==1;assert pg.locator('.pagination .page-numbers a').count()==29
 check('29 real pagination links / previous / next',pages)
 def nojs():
  load(paths['entry'],interactive=False);pg.locator('.faq-item summary').first.click();assert pg.locator('.faq-item').first.evaluate('e=>e.open');assert pg.locator('a[href="index.md"]').is_visible();pg.locator('.mobile-nav summary').click();assert pg.locator('.mobile-nav nav').is_visible();assert pg.locator('[data-copy]').first.is_hidden()
 check('no-JS native FAQ, menu and Markdown link',nojs)
 load(paths['entry'],1440);pg.locator('.faq-item summary').first.scroll_into_view_if_needed();pg.locator('.faq-item summary').first.click();pg.screenshot(path=str(screens/'entry-faq-1440.png'),animations='disabled');load(paths['entry'],390);pg.locator('.faq-item summary').first.scroll_into_view_if_needed();pg.locator('.faq-item summary').first.click();pg.screenshot(path=str(screens/'entry-faq-390.png'),animations='disabled');
 b.close()
report={'passed':not errors,'errors':errors,'results':results,'full_site_layout_cases':len(files)*2,'representative_layout_cases':len(paths)*7,'representative_pages':paths,'limitations':['Local HTTP navigation blocked; used actual generated HTML/CSS/JS in Chromium with inline images. Full site width tests use placeholder pixels with original dimensions.','Clipboard API mocked; OS clipboard, real navigation, field performance, native WebMCP, Safari and Firefox not verified.','No WCAG certification.']};(P/'v56-browser-audit.json').write_text(json.dumps(report,ensure_ascii=False,indent=2));print(json.dumps(report,ensure_ascii=False,indent=2));raise SystemExit(bool(errors))
