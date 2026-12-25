"""Writes /mayor/index.html from tools/mayor/data.py (what they say), money.py (prices, records, changes) and the daily site counts (sites.json, made on main by watch.py).   python3 tools/mayor/page.py"""
import html, json, os, re, sys
H = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(H)); sys.path[:0] = [H, os.path.join(ROOT, 'tools', 'site')]
from nav import nav_for
from data import C, S, I, Q, CHECKED
import money as Z
P = lambda *a: os.path.join(ROOT, *a); e = html.escape
hd = open(P('press', 'index.html')).read(); header = re.sub(r'<nav class="sc-nav".*?</nav>', lambda m: nav_for('/mayor/'), re.search(r'<header class="sc-head">.*?</header>', hd, re.S).group(0), flags=re.S)
SHORT = dict(housing='Housing', taxes='Taxes', pensions='Pensions', police='Police', care='Mental health', cta='CTA', schools='Schools', immigration='Immigration', jobs='Jobs', water='Water and air')
ICON = dict(housing='z_3flat', taxes='b_property', pensions='p_pay', police='m_police', care='m_care', cta='train', schools='m_school', immigration='m_globe', jobs='b_biz', water='m_water')
ON = dict(shot='police', cops='police', head='taxes', rich='taxes', close='schools', city='immigration', flats='housing')      # which issue each yes-or-no question sits under
assert set(ON) == {q[0] for q in Q} and set(ICON) == {i[0] for i in I} == set(SHORT)
I.sort(key=lambda i: ['taxes', 'pensions', 'housing', 'police', 'care', 'cta', 'schools', 'jobs', 'immigration', 'water'].index(i[0]))
S.update(Z.SRC); N = {c[0]: c[1] for c in C}; last = lambda k: N[k].split()[-1]
assert set(Z.M) == set(N) == set(Z.DID)
def amt(lo, hi, yr=''):      # $92–156 million
    lo, hi = int(lo + .5), int(hi + .5)
    f = lambda v: (f'{v / 1000:.1f}'.rstrip('0').rstrip('.') + ' billion') if v >= 1000 else f'{v:.0f} million'
    if round(lo) == round(hi): return '$' + f(hi) + yr
    if lo == 0: return 'up to $' + f(hi) + yr
    a, b = f(lo), f(hi); return (f'${a.split()[0]}–{b}' if a.split()[1] == b.split()[1] else f'${a} to ${b}') + yr
glue = lambda txt, tail: (e(txt.rpartition(' ')[0]) + ' ' if ' ' in txt else '') + f'<span class="nb">{e(txt.rpartition(" ")[2])}{tail}</span>'      # the arrow never wraps alone
ARROW = '<svg viewBox="0 0 12 12" aria-hidden="true"><path d="M4 2.5h5.5V8M9.5 2.5l-7 7"/></svg>'
src = lambda k: f'<a class="sl" href="{e(S[k][1])}" target="_blank" rel="noopener" title="{e(S[k][0])}" aria-label="Source: {e(S[k][0])}">{ARROW}</a>'
TAG = {(k, x[7]): amt(x[2], x[3], ' once' if x[0] == 'one' else ' a year') for k, L in Z.M.items() for x in L if x[0] != 'np' and x[0] != 'nt' and x[7]}
for i in I:
    for k, L in i[3].items(): i[3][k] = [[*l, TAG[k, f'{i[0]}:{n}']] if (k, f'{i[0]}:{n}') in TAG and '$' not in l[0] else list(l) for n, l in enumerate(L)]
