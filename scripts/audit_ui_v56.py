"""UI regression audit: no browser or external network required."""
from pathlib import Path
from bs4 import BeautifulSoup
import json,hashlib,re
R=Path(__file__).resolve().parents[1];D=R/'dist';P=R/'reports'; baseline=P/'v56-baseline.json'
h=lambda t:hashlib.sha256(t.encode()).hexdigest()
def snapshot(root):
 out={}
 for f in sorted(root.rglob('*.html')):
  s=BeautifulSoup(f.read_text(),'html.parser'); prose=s.select_one('.prose'); out[f.relative_to(root).as_posix()]={'head':h(str(s.head).replace('<link href="assets/css/site.css"','<link href="assets/css/site.css"')),'schema':h(str(s.find('script',type='application/ld+json').string)),'tdk':h(str(s.title)+str(s.find('meta',attrs={'name':'description'}))+str(s.find('meta',attrs={'name':'keywords'}))+str(s.find('meta',attrs={'name':'robots'}))+str(s.find('link',rel='canonical'))),'prose_text':h(re.sub(r'\s+','',prose.get_text(' ',strip=True))) if prose else None,'heading_anchors':[(x.get('id'),x.get_text(' ',strip=True)) for x in s.select('.prose h2,.prose h3,.prose h4,.prose h5,.prose h6')], 'media_count':len(s.select('.prose img')),'table_count':len(s.select('.prose table'))}
 return out
if __name__=='__main__':
 import argparse
 ap=argparse.ArgumentParser();ap.add_argument('--record-baseline',type=Path);args=ap.parse_args()
 if args.record_baseline:baseline.write_text(json.dumps(snapshot(args.record_baseline),ensure_ascii=False,indent=2));print('baseline recorded');raise SystemExit
 old=json.loads(baseline.read_text());new=snapshot(D);errors=[];checks={'pages':len(new),'faq':{},'topic_modules':{}}
 def require(v,msg):
  if not v:errors.append(msg)
 require(set(old)==set(new),'URL inventory changed')
 for path,rec in new.items():
  for key in ['schema','tdk','prose_text','heading_anchors','media_count','table_count']:
   require(json.dumps(rec[key],ensure_ascii=False)==json.dumps(old.get(path,{}).get(key),ensure_ascii=False),path+' '+key+' changed')
  s=BeautifulSoup((D/path).read_text(),'html.parser')
  require(bool(s.select_one('a.skip[href="#main"]')) and bool(s.select_one('main#main')),path+' no skip link')
  require(len(s.select('h1'))==1,path+' H1')
  require(not s.select('input[type=search],form[action*=search]'),path+' unexpected search')
  if s.select_one('#reading'):
   require(bool(s.select_one('.reading-actions a[href="index.md"]')),path+' markdown action')
   require(len(s.select('[data-copy]'))==2,path+' copy actions')
  if path.startswith('topics/') and s.select_one('.topic-reading'):
   checks['faq'][path]=len(s.select('.faq-item'));checks['topic_modules'][path]=len(s.select('.topic-module'))
   require(all(x.select_one('summary') and x.select_one('a[href]') for x in s.select('.faq-item')),path+' incomplete FAQ item')
 require(sum(checks['faq'].values())==73,'FAQ coverage')
 require(sum(checks['topic_modules'].values())==32,'topic module coverage')
 result={'passed':not errors,'error_count':len(errors),'errors':errors,'checks':checks,'limits':['Checks compare normalized visible text, anchors, schema and metadata against V5.5; browser behavior is checked separately.','Not an external accessibility certification or deployment acceptance.']};(P/'v56-ui-audit.json').write_text(json.dumps(result,ensure_ascii=False,indent=2));print(json.dumps(result,ensure_ascii=False,indent=2));raise SystemExit(bool(errors))
