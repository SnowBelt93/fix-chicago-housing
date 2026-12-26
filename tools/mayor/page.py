"""The race for mayor, as a guide (owner, Dec. 26: "a full summary of the race so who is running, who are they with backgrounds, what their platform is, who is supporting them, the comparison").
Writes /mayor/index.html, in this order: the race in brief, who's running, compare, who's backing them (endorsements, then the money), where to vote. And /mayor/money/, the lookup.
Reads data.py (what they say), who.py (background, record, backers), money.py (changes), places.py (voting sites) and four files made daily on main: funds.json, cityhall.json, sites.json, votes.json.
The promises' prices in money.py are not shown.   python3 tools/mayor/page.py"""
import html, json, os, re, sys
H = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(H)); sys.path[:0] = [H, os.path.join(ROOT, 'tools', 'site')]
from nav import nav_for
from data import C, S, I, CHECKED
import money as Z, hall, who as Y, places, groups as R      # groups.py (plans sorted into groups) is only used for its extra answers
P = lambda *a: os.path.join(ROOT, *a); e = html.escape
hd = open(P('press', 'index.html')).read(); header = re.sub(r'<nav class="sc-nav".*?</nav>', lambda m: nav_for('/mayor/'), re.search(r'<header class="sc-head">.*?</header>', hd, re.S).group(0), flags=re.S)
SHORT = dict(housing='Housing', taxes='Taxes', pensions='Pensions', police='Police', care='Mental health', cta='CTA', schools='Schools', immigration='Immigration', jobs='Jobs', water='Water and air')
ICON = dict(housing='build', taxes='b_property', pensions='p_pay', police='m_police', care='m_care', cta='train', schools='m_school', immigration='m_globe', jobs='b_biz', water='m_water')
assert set(ICON) == {i[0] for i in I} == set(SHORT)
I.sort(key=lambda i: ['taxes', 'pensions', 'housing', 'police', 'care', 'cta', 'schools', 'jobs', 'immigration', 'water'].index(i[0]))
S.update(Z.SRC); S.update(Y.SRC); N = {c[0]: c[1] for c in C}; last = lambda k: N[k].split()[-1]
assert set(N) == set(Y.BG) == set(Y.REC) and set(Y.BACK) <= set(N)
IT = [[k, n, w, d, SHORT[k], ICON[k]] for k, n, w, d in I]
glue = lambda txt, tail: (e(txt.rpartition(' ')[0]) + ' ' if ' ' in txt else '') + f'<span class="nb">{e(txt.rpartition(" ")[2])}{tail}</span>'      # the arrow never wraps alone
ARROW = '<svg viewBox="0 0 12 12" aria-hidden="true"><path d="M4 2.5h5.5V8M9.5 2.5l-7 7"/></svg>'
src = lambda k: f'<a class="sl" href="{e(S[k][1])}" target="_blank" rel="noopener" title="{e(S[k][0])}" aria-label="Source: {e(S[k][0])}">{ARROW}</a>'
lst = lambda a: a[0] if len(a) == 1 else ', '.join(a[:-1]) + (',' if len(a) > 2 else '') + ' and ' + a[-1]
js = lambda o: json.dumps(o, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
# ---- who is paying for the campaigns (sums by type of giver, read daily by funds.py)
FN = next((p for p in (P('tools', 'raw', 'mayor', 'funds.json'), os.path.join(ROOT, '..', 'fch-main', 'tools', 'raw', 'mayor', 'funds.json')) if os.path.exists(p)), None); F = json.load(open(FN))
def fund(k): c = F['c'][k]; return [c['small'], c['people'], c['union'], c['biz'], c['own'] + c['loan'], c['other'] + c['moved']]      # small gifts, bigger gifts, unions, businesses, own money and loans, politicians and other funds
assert all(sum(fund(k)) > 0 for k in N)
for k in N:
    if k != 'quigley' and F['c'][k]['moved'] > 50000: print('CHECK: money moved from an earlier fund for', k, F['c'][k]['moved'], '(the note under How we did this names only one person)')
# Law firms carry their partners' names, so they are counted with the other givers "named after a person or family" and never named (owner: no private people's names)
FIRM = re.compile(r"\b(law|legal|attorneys?|pllc|llp)\b|& associates\b|^[A-Z]\w+,? (?:[A-Z]\w+ )?(?:&|and) (?!Company|Sons|Wall|Grill)[A-Z]\w+(?: PLLC)?$|kell(e|er)y? (ferraro|postman)|simmons hanly|soucie horner|kovitz shifrin|hughes socol|cozen o|flanagan bilton|mcguirewoods|ice mi+ller|vrdolyak", re.I)
def firm(o): return o[0] == 'bz' and bool(FIRM.search(o[1])) and not re.search(r'action|association|council|toyota|construction|ashland', o[1], re.I)
for o in F['orgs']:
    if firm(o):
        for k, v in o[2].items(): F['unnamed'][k] = F['unnamed'].get(k, 0) + v
OUT_ = [o[1] for o in F['orgs'] if firm(o)]; F['orgs'] = [o for o in F['orgs'] if not firm(o)]
HALL = json.load(open(os.path.join(os.path.dirname(FN), 'cityhall.json'))); HF = hall.facts(HALL, {o[1] for o in F['orgs']})
mo_ = 'Jan. Feb. March April May June July Aug. Sept. Oct. Nov. Dec.'.split(); dd = lambda d: f"{mo_[int(d[5:7]) - 1]} {int(d[8:])}, {d[:4]}"
FUND = f"""<section class="mc" id="gave"><div class="fk" id="fk" role="group" aria-label="Kind of money"></div>
<p class="fs" id="fs" aria-live="polite"></p>
<div class="sc-seg" id="fm" role="group" aria-label="Show as"><button type="button" data-v="w" aria-pressed="true">Who gave</button><button type="button" data-v="d" aria-pressed="false">By candidate</button><button type="button" data-v="s" aria-pressed="false">Their share</button></div>
<div class="fk ff" id="ff" role="group" aria-label="Which givers" hidden></div><div class="frs" id="frs"></div><div class="frs" id="fw" hidden></div><p class="none" id="fz"></p>
<p class="nt">State reports from April 2023 to {dd(F["last"])}. <a href="https://www.publicgoodpolicy.org/who-is-funding-the-27-mayoral-race" target="_blank" rel="noopener">Institute for the Public Good</a>, <a href="https://illinoissunshine.org/mayoral-races/" target="_blank" rel="noopener">Illinois Sunshine</a>.</p></section>"""
# ---- the 14 people (each name opens their own page: plans, record, money)
JOB = dict(kelly='Lobbyist and business owner', giannoulias='Illinois secretary of state', brewer='Attorney, former housing authority chair', wilson='Medical supply company founder', quigley='Member of Congress', johnson='Mayor since 2023', mendoza='Illinois comptroller', nee='Cardiologist', quinlan='Attorney', pappas='Cook County treasurer', holberg='Financial advice company founder', ma='Real estate developer', carter='Small business owner', cardenas='County Board of Review commissioner')
assert set(JOB) == set(N); ORD = [c[0] for c in C]
ph = all(os.path.exists(P('mayor', 'photos', k + '.webp')) for k in N); pic = lambda k, z: f'<img class="pf" src="/mayor/photos/{k}.webp" alt="" width="{z}" height="{z}" loading="lazy">' if ph else ''
usd = lambda v: f'${v / 1e6:.1f}'.replace('.0', '') + ' million' if v >= 999500 else f'${round(v, -3) if v >= 1e4 else v:,.0f}'
WORD = 'no one two three four five six seven eight nine ten eleven twelve thirteen fourteen'.split()
names = lambda a: a[0] if len(a) == 1 else ', '.join(a[:-1]) + ' and ' + a[-1]
WHO = '<ul class="who">' + ''.join(f'<li><a href="#{k}">{pic(k, 52)}<span class="wt"><b translate="no">{e(N[k])}</b><span>{e(JOB[k])}</span><small>{e(Y.BG[k][0])}</small></span><svg class="go" viewBox="0 0 10 16" aria-hidden="true"><path d="m2 2 6 6-6 6"/></svg></a></li>' for k in ORD) + '</ul>'
# ---- the flow: five kinds of giver on the left, 14 people on the right. Part of each stream can light up: groups that backed two or more people, groups that deal with City Hall
FROM = ['People', 'Unions', 'Businesses', 'Own money and loans', 'Political funds']
five = lambda k: (lambda f: [f[0] + f[1], f[2], f[3], f[4], f[5]])(fund(k)); SRCI = dict(un=1, bz=2, ot=4)
def part(test):      # how much of each stream comes from the named givers that pass a test
    out = {k: [0] * 5 for k in N}
    for o in F['orgs']:
        if test(o):
            for k, v in o[2].items(): out[k][SRCI[o[0]]] += v
    return out
gave = lambda o: sum(v >= 1 for v in o[2].values()); cash = lambda L: sum(sum(o[2].values()) for o in L)
TWO = [o for o in F['orgs'] if gave(o) > 1]; DEAL = [o for o in F['orgs'] if o[1] in HF]; CON = [o for o in DEAL if 'u' in HF[o[1]][0]]
TOT = sorted(((sum(fund(k)), k) for k in N), reverse=True); ALL = sum(t for t, _ in TOT); SUMS = [sum(five(k)[i] for k in N) for i in range(5)]; groups = SUMS[1] + SUMS[2] + sum(F['c'][k]['other'] for k in N)
per = lambda v: round(100 * v / ALL); small = sum(F['c'][k]['small'] for k in N) / ALL; top = TOT[0]
three = max((o for o in TWO if gave(o) == 3), key=lambda o: sum(o[2].values())); share = cash(TWO) / groups      # the daily job rewrites this page, so every sentence has to hold for any numbers
lnm = lambda k: f'<span translate="no">{e(last(k))}</span>'
ASK = [('top', 'Who raised the most?', f'{lnm(top[1])} has raised {usd(top[0])}, {"more than the other 13 combined" if 2 * top[0] > ALL else "the most of the 14"}.', 'This counts everything since the 2023 election for mayor, including money some of them raised for other offices.'),
       ('all', 'Where did it come from?', f'Of every $100, people gave ${per(SUMS[0])}, unions ${per(SUMS[1])} and businesses ${per(SUMS[2])}.', (f'About {max(5, round(100 * 100 * small / 5) * 5)} cents of it' if small < .0095 else f'About ${100 * small:.2f} of it') + ' came in gifts of $150 or less.'),
       ('two', 'Who backed more than one?', f'{len(TWO)} unions, companies and groups gave to two or more people.', f'That’s {usd(cash(TWO))}, {"more than half" if share > .5 else f"{round(100 * share)}%"} of what groups gave. The <span translate="no">{e(three[1])}</span> split {usd(sum(three[2].values()))} between three.'),
       ('hall', 'Who deals with City Hall?', f'{len(DEAL)} of the givers also deal with City Hall. They gave at least {usd(cash(DEAL))}.', 'They have a labor contract with the city, get paid by it or have hired lobbyists to work on it. A gift doesn’t prove a favor.')]
FLOW = js(dict(a=[dict(k=a, h=h, p=p) for a, _, h, p in ASK], f=FROM, r=[[k, last(k), N[k], [round(x) for x in five(k)]] for _, k in TOT], two=part(lambda o: gave(o) > 1), hall=part(lambda o: o[1] in HF)))
FLOWCARD = f"""<section class="mc fw" id="flow"><h3 class="ct">Campaign money</h3><div class="ask" role="group" aria-label="Pick a question">{''.join(f'<button type="button" data-a="{a}" aria-pressed="{"true" if i == 0 else "false"}">{q}</button>' for i, (a, q, _, _) in enumerate(ASK))}</div>
<div class="say" id="say" aria-live="polite"><h2>{ASK[0][2]}</h2><p>{ASK[0][3]}</p></div>
<div class="fl0" id="fl0"><svg id="fs0" aria-hidden="true"></svg></div>
<div class="ftr"><a class="sc-btn" href="/mayor/money/">Look up who gave</a><p class="tp">Tap a name to follow their money.</p></div></section>"""
# ---- the contracts: 21 of the givers are unions that bargain with the city
G2 = {k: sum(o[2].get(k, 0) for o in CON) for k in N}; GOT = sorted(((v, k) for k, v in G2.items() if v >= 1), reverse=True); NOT = [k for k in ORD if G2[k] < 1]
bar = lambda n, v, m, extra='': f'<li>{n}<span class="gb am"><i style="width:{max(1, 100 * v / m):.1f}%"></i></span><em>{usd(v)}</em>{extra}</li>'
TALKS = f"""<section class="mc"><h2>The next mayor will bargain with {len(CON)} of the givers</h2>
<p class="bd">They’re unions with city workers, and they’ve given {usd(cash(CON))} so far.</p>
<ol class="tl"><li><b>Feb. 23</b><span>Chicago votes. A runoff, if needed, is April 6.</span></li><li><b>May 17</b><span>{glue('The new term starts.', src('termstart'))}</span></li><li class="am"><b>June 30</b><span>Contracts with 30 city trade unions {glue('run out.', src('trades30'))} So does {glue('the police contract.', src('fopcba'))}</span></li></ol>
<h3>Who got their money</h3>
<ul class="br">{''.join(bar(f'<a href="/mayor/#{k}-money" translate="no">{e(last(k))}</a>', v, GOT[0][0]) for v, k in GOT)}</ul><p class="none">We found nothing from them to the other {WORD[len(NOT)]}.</p></section>"""
BIG = sorted(DEAL, key=lambda o: -sum(o[2].values()))[:5]
def line(o): w = HF[o[1]][1]; return f'<small>{e(w)}</small>'
GIVE = f"""<section class="mc"><h2>The biggest givers that deal with City Hall</h2><ul class="br tall">{''.join(bar(f'<b translate="no">{e(o[1])}</b>', sum(o[2].values()), sum(BIG[0][2].values()), line(o)) for o in BIG)}</ul>
</section>"""
# ---- what changed on their websites (read daily by watch.py)
RAW = next((p for p in (P('tools', 'raw', 'mayor', 'sites.json'), os.path.join(ROOT, '..', 'fch-main', 'tools', 'raw', 'mayor', 'sites.json')) if os.path.exists(p)), None); W = json.load(open(RAW)) if RAW else None
mo = {'%02d' % (i + 1): m for i, m in enumerate('Jan. Feb. March April May June July Aug. Sept. Oct. Nov. Dec.'.split())}; day = lambda d: f"{mo[d[5:7]]} {int(d[8:])}"
if W:
    auto = [(l['d'], l['k'], f"Added about {round(l['add'], -1)} words to the campaign site" + (f", mostly on {lst([SHORT[i].lower().replace('cta', 'the CTA') for i in l['on']])}" if l.get('on') else '') + '.', None, l.get('page', '')) for l in W['log'] if l['add'] >= 60 and l['k'] in N]
else: auto = []
URL = {c[0]: c[3] for c in C}; CHP = {}      # who: [day, what changed, link, its label], newest first; shown on that person's page
for d, k, t_, s, pg in sorted([(d, k, t_, s, '') for d, k, t_, s in Z.CH] + auto, key=lambda x: x[0], reverse=True): CHP.setdefault(k, []).append([day(d), t_, S[s][1] if s else URL[k].rstrip('/') + pg, S[s][0] if s else 'Campaign site'])
MD = dict(ph=ph, f={k: fund(k) for k in N}, g=[[dict(un=3, bz=4, ot=6)[o[0]], o[1], o[2]] for o in F['orgs']], w=F['work'], p=F['place'], o=F['own'], u=F['unnamed'], n=F['count'], c=[[k, n, JOB[k], u] for k, n, j, u in C])
D = js(dict(MD, s=S, i=IT, x=R.X, ch=CHP, d=Y.REC, b=Y.BG, e=Y.BACK))
# ---- the race in brief: what is waiting, how it works, the dates (all dates from the Chicago Board of Elections; the forum from WTTW, the term from WTTW)
tile = lambda u, i, n, t: f'<a class="wi" href="{u}"><img src="/shape/art/icons/{i}.webp" alt="" width="64" height="64"><span><b>{n}</b><span>{t}</span></span></a>'
BRIEF = f"""<section class="mc" id="race"><h2>What’s waiting for the next mayor</h2><div class="wis">{tile('/budget/', 'b_spend', f'${Z.GAP:.0f} million', f'gap forecast in the {Z.GAP_YEAR} budget')}{tile('/pensions/', 'p_pay', '27 cents', 'saved for every $1 owed in city pensions')}{tile('/housing/', 'build', '54,000 homes', 'the city is short, by one estimate')}{tile('/mayor/money/', 'b_people', 'June 30', 'when the police contract and 30 other union contracts run out')}</div>
<h3>How the election works</h3><p class="bd">All 14 are on one ballot, with no party labels. If no one gets more than half the votes, the top two go to a runoff. The winner takes office on May 17 {glue('for four years.', src('termstart'))}</p>
<ol class="tm" id="tm"><li data-d="2027-01-21"><b>Jan. 21</b><span>Early voting opens downtown. Five candidates <a href="https://politics.uchicago.edu/events/speaker-series/25978" target="_blank" rel="noopener">debate</a>, 6&nbsp;p.m.</span></li><li data-d="2027-01-25"><b>Jan. 25</b><span><a href="https://news.wttw.com/2026/12/17/wttw-news-host-chicago-mayoral-forum-featuring-all-candidates" target="_blank" rel="noopener">All-candidate forum</a> on WTTW, 8&nbsp;p.m.</span></li><li data-d="2027-01-26"><b>Jan. 26</b><span>Last day for regular registration</span></li><li data-d="2027-02-08"><b>Feb. 8</b><span>Early voting opens in every ward</span></li><li class="big" data-d="2027-02-23"><b>Feb. 23</b><span>Election Day</span></li><li data-d="2027-04-06"><b>April 6</b><span>Runoff, if needed</span></li></ol></section>"""
# ---- compare: pick two or three people, or one issue
COMPARE = f"""<section class="mc cp" id="cp"><div><h3 class="ct">Two or three people</h3><div class="ppl" id="ppl" role="group" aria-label="Pick two or three people">{''.join(f'<button type="button" data-k="{k}" aria-pressed="false" translate="no">{e(last(k))}</button>' for k in ORD)}</div><a class="sc-btn primary" id="cgo" aria-disabled="true"><span>Pick two people</span></a></div>
<div><h3 class="ct">All 14 on one issue</h3><div class="ish">{''.join(f'<a href="#{k}"><img src="/shape/art/icons/{i}.webp" alt="" width="64" height="64"><span>{e(SHORT[k])}</span></a>' for k, _, _, _, _, i in IT)}</div></div></section>"""
# ---- endorsements (who.py): alderpeople first, since there are exactly 50 of them
ALD = {k: next((len(L) for t, _, L in v if t == 'ald'), 0) for k, v in Y.BACK.items()}; AT = sum(ALD.values()); assert len({w for v in Y.BACK.values() for t, _, L in v if t == 'ald' for _, w in L}) == AT      # nobody counted twice
NOB = [k for k in ORD if k not in Y.BACK]
ENDS = f"""<section class="mc" id="ends"><h3 class="ct">Endorsements</h3><h2>{AT} of the 50 alderpeople have picked someone.</h2><ul class="br al">{''.join(f'<li><a href="#{k}" translate="no">{e(last(k))}</a><span class="gb"><i style="width:{100 * n / max(ALD.values()):.0f}%"></i></span><em>{n}</em></li>' for n, k in sorted(((n, k) for k, n in ALD.items() if n), key=lambda x: -x[0]))}</ul>
<h3>Everyone who has endorsed</h3><div class="kd en" id="enl">{''.join(f'<details data-k="{k}"><summary><b translate="no">{e(N[k])}</b><small></small></summary><div></div></details>' for k in ORD if k in Y.BACK)}</div><p class="none">We found none for {lst([lnm(k) for k in NOB])} as of Dec.&nbsp;26.</p></section>"""
# ---- where to vote: the nearest of the board's early voting sites and vote centers, which any Chicago voter may use. The assigned polling place comes only from the board's own lookup
V = places.sites(quiet=True); import math; KX = math.cos(math.radians(41.85)); SC = 300 / (.425 * KX); XY = lambda lo, la: (round((lo + 87.945) * KX * SC, 1), round((42.03 - la) * SC, 1)); LOOK = 'https://chicagoelections.gov/voting/your-voter-information'
VOTE = f"""<section class="mc vt" id="vt"><div><p class="bd">Any Chicago voter can use any of these {len(V['s'])} places, wherever you live {glue('in the city.', f'<a class="sl" href="https://chicagoelections.gov/voting/election-day-voting" target="_blank" rel="noopener" title="Chicago Board of Elections" aria-label="Source: Chicago Board of Elections">{ARROW}</a>')}</p>
<form class="vf" id="vf" autocomplete="off"><label for="va">Your address</label><div class="vr"><span class="vi"><input id="va" type="text" placeholder="121 N. LaSalle St."><span class="vsg" id="vs" role="listbox" aria-label="Matching addresses" hidden></span></span><button class="sc-btn primary" type="submit">Find the nearest</button></div><button type="button" class="tx" id="vg">Use my location</button><p class="vht" id="vh" aria-live="polite"></p></form>
<ol class="vo" id="vo" aria-live="polite"></ol></div>
<div class="vm" aria-hidden="true"><img src="/shape/map/under.svg" alt="" width="1200" height="1480" loading="lazy"><img src="/shape/map/over.svg" alt="" width="1200" height="1480" loading="lazy"><svg id="vz" viewBox="0 0 300 370">{''.join('<circle cx="%s" cy="%s" r="3.1"/>' % XY(v[3], v[4]) for v in V['s'])}</svg></div>
<div><div class="vw" id="vw"></div>
<div class="own"><b>Want your own polling place?</b><span>On Election Day you can also vote at the one assigned to your address. Only the elections board can tell you which it is.</span><p class="mo"><a class="sc-btn" href="{LOOK}" target="_blank" rel="noopener">Look it up at the board</a><a class="sc-btn" href="https://chicagoelections.gov/voting" target="_blank" rel="noopener">Register to vote</a></p></div></div>
</section>"""
T = 'Who’s running for mayor of Chicago?'; DESC = 'All 14 candidates for mayor of Chicago: their background, record, plans, endorsements and money, side by side. And where to vote.'
HEAD = lambda T, DESC, at: f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<link rel="icon" href="/shape/icon.svg" type="image/svg+xml"><link rel="icon" href="/favicon.ico" sizes="32x32"><link rel="apple-touch-icon" href="/shape/icon-180.png"><link rel="manifest" href="/site.webmanifest"><script src="/shape/guard.js"></script><meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{T} · Shape Chicago</title>
<meta name="description" content="{DESC}"><meta property="og:title" content="{T}"><meta property="og:description" content="{DESC}"><meta property="og:image" content="https://shapechicago.city/shape/art/og-mayor.jpg"><meta name="twitter:card" content="summary_large_image">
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
<div class="sc-pghead"><div><p class="sc-trail"><a href="/">Home</a> › Race for mayor</p><h1>{T}</h1><p class="sc-lede">Fourteen people want the job. Here’s who they are, what they’d do and who’s behind them.</p><p class="sc-updated">Checked Dec. 26, 2026 · money through {dd(F["last"])}</p></div><img class="sc-pgart" src="/shape/art/mayor.webp" alt="A ballot box"></div>
<nav class="mj" aria-label="On this page"><a href="#who">Who’s running</a><a href="#compare">Compare</a><a href="#backing">Who’s backing them</a><a href="#vote">Where to vote</a></nav>
{BRIEF}
<h2 class="h14" id="who">Who’s running</h2><p class="sub14">In ballot order. Tap a name for their background, record, plans and backers.</p>
{WHO}
<h2 class="h14" id="compare">Compare them</h2>
{COMPARE}
<h2 class="h14" id="backing">Who’s backing them</h2>
{ENDS}
{FLOWCARD}
<h2 class="h14" id="vote">Where to vote</h2>
{VOTE}
<section class="mf"><details><summary>How we did this</summary><ul class="how"><li>Candidates are in the order the elections board put them on the ballot. Plans come from their own sites, interviews and questionnaires. Backgrounds come from their sites and news profiles, and we leave out family, age and health.</li><li>Endorsements come from each campaign’s own list or a news report, read Dec. 26, 2026. A campaign can list someone we couldn’t confirm. A gift isn’t an endorsement, and we don’t list private people.</li><li>Voting sites, dates and hours come from the <a href="{V["url"]}" target="_blank" rel="noopener">Chicago Board of Elections</a>, last read {dd(V["date"])}. Distances are straight lines. Your address and location stay on your device.</li><li>Campaign money comes from reports filed with the state, sorted by type of giver by the Institute for the Public Good. It starts the day after the 2023 election for mayor, so it includes money raised for other offices. Unions, businesses and political groups are named as they were reported. People aren’t, and neither are law firms or businesses that carry a person’s full name. Loans may be from the candidate, family or others. We leave out interest and refunds, so our totals run up to 6% below Illinois Sunshine’s. <span translate="no">Cardenas</span>’s is higher because we count both of his committees.</li><li>“Deals with City Hall” means one of three things: a labor contract covering <a href="{hall.CBA}" target="_blank" rel="noopener">city workers</a>, at least $20,000 <a href="{hall.PAY}" target="_blank" rel="noopener">paid</a> under a city contract since April 2023, or a <a href="{hall.LOB}" target="_blank" rel="noopener">registered lobbyist</a> since 2023. We matched names by hand. Law firms the city has paid are left out, because a settlement goes to the client’s lawyer first. Projects are often filed under a company made for that one building, so some ties won’t show.</li><li>“Groups” are the unions, companies, trade groups and political funds named in the reports. Money <span translate="no">Quigley</span> moved over from his fund for Congress is counted under political funds.</li><li>On each person’s page, a line is our short version of something they said or did, with a link to the original. There are at most three an issue. “Nothing found” doesn’t mean they have no opinion. Last read {CHECKED}.</li><li>People are in ballot order, except in the money charts, where the largest amount comes first. The names come from the <a href="https://cboeprod.blob.core.usgovcloudapi.net/prod/2026-12/Candidate%20List_20261222-1.pdf" target="_blank" rel="noopener">Board of Elections’ list of Dec. 22</a>. Challenges could still take names off.</li><li>We don’t endorse or score anyone, and no campaign has paid for or reviewed this page.</li><li>Joe Holberg’s answer on the employer tax comes from <a href="https://playpotus.com/il/chicago/joe-holberg" target="_blank" rel="noopener">a candidate guide</a> that quotes The Real Deal. We couldn’t open the original.</li></ul></details>
<p class="fix">Something wrong or missing? Write to <a href="mailto:hello@shapechicago.city?subject=Race%20for%20mayor">hello@shapechicago.city</a> with a link.</p></section>
</div>
<div id="one" hidden></div>
</main>
<footer class="sc-foot" data-sc-foot>Not affiliated with the City of Chicago.</footer>
<script id="md" type="application/json">{D}</script>
<script id="fd" type="application/json">{FLOW}</script>
<script id="vd" type="application/json">{js(dict(s=V["s"], ok=V["same"], u=V["url"]))}</script>
<script src="/shape/addr.js"></script><script src="/mayor/mayor.js"></script><script src="/mayor/flow.js"></script><script src="/mayor/vote.js"></script>
</body>
</html>
''')
os.makedirs(P('mayor', 'money'), exist_ok=True); T2 = 'Look up who gave'; DESC2 = 'Every union, business and political group that gave to Chicago’s candidates for mayor, by name and amount.'
open(P('mayor', 'money', 'index.html'), 'w').write(HEAD(T2, DESC2, '/mayor/money/') + f'''<div class="sc-pghead"><div><p class="sc-trail"><a href="/">Home</a> › <a href="/mayor/">Race for mayor</a> › Who gave</p><h1>{T2}</h1><p class="sc-lede">Unions, businesses and groups by name.</p></div><img class="sc-pgart" src="/shape/art/race.webp" width="1207" height="731" alt="A ballot box between stacks of coins"></div>
{FUND}
<div class="pair">{TALKS}{GIVE}</div>
<section class="mf"><details><summary>How we did this</summary><ul class="how"><li>Campaign money comes from reports filed with the state, sorted by type of giver by the Institute for the Public Good. It starts the day after the 2023 election for mayor, so it includes money raised for other offices. Unions, businesses and political groups are named as they were reported. People aren’t, and neither are law firms or businesses that carry a person’s full name. Loans may be from the candidate, family or others. We leave out interest and refunds, so our totals run up to 6% below Illinois Sunshine’s. <span translate="no">Cardenas</span>’s is higher because we count both of his committees.</li><li>“Deals with City Hall” means one of three things: a labor contract covering <a href="{hall.CBA}" target="_blank" rel="noopener">city workers</a>, at least $20,000 <a href="{hall.PAY}" target="_blank" rel="noopener">paid</a> under a city contract since April 2023, or a <a href="{hall.LOB}" target="_blank" rel="noopener">registered lobbyist</a> since 2023. We matched names by hand. Law firms the city has paid are left out, because a settlement goes to the client’s lawyer first. Projects are often filed under a company made for that one building, so some ties won’t show.</li></ul></details>
<p class="fix">Something wrong or missing? Write to <a href="mailto:hello@shapechicago.city?subject=Race%20for%20mayor">hello@shapechicago.city</a> with a link.</p></section>
</main>
<footer class="sc-foot" data-sc-foot>Not affiliated with the City of Chicago.</footer>
<script id="md" type="application/json">{js(dict(MD, h=HF, ce=hall.END))}</script>
<script src="/mayor/mayor.js"></script>
</body>
</html>
''')
print('law firms counted, not named:', len(OUT_), OUT_)
print(sum(len(l) for *_, d in I for l in d.values()), 'statements', 'sites', W and W['date'], 'money', F['date'])
