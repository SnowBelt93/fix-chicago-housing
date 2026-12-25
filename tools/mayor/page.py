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
    f = lambda v: (f'{v / 1000:.1f}'.rstrip('0').rstrip('.') + ' billion') if v >= 1000 else f'{v:.0f} million'
    if round(lo) == round(hi): return '$' + f(hi) + yr
    if lo == 0: return 'up to $' + f(hi) + yr
    a, b = f(lo), f(hi); return (f'${a.split()[0]}–{b}' if a.split()[1] == b.split()[1] else f'${a} to ${b}') + yr
src = lambda k: f'<a class="sl" href="{e(S[k][1])}" target="_blank" rel="noopener">{e(S[k][0])}</a>'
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
    li = lambda x: f'<li><div><b>{e(x[1])}</b><em>{amt(x[2], x[3], " once" if x[0] == "one" else " a year")}</em></div><p>{(e(x[5]) + " ") if x[5] else ""}<span class="who">{WHO[x[4]]}.</span> {" ".join(src(q) for q in x[6])}</p></li>'
    part = lambda t, R: f'<h4>{t}</h4><ul class="ml">{"".join(map(li, R))}</ul>' if R else ''
    flat = Z.FLAT.get(k, []); body = part('Would save or raise', IN + ONE) + part('Would cost', OUT) + (f'<h4>Not enough detail to price</h4><p class="np">{e(". ".join(x[1] for x in NP))}.</p>' if NP else '') + (f'<h4>Doesn’t change the gap</h4><p class="np">{e(" ".join(flat))}</p>' if flat else '') + ''.join(f'<p class="np">{e(x[1])}</p>' for x in NT)
    more = f'{len(NP)} we can’t price' if NP else ''
    return f'<details class="mr"><summary><b translate="no">{e(N[k])}</b><div class="bars">{bar(IN or ONE, "in", "No savings amount given" if OUT else "No amounts we can price", "" if IN else " once")}{bar(OUT, "out", "", "")}</div><small>{more}<svg viewBox="0 0 16 16" aria-hidden="true"><path d="m4 6 4 4 4-4"/></svg></small></summary><div class="mb">{body}</div></details>'
