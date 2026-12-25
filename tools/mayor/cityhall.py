"""Which of the named givers (unions, businesses, political groups in funds.json) also have business at City Hall: city contracts and payments, and registered lobbying.
Only the givers already named on the page are looked up; no other vendor, client or applicant is stored or printed, and people's names never are. Writes tools/raw/mayor/cityhall.json.
A match means the name is the same once LLC, Inc. and punctuation are gone, or is in ALSO (checked by hand). What the page says about each one is written by hand in tools/mayor/hall.py.
Zoning applications were tried too (2,531 texts, Dec. 25, 2026): no named giver was a clear applicant, so they're left out.
   python3 tools/mayor/cityhall.py   (needs the city data portal, so it runs in Actions)"""
import collections, json, os, re, time, urllib.parse, urllib.request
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
key = lambda n: ' '.join(words(n))
F = json.load(open(os.path.join(ROOT, 'tools', 'raw', 'mayor', 'funds.json'))); G = [o for o in F['orgs'] if sum(o[2].values()) >= 2500]; K = {o[1]: key(o[1]) for o in G}
# checked by hand on Dec. 25, 2026: a different spelling, but the same organization. Everything else needs the same name
ALSO = {'Operating Engineers Local 150': ['LOCAL #150 OPERATING ENGINEERS'], 'Illinois Road Builders PAC': ['ILLINOIS ROAD & TRANSPORTATION BUILDERS ASSOCIATION'], 'Illinois Pipe Trades PAC': ['ILLINOIS PIPE TRADES ASSOCATION'],
        'SEIU Illinois Council PAC Fund': ['SEIU ILLINOIS STATE COUNCIL'], 'Illinois Bankers PAC': ['ILLINOIS BANKERS ASSOCIATION'], 'Building Owners & Managers Association of Chicago PAC': ['BUILDING OWNERS AND MANAGERS ASSOCIATION OF CHICAGO (BOMA/CHICAGO)'],
        'Illinois Hospital Association PAC': ['ILLINOIS HEALTH & HOSPITAL ASSOCIATION', 'ILLINOIS HEALTH AND HOSPITAL ASSOCIATION'], 'Chicago Stagehands Local 2 PAC': ['STAGEHANDS LOCAL 2 CHICAGO'], 'Division Street Merchants Association': ['DIVISION STREET MERCHANTS ASSOCIATION, NFP'],
        "Cozen O'Connor": ['COZEN OCONNOR, A PROFESSIONAL CORPORATION'], 'Illinois Realtors PAC': ['ILLINOIS REALTORS ASSOCIATION']}
def names_for(g, names): k = K[g]; return sorted({n for n in names if n and ((k and key(n) == k) or n in ALSO.get(g, []))})
res = collections.defaultdict(dict); q = lambda n: "'" + n.replace("'", "''") + "'"
# ---- what the city has paid them since the last election, by department, and their contracts
PV = [r.get('vendor_name') for r in soda('s4vu-giwb', select='vendor_name', group='vendor_name', limit=400000)]; print('paid vendors', len(PV))
def day(d): return d[:10] if re.match(r'\d{4}-', d) else d[6:10] + '-' + d[:2] + '-' + d[3:5] if re.match(r'\d\d/\d\d/\d{4}', d) else ''
for g in K:
    L = names_for(g, PV); P = [p for v in L for p in soda('s4vu-giwb', select='check_date,amount,department_name,contract_number', where=f'vendor_name={q(v)}', limit=20000)]; P = [(day(str(p.get('check_date', ''))), float(p.get('amount') or 0), str(p.get('department_name', '')), str(p.get('contract_number', ''))) for p in P]; P = [p for p in P if p[0] >= SINCE]
    if not P: continue
    dep = collections.Counter(); con = collections.Counter()
    for d, a, n, c in P: dep[n] += a; con['no contract' if c.upper().startswith('DV') or not c else 'contract'] += a
    res[g]['paid'] = [round(sum(p[1] for p in P)), len(P), min(p[0] for p in P), max(p[0] for p in P), [[k, round(v)] for k, v in dep.most_common(4)], {k: round(v) for k, v in con.items()}, L]
CV = [r.get('vendor_name') for r in soda('rsxa-ify5', select='vendor_name', group='vendor_name', limit=100000)]
for g in K:
    C = [c for v in names_for(g, CV) for c in soda('rsxa-ify5', select='purchase_order_contract_number,purchase_order_description,award_amount,approval_date,department', where=f'vendor_name={q(v)}', limit=3000)]; C = [c for c in C if str(c.get('approval_date', ''))[:10] >= SINCE]
    if C: res[g]['contracts'] = [len({c.get('purchase_order_contract_number') for c in C}), [[x[0][:110], x[1]] for x in collections.Counter(str(c.get('purchase_order_description', '')) for c in C).most_common(5)]]
# ---- registered lobbying since 2023. Lobbyists' own names are never requested
for i, yr, ask in (('pahz-egmi', 'period_start', True), ('dw2f-w78u', 'period_start', False), ('2eqz-3nvz', 'year', False)):
    N = [x.get('client_name') for x in soda(i, select='client_name', group='client_name', limit=50000)]; print(i, len(N), 'clients')
    for g in K:
        A = [a for v in names_for(g, N) for a in soda(i, select=yr + (',action_sought,department' if ask else ''), where=f'client_name={q(v)}', limit=5000)]; A = [a for a in A if str(a.get(yr, ''))[:4] >= '2023']
        if not A: continue
        r = res[g].setdefault('lobby', [[], 0, []]); r[0] = sorted(set(r[0]) | {str(a.get(yr, ''))[:4] for a in A})
        if ask: r[1] = len(A); r[2] = [[a, d, n] for (a, d), n in collections.Counter((str(a.get('action_sought', ''))[:170], str(a.get('department', ''))[:50]) for a in A).most_common(14)]
json.dump(dict(date=time.strftime('%Y-%m-%d'), since=SINCE, m=res), open(OUT, 'w'), ensure_ascii=False, separators=(',', ':')); print('givers with something at City Hall', len(res), 'of', len(G))
