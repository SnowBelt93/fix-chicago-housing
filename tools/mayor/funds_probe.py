"""One-off look at the layout of the Institute for the Public Good's data file (state election board records). Prints structure and totals, never donor names."""
import re, urllib.request, json
UA='Mozilla/5.0 (compatible; ShapeChicagoBot/1.0; +https://shapechicago.city/about/)'
def get(u):
    try:
        r=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':UA}),timeout=120); print(u[-40:],r.headers.get('last-modified')); return r.read().decode('utf8','replace')
    except Exception as e: print('ERR',u[:150],e); return ''
B='https://publicgoodpolicy.github.io/mayoral-money/'
get('https://publicgoodpolicy.github.io/robots.txt')
d=get(B+'mayoral-money-data.js'); print(len(d))
def shape(o,k='',depth=0):
    if depth>5: return
    pad='  '*depth
    if isinstance(o,dict):
        ks=list(o); print(pad+k,'{',len(ks),[x if len(str(x))<24 else '~' for x in ks[:22]] if depth<3 else '','}')
        for x in ks[:(14 if depth<2 else 3)]: shape(o[x],str(x)[:20] if depth<3 else '*',depth+1)
    elif isinstance(o,list): print(pad+k,'[',len(o),']'); (shape(o[0],'0',depth+1) if o else None)
    elif isinstance(o,(int,float)): print(pad+k,o)
    else: print(pad+k,type(o).__name__,len(str(o)), str(o)[:60] if re.match(r'^(\d{4}-|http|small|large|union|biz|self)',str(o)) else '')
for m in re.finditer(r'(?:window\.)?([A-Za-z_$][\w$]*)\s*=\s*(?=[\[{])',d):
    try: o,_=json.JSONDecoder().raw_decode(d[m.end():]); print('VAR',m.group(1)); shape(o)
    except Exception as e: print('VAR',m.group(1),'not plain json',e, re.sub(r'"[^"]*"','""',d[m.end():m.end()+300]))
    if m.start()>3000: break
a=get(B+'mayoral-money-app.js')
for w in ('LARGE_MIN','smallOf','function catsFor','unitemized','netWindow','since'):
    for x in list(re.finditer(w,a))[:4]: print(w,'>>',re.sub(r'\s+',' ',a[max(0,x.start()-160):x.start()+420])); print()
for w in ('Method','How we','Notes','caveat'):
    for x in list(re.finditer(w,a))[:3]: print(w,'##',re.sub(r'\s+',' ',a[x.start():x.start()+1500])); print()
