"""Writes /mayor/index.html from tools/mayor/data.py (what they say), money.py (records, changes), and two files made daily on main: sites.json (campaign site changes, watch.py) and funds.json (campaign money, funds.py).
The promises' prices in money.py are not shown (owner, Dec. 25: "I don't think we have enough data for the budget piece").   python3 tools/mayor/page.py"""
import html, json, os, re, sys
H = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(H)); sys.path[:0] = [H, os.path.join(ROOT, 'tools', 'site')]
from nav import nav_for
from data import C, S, I, CHECKED
import money as Z, hall, groups as R
P = lambda *a: os.path.join(ROOT, *a); e = html.escape
hd = open(P('press', 'index.html')).read(); header = re.sub(r'<nav class="sc-nav".*?</nav>', lambda m: nav_for('/mayor/'), re.search(r'<header class="sc-head">.*?</header>', hd, re.S).group(0), flags=re.S)
SHORT = dict(housing='Housing', taxes='Taxes', pensions='Pensions', police='Police', care='Mental health', cta='CTA', schools='Schools', immigration='Immigration', jobs='Jobs', water='Water and air')
ICON = dict(housing='build', taxes='b_property', pensions='p_pay', police='m_police', care='m_care', cta='train', schools='m_school', immigration='m_globe', jobs='b_biz', water='m_water')
assert set(ICON) == {i[0] for i in I} == set(SHORT)
I.sort(key=lambda i: ['taxes', 'pensions', 'housing', 'police', 'care', 'cta', 'schools', 'jobs', 'immigration', 'water'].index(i[0]))
S.update(Z.SRC); N = {c[0]: c[1] for c in C}; last = lambda k: N[k].split()[-1]
assert set(N) == set(Z.DID)
IT = [[k, n, w, d, SHORT[k], ICON[k]] for k, n, w, d in I]
glue = lambda txt, tail: (e(txt.rpartition(' ')[0]) + ' ' if ' ' in txt else '') + f'<span class="nb">{e(txt.rpartition(" ")[2])}{tail}</span>'      # the arrow never wraps alone
ARROW = '<svg viewBox="0 0 12 12" aria-hidden="true"><path d="M4 2.5h5.5V8M9.5 2.5l-7 7"/></svg>'
src = lambda k: f'<a class="sl" href="{e(S[k][1])}" target="_blank" rel="noopener" title="{e(S[k][0])}" aria-label="Source: {e(S[k][0])}">{ARROW}</a>'
lst = lambda a: a[0] if len(a) == 1 else ', '.join(a[:-1]) + (',' if len(a) > 2 else '') + ' and ' + a[-1]
# ---- who is paying for the campaigns (sums by type of giver, read daily by funds.py)
FN = next((p for p in (P('tools', 'raw', 'mayor', 'funds.json'), os.path.join(ROOT, '..', 'fch-main', 'tools', 'raw', 'mayor', 'funds.json')) if os.path.exists(p)), None); F = json.load(open(FN))
def fund(k): c = F['c'][k]; return [c['small'], c['people'], c['union'], c['biz'], c['own'] + c['loan'], c['other'] + c['moved']]      # small gifts, bigger gifts, unions, businesses, own money and loans, politicians and other funds
assert all(sum(fund(k)) > 0 for k in N) and {k for k in N if F['c'][k]['moved'] > 50000} <= {'quigley'}
HALL = json.load(open(os.path.join(os.path.dirname(FN), 'cityhall.json'))); HF = hall.facts(HALL, {o[1] for o in F['orgs']})
mo_ = 'Jan. Feb. March April May June July Aug. Sept. Oct. Nov. Dec.'.split(); dd = lambda d: f"{mo_[int(d[5:7]) - 1]} {int(d[8:])}, {d[:4]}"
FUND = f"""<section class="mc" id="gave"><div class="fk" id="fk" role="group" aria-label="Kind of money"></div>
<p class="fs" id="fs" aria-live="polite"></p>
<div class="sc-seg" id="fm" role="group" aria-label="Show as"><button type="button" data-v="w" aria-pressed="true">Who gave</button><button type="button" data-v="d" aria-pressed="false">By candidate</button><button type="button" data-v="s" aria-pressed="false">Their share</button></div>
<div class="fk ff" id="ff" role="group" aria-label="Which givers" hidden></div><div class="frs" id="frs"></div><div class="frs" id="fw" hidden></div><p class="none" id="fz"></p>
<p class="nt">State reports from April 2023 to {dd(F["last"])}. <a href="https://www.publicgoodpolicy.org/who-is-funding-the-27-mayoral-race" target="_blank" rel="noopener">Institute for the Public Good</a>, <a href="https://illinoissunshine.org/mayoral-races/" target="_blank" rel="noopener">Illinois Sunshine</a>.</p></section>"""
# ---- the questions: every line in data.py sits in a group or under "other ideas"
JOB = dict(kelly='Lobbyist and business owner', giannoulias='Illinois secretary of state', brewer='Attorney, former housing authority chair', wilson='Medical supply company founder', quigley='Member of Congress', johnson='Mayor since 2023', mendoza='Illinois comptroller', nee='Cardiologist', quinlan='Attorney', pappas='Cook County treasurer', holberg='Financial advice company founder', ma='Real estate developer', carter='Small business owner', cardenas='County Board of Review commissioner')
assert set(JOB) == set(N); ORD = [c[0] for c in C]; BY = {i[0]: i[3] for i in I}; WORD = 'No One Two Three Four Five Six Seven Eight Nine Ten Eleven Twelve Thirteen Fourteen'.split()
def look(r, i):      # a reference in groups.py -> who, words, source
    a = r.split(':'); k = a[0]
    if a[1] == 'x': return (k, *R.X[i][k])
    return (k, *BY[a[1] if len(a) == 3 else i][k][int(a[-1])])
