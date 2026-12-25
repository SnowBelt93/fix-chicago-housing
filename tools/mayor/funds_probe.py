"""One-off look at what the campaign money pages hold. Prints layout, never donor names."""
import re, urllib.request, time, json
UA='Mozilla/5.0 (compatible; ShapeChicagoBot/1.0; +https://shapechicago.city/about/)'
def get(u):
    try:
        r=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':UA}),timeout=120); return r.read().decode('utf8','replace')
    except Exception as e: print('ERR',u[:150],e); return ''
B='https://illinoissunshine.org'
h=get(B+'/mayoral-races/'); L=sorted(set(re.findall(r'href="(/(?:committees|candidates|contributions|mayoral)[^"]*)"',h))); print('LINKS',L); print('DATA-URL',re.findall(r"location(?:\.href)?\s*=\s*[^;]+;|data-\w+=\"[^\"]{1,80}\"",h)[:20])
txt=lambda h: re.sub(r'\s+',' ',re.sub(r'<[^>]+>',' ',re.sub(r'<script.*?</script>','',h,flags=re.S)))
i=h.find('Funds Raised'); print(txt(h[i:i+9000])[:1500])
h=get(B+'/committees/19323/'); sc=re.findall(r'<script(?![^>]*src)[^>]*>(.*?)</script>',h,re.S)
for s in sc:
    if 'function' in s or 'var' in s: print('SCRIPT',len(s),re.sub(r"\s+",' ',s)[:3500]); print('---')
t=txt(h); i=t.find('quarterly report'); print('TEXT',t[i-300:i+1200])
for u in ('https://www.publicgoodpolicy.org/robots.txt','https://www.publicgoodpolicy.org/who-is-funding-the-27-mayoral-race'):
    h=get(u); print('=====',u,len(h)); 
    if 'robots' in u: print(h[:1200]); continue
    print('SRC',[x for x in re.findall(r'(?:src|href)="([^"]+)"',h) if re.search(r'json|csv|embed|github|vercel|netlify|datawrapper|flourish|iframe|pages\.dev|html',x)][:30]); print('IFRAME',re.findall(r'<iframe[^>]+>',h)[:5]); t=txt(h); print(len(t),t[:300])
    for m in ('small donors','Biggest sources','How we','Method','threshold','2,500'):
        for k in [x.start() for x in re.finditer(m,t)][:2]: print(m,'>>',t[max(0,k-200):k+500])