gives = [k for k in N if any(x[0] == 'in' and x[4] == 'me' for x in Z.M[k])]; anyin = [k for k in N if any(x[0] == 'in' for x in Z.M[k])]; NUM = 'no one two three four five six seven eight nine ten eleven twelve thirteen fourteen'.split()
lst = lambda a: a[0] if len(a) == 1 else ', '.join(a[:-1]) + (',' if len(a) > 2 else '') + ' and ' + a[-1]
gapw = f'${round(Z.GAP)} million'
MONEY = f"""<section class="mc bud" id="budget"><h2>The next mayor starts {gapw} short</h2><p class="ld">That’s the hole the city expects in its {Z.GAP_YEAR} budget, the first one the next mayor writes. {NUM[len(gives)].capitalize()} of the fourteen say how much they’d save in a year: {lst([f'<span translate="no">{e(last(k))}</span>' for k in gives])}. Tap a name to see each promise and its price.</p>
<div class="key"><span><i class="in"></i>Savings or new money</span><span><i class="in own"></i>Mostly their own number, not checked</span><span><i class="out"></i>New costs</span><span><i class="gp"></i>The gap</span></div>
<div class="mrs" style="--gap:{100 * Z.GAP / TOP:.2f}%">{''.join(money(k) for k in N)}</div>
<p class="nt">A short list of costs can mean few promises, or promises without details. <a href="/budget/">Try closing the gap yourself</a>.</p></section>"""
# ---- what their websites talk about (counted daily by watch.py)
RAW = next((p for p in (P('tools', 'raw', 'mayor', 'sites.json'), os.path.join(ROOT, '..', 'fch-main', 'tools', 'raw', 'mayor', 'sites.json')) if os.path.exists(p)), None); W = json.load(open(RAW)) if RAW else None
SH, SITES = {}, ''
if W:
    for k in N:
        s = W['sites'].get(k); t = sum(s['by'].values()) if s else 0
        if t >= 80: SH[k] = {i: round(100 * v / t) for i, v in s['by'].items()}
    mo = {'%02d' % (i + 1): m for i, m in enumerate('Jan. Feb. March April May June July Aug. Sept. Oct. Nov. Dec.'.split())}; day = lambda d: f"{mo[d[5:7]]} {int(d[8:])}"
    step = lambda v: 0 if v < 3 else 1 if v < 8 else 2 if v < 15 else 3 if v < 25 else 4
    ik = [i[0] for i in I]; low = [k for k in SH if SH[k]['pensions'] < 5]; topi = {}; [topi.setdefault(max(SH[k], key=SH[k].get), []).append(k) for k in SH]
    head_ = ''.join(f'<th scope="col"><img src="/shape/art/icons/{ICON[i]}.webp" alt="" width="64" height="64"><span>{SHORT[i]}</span></th>' for i in ik)
    rows = ''.join(f'<tr><th scope="row" translate="no"><span class="fn">{e(N[k])}</span><span class="ln2">{e(last(k))}</span></th>' + (''.join(f'<td class="h{step(SH[k][i])}"><span>{SH[k][i]}<u>%</u></span></td>' for i in ik) if k in SH else f'<td colspan="{len(ik)}" class="nos">{"No campaign site found" if k not in W["sites"] else "Too few words to count"}</td>') + '</tr>' for k in N)
    big = sorted(topi.items(), key=lambda x: -len(x[1]))[0]
    SITES = f"""<section class="mc" id="sites"><h2>What their websites talk about</h2><p class="ld">The city owes its pension funds about $36 billion. On {NUM[len(low)]} of {NUM[len(SH)]} campaign sites, pensions get less than 5% of the words about issues. {SHORT[big[0]]} get the most words on {NUM[len(big[1])]}.</p><div class="hw"><table class="hm"><thead><tr><td></td>{head_}</tr></thead><tbody>{rows}</tbody></table></div><details class="hy"><summary>How we counted</summary><p>Each day we read every campaign site the same way and count the words in each paragraph about one of these ten issues. We leave out news, events, endorsements and biographies. A paragraph on two issues is split between them. More words doesn’t mean a better plan. Counted {day(W['date'])}. <a href="https://github.com/SnowBelt93/fix-chicago-housing/blob/main/tools/mayor/watch.py" target="_blank" rel="noopener">The words we look for</a>.</p></details></section>"""
    auto = [(l['d'], l['k'], f"Added about {round(l['add'], -1)} words to the campaign site" + (f", mostly on {lst([SHORT[i].lower().replace('cta', 'the CTA') for i in l['on']])}" if l.get('on') else '') + '.', None, l.get('page', '')) for l in W['log'] if l['add'] >= 60 and l['k'] in N]