short = lambda lo, hi: f'${lo / 1000:.1f}–{hi / 1000:.1f} billion' if hi >= 1000 and round(lo) != round(hi) else amt(lo, hi)
used = {(k, f'{i[0]}:{n}') for i in I for k, L in i[3].items() for n in range(len(L))}; assert set(TAG) <= used, set(TAG) - used
# ---- the budget
WHO = dict(me='Their number', city='City study or estimate', us='Our estimate'); TOP = 2100
def money(k):
    L = Z.M[k]; get = lambda kind: [x for x in L if x[0] == kind]; tot = lambda R: (sum(x[2] for x in R), sum(x[3] for x in R)); IN, ONE, OUT, NP, NT = (get(x) for x in ('in', 'one', 'out', 'np', 'nt'))
    def bar(R, cls, none, words):
        if not R: return f'<div class="ln no"><span>{none}</span></div>' if none else ''
        lo, hi = tot(R); own = sum(x[3] for x in R if x[4] == 'me'); c = cls + (' own' if own > hi / 2 else ''); w = lambda v: f'{100 * v / TOP:.2f}%'
        return f'<div class="ln"><i class="{c}" style="width:{w(max(hi, 6))}"><s style="width:{100 * (lo if lo else 0) / hi:.1f}%"></s></i><span><b>{short(lo, hi)}</b>{words}</span></div>'
    li = lambda x: f'<li><div><b>{e(x[1])}</b><em>{amt(x[2], x[3], " once" if x[0] == "one" else " a year")}</em></div><p>{glue(" ".join(filter(None, [x[5], "" if x[4] == "city" and re.search("city|Mayor", x[5]) else WHO[x[4]] + "."])), "".join(src(q) for q in x[6]))}</p></li>'
    part = lambda t, R: f'<h4>{t}</h4><ul class="ml">{"".join(map(li, R))}</ul>' if R else ''
    flat = Z.FLAT.get(k, []); body = part('Would save or raise', IN + ONE) + part('Would cost', OUT) + (f'<h4>Not enough detail to price</h4><p class="np">{e(". ".join(x[1] for x in NP))}.</p>' if NP else '') + (f'<h4>Doesn’t change the gap</h4><p class="np">{e(" ".join(flat))}</p>' if flat else '') + ''.join(f'<p class="np">{e(x[1])}</p>' for x in NT)
    return f'<details class="mr"><summary><b translate="no">{e(N[k])}</b><div class="bars">{bar(IN or ONE, "in", "" if OUT else (f"{len(NP)} promises, no amounts" if NP else "No plan for 2028 yet"), "" if IN else " once")}{bar(OUT, "out", "", "")}</div><small><svg viewBox="0 0 16 16" aria-hidden="true"><path d="m4 6 4 4 4-4"/></svg></small></summary><div class="mb">{body}</div></details>'
NUM = 'no one two three four five six seven eight nine ten eleven twelve thirteen fourteen'.split()
lst = lambda a: a[0] if len(a) == 1 else ', '.join(a[:-1]) + (',' if len(a) > 2 else '') + ' and ' + a[-1]
gapw = f'${round(Z.GAP)} million'
MONEY = f"""<section class="mc bud" id="budget"><h2>The next mayor starts {gapw} short</h2><p class="ld">That’s the city’s own forecast for {Z.GAP_YEAR}, the next mayor’s first budget. Tap a name for each promise and its price.</p>
<div class="key"><span><i class="in"></i>Savings or new money</span><span><i class="in own"></i>Their own number, not checked</span><span><i class="out"></i>New costs</span><span><i class="gp"></i>The gap</span></div>
<div class="mrs" style="--gap:{100 * Z.GAP / TOP:.2f}%">{''.join(money(k) for k in N)}</div>
<p class="nt">Few costs can mean few promises, or promises without details. <a href="/budget/">Try closing the gap yourself</a>.</p></section>"""
# ---- what changed on their websites (read daily by watch.py)
RAW = next((p for p in (P('tools', 'raw', 'mayor', 'sites.json'), os.path.join(ROOT, '..', 'fch-main', 'tools', 'raw', 'mayor', 'sites.json')) if os.path.exists(p)), None); W = json.load(open(RAW)) if RAW else None
mo = {'%02d' % (i + 1): m for i, m in enumerate('Jan. Feb. March April May June July Aug. Sept. Oct. Nov. Dec.'.split())}; day = lambda d: f"{mo[d[5:7]]} {int(d[8:])}"
if W:
    auto = [(l['d'], l['k'], f"Added about {round(l['add'], -1)} words to the campaign site" + (f", mostly on {lst([SHORT[i].lower().replace('cta', 'the CTA') for i in l['on']])}" if l.get('on') else '') + '.', None, l.get('page', '')) for l in W['log'] if l['add'] >= 60 and l['k'] in N]
