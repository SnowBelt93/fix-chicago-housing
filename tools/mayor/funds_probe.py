"""One-off look at which record requests illinoissunshine.org answers. Prints field names and counts, never names."""
import re, urllib.request, time, json
UA='Mozilla/5.0 (compatible; ShapeChicagoBot/1.0; +https://shapechicago.city/about/)'
def get(u):
    try:
        r=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':UA}),timeout=120); return r.read()
    except Exception as e: print('ERR',u[25:150],e); return b''
B='https://illinoissunshine.org'
for p in ('/api/receipts/?committee_id=40942&datatype=csv&limit=100000','/api/receipts/?committee_id=40942&datatype=csv','/api/receipts/?committee_id=40942&limit=50','/api/receipts/?committee_id=40942','/api/receipts/?committee_id=25185&amount__ge=50000&received_date__ge=2015-01-01','/api/committees/?id=40942','/api/committees/?name__ilike=%25pappas%25','/api/top-money/?type=receipts&limit=25&committee_id=40942','/api/advanced-search/?term=cullerton'):
    b=get(B+p); print(len(b),p, end=' ')
    if b[:1]==b'{': j=json.loads(b); O=j.get('objects') or j; O=O if isinstance(O,list) else [O]; print('KEYS',list(j)[:8],len(O),list(O[0])[:40] if O and isinstance(O[0],dict) else '')
    elif b: print('CSV',b[:600].decode('utf8','replace').split('\n')[0], b.count(b'\n'))
    time.sleep(2)
h=get(B+'/committees/40942/').decode('utf8','replace')
for m in re.finditer(r'(?:var\s+)?([\w\.]+)\s*=\s*(\[|\{)',h): print('VAR',m.group(1),h[m.start():m.start()+260].replace('\n',' '))
i=h.find('quarterly report'); print(re.sub(r'\s+',' ',re.sub(r'<[^>]+>',' ',h[i-200:i+3500])))
h=get(B+'/mayoral-races/').decode('utf8','replace'); i=h.find('Total Funds'); print(re.sub(r'\s+',' ',re.sub(r'<[^>]+>',' ',h[i-1500:i+1500])))
