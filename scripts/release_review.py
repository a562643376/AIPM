"""Create and validate an offline publication review ledger; no public network actions.
`--apply` records human review decisions only when every entry matches its source hash.
Do not upload the editable review ledger or unapproved source to a public repository.
"""
import argparse,csv,hashlib,json,re,sys
from pathlib import Path
from datetime import date,datetime,timezone,timedelta
from collections import Counter
import yaml
R=Path(__file__).resolve().parents[1]; P=R/'reports'; P.mkdir(exist_ok=True)
FIELDS=['id','type','title','file','source_sha256','original_date','scheduled_date','archive_only','privacy_flags','rights_review','content_review','privacy_review','index_review','confirmed_date','date_basis','notes']
APPROVED='approved'
def load_docs():
 out={}
 for f in sorted((R/'content').rglob('*.md')):
  raw=f.read_bytes();_,h,b=re.split(r'^---\s*$',raw.decode('utf8'),maxsplit=2,flags=re.M);m=yaml.safe_load(h)
  if m.get('status') not in ('candidate','published'):continue
  flags=[]
  if re.search(r'[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}',b):flags.append('possible_email')
  if re.search(r'(?<!\d)1[3-9]\d{9}(?!\d)',b):flags.append('possible_phone')
  if re.search(r'身份证号码|身份证编号|家庭住址|个人微信号',b):flags.append('sensitive_text_keyword')
  out[m['id']]=(f,raw,m,b,flags)
 return out
def ledger_rows(docs):
 for i,(f,raw,m,b,flags) in docs.items():
  original=str(m.get('source_published_at') or (m.get('published_at') if m.get('date_kind')=='original_publication' else '') or '')
  yield {'id':i,'type':m['type'],'title':m['title'],'file':f.relative_to(R).as_posix(),'source_sha256':hashlib.sha256(raw).hexdigest(),'original_date':original,'scheduled_date':str(m.get('scheduled_at') or ''),'archive_only':str(bool(m.get('archive_only'))).lower(),'privacy_flags':'|'.join(flags),'rights_review':'pending','content_review':'pending','privacy_review':'pending','index_review':'pending','confirmed_date':str(m.get('published_at') or ''),'date_basis':'verified_original' if original else '','notes':''}
def main():
 ap=argparse.ArgumentParser();ap.add_argument('command',choices=['inventory','check','apply']);ap.add_argument('--ledger',type=Path,default=P/'v60-publication-review.csv');ap.add_argument('--operator',default='');ap.add_argument('--approve-public-knowledge-data',action='store_true');ap.add_argument('--confirm-pages-use',action='store_true');a=ap.parse_args(); docs=load_docs(); current={r['id']:r for r in ledger_rows(docs)}
 if a.command=='inventory':
  if a.ledger.exists():raise SystemExit('Ledger already exists; avoid overwriting human review.')
  with a.ledger.open('w',encoding='utf-8-sig',newline='') as f:w=csv.DictWriter(f,fieldnames=FIELDS);w.writeheader();w.writerows(current.values())
  report={'contents':len(docs),'types':dict(Counter(r['type'] for r in current.values())),'original_dates':sum(bool(r['original_date']) for r in current.values()),'date_confirmation_needed':sum(not r['confirmed_date'] for r in current.values()),'archive_only':sum(r['archive_only']=='true' for r in current.values()),'privacy_flagged_ids':[r['id'] for r in current.values() if r['privacy_flags']],'pending_rights_review':len(docs),'pending_content_review':len(docs),'pending_privacy_review':len(docs),'pending_index_review':len(docs)}
  (P/'v60-publication-inventory.json').write_text(json.dumps(report,ensure_ascii=False,indent=2));print(json.dumps(report,ensure_ascii=False,indent=2));return
 rows=list(csv.DictReader(a.ledger.open(encoding='utf-8-sig')));errors=[];prepared=[]; today=datetime.now(timezone(timedelta(hours=8))).date()
 if not a.operator.strip() or len(a.operator)>120 or '\n' in a.operator or '\r' in a.operator:errors.append('verified operator required')
 if not a.approve_public_knowledge_data:errors.append('explicit approval of public knowledge data, derived handbook and static assets required')
 if not a.confirm_pages_use:errors.append('confirm non-transactional educational Pages use')
 if len(rows)!=len(current) or {x['id'] for x in rows}!=set(current):errors.append('ledger inventory mismatch')
 for row in rows:
  i=row['id'];cur=current.get(i)
  if not cur:continue
  err=[]
  for k in ('type','title','file','source_sha256','original_date','scheduled_date','archive_only','privacy_flags'):
   if row.get(k)!=cur[k]:err.append('changed '+k)
  for k in ('rights_review','content_review','privacy_review','index_review'):
   if row.get(k)!=APPROVED:err.append(k+' pending')
  if cur['privacy_flags'] and not row.get('notes','').strip():err.append('privacy disposition required')
  try:
   dt=date.fromisoformat(row.get('confirmed_date',''));basis=row.get('date_basis')
   if dt>today:err.append('future date cannot be actual publication')
   if cur['original_date']:
    if row['confirmed_date']!=cur['original_date'] or basis!='verified_original':err.append('historical original date must be preserved')
   elif basis=='verified_original':
    if not row.get('notes','').strip():err.append('date evidence note required')
   elif basis=='first_aipm_release':
    if dt!=today:err.append('first AIPM publication must be deployment day (China time)')
   else:err.append('date basis required')
  except (ValueError,TypeError):err.append('confirmed date required')
  if err:errors.append({'id':i,'issues':err});continue
  f,raw,m,b,_=docs[i];m['published_at']=row['confirmed_date'];m['status']='published';m['publication_review']='approved';m['canonical_strategy']='archive_approved' if m.get('archive_only') else 'self_approved';m['date_kind']='original_publication' if row['date_basis']=='verified_original' else 'first_aipm_release'
  if not cur['original_date'] and m['type']=='article':m['source_note']='转载自言e实验室。依据用户提供的供稿原件整理；'+('日期为经审核确认的原始公开日期。' if row['date_basis']=='verified_original' else '日期为本站首次公开发布日。')
  prepared.append((f,m,b))
 report={'passed':not errors,'mode':a.command,'checked':len(rows),'ready':len(prepared),'errors':errors};(P/'v60-release-review-result.json').write_text(json.dumps(report,ensure_ascii=False,indent=2));print(f'Checked {len(rows)}; ready {len(prepared)}; blockers {len(errors)}')
 if errors:raise SystemExit(1)
 if a.command=='apply':
  for f,m,b in prepared:f.write_text('---\n'+yaml.safe_dump(m,allow_unicode=True,sort_keys=False,width=120)+'---'+b,encoding='utf8')
  print('Approved metadata applied locally; publication still requires release build and deployment.')
if __name__=='__main__':main()
