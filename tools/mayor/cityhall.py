"""Which of the named givers (unions, businesses, political groups in funds.json) also have business at City Hall: city contracts and payments, registered lobbying, and zoning changes they asked for.
Only the givers already named on the page are looked up; no other vendor, client or applicant is stored or printed, and people's names never are. Writes tools/raw/mayor/cityhall.json.
'same' = the name is the same once LLC, Inc. and punctuation are gone. 'near' = every word of the giver's name is in the other name: a lead for a person to check, never shown on the page by itself.
   python3 tools/mayor/cityhall.py   (needs the city data portal, so it runs in Actions)"""
import collections, glob, json, os, re, sys, time, urllib.parse, urllib.request
H = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(H)); OUT = os.path.join(ROOT, 'tools', 'raw', 'mayor', 'cityhall.json'); SINCE = '2023-04-05'
def jget(u, tries=4):
    for i in range(tries):
        try: return json.load(urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'shapechicago.city data job'}), timeout=120))
        except Exception as x:
            print('retry', type(x).__name__, u[:110]); time.sleep(5 * (i + 1))
    return None
def soda(i, **q): return jget(f'https://data.cityofchicago.org/resource/{i}.json?' + urllib.parse.urlencode({'$' + k: v for k, v in q.items()})) or []
DROP = {'llc', 'inc', 'incorporated', 'corp', 'corporation', 'co', 'company', 'ltd', 'limited', 'lp', 'llp', 'pc', 'plc', 'pllc', 'the', 'and', 'of', 'pac', 'political', 'action', 'committee', 'fund', 'cope', 'education', 'dba'}
def words(n): return [w for w in re.findall(r'[a-z0-9]+', n.lower().replace("'", '').replace('’', '').replace('.', '')) if w not in DROP]
key = lambda n: ' '.join(words(n)); GEN = {'chicago', 'illinois', 'group', 'management', 'development', 'realty', 'capital', 'partners', 'services', 'service', 'associates', 'holdings', 'construction', 'properties', 'local', 'union', 'workers', 'international', 'holding', 'consulting', 'solutions', 'investments', 'ventures', 'law', 'district', 'council', 'state', 'county', 'cook', 'area', 'national', 'association'}
F = json.load(open(os.path.join(ROOT, 'tools', 'raw', 'mayor', 'funds.json'))); G = [o for o in F['orgs'] if sum(o[2].values()) >= 2500]; K = {o[1]: key(o[1]) for o in G}
def look(names):
    """names: list of names in a city file -> {giver: ([same], [near])}"""
    by = collections.defaultdict(list); W = [(n, set(words(n))) for n in names if n]
    for n, w in W: by[key(n)].append(n)
    R = {}
    for g, k in K.items():
        s = by.get(k, []) if k else []; t = set(k.split()); near = [n for n, w in W if t <= w and n not in s] if len(t - GEN) >= 1 and (len(t) >= 2 or len(k) >= 7) else []
        if s or near: R[g] = (sorted(set(s)), sorted(set(near))[:8])
    return R
res = collections.defaultdict(dict)
# ---- contracts and payments
V = [r.get('vendor_name') for r in soda('rsxa-ify5', select='vendor_name', group='vendor_name', limit=100000)]; print('contract vendors', len(V))
PV = [r.get('vendor_name') for r in soda('s4vu-giwb', select='vendor_name', group='vendor_name', limit=400000)]; print('paid vendors', len(PV)); q = lambda n: "'" + n.replace("'", "''") + "'"
for g, (s, n) in look(V).items():
    for tag, L in (('same', s), ('near', n)):
        for v in L:
            C = soda('rsxa-ify5', select='purchase_order_contract_number,purchase_order_description,award_amount,approval_date,end_date,department', where=f'vendor_name={q(v)}', limit=2000)
            C = [c for c in C if str(c.get('approval_date', ''))[:10] >= SINCE or str(c.get('end_date', ''))[:10] >= SINCE]
            if C: res[g].setdefault('contracts', []).append([tag, v, len(C), round(sum(float(c.get('award_amount') or 0) for c in C)), [[str(c.get('approval_date', ''))[:10], round(float(c.get('award_amount') or 0)), str(c.get('purchase_order_description', ''))[:90], str(c.get('department', ''))[:50]] for c in sorted(C, key=lambda c: -float(c.get('award_amount') or 0))[:4]]])