else: auto = []
ch = sorted([(d, k, t_, s, '') for d, k, t_, s in Z.CH] + auto, key=lambda x: x[0], reverse=True)[:8]; URL = {c[0]: c[3] for c in C}
CHG = f"""<section class="mc" id="changes"><h2>What changed</h2><ul class="ch">{''.join(f'<li><b>{day(d)}</b><span><b translate="no">{e(N[k])}</b> {glue(t_, src(s)) if s else e(t_) + ' ' + f"""<a class="sl" href="{e(URL[k].rstrip("/") + pg)}" target="_blank" rel="noopener">Campaign site</a>"""}</span></li>' for d, k, t_, s, pg in ch)}</ul></section>"""
D = json.dumps(dict(c=[[k, n, j, u] for k, n, j, u in C], s=S, i=[[k, n, w, d, SHORT[k], ICON[k]] for k, n, w, d in I], q=[[ON[q[0]], *q[1:]] for q in Q], d={k: [list(x) for x in v] for k, v in Z.DID.items()}), ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
T = 'Who’s running for mayor?'; DESC = 'Fourteen people are running for mayor of Chicago. See what their promises would cost, what they’ve done and what they say on the issues you pick.'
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
<div class="sc-pghead"><div><p class="sc-trail"><a href="/">Home</a> › Race for mayor</p><h1>{T}</h1><p class="sc-lede">Fourteen people, one election on Feb. 23.</p></div><img class="sc-pgart" src="/shape/art/podiums.webp" width="1600" height="860" alt="Fourteen identical podiums on a stage"></div>

{MONEY}

<section class="mc" id="mm"><h2>Compare them on what matters to you</h2><div class="sc-seg" role="group" aria-label="Show" id="by"><button type="button" data-v="i" aria-pressed="true">By issue</button><button type="button" data-v="c" aria-pressed="false">By candidate</button></div><div class="g"><nav class="rail" id="rail" aria-label="Pick one"></nav><div class="pane" id="pane" aria-live="polite"></div></div></section>

{CHG}

<ul class="when"><li><b>Jan. 25</b><span>All the candidates are invited to <a href="https://news.wttw.com/2026/12/17/wttw-news-host-chicago-mayoral-forum-featuring-all-candidates" target="_blank" rel="noopener">WTTW’s forum</a>, 8 p.m. on Channel 11.</span></li><li><b>Feb. 23</b><span>Election day. <a href="/progress/decisions/city-election-2027/">How to register and vote</a>, and what else is on the ballot.</span></li></ul>

<section class="mf"><details><summary>How we did this</summary><ul class="how"><li>Each line is our short version of something they said or did. The arrow opens the original. Last read {CHECKED}.</li><li>Everyone is in ballot order, with at most three lines an issue. “Nothing found” doesn’t mean they have no opinion.</li><li>Prices are for one year, and the same promise gets the same price for everyone. We use city studies and the city budget first, then our own math: a new officer costs $92,000 a year and an average one $156,000, with 40% added to pay for benefits (our assumption). With no amount or number, we don’t guess.</li><li>The gap comes from the city’s 2027 forecast. A stronger economy would make it $576 million, and lasting fixes in the 2027 budget would shrink it.</li><li>We don’t check whether a promise would work. We don’t endorse or score anyone, and no campaign has paid for or reviewed this page.</li><li>The names come from the <a href="https://cboeprod.blob.core.usgovcloudapi.net/prod/2026-12/Candidate%20List_20261222-1.pdf" target="_blank" rel="noopener">Board of Elections’ list of Dec. 22</a>. Challenges could still take names off.</li><li>Joe Holberg’s answer on the employer tax comes from <a href="https://playpotus.com/il/chicago/joe-holberg" target="_blank" rel="noopener">a candidate guide</a> that quotes The Real Deal. We couldn’t open the original.</li></ul></details>
<p class="fix">Something wrong or missing? Write to <a href="mailto:hello@shapechicago.city?subject=Race%20for%20mayor">hello@shapechicago.city</a> with a link.</p></section>
</main>
<footer class="sc-foot" data-sc-foot>Not affiliated with the City of Chicago.</footer>
<script id="md" type="application/json">{D}</script>
<script src="/mayor/mayor.js"></script>
</body>
</html>
''')
print(sum(len(l) for *_, d in I for l in d.values()), 'statements', len(TAG), 'price tags', 'site counts from', W and W['date'])
