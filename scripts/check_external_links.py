"""Opt-in external link diagnostics. HTTP 403/429, redirects and network errors are not dead-link proof."""
import csv,argparse,urllib.request,urllib.error,concurrent.futures,socket,ipaddress
from urllib.parse import urlsplit
from pathlib import Path
R=Path(__file__).resolve().parents[1];P=R/'reports'
ap=argparse.ArgumentParser();ap.add_argument('--limit',type=int,default=30);args=ap.parse_args();rows=list(csv.DictReader((P/'v57-external-links.csv').open(encoding='utf-8-sig')));selected=rows[:max(0,args.limit)]
class NoRedirect(urllib.request.HTTPRedirectHandler):
 def redirect_request(self,*args,**kwargs):return None
opener=urllib.request.build_opener(NoRedirect())
def check(x):
 u=x['url'];status='unverified';detail=''
 try:
  p=urlsplit(u)
  if p.scheme not in ('http','https') or p.username or p.password or p.port not in (None,80,443):return [u,'skipped_unsafe','not a public HTTP(S) URL']
  if any(not ipaddress.ip_address(a[4][0]).is_global for a in socket.getaddrinfo(p.hostname,p.port or (443 if p.scheme=='https' else 80))):return [u,'skipped_unsafe','non-public address']
  with opener.open(urllib.request.Request(u,headers={'User-Agent':'AIPM-Link-Check/1.0'},method='HEAD'),timeout=7) as r:status='http_'+str(r.status);detail=r.geturl()
 except urllib.error.HTTPError as e:status='http_'+str(e.code);detail='requires manual GET/validity verification'
 except Exception as e:status='network_unverified';detail=str(e)[:180]
 return [u,status,detail]
with concurrent.futures.ThreadPoolExecutor(max_workers=4) as ex:res=list(ex.map(check,selected))
with (P/'v57-external-network.csv').open('w',encoding='utf-8-sig',newline='') as f:w=csv.writer(f);w.writerow(['url','status','detail']);w.writerows(res)
print('Attempted',len(res),'of',len(rows),'; network errors are not dead links')
