"""Who is paying for the campaigns for mayor of Chicago: totals by type of giver, for all 14 people on the ballot. Runs daily (.github/workflows/mayor-funds.yml).
Source: campaign reports filed with the Illinois State Board of Elections, sorted by type of giver by the Institute for the Public Good (publicgoodpolicy.org).
Counted from April 5, 2023, the day after the last election for mayor, the same for everyone. Left out: interest and refunds. Money moved in from a person's own older committees (a congressional fund, say) is kept apart as 'moved'.
Small gifts ($150 or less) are only reported as one sum per quarter, so they come from the quarterly reports.
Only sums are kept. No giver's name is stored or printed. Checked against the totals on illinoissunshine.org/mayoral-races, which are saved beside them.
George Cardenas has two committees; the other site counts one, so his total here is higher.
Output: tools/raw/mayor/funds.json, in dollars."""
import collections, html, json, os, re, urllib.request
from datetime import datetime, timezone, timedelta
OUT = 'tools/raw/mayor/funds.json'; SINCE = '2023-04-05'; UA = 'Mozilla/5.0 (compatible; ShapeChicagoBot/1.0; +https://shapechicago.city/about/)'
get = lambda u: urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': UA}), timeout=60).read().decode('utf8', 'replace')
KEYS = dict(kelly='kelly', giannoulias='giannoulias', brewer='brewer', wilson='wilson', quigley='quigley', johnson='johnson', mendoza='mendoza', nee='nee', quinlan='quinlan', pappas='pappas', holberg='holberg', ma='ma', carter='carter', cardenas='cardenas')
def kind(label):
    t = label.lower()
    for k, w in (('small', 'unitemized'), ('own', 'family'), ('union', 'union'), ('biz', 'business'), ('skip', 'own committees'), ('skip', 'interest'), ('loan', 'loans'), ('people', 'individual')):
        if w in t and not (k == 'own' and 'non-family' in t): return k
    return 'other'                                                                   # other politicians, parties and issue groups
t = get('https://publicgoodpolicy.github.io/mayoral-money/mayoral-money-data.js'); i = t.index('__MM_DATA__'); D, _ = json.JSONDecoder().raw_decode(t, t.index('{', i))
F = {f: n for n, f in enumerate(D['fields'])}; lab = D['cat_labels']; print('labels', lab, 'candidates', D['candidates'], 'rows', len(D['rows']), 'eras', list(D['eras'])[:3])
print('one committee, keys only', {k: (type(v).__name__, v if isinstance(v, (int, float)) else '') for k, v in next(iter(D['committees'].values())).items()})
name = {k: (v if isinstance(v, str) else v.get('name', '')) for k, v in D['candidates'].items()}
who = {k: next((m for m in KEYS if re.search(r'\b' + m + r'\b', n.lower().replace('-', ' ')) or m == k.lower()), None) for k, n in name.items()}; print('matched', who); assert len({v for v in who.values() if v}) == 14
S = collections.defaultdict(collections.Counter); N = collections.defaultdict(set); G = collections.defaultdict(collections.Counter); last = ''; cats = collections.Counter(); M = collections.Counter(); MC = collections.defaultdict(collections.Counter)
val = lambda r, f: r[F[f]]
for r in D['rows']:
    if str(val(r, 'date')) < SINCE: continue
    c = val(r, 'cat'); L = lab[c] if isinstance(lab, list) else lab[str(c)]; L = L if isinstance(L, str) else str(L); k = kind(L); w = who.get(str(val(r, 'cand'))); a = float(val(r, 'amt') or 0)
    if not w: continue
    cats[L] += a
    if 'own committees' in L.lower(): M[w] += a; MC[w][str(val(r, 'comm'))] += a; continue
    if k == 'skip': continue
    S[w][k] += a; last = max(last, str(val(r, 'date')))
    if k == 'people': N[w].add(val(r, 'donor_id'))
print('types', {k: round(v) for k, v in cats.items()})
for c in D['committees'].values():                                                   # periods: [start, end, small gifts from people, other small sums x 2, kind of report]
    w = who.get(c['cand'])
    for p in c['periods']:
        if w and p[0] >= '2023-04-01': S[w]['small'] += float(p[2] or 0)
print('moved', {w: dict(v) for w, v in MC.items()})

# ---- one-off look at how organizations are recorded (organizations only, never people)
O = collections.defaultdict(collections.Counter); sub = collections.Counter(); ind = collections.Counter(); geo = collections.Counter(); occ = collections.Counter()
for r in D['rows']:
    if str(val(r, 'date')) < SINCE: continue
    c = str(val(r, 'cat')); a = float(val(r, 'amt') or 0); sub[(c, str(val(r, 'sub')))] += a
    if c == 'ind': ind[str(val(r, 'industry'))] += a; geo[str(val(r, 'geo'))] += a
    if c in ('labor', 'biz', 'cand', 'party', 'issue'): O[c][str(val(r, 'donor'))] += a
    if c == 'biz': occ[str(val(r, 'industry'))] += a
print('SUBS', {str(k): round(v) for k, v in sub.most_common(60)}); print('IND', {k: round(v) for k, v in ind.most_common(40)}); print('GEO', {k: round(v) for k, v in geo.most_common(12)}); print('BIZIND', {k: round(v) for k, v in occ.most_common(40)})
for c in O: print('ORG', c, len(O[c]), [(k, round(v)) for k, v in O[c].most_common(45)])
h = get('https://illinoissunshine.org/mayoral-races/'); x = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', h[h.find('Funds Raised'):]))); SUN = {}
for m in KEYS:
    q = re.search(r'[A-Z][\w.]* ' + m.capitalize() + r'(?: \(i\))? \$([\d,]+\.\d\d)', x)
    if q: SUN[m] = round(float(q.group(1).replace(',', '')))
now = datetime.now(timezone(timedelta(hours=-6))).strftime('%Y-%m-%d')
R = dict(date=now, since=SINCE, last=last, c={m: dict(total=round(sum(S[m].values())), **{k: round(S[m][k]) for k in ('small', 'people', 'own', 'loan', 'union', 'biz', 'other')}, moved=round(M[m]), givers=len(N[m])) for m in KEYS}, check=SUN)
for m, v in R['c'].items(): print(m, v, 'state site:', SUN.get(m))
os.makedirs(os.path.dirname(OUT), exist_ok=True); json.dump(R, open(OUT, 'w'), indent=1)