else: auto = []; day = lambda d: d
ch = sorted([(d, k, t_, s, '') for d, k, t_, s in Z.CH] + auto, key=lambda x: x[0], reverse=True)[:8]; URL = {c[0]: c[3] for c in C}
WHOCH = 'So far the Mayor is the only one we’ve seen change a position. ' if {c[1] for c in ch} == {'johnson'} else ''
CHG = f"""<section class="mc" id="changes"><h2>What changed</h2><p class="ld">{WHOCH}New positions, and positions that moved. We started checking the campaign sites every day on Dec. 25.</p><ul class="ch">{''.join(f'<li><b>{day(d)}</b><span><b translate="no">{e(N[k])}</b> {e(t_)} {src(s) if s else f"""<a class="sl" href="{e(URL[k].rstrip("/") + pg)}" target="_blank" rel="noopener">Campaign site</a>"""}</span></li>' for d, k, t_, s, pg in ch)}</ul></section>"""
D = json.dumps(dict(c=[[k, n, j, u] for k, n, j, u in C], s=S, i=[[k, n, w, d, SHORT[k], ICON[k]] for k, n, w, d in I], q=[[ON[q[0]], *q[1:]] for q in Q], d={k: [list(x) for x in v] for k, v in Z.DID.items()}, w=SH), ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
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
<div class="sc-pghead"><div><p class="sc-trail"><a href="/">Home</a> › Race for mayor</p><h1>{T}</h1><p class="sc-lede">Fourteen people, one election on Feb. 23. See how each would handle the city’s budget, what they’ve done, and what they say on the issues you pick.</p></div><img class="sc-pgart" src="/shape/art/podiums.webp" width="1600" height="860" alt="Fourteen identical podiums on a stage"></div>

{MONEY}

<section class="mc" id="mm"><h2>Compare them on what matters to you</h2><div class="sc-seg" role="group" aria-label="Show" id="by"><button type="button" data-v="i" aria-pressed="true">By issue</button><button type="button" data-v="c" aria-pressed="false">By candidate</button></div><div class="g"><nav class="rail" id="rail" aria-label="Pick one"></nav><div class="pane" id="pane" aria-live="polite"></div></div></section>

{SITES}

{CHG}

<ul class="when"><li><b>Jan. 25</b><span>All the candidates are invited to <a href="https://news.wttw.com/2026/12/17/wttw-news-host-chicago-mayoral-forum-featuring-all-candidates" target="_blank" rel="noopener">WTTW’s forum</a>, 8 p.m. on Channel 11.</span></li><li><b>Feb. 23</b><span>Election day. <a href="/progress/decisions/city-election-2027/">How to register and vote</a>, and what else is on the ballot.</span></li></ul>

<section class="mf"><details><summary>How we did this</summary><ul class="how"><li>We used each candidate’s campaign site, interviews, answers to questionnaires, and what they’ve done in office. Last read {CHECKED}.</li><li>Each line is our short version of what they said. The link goes to the original.</li><li>We asked the same thing of all 14, list them in ballot order, and show at most three lines a person on each issue. When we found nothing, we say so. It doesn’t mean they have no opinion.</li><li>Prices are for one year. The same promise gets the same price for everyone. We use the city’s own studies and budget first, then our own math: a new officer costs $92,000 a year in the first year, and an average one $156,000, with 40% added to pay for benefits (our assumption).</li><li>When a promise has no amount or number, we don’t guess. We say it can’t be priced.</li><li>The gap comes from the city’s 2027 forecast, before the 2027 budget passes. In a stronger economy it would be $576 million. Lasting fixes in the 2027 budget would shrink it.</li><li>“Has done” lists jobs held, votes and results that are on record, at most four a person. We don’t check whether a promise would work.</li><li>We don’t endorse anyone, score anyone or tell you who fits you best. No campaign has paid for or reviewed this page.</li><li>The names come from the <a href="https://cboeprod.blob.core.usgovcloudapi.net/prod/2026-12/Candidate%20List_20261222-1.pdf" target="_blank" rel="noopener">Board of Elections’ list of Dec. 22</a>. Challenges to some candidates were still being decided, so names can come off.</li><li>We couldn’t open one source ourselves: The Real Deal’s September interview with Joe Holberg, for his answer on the employer tax. That answer comes from <a href="https://playpotus.com/il/chicago/joe-holberg" target="_blank" rel="noopener">a candidate guide that quotes it</a>.</li></ul></details>
<p class="fix">Something wrong or missing? Write to <a href="mailto:hello@shapechicago.city?subject=Race%20for%20mayor">hello@shapechicago.city</a> with a link.</p></section>
</main>
<footer class="sc-foot" data-sc-foot>Not affiliated with the City of Chicago.</footer>
<script id="md" type="application/json">{D}</script>
<script src="/mayor/mayor.js"></script>
</body>
</html>
''')
print(sum(len(l) for *_, d in I for l in d.values()), 'statements', len(TAG), 'price tags', 'site counts from', W and W['date'])
