"""Writes /mayor/index.html from tools/mayor/data.py (what they say), money.py (records, changes), and two files made daily on main: sites.json (campaign site changes, watch.py) and funds.json (campaign money, funds.py).
The promises' prices in money.py are not shown (owner, Dec. 25: "I don't think we have enough data for the budget piece").   python3 tools/mayor/page.py"""
import html, json, os, re, sys
H = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(H)); sys.path[:0] = [H, os.path.join(ROOT, 'tools', 'site')]
from nav import nav_for
from data import C, S, I, Q, CHECKED
import money as Z
P = lambda *a: os.path.join(ROOT, *a); e = html.escape
hd = open(P('press', 'index.html')).read(); header = re.sub(r'<nav class="sc-nav".*?</nav>', lambda m: nav_for('/mayor/'), re.search(r'<header class="sc-head">.*?</header>', hd, re.S).group(0), flags=re.S)
SHORT = dict(housing='Housing', taxes='Taxes', pensions='Pensions', police='Police', care='Mental health', cta='CTA', schools='Schools', immigration='Immigration', jobs='Jobs', water='Water and air')
ICON = dict(housing='build', taxes='b_property', pensions='p_pay', police='m_police', care='m_care', cta='train', schools='m_school', immigration='m_globe', jobs='b_biz', water='m_water')
ON = dict(shot='police', cops='police', head='taxes', rich='taxes', close='schools', city='immigration', flats='housing')      # which issue each yes-or-no question sits under
QI = dict(shot=('q_shot', 'Gunshot sensors'), cops=('q_cops', 'More police'), head=('q_head', 'Tax per worker'), rich=('b_savings', 'Tax on $1M+'), close=('m_school', 'School closures'), city=('m_globe', 'Welcoming City'), flats=('q_flats', 'More flats'))
Q.sort(key=lambda q: (-min(len(q[3]), len(q[4])), -len(q[3]) - len(q[4])))      # the ones they split on most come first
assert set(ON) == {q[0] for q in Q} and set(ICON) == {i[0] for i in I} == set(SHORT)
I.sort(key=lambda i: ['taxes', 'pensions', 'housing', 'police', 'care', 'cta', 'schools', 'jobs', 'immigration', 'water'].index(i[0]))
S.update(Z.SRC); N = {c[0]: c[1] for c in C}; last = lambda k: N[k].split()[-1]
assert set(N) == set(Z.DID)
glue = lambda txt, tail: (e(txt.rpartition(' ')[0]) + ' ' if ' ' in txt else '') + f'<span class="nb">{e(txt.rpartition(" ")[2])}{tail}</span>'      # the arrow never wraps alone
ARROW = '<svg viewBox="0 0 12 12" aria-hidden="true"><path d="M4 2.5h5.5V8M9.5 2.5l-7 7"/></svg>'
src = lambda k: f'<a class="sl" href="{e(S[k][1])}" target="_blank" rel="noopener" title="{e(S[k][0])}" aria-label="Source: {e(S[k][0])}">{ARROW}</a>'
lst = lambda a: a[0] if len(a) == 1 else ', '.join(a[:-1]) + (',' if len(a) > 2 else '') + ' and ' + a[-1]
# ---- who is paying for the campaigns (sums by type of giver, read daily by funds.py)
FN = next((p for p in (P('tools', 'raw', 'mayor', 'funds.json'), os.path.join(ROOT, '..', 'fch-main', 'tools', 'raw', 'mayor', 'funds.json')) if os.path.exists(p)), None); F = json.load(open(FN))
KIND = [('sm', 'Gifts of $150 or less'), ('pe', 'Bigger gifts from people'), ('un', 'Unions'), ('bz', 'Businesses and their groups'), ('ow', 'Own money, family and loans'), ('ot', 'Politicians, parties and other funds')]
def fund(k): c = F['c'][k]; return dict(sm=c['small'], pe=c['people'], un=c['union'], bz=c['biz'], ow=c['own'] + c['loan'], ot=c['other'] + c['moved'])
def usd(v): return f'${v / 1e6:.1f} million' if v >= 999500 else f'${round(v, -3):,.0f}' if v >= 10000 else f'${v:,.0f}'
def frow(k):
    f = fund(k); t = sum(f.values()); assert t > 0, k
    seg = ''.join(f'<i class="{a}" style="flex-grow:{f[a] / t:.4f}"></i>' for a, _ in KIND if f[a] / t >= .004)
    return f'<details class="fr"><summary><b translate="no">{e(N[k])}</b><em>{usd(t)}</em><span class="fb">{seg}</span></summary><ul class="fl">{"".join(f"""<li><i class="{a}"></i><span>{w}</span><b>{usd(f[a])}</b></li>""" for a, w in KIND if f[a] >= 1)}</ul></details>'