ph = all(os.path.exists(P('mayor', 'photos', k + '.webp')) for k in N); pic = lambda k, z: f'<img class="pf" src="/mayor/photos/{k}.webp" alt="" width="{z}" height="{z}" loading="lazy">' if ph else ''
ln = lambda k: f'<span class="nb">{e(last(k))}</span>' if '-' in last(k) else e(last(k))
CHEV = '<svg viewBox="0 0 16 16" aria-hidden="true"><path d="m4 6 4 4 4-4"/></svg>'
def words(rows):      # who said what: a name that opens their page, then each thing they said in this group
    by = {}; [by.setdefault(k, []).append(glue(t, src(s))) for k, t, s in rows]
    return '<ul class="wd">' + ''.join(f'<li><a href="#{k}" translate="no">{pic(k, 26)}{ln(k)}</a><div>{"".join(f"<p>{x}</p>" for x in L)}</div></li>' for k, L in by.items()) + '</ul>'
SAY = {}; names = lambda a: a[0] if len(a) == 1 else ', '.join(a[:-1]) + ' and ' + a[-1]
def panel(i, first, hint):
    say, gs = R.G[i]; W = {x[0]: x for x in I}[i][2]; used, rows, seen = set(), [], set()
    for label, refs in gs:
        rs = refs.split(); [look(r, i) for r in rs]; used |= {r for r in rs if r.count(':') == 1 and not r.endswith(':x')}; who = [k for k in ORD if any(r.split(':')[0] == k for r in rs)]; seen |= set(who)
        rows.append((len(who), f'<details class="gr"><summary><h3>{e(label)}</h3><b>{len(who)}{CHEV}</b><span class="gb"><i style="width:{100 * len(who) / len(C):.1f}%"></i></span><span class="wn" translate="no">{", ".join(ln(k) for k in who)}</span></summary>{words([look(r, i) for k in who for r in rs if r.split(":")[0] == k])}</details>'))
    n = [r[0] for r in rows]; assert n == sorted(n, reverse=True), (i, n)
    taken = {r for j in R.G for _, rs in R.G[j][1] for r in rs.split()}; every = {f'{k}:{x}' for k, L in BY[i].items() for x in range(len(L))} | {f'{k}:x' for k in R.X.get(i, {})}
    left = [r for k in ORD for r in sorted(every) if r.split(':')[0] == k and r not in used and r not in {x for _, rs in gs for x in rs.split()} and f'{k}:{i}:{r.split(":")[1]}' not in taken]
    none = [k for k in ORD if k not in BY[i]]; say = say.format(*[WORD[x] for x in n]); say = re.sub(r'([^.] )([A-Z][a-z]+)( would)', lambda m: m[1] + m[2].lower() + m[3], say)
    SAY[i] = say
    return f'<div class="ip" data-i="{i}"{"" if first else " hidden"}><p class="fd">{e(say)} <button type="button" class="ib" aria-expanded="false" aria-label="What the mayor controls">i</button></p><p class="wy" hidden>{e(W)}</p>' + ('<p class="ht">Tap a group to read what they said.</p>' if hint else '') + f'<div class="gs">{"".join(r[1] for r in rows)}</div>' + \
        (f'<details class="ot"><summary>{len(left)} other idea{"" if len(left) == 1 else "s"}</summary>{words([look(r, i) for r in left])}</details>' if left else '') + (f'<p class="none">We found nothing from {names([f"""<span translate="no">{e(last(k))}</span>""" for k in none])}.</p>' if none else '') + '</div>'
