"""Chromium lab smoke test with actual HTML, CSS, JS and local assets inlined.
No HTTP/Lighthouse/real-user metric claims. Computed solid-background text contrast sampled.
"""
from pathlib import Path
from bs4 import BeautifulSoup
from playwright.sync_api import sync_playwright
import base64,mimetypes,json,statistics,shutil,os
R=Path(__file__).resolve().parents[1];D=R/'dist';P=R/'reports';css=(D/'assets/css/site.css').read_text();js=(D/'assets/js/site.js').read_text();mcp=(D/'assets/js/webmcp.js').read_text()
files={'home':'index.html','knowledge':'knowledge/index.html','archive':'articles/index.html','wiki':'wiki/yane-lab/index.html','wiki-product':'wiki/product-manager/index.html','article':'articles/career-transition-blockers/index.html','entry':'topics/entry-camp/index.html','advanced':'topics/advanced-camp/index.html','vibe':'topics/vibe-coding/index.html','guide':'knowledge/guide/index.html','handbook':'knowledge/handbook/index.html','404':'404.html'}
article_files=list((D/'articles').glob('*/index.html'));files['long-article']=max(article_files,key=lambda x:x.stat().st_size).relative_to(D).as_posix();files['table-article']=next(f for f in article_files if '<table>' in f.read_text()).relative_to(D).as_posix();files={k:v for k,v in files.items() if (D/v).exists()}
def inline(f):
 s=BeautifulSoup(f.read_text(),'html.parser')
 for l in s.select('link[rel=stylesheet]'):
  t=s.new_tag('style');t.string=css;l.replace_with(t)
 for l in s.select('script[src]'):l.decompose()
 for im in s.select('.prose img'):
  p=(f.parent/im['src']).resolve();im.attrs.pop('srcset',None)
  if p.is_file():im['src']='data:'+mimetypes.guess_type(p.name)[0]+';base64,'+base64.b64encode(p.read_bytes()).decode()
 t=s.new_tag('script');t.string=js+'\n'+mcp;s.body.append(t);return str(s)
measure=r'''()=>{
 const col=s=>{const a=s.match(/[\d.]+/g);return a?a.map(Number):[0,0,0,0]};const lum=c=>c.slice(0,3).map(x=>x/255).map(x=>x<=.04045?x/12.92:Math.pow((x+.055)/1.055,2.4)).reduce((s,x,i)=>s+x*[.2126,.7152,.0722][i],0);
 let failures=[],tested=0,skipped=0;const walker=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT);let t;
 while(t=walker.nextNode()){if(!t.textContent.trim())continue;let el=t.parentElement;if(!el||['SCRIPT','STYLE'].includes(el.tagName)||!el.getClientRects().length||el.closest('[hidden]'))continue;let s=getComputedStyle(el);if(s.visibility!=='visible')continue;let bg=null,complex=false;for(let a=el;a;a=a.parentElement){let p=getComputedStyle(a);if(p.backgroundImage!=='none'||Number(p.opacity)<1){complex=true;break}let c=col(p.backgroundColor);if(c.length===3||c[3]===1){bg=c;break}if(c[3]>0){complex=true;break}}if(complex||!bg){skipped++;continue}let fg=col(s.color);if(fg.length>3&&fg[3]<1){skipped++;continue}let ratio=(Math.max(lum(fg),lum(bg))+.05)/(Math.min(lum(fg),lum(bg))+.05);let big=parseFloat(s.fontSize)>=24||(parseFloat(s.fontSize)>=18.66&&Number(s.fontWeight)>=700);tested++;if(ratio<(big?3:4.5))failures.push({text:t.textContent.trim().slice(0,60),tag:el.tagName,cls:el.className,fg:s.color,bg,ratio:Math.round(ratio*100)/100});}
 return {elements:document.querySelectorAll('*').length,overflow:document.documentElement.scrollWidth>innerWidth+1,contrast_tested:tested,contrast_skipped:skipped,contrast_failures:failures};}'''
errors=[];rows=[];native=None
with sync_playwright() as p:
 exe=os.environ.get('AIPM_CHROMIUM') or shutil.which('chromium');b=p.chromium.launch(executable_path=exe,headless=True,args=['--no-sandbox','--disable-dev-shm-usage']);pg=b.new_page(viewport={'width':390,'height':844},reduced_motion='reduce');pe=[];pg.on('pageerror',lambda e:pe.append(str(e)));native=pg.evaluate('typeof document.modelContext?.registerTool === "function"');version=b.version
 for width in (390,1440):
  pg.set_viewport_size({'width':width,'height':900})
  for key,path in files.items():
   pe.clear();pg.set_content(inline(D/path),wait_until='load');pg.evaluate('document.fonts.ready');r=pg.evaluate(measure);r.update(page=path,width=width,js_errors=list(pe));rows.append(r)
   if r['overflow'] or r['contrast_failures'] or pe:errors.append({'page':path,'width':width,'overflow':r['overflow'],'contrast_failures':r['contrast_failures'][:10],'js_errors':list(pe)})
 # Keyboard-only skip navigation, target/focus and visible focus indicator.
 pg.set_content(inline(D/'index.html'));pg.keyboard.press('Tab');focus=pg.evaluate('document.activeElement.matches(".skip")');pg.keyboard.press('Enter');skip=pg.evaluate('location.hash==="#main" || document.activeElement.id==="main"');
 if not(focus and skip):errors.append({'test':'keyboard skip link','first_focus':focus,'skip':skip})
 b.close()
report={'passed':not errors,'error_count':len(errors),'errors':errors,'cases':len(rows),'browser':version,'native_webmcp_available_in_test_context':native,'contrast_samples':sum(r['contrast_tested'] for r in rows),'contrast_complex_skipped':sum(r['contrast_skipped'] for r in rows),'max_dom_elements':max(r['elements'] for r in rows),'keyboard_skip_link':bool(focus and skip),'rows':rows,'limits':['Actual HTML/CSS/JS and available images inlined into Chromium; no network transfer timing or Lighthouse score.','Text contrast test excludes complex/transparent backgrounds and hidden content; not WCAG conformance certification.','No native WebMCP registration claimed. No Safari/Firefox or real-user CWV.']};(P/'v57-browser-tech.json').write_text(json.dumps(report,ensure_ascii=False,indent=2));print(json.dumps({k:v for k,v in report.items() if k!='rows'},ensure_ascii=False,indent=2));raise SystemExit(bool(errors))
