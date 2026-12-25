"""One-off look at how illinoissunshine.org lays out a committee's pages. Prints links and headings only, never names."""
import re, urllib.request, time
UA='Mozilla/5.0 (compatible; ShapeChicagoBot/1.0; +https://shapechicago.city/about/)'
def get(u):
    try:
        r=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':UA}),timeout=60); return r.status,r.headers.get('content-type'),r.read()
    except Exception as e: return getattr(e,'code',str(e)),'',b''
B='https://illinoissunshine.org'
for p in ('/robots.txt','/mayoral-races/','/committees/19323/','/about/','/api-documentation/','/donations/'):
    s,t,b=get(B+p); h=b.decode('utf8','replace'); print('=====',p,s,t,len(h))
    L=sorted(set(re.findall(r'(?:href|src|action)="([^"]+)"',h))); L=[l for l in L if re.search(r'api|csv|download|bulk|receipt|s3|zip|\.js|datatype|committee_id',l)]; print('\n'.join(L[:60]))
    print('API in scripts:',sorted(set(re.findall(r'["\'](/?[\w/\-]*api/[^"\']*)["\']',h)))[:40]); print('HEAD:',[re.sub(r'<[^>]+>|\s+',' ',x).strip()[:80] for x in re.findall(r'<(?:h\d|th)[^>]*>(.*?)</(?:h\d|th)>',h,re.S)][:50]); time.sleep(2)