assert [i for q in R.QS for i in q[2]] and {i for q in R.QS for i in q[2]} == set(BY) == set(R.G)
icon = lambda f: f'<img src="/shape/art/icons/{f}.webp" alt="" width="64" height="64">'
def card(id, f, t, body, say, op=False):      # a question: closed it shows the short answer, open it shows everything
    return f'<details class="mc qc" id="{id}"{" open" if op else ""}><summary><span class="ic">{icon(f)}</span><span class="qt"><h2>{e(t)}</h2><span class="qa">{say}</span></span>{CHEV}</summary><div class="qb">{body}</div></details>\n'
QH = ''
for q, t, L in R.QS:
    body = ''.join(panel(i, n == 0, q == 'budget' and n == 0) for n, i in enumerate(L))
    seg = '<div class="sc-seg" role="group" aria-label="Topic">' + ''.join(f'<button type="button" data-i="{i}" data-f="{ICON[i]}" aria-pressed="{"true" if n == 0 else "false"}">{e(R.TAB[i])}</button>' for n, i in enumerate(L)) + '</div>' if len(L) > 1 else ''
    QH += card(q, ICON[L[0]], t, seg + body, e(SAY[L[0]]), q == 'budget')
WHO = '<ul class="who">' + ''.join(f'<li><a href="#{k}">{pic(k, 44)}<b translate="no">{e(N[k])}</b><span>{e(JOB[k])}</span></a></li>' for k in ORD) + '</ul>'
usd = lambda v: f'${v / 1e6:.1f}'.replace('.0', '') + ' million' if v >= 999500 else f'${round(v, -3) if v >= 1e4 else v:,.0f}'
TOT = sorted(((sum(fund(k)), k) for k in N), reverse=True); rest = sum(t for t, _ in TOT[1:]); nh = sum(o[1] in HF for o in F['orgs'])
MSAY = f"""<span translate="no">{e(N[TOT[0][1]])}</span> has raised {usd(TOT[0][0])}, {'more than the other 13 combined' if TOT[0][0] > rest else 'the most of the 14'}."""
FUND1 = card('money', 'm_fund', 'Who’s paying for the campaigns?', f"""<p class="fd">{MSAY}</p><ul class="mr">{''.join(f'<li><a href="#{k}-money"><b translate="no">{e(N[k])}</b><span class="gb"><i style="width:{max(.6, 100 * t / TOT[0][0]):.1f}%"></i></span><em>{usd(t)}</em></a></li>' for t, k in TOT)}</ul>
<p class="mo"><a class="sc-btn primary" href="/mayor/money/">See who gave</a><span>{len(F['orgs'])} unions, businesses and groups by name. {nh} also deal with City Hall.</span></p>""", MSAY)
# ---- what changed on their websites (read daily by watch.py)
RAW = next((p for p in (P('tools', 'raw', 'mayor', 'sites.json'), os.path.join(ROOT, '..', 'fch-main', 'tools', 'raw', 'mayor', 'sites.json')) if os.path.exists(p)), None); W = json.load(open(RAW)) if RAW else None
mo = {'%02d' % (i + 1): m for i, m in enumerate('Jan. Feb. March April May June July Aug. Sept. Oct. Nov. Dec.'.split())}; day = lambda d: f"{mo[d[5:7]]} {int(d[8:])}"
if W:
    auto = [(l['d'], l['k'], f"Added about {round(l['add'], -1)} words to the campaign site" + (f", mostly on {lst([SHORT[i].lower().replace('cta', 'the CTA') for i in l['on']])}" if l.get('on') else '') + '.', None, l.get('page', '')) for l in W['log'] if l['add'] >= 60 and l['k'] in N]
