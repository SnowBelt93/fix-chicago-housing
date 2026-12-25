"""One-off look at illinoissunshine.org's records for the committees of the people running for mayor. Prints field names and totals by type, never names."""
import re, urllib.request, time, csv, io, collections, json, html
UA='Mozilla/5.0 (compatible; ShapeChicagoBot/1.0; +https://shapechicago.city/about/)'
def get(u):
    try:
        r=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':UA}),timeout=120); return r.read()
    except Exception as e: print('ERR',u[:120],e); return b''
B='https://illinoissunshine.org'
h=get(B+'/api-documentation/').decode('utf8','replace'); t=re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',re.sub(r'<script.*?</script>','',h,flags=re.S)))); i=t.find('About the data'); print(t[i:i+7000])
C=dict(kelly=40942,giannoulias=19323,brewer=41238,wilson=41192,quigley=40800,johnson=34198,mendoza=18308,nee=41265,quinlan=41442,holberg=40876,cardenas=17290)
for k,c in C.items():
    R=list(csv.DictReader(io.StringIO(get(f'{B}/api/receipts/?committee_id={c}&datatype=csv&limit=100000&received_date__ge=2023-04-05').decode('utf8','replace')))); time.sleep(2)
    if k=='kelly': print('FIELDS',list(R[0]) if R else None)
    if not R: print(k,'none'); continue
    A=lambda r: float(r.get('amount') or 0); S=collections.Counter(); N=collections.Counter()
    for r in R: q=(r.get('d2_part'),'person' if (r.get('first_name') or '').strip() else 'org'); S[q]+=A(r); N[q]+=1
    print(k,len(R),round(sum(map(A,R))),{str(q):(round(v),N[q]) for q,v in S.items()},'dates',min(r['received_date'] for r in R)[:10],max(r['received_date'] for r in R)[:10],'<=150:',round(sum(A(r) for r in R if A(r)<=150)),sum(A(r)<=150 for r in R),'archived',collections.Counter(r.get('archived') for r in R),'types',collections.Counter(r.get('filed_type') or r.get('doc_name') for r in R).most_common(4),'notitem',sum('itemized' in (r.get('last_name') or '').lower() for r in R), round(sum(A(r) for r in R if 'itemized' in (r.get('last_name') or '').lower())))
for q in ('pappas','zoe ma','ma for','carter','walters','dannic'):
    try:
        for b in ('/api/advanced-search/?term=%s&table_name=candidates&table_name=committees'%q.replace(' ','%20'),):
            j=json.loads(get(B+b) or b'{}'); O=j.get('objects') or {}; print('SEARCH',q,[(x.get('id'),x.get('name') or x.get('committee_name')) for x in (O.get('committees') or []) if isinstance(x,dict)][:25])
    except Exception as e: print(q,e)
    time.sleep(1)