sm = sum(fund(k)['sm'] for k in N) / sum(sum(fund(k).values()) for k in N); mv = {k: F['c'][k]['moved'] for k in N if F['c'][k]['moved'] > 50000}; assert set(mv) <= {'quigley'}, mv
mo_ = 'Jan. Feb. March April May June July Aug. Sept. Oct. Nov. Dec.'.split(); dd = lambda d: f"{mo_[int(d[5:7]) - 1]} {int(d[8:])}, {d[:4]}"
FUND = f"""<section class="mc" id="money"><div class="sh"><img src="/shape/art/icons/m_fund.webp" alt="" width="64" height="64"><div><h2>{"Gifts of $150 or less are under 1% of the money" if sm < .0095 else f"Gifts of $150 or less are {100 * sm:.0f}% of the money"}</h2></div></div><p class="ld">Who has paid for each campaign since April 2023. Tap a name for the amounts.</p>
<div class="key">{"".join(f'<span><i class="{a}"></i>{w}</span>' for a, w in KIND)}</div>
<div class="frs">{"".join(map(frow, N))}</div>
<p class="nt">Reports through {dd(F["last"])}. Small gifts made since Oct. 1 won’t show until the next reports, due Jan. 15.{f" Mike Quigley’s includes {usd(mv['quigley'])} moved from his fund for Congress." if mv else ""} Sources: <a href="https://www.publicgoodpolicy.org/who-is-funding-the-27-mayoral-race" target="_blank" rel="noopener">Institute for the Public Good</a>, <a href="https://illinoissunshine.org/mayoral-races/" target="_blank" rel="noopener">Illinois Sunshine</a>.</p></section>"""
SPLIT = """<section class="mc" id="split"><div class="sh"><img src="/shape/art/icons/m_split.webp" alt="" width="64" height="64"><div><h2>Where they split</h2></div></div>
<div class="qs" id="qs" role="group" aria-label="Pick a question"></div>
<div class="qb" id="stage"><h3 id="qt" aria-live="polite"></h3><p id="qd"></p><div class="yn2"><div class="ys"><h4>Yes <span id="cy"></span></h4><div class="tgs" id="sy"></div></div><div class="ns"><h4>No <span id="cn"></span></h4><div class="tgs" id="sn"></div></div></div>
<p id="say" class="say" aria-live="polite"></p><div id="other" class="ob"><h4>Something else</h4><div class="tgs" id="so"></div></div><div class="ob zz"><h4>We found no answer</h4><div class="tgs" id="sz"></div></div></div></section>"""
# ---- what changed on their websites (read daily by watch.py)
RAW = next((p for p in (P('tools', 'raw', 'mayor', 'sites.json'), os.path.join(ROOT, '..', 'fch-main', 'tools', 'raw', 'mayor', 'sites.json')) if os.path.exists(p)), None); W = json.load(open(RAW)) if RAW else None
mo = {'%02d' % (i + 1): m for i, m in enumerate('Jan. Feb. March April May June July Aug. Sept. Oct. Nov. Dec.'.split())}; day = lambda d: f"{mo[d[5:7]]} {int(d[8:])}"
if W:
    auto = [(l['d'], l['k'], f"Added about {round(l['add'], -1)} words to the campaign site" + (f", mostly on {lst([SHORT[i].lower().replace('cta', 'the CTA') for i in l['on']])}" if l.get('on') else '') + '.', None, l.get('page', '')) for l in W['log'] if l['add'] >= 60 and l['k'] in N]
