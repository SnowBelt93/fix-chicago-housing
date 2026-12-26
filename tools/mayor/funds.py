"""Who is paying for the campaigns for mayor of Chicago: totals by type of giver, for all 14 people on the ballot. Runs daily (.github/workflows/mayor-funds.yml).
Source: campaign reports filed with the Illinois State Board of Elections, sorted by type of giver by the Institute for the Public Good (publicgoodpolicy.org).
Counted from April 5, 2023, the day after the last election for mayor, the same for everyone. Left out: interest and refunds. Money moved in from a person's own older committees (a congressional fund, say) is kept apart as 'moved'.
Small gifts ($150 or less) are only reported as one sum per quarter, so they come from the quarterly reports.
Unions, businesses and political groups are named, as in the public filings. People never are: gifts from people are kept only as sums by line of work and by place, and a business that
carries a person's full name, a family or a trust is counted but not named (named_after_person). Checked against the totals on illinoissunshine.org/mayoral-races, which are saved beside them.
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
def refile(cat, donor):                                                             # two slips in the source's sorting: a real estate project filed as a union, union locals filed as businesses
    if cat == 'labor' and 'north union' in donor.lower(): return 'biz'
    if cat == 'biz' and re.search(r'\blocal (union )?(no\.? ?)?#?\d+', donor, re.I): return 'labor'
    return cat
t = get('https://publicgoodpolicy.github.io/mayoral-money/mayoral-money-data.js'); i = t.index('__MM_DATA__'); D, _ = json.JSONDecoder().raw_decode(t, t.index('{', i))
F = {f: n for n, f in enumerate(D['fields'])}; lab = D['cat_labels']; print('labels', lab, 'candidates', D['candidates'], 'rows', len(D['rows']), 'eras', list(D['eras'])[:3])
print('one committee, keys only', {k: (type(v).__name__, v if isinstance(v, (int, float)) else '') for k, v in next(iter(D['committees'].values())).items()})
name = {k: (v if isinstance(v, str) else v.get('name', '')) for k, v in D['candidates'].items()}
who = {k: next((m for m in KEYS if re.search(r'\b' + m + r'\b', n.lower().replace('-', ' ')) or m == k.lower()), None) for k, n in name.items()}; print('matched', who); assert len({v for v in who.values() if v}) == 14
S = collections.defaultdict(collections.Counter); N = collections.defaultdict(set); G = collections.defaultdict(collections.Counter); last = ''; cats = collections.Counter(); M = collections.Counter(); MC = collections.defaultdict(collections.Counter)
val = lambda r, f: r[F[f]]
for r in D['rows']:
    if str(val(r, 'date')) < SINCE: continue
    c = refile(str(val(r, 'cat')), str(val(r, 'donor'))); L = lab[c] if isinstance(lab, list) else lab[str(c)]; L = L if isinstance(L, str) else str(L); k = kind(L); w = who.get(str(val(r, 'cand'))); a = float(val(r, 'amt') or 0)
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
# ---- who the organizations are
FIRST = set("""aaron adam adrian agnes al alan albert alex alexander alexis alfred alice alicia allan allen allison alma alvin amanda amber amy ana andre andrea andrew andy angel angela anita ann anna anne annie anthony antonio april arlene arnold arthur ashley audrey barbara barry beatrice becky ben benjamin bernard bernice bertha beth betty beverly bill billy bob bobby bonnie brad bradley brandon brenda brent brett brian brittany bruce bryan calvin carl carla carlos carmen carol caroline carolyn carrie cassandra catherine cathy cecil chad charles charlene charlie charlotte cheryl chester chris christian christina christine christopher cindy claire clara clarence claude clayton clifford clifton clinton clyde connie constance corey cory craig cristina crystal curtis cynthia dale dan dana daniel danielle danny darlene darrell darren dave david dawn dean deanna deborah debbie debra delores denise dennis derek derrick diana diane dolores don donald donna dora doris dorothy doug douglas duane dustin dwayne dwight earl ed eddie edgar edith edna eduardo edward edwin eileen elaine eleanor elizabeth ella ellen elmer elsie emily emma eric erica erik erika erin ernest esther ethel eugene eva evelyn felicia felix fernando florence floyd frances francis francisco frank franklin fred frederick gabriel gail gary gene george gerald geraldine gilbert gina gladys glen glenn gloria gordon grace greg gregory guy gwendolyn harold harry harvey heather hector heidi helen henry herbert herman holly howard hugh ida irene isaac ivan jack jackie jacob jacqueline jaime james jamie jan jane janet janice jared jason jay jean jeanette jeff jeffery jeffrey jennifer jeremy jerome jerry jesse jessica jessie jesus jill jim jimmie jimmy jo joan joann joanne joe joel john johnnie johnny jon jonathan jordan jorge jose joseph josephine joshua joy joyce juan juanita judith judy julia julian julie june justin karen karl katherine kathleen kathryn kathy katie keith kelly ken kenneth kent kevin kim kimberly kirk kristen kristin kurt kyle larry latoya laura lauren laurie lawrence leah lee leo leon leonard leroy leslie lester lewis lillian linda lisa lloyd lois lonnie loretta lori lorraine louis louise lucille lucy luis lynn mabel manuel marc marcia marcus margaret maria marian marie marilyn mario marion marjorie mark marlene marsha marshall martha martin marvin mary mathew matt matthew maureen maurice max maxine megan melanie melinda melissa melvin michael micheal michele michelle miguel mike mildred milton minnie miriam misty mitchell monica morris myrtle nancy naomi natalie nathan nathaniel neil nelson nicholas nick nicole nina nora norma norman olga oliver oscar pamela patricia patrick patsy paul paula pauline pedro peggy penny perry pete peter phil philip phillip phyllis priscilla rachel ralph ramon ramona randall randy raul ray raymond rebecca regina renee ricardo richard rick ricky rita rob robert roberta roberto robin rodney roger roland ron ronald ronnie rosa rose rosemary ross roy ruben ruby russell ruth ryan sally sam samantha samuel sandra sara sarah scott sean sergio seth shannon sharon shawn sheila shelly sherri sherry shirley sidney sonia stacey stacy stanley stella stephanie stephen steve steven sue susan suzanne sylvia tamara tammy tanya tara ted teresa terrance terrence terri terry thelma theodore theresa thomas tiffany tim timothy tina todd tom tommy toni tony tracey tracy travis troy tyler tyrone valerie vanessa velma vera vernon veronica vicki vickie victor victoria vincent viola violet virginia vivian wade wallace walter wanda warren wayne wendy wesley willard william willie wilma yolanda yvonne zachary""".split())
FIRST |= {'francesca', 'spencer', 'mick', 'bert', 'remi', 'antonia', 'sofia', 'sophia', 'mia', 'nico', 'luca', 'gino', 'vito', 'sal', 'angelo', 'dino', 'demetrios', 'george', 'costas', 'kostas', 'raj', 'amir', 'omar', 'ali', 'mohammed', 'mohammad', 'ahmed', 'wei', 'jin'}
OKFIRST = {'grant', 'jordan'}                                                   # words that are also places
def named_after_person(n):
    w = re.findall(r"[a-z]+", n.lower().replace("'s", '')); t = set(w)
    if t & {'family', 'trust', 'estate', 'esq', 'dds', 'md', 'cpa', 'attorney', 'personal'} or re.search(r'law offices? of|\bm\.?d\.?\b|\bd\.?d\.?s\b|\brevocable\b', n.lower()): return True
    if re.match(r"^(the )?[A-Z]\.? [A-Z][a-z]+", n) or (w and w[0] in FIRST and w[0] not in OKFIRST and len(w) > 1 and "'s " not in n[:14].lower()): return True          # J. Smith..., Mary Jones Insurance
    f = [x for x in w if x in FIRST and x not in OKFIRST]; other = [x for x in w if x not in FIRST and x not in {'llc', 'inc', 'ltd', 'co', 'corp', 'pc', 'the', 'and', 'of', 'group', 'company', 'associates', 'llp', 'lp', 'p', 'c'} and len(x) > 1]
    return bool(f) and (len(other) <= 1 or len(f) > 1)
ALIAS = [(r'^i\.?p\.?a\.?c\.?e', 'Illinois Education Association (IPACE)'), (r'plumbers (local union|lu) 130', 'Chicago Journeymen Plumbers Local 130'), (r'ibew illinois', 'IBEW Illinois PAC'), (r'^car of illinois|automobile dealers association', 'Illinois Automobile Dealers Association'), (r'realtor pac', 'Illinois Realtors PAC'), (r'latino leadership council', 'Latino Leadership Council'), (r'^drive committee', 'Teamsters DRIVE Committee'), (r'^raja for|friends of raja', 'Raja for Illinois')]
TRADE = [(r'teamster', 'Teamsters'), (r's\.?e\.?i\.?u|service employees', 'SEIU'), (r'ibew', 'IBEW'), (r'iron ?workers', 'Ironworkers'), (r'sprinkler', 'Sprinkler Fitters'), (r'sheet ?metal', 'Sheet Metal Workers'), (r'operating eng|i\.?u\.?o\.?e', 'Operating Engineers'), (r'ufcw', 'UFCW'), (r'plumbers|pipefitters|steamfitters', 'Plumbers and Pipefitters')]
def local(n):
    m = re.search(r'(?:local|lu)(?: union)?(?: no\.?)?\s*#?\s*(\d+)|union local no\.? ?(\d+)|local no (\d+)', n, re.I); t = next((v for k, v in TRADE if re.search(k, n, re.I)), None)
    return f"{t} Local {next(x for x in m.groups() if x)}" if m and t else None
ALIAS += [(r"liuna chicago laborer'?s'? district council", "LIUNA Chicago Laborers' District Council PAC"), (r'^mid-?america carpenters regional council', 'Mid-America Carpenters Regional Council PAC'), (r'^chicago journeymen plumbers.*130', 'Plumbers and Pipefitters Local 130'), (r'^chicago(land)? operators joint labor', 'Chicagoland Operators Joint Labor-Management PAC'), (r'^(cfl & iuc|chicago federation of labor and industrial union) cook county', 'Chicago Federation of Labor, Cook County PAC'), (r'^(the )?vrdolyak law group', 'Vrdolyak Law Group'), (r'^keller postman', 'Keller Postman'), (r'^citadel', 'Citadel care centers'), (r'^the citadel of|^citadel care', 'Citadel care centers'), (r'^pavilion of', 'Pavilion care centers'), (r'^point of difference', 'Point of Difference'), (r'^hawk (chrysler|ford|joliet)', 'Hawk Auto Group'), (r'^gillespie', 'Gillespie Auto Group'), (r'^teamsters volunteers', 'Teamsters Volunteers in Politics'), (r'^npsg', 'NPSG'), (r'^elgin (toyota|chrysler|acceptance)', 'Elgin Toyota and Chrysler'), (r'^alecko', 'Alecko'), (r'promotional re(tai|al)', 'National Association of Promotional Retailers'), (r'^mcgrath .*properties', 'McGrath Properties')]
shop = lambda n: re.sub(r'\s*(#|No\.?)\s*\d+$', '', n)
clean = lambda n: local(n) or shop(next((v for k, v in ALIAS if re.search(k, n, re.I)), re.sub(r'\s+', ' ', re.sub(r',? (LLC|L\.L\.C\.?|Inc\.?|LTD\.?|Ltd\.?|LLP|P\.?C\.?|Corp\.?)$', '', n.strip(), flags=re.I)).strip(' ,')))
OK = dict(labor='un', biz='bz', cand='ot', party='ot', issue='ot'); nm = {}; ORG = collections.defaultdict(collections.Counter); WORK = collections.defaultdict(collections.Counter); GEO = collections.defaultdict(collections.Counter); OWN = collections.defaultdict(collections.Counter); CNT = collections.defaultdict(lambda: collections.defaultdict(set)); hid = collections.Counter(); HID = collections.Counter()
votes = collections.defaultdict(collections.Counter)
for r in D['rows']: votes[val(r, 'donor_id')][str(val(r, 'donor'))] += 1
for r in D['rows']:
    if str(val(r, 'date')) < SINCE: continue
    c, w, a = refile(str(val(r, 'cat')), str(val(r, 'donor'))), who.get(str(val(r, 'cand'))), float(val(r, 'amt') or 0); full = votes[val(r, 'donor_id')].most_common(1)[0][0]
    if c in OK:
        CNT[w][OK[c]].add(val(r, 'donor_id'))
        if c == 'biz' and (named_after_person(full) or named_after_person(str(val(r, 'donor')))): hid[val(r, 'donor_id')] += a; HID[w] += a; continue
        ORG[(OK[c], clean(full))][w] += a
    elif c == 'ind': WORK[w][str(val(r, 'industry'))] += a; GEO[w][str(val(r, 'geo'))] += a; CNT[w]['pe'].add(val(r, 'donor_id'))
    elif c == 'self': OWN[w]['self'] += a
    elif c == 'loan': n = str(val(r, 'donor')); OWN[w][clean(n) if str(val(r, 'sub')) == 'biz' and not named_after_person(n) else '?biz' if str(val(r, 'sub')) == 'biz' else '?'] += a
ZIP = collections.defaultdict(lambda: collections.defaultdict(lambda: [0, set()]))      # gifts from people by Chicago ZIP code; a ZIP code with fewer than FEW givers to a person is folded into 'few', so no sum points at anyone
FEW = 5
for r in D['rows']:
    if str(val(r, 'date')) < SINCE or str(val(r, 'cat')) != 'ind': continue
    w, z = who.get(str(val(r, 'cand'))), str(val(r, 'zip') or '')[:5]; a = float(val(r, 'amt') or 0)
    if str(val(r, 'geo')) != 'Chicago': continue
    for k in (w, 'all'): ZIP[k][z if re.match(r'60[67]\d\d$', z) else '?'][0] += a; ZIP[k][z if re.match(r'60[67]\d\d$', z) else '?'][1].add(val(r, 'donor_id'))
zips = {k: dict({z: [round(a), len(g)] for z, (a, g) in v.items() if z != '?' and len(g) >= FEW}, few=[round(sum(a for z, (a, g) in v.items() if z == '?' or len(g) < FEW)), sum(len(g) for z, (a, g) in v.items() if z == '?' or len(g) < FEW)]) for k, v in ZIP.items()}
print('ZIP codes', {k: (len(v) - 1, v['few']) for k, v in zips.items()}); print('ALLZIP', sorted(zips['all'].items(), key=lambda x: -x[1][0])[:15])
orgs = [[k, n, {w: round(v) for w, v in c.items()}] for (k, n), c in ORG.items() if sum(c.values()) >= 2500]; orgs.sort(key=lambda o: -sum(o[2].values()))
print('organizations named', len(orgs), {k: (sum(o[0] == k for o in orgs), round(sum(sum(o[2].values()) for o in orgs if o[0] == k))) for k in ('un', 'bz', 'ot')}, 'businesses counted but not named', len(hid), round(sum(hid.values())))
print('NAMED', [(o[0], o[1], sum(o[2].values())) for o in orgs if sum(o[2].values()) >= 6000])
h = get('https://illinoissunshine.org/mayoral-races/'); x = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', h[h.find('Funds Raised'):]))); SUN = {}
for m in KEYS:
    q = re.search(r'[A-Z][\w.]* ' + m.capitalize() + r'(?: \(i\))? \$([\d,]+\.\d\d)', x)
    if q: SUN[m] = round(float(q.group(1).replace(',', '')))
# ---- money out: what each campaign has spent since April 2023, what is left, what it owes (from the quarterly reports, so it stands still between them)
def cash(m):
    q = next((v for k, v in D.get('cash', {}).items() if who.get(k) == m or m in k.replace('-', '')), None)
    return q and dict(spent=round(q['spent_cycle']), left=round(q['cash']), owes=round(q['debts']), asof=q['asof'])
CASH = {m: cash(m) for m in KEYS}; print('CASH', CASH)
# money spent by outside groups for or against someone (independent expenditures), as listed on illinoissunshine.org/mayoral-races
OUTS = {}; pos = sorted((q.start(), m) for m in KEYS for q in [re.search(r'[A-Z][\w.]* ' + m.capitalize() + r'(?: \(i\))? \$[\d,]+\.\d\d', x)] if q)
for i, (at, m) in enumerate(pos):
    b = x[at:pos[i + 1][0] if i + 1 < len(pos) else at + 600]; f, g = re.search(r'Supporting:? \$([\d,.]+\d)', b), re.search(r'Opposing:? \$([\d,.]+\d)', b)
    if f or g: OUTS[m] = [round(float(q.group(1).replace(',', ''))) if q else 0 for q in (f, g)]
print('OUTSIDE', OUTS, '| sample', x[pos[0][0]:pos[0][0] + 400] if pos else '')
now = datetime.now(timezone(timedelta(hours=-6))).strftime('%Y-%m-%d')
R = dict(date=now, since=SINCE, last=last, c={m: dict(total=round(sum(S[m].values())), **{k: round(S[m][k]) for k in ('small', 'people', 'own', 'loan', 'union', 'biz', 'other')}, moved=round(M[m]), givers=len(N[m])) for m in KEYS}, check=SUN, cash=CASH, outside=OUTS, zips=zips, unnamed={m: round(HID[m]) for m in KEYS}, orgs=orgs, count={m: {k: len(v) for k, v in CNT[m].items()} for m in KEYS}, work={m: {k: round(v) for k, v in WORK[m].most_common()} for m in KEYS}, place={m: {k: round(v) for k, v in GEO[m].most_common()} for m in KEYS}, own={m: {k: round(v) for k, v in OWN[m].most_common()} for m in KEYS})
for m, v in R['c'].items(): print(m, v, 'state site:', SUN.get(m))
os.makedirs(os.path.dirname(OUT), exist_ok=True); json.dump(R, open(OUT, 'w'), separators=(',', ':'))