else: auto = []
URL = {c[0]: c[3] for c in C}; CHP = {}      # who: [day, what changed, link, its label], newest first; shown on that person's page
for d, k, t_, s, pg in sorted([(d, k, t_, s, '') for d, k, t_, s in Z.CH] + auto, key=lambda x: x[0], reverse=True): CHP.setdefault(k, []).append([day(d), t_, S[s][1] if s else URL[k].rstrip('/') + pg, S[s][0] if s else 'Campaign site'])
MD = dict(ph=ph, f={k: fund(k) for k in N}, g=[[dict(un=3, bz=4, ot=6)[o[0]], o[1], o[2]] for o in F['orgs']], w=F['work'], p=F['place'], o=F['own'], u=F['unnamed'], n=F['count'], c=[[k, n, j, u] for k, n, j, u in C])
js = lambda o: json.dumps(o, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
D = js(dict(MD, s=S, i=IT, x=R.X, ch=CHP, d={k: [list(x) for x in v] for k, v in Z.DID.items()}))
T = 'Who’s running for mayor?'; DESC = 'Fourteen people are running for mayor of Chicago. See what each would do about the budget, crime, housing, schools and more, what they’ve done, and who pays for their campaigns.'
HEAD = lambda T, DESC, at: f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<link rel="icon" href="/shape/icon.svg" type="image/svg+xml"><link rel="icon" href="/favicon.ico" sizes="32x32"><link rel="apple-touch-icon" href="/shape/icon-180.png"><link rel="manifest" href="/site.webmanifest"><script src="/shape/guard.js"></script><meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{T} · Shape Chicago</title>
<meta name="description" content="{DESC}"><meta property="og:title" content="{T}"><meta property="og:description" content="{DESC}"><meta name="twitter:card" content="summary_large_image">
<link rel="canonical" href="https://shapechicago.city{at}">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Instrument+Sans:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/shape/shape.css"><link rel="stylesheet" href="/mayor/mayor.css">
<script src="/shape/shape.js" defer></script>
</head>
<body class="my">
{header}
<main class="sc-main">
'''
open(P('mayor', 'index.html'), 'w').write(HEAD(T, DESC, '/mayor/') + f'''<div id="all">
<div class="sc-pghead"><div><p class="sc-trail"><a href="/">Home</a> › Race for mayor</p><h1>{T}</h1><p class="sc-lede">Fourteen people, one election on Feb. 23.</p></div><img class="sc-pgart" src="/shape/art/mayor.webp" width="1207" height="731" alt="A ballot box between two voting booths"></div>
{WHO}
{QH}{FUND1}
<ul class="when"><li><img src="/shape/art/icons/m_vs.webp" alt="" width="64" height="64"><div><b>Jan. 25</b><span>All the candidates are invited to <a href="https://news.wttw.com/2026/12/17/wttw-news-host-chicago-mayoral-forum-featuring-all-candidates" target="_blank" rel="noopener">WTTW’s forum</a>, 8&nbsp;p.m. on Channel&nbsp;11.</span></div></li><li><img src="/shape/art/icons/m_vote.webp" alt="" width="64" height="64"><div><b>Feb. 23</b><span>Election day. <a href="/progress/decisions/city-election-2027/">How to register and vote</a>, and what else is on the ballot.</span></div></li></ul>
<section class="mf"><details><summary>How we did this</summary><ul class="how"><li>Each line is our short version of something they said or did. The arrow opens the original. Last read {CHECKED}.</li><li>Everyone is in ballot order, except in the money charts, where the largest amount comes first. There are at most three lines an issue. “Nothing found” doesn’t mean they have no opinion.</li><li>We sorted what they said into groups of similar ideas. A person can be in more than one. Groups with the most people come first. An idea only one person has is listed under “other ideas,” unless it’s the direct opposite of a group.</li><li>We don’t check whether a promise would work. We don’t endorse or score anyone, and no campaign has paid for or reviewed this page.</li><li>The names come from the <a href="https://cboeprod.blob.core.usgovcloudapi.net/prod/2026-12/Candidate%20List_20261222-1.pdf" target="_blank" rel="noopener">Board of Elections’ list of Dec. 22</a>. Challenges could still take names off.</li><li>Joe Holberg’s answer on the employer tax comes from <a href="https://playpotus.com/il/chicago/joe-holberg" target="_blank" rel="noopener">a candidate guide</a> that quotes The Real Deal. We couldn’t open the original.</li></ul></details>
<p class="fix">Something wrong or missing? Write to <a href="mailto:hello@shapechicago.city?subject=Race%20for%20mayor">hello@shapechicago.city</a> with a link.</p></section>
</div>
<div id="one" hidden></div>
</main>
<footer class="sc-foot" data-sc-foot>Not affiliated with the City of Chicago.</footer>
<script id="md" type="application/json">{D}</script>
<script src="/mayor/mayor.js"></script>
</body>
</html>
''')
os.makedirs(P('mayor', 'money'), exist_ok=True); T2 = 'Who’s paying for the campaigns?'; DESC2 = 'Every union, business and political group that gave to Chicago’s candidates for mayor, by name and amount.'
open(P('mayor', 'money', 'index.html'), 'w').write(HEAD(T2, DESC2, '/mayor/money/') + f'''<div class="sc-pghead"><div><p class="sc-trail"><a href="/">Home</a> › <a href="/mayor/">Race for mayor</a> › Money</p><h1>{T2}</h1><p class="sc-lede">Unions, businesses and groups by name.</p></div><img class="sc-pgart" src="/shape/art/mayor.webp" width="1207" height="731" alt="A ballot box between two voting booths"></div>
{FUND}
<section class="mf"><details><summary>How we did this</summary><ul class="how"><li>Campaign money comes from reports filed with the state, sorted by type of giver by the Institute for the Public Good. It starts the day after the 2023 election for mayor, so it includes money raised for other offices. Unions, businesses and political groups are named as they were reported. People aren’t, and neither is a business that carries a person’s or family’s name. Loans may be from the candidate, family or others. Totals can differ a little from the state’s because of timing.</li><li>“Deals with City Hall” means one of three things: a labor contract covering <a href="{hall.CBA}" target="_blank" rel="noopener">city workers</a>, at least $20,000 <a href="{hall.PAY}" target="_blank" rel="noopener">paid</a> under a city contract since April 2023, or a <a href="{hall.LOB}" target="_blank" rel="noopener">registered lobbyist</a> since 2023. We matched names by hand. Law firms the city has paid are left out, because a settlement goes to the client’s lawyer first. Projects are often filed under a company made for that one building, so some ties won’t show.</li></ul></details>
<p class="fix">Something wrong or missing? Write to <a href="mailto:hello@shapechicago.city?subject=Race%20for%20mayor">hello@shapechicago.city</a> with a link.</p></section>
</main>
<footer class="sc-foot" data-sc-foot>Not affiliated with the City of Chicago.</footer>
<script id="md" type="application/json">{js(dict(MD, h=HF, ce=hall.END))}</script>
<script src="/mayor/mayor.js"></script>
</body>
</html>
''')
print(sum(len(l) for *_, d in I for l in d.values()), 'statements', 'sites', W and W['date'], 'money', F['date'])