else: auto = []
ch = sorted([(d, k, t_, s, '') for d, k, t_, s in Z.CH] + auto, key=lambda x: x[0], reverse=True)[:8]; URL = {c[0]: c[3] for c in C}
CHG = f"""<section class="mc" id="changes"><h2>What changed</h2><ul class="ch">{''.join(f'<li><b>{day(d)}</b><span><b translate="no">{e(N[k])}</b> {glue(t_, src(s)) if s else e(t_) + ' ' + f"""<a class="sl" href="{e(URL[k].rstrip("/") + pg)}" target="_blank" rel="noopener">Campaign site</a>"""}</span></li>' for d, k, t_, s, pg in ch)}</ul></section>"""
D = json.dumps(dict(c=[[k, n, j, u] for k, n, j, u in C], s=S, i=[[k, n, w, d, SHORT[k], ICON[k]] for k, n, w, d in I], q=[[ON[q[0]], *q[1:], *QI[q[0]]] for q in Q], d={k: [list(x) for x in v] for k, v in Z.DID.items()}), ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
T = 'Who’s running for mayor?'; DESC = 'Fourteen people are running for mayor of Chicago. See where they split, what they’ve done, who pays for their campaigns, and any two side by side.'
open(P('mayor', 'index.html'), 'w').write(f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<link rel="icon" href="/shape/icon.svg" type="image/svg+xml"><link rel="icon" href="/favicon.ico" sizes="32x32"><link rel="apple-touch-icon" href="/shape/icon-180.png"><link rel="manifest" href="/site.webmanifest"><script src="/shape/guard.js"></script><meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{T} · Shape Chicago</title>
<meta name="description" content="{DESC}"><meta property="og:title" content="{T}"><meta property="og:description" content="{DESC}"><meta name="twitter:card" content="summary_large_image">
<link rel="canonical" href="https://shapechicago.city/mayor/">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Instrument+Sans:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/shape/shape.css"><link rel="stylesheet" href="/mayor/mayor.css">
<script src="/shape/shape.js" defer></script>
</head>
<body class="my">
{header}
<main class="sc-main">
<div class="sc-pghead"><div><p class="sc-trail"><a href="/">Home</a> › Race for mayor</p><h1>{T}</h1><p class="sc-lede">Fourteen people, one election on Feb. 23.</p></div><img class="sc-pgart" src="/shape/art/mayor.webp" width="1207" height="731" alt="A ballot box between two voting booths"></div>

{SPLIT}

<section class="mc" id="mm"><h2>Compare them on what matters to you</h2><div class="sc-seg" role="group" aria-label="Show" id="by"><button type="button" data-v="i" aria-pressed="true">By issue</button><button type="button" data-v="c" aria-pressed="false">By person</button><button type="button" data-v="h" aria-pressed="false">Head to head</button></div><div class="g"><nav class="rail" id="rail" aria-label="Pick one"></nav><div class="pane" id="pane" aria-live="polite"></div></div></section>

{FUND}

{CHG}

<ul class="when"><li><img src="/shape/art/icons/m_vs.webp" alt="" width="64" height="64"><div><b>Jan. 25</b><span>All the candidates are invited to <a href="https://news.wttw.com/2026/12/17/wttw-news-host-chicago-mayoral-forum-featuring-all-candidates" target="_blank" rel="noopener">WTTW’s forum</a>, 8&nbsp;p.m. on Channel&nbsp;11.</span></div></li><li><img src="/shape/art/icons/m_vote.webp" alt="" width="64" height="64"><div><b>Feb. 23</b><span>Election day. <a href="/progress/decisions/city-election-2027/">How to register and vote</a>, and what else is on the ballot.</span></div></li></ul>

<section class="mf"><details><summary>How we did this</summary><ul class="how"><li>Each line is our short version of something they said or did. The arrow opens the original. Last read {CHECKED}.</li><li>Everyone is in ballot order, with at most three lines an issue. “Nothing found” doesn’t mean they have no opinion.</li><li>Questions with the most people on both sides come first. “Something else” is an answer that isn’t a clear yes or no.</li><li>Campaign money comes from reports filed with the state, sorted by type of giver by the Institute for the Public Good. It starts the day after the 2023 election for mayor, so it includes money raised for other offices. Loans may be from the candidate, family or others. Totals can differ a little from the state’s because of timing.</li><li>We don’t check whether a promise would work. We don’t endorse or score anyone, and no campaign has paid for or reviewed this page.</li><li>The names come from the <a href="https://cboeprod.blob.core.usgovcloudapi.net/prod/2026-12/Candidate%20List_20261222-1.pdf" target="_blank" rel="noopener">Board of Elections’ list of Dec. 22</a>. Challenges could still take names off.</li><li>Joe Holberg’s answer on the employer tax comes from <a href="https://playpotus.com/il/chicago/joe-holberg" target="_blank" rel="noopener">a candidate guide</a> that quotes The Real Deal. We couldn’t open the original.</li></ul></details>
<p class="fix">Something wrong or missing? Write to <a href="mailto:hello@shapechicago.city?subject=Race%20for%20mayor">hello@shapechicago.city</a> with a link.</p></section>
</main>
<footer class="sc-foot" data-sc-foot>Not affiliated with the City of Chicago.</footer>
<script id="md" type="application/json">{D}</script>
<script src="/mayor/mayor.js"></script>
</body>
</html>
''')
print(sum(len(l) for *_, d in I for l in d.values()), 'statements', 'sites', W and W['date'], 'money', F['date'], f'small gifts {100 * sm:.2f}%')