for g, (s, n) in look(PV).items():
    for tag, L in (('same', s), ('near', n)):
        for v in L:
            P = soda('s4vu-giwb', select='check_date,amount,department_name', where=f'vendor_name={q(v)}', limit=20000); t = 0; m = 0
            for p in P:
                d = str(p.get('check_date', '')); y = d[:10] if re.match(r'\d{4}-', d) else (d[6:10] + '-' + d[:2] + '-' + d[3:5] if re.match(r'\d\d/\d\d/\d{4}', d) else '')
                if y >= SINCE: t += float(p.get('amount') or 0); m += 1
            if m: res[g].setdefault('paid', []).append([tag, v, m, round(t)])
print('payment dates look like', [p.get('check_date') for p in soda('s4vu-giwb', select='check_date', limit=3, order='check_date DESC')])
# ---- registered lobbying: who the clients are and what they asked for. Lobbyists' own names are never requested
cat = jget('https://api.us.socrata.com/api/catalog/v1?' + urllib.parse.urlencode({'domains': 'data.cityofchicago.org', 'q': 'Lobbyist Data', 'limit': 60}))['results']
for r in cat: print('lobby set', r['resource']['id'], r['resource']['name'], r['resource']['columns_field_name'])
for r in cat:
    n, i, cols = r['resource']['name'], r['resource']['id'], r['resource']['columns_field_name']
    if 'Deprecated' in n or 'Historical' in n or 'client_name' not in cols: continue
    yr = next((c for c in ('year', 'period_start', 'created_date', 'period_end') if c in cols), None); ask = next((c for c in ('action_sought', 'action') if c in cols), None)
    N = [x.get('client_name') for x in soda(i, select='client_name', group='client_name', limit=50000)]; print(n, i, len(N), 'clients', yr, ask)
    for g, (s, ne) in look(N).items():
        for tag, L in (('same', s), ('near', ne)):
            for v in L:
                want = [c for c in (yr, ask, 'department') if c and c in cols]; A = soda(i, select=','.join(want), where=f'client_name={q(v)}', limit=5000); A = [a for a in A if not yr or str(a.get(yr, ''))[:4] >= '2023']
                if A: res[g].setdefault('lobby', []).append([tag, v, n, len(A), sorted({str(a.get(yr, ''))[:4] for a in A}) if yr else [], [x for x, _ in collections.Counter((str(a.get(ask, ''))[:160] if ask else '') + ' | ' + str(a.get('department', ''))[:50] for a in A).most_common(4)]])
# ---- zoning changes: the giver is named in the application's text (the texts stay in the Actions cache)
Z = json.load(__import__('gzip').open(os.path.join(ROOT, 'tools', 'raw', 'tracker', 'elms_zoning.json.gz'))); print('zoning file', type(Z).__name__, len(Z), str(Z[0] if isinstance(Z, list) else list(Z.items())[0])[:300])
T = glob.glob(os.path.join(ROOT, 'tools', 'raw', 'tracker', 'elms_text', '*.json')); print('zoning texts', len(T)); pat = {g: re.compile(r'\b' + r'[\s,.&]+(?:and[\s,.&]+)?'.join(map(re.escape, words(g))) + r'\b') for g in K if len(set(words(g)) - GEN) >= 1 and (len(words(g)) >= 2 or len(key(g)) >= 7)}
for p in T:
    d = json.load(open(p)); x = re.sub(r"['’]", '', json.dumps(d, ensure_ascii=False).lower().replace('\\n', ' '))
    for g, r in pat.items():
        m = r.search(x)
        if m: before = x[max(0, m.start() - 160):m.start()]; res[g].setdefault('zoning', []).append([os.path.basename(p)[:-5], 'applicant' if 'applicant' in before else 'owner' if 'owner' in before else 'attorney' if 'attorney' in before or 'law' in before else 'mentioned'])
json.dump(dict(date=time.strftime('%Y-%m-%d'), since=SINCE, m=res), open(OUT, 'w'), ensure_ascii=False, separators=(',', ':')); print('givers with something at City Hall', len(res), 'of', len(G))
for g, r in sorted(res.items()): print('HIT', g, '|', round(sum(next(o[2] for o in G if o[1] == g).values())), json.dumps(r, ensure_ascii=False)[:1500])
