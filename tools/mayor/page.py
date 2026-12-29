"""One page for each candidate too, /mayor/<key>/ (owner, Dec. 29): what their campaign sent us (campaign/), background, record, plans, endorsements, money.
The race for mayor, as a guide (owner, Dec. 26: "a full summary of the race so who is running, who are they with backgrounds, what their platform is, who is supporting them, the comparison").
Writes /mayor/index.html, in this order: the race in brief, who's running, compare, who's backing them (endorsements, then the money), where to vote. And /mayor/money/, the lookup.
Then the polls (polls.py) and the debates (debates.py; /mayor/debates/ is its own page), and what each campaign has spent on /mayor/money/.
Reads data.py (what they say), who.py (background, record, backers), money.py (changes), places.py (voting sites) and four files made daily on main: funds.json, cityhall.json, sites.json, votes.json.
The promises' prices in money.py are not shown.   python3 tools/mayor/page.py"""
import html, json, os, re, sys
H = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(H)); sys.path[:0] = [H, os.path.join(ROOT, 'tools', 'site')]
from nav import nav_for
from data import C, S, I, CHECKED
import money as Z, hall, who as Y, places, polls as L, debates as B, groups as R      # groups.py (plans sorted into groups) is only used for its extra answers
P = lambda *a: os.path.join(ROOT, *a); e = html.escape
hd = open(P('press', 'index.html')).read(); header = re.sub(r'<nav class="sc-nav".*?</nav>', lambda m: nav_for('/mayor/'), re.search(r'<header class="sc-head">.*?</header>', hd, re.S).group(0), flags=re.S)
SHORT = dict(housing='Housing', taxes='Taxes', pensions='Pensions', police='Police', care='Mental health', cta='CTA', schools='Schools', immigration='Immigration', jobs='Jobs', water='Water and air')
ICON = dict(housing='build', taxes='b_property', pensions='p_pay', police='m_police', care='m_care', cta='train', schools='m_school', immigration='m_globe', jobs='b_biz', water='m_water')
assert set(ICON) == {i[0] for i in I} == set(SHORT)
I.sort(key=lambda i: ['taxes', 'pensions', 'housing', 'police', 'care', 'cta', 'schools', 'jobs', 'immigration', 'water'].index(i[0]))
S.update(Z.SRC); S.update(Y.SRC); S.update(L.SRC); S.update(B.SRC); S['burn'] = ('Sun-Times on campaign spending, Oct. 16', 'https://chicago.suntimes.com/elections/2026/10/16/brandon-johnson-alexi-giannoulias-campaign-cash-chicago-mayor'); N = {c[0]: c[1] for c in C}; last = lambda k: N[k].split()[-1]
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
mo_ = 'Jan. Feb. March April May June July Aug. Sept. Oct. Nov. Dec.'.split(); dd = lambda d: f"{mo_[int(d[5:7]) - 1]} {int(d[8:])}, {d[:4]}"; short = lambda d: f"{mo_[int(d[5:7]) - 1]} {int(d[8:])}"
CA = F.get('cash') or {}; CA = CA if all(CA.get(k) for k in N) else None      # what each campaign has spent, has left and owes, from the quarterly reports
FUND = f"""<section class="mc" id="gave"><div class="fbar"><div class="sc-seg" id="fm" role="group" aria-label="Show as"><button type="button" data-v="w" aria-pressed="true">Who gave</button><button type="button" data-v="d" aria-pressed="false">By candidate</button><button type="button" data-v="s" aria-pressed="false">Their share</button></div>
<button type="button" class="sc-btn" id="fo" aria-expanded="false" aria-controls="fp"><svg viewBox="0 0 18 14" aria-hidden="true"><path d="M1 2h16M4 7h10M7 12h4"/></svg><span id="fol">Filter</span></button></div>
<div class="fpan" id="fp" hidden><h3>Kind of money</h3><div class="fk" id="fk" role="group" aria-label="Kind of money"></div><div id="ffw"><h3>Which givers</h3><div class="fk ff" id="ff" role="group" aria-label="Which givers" hidden></div></div></div>
<p class="fs" id="fs" aria-live="polite"></p>
<div class="frs" id="frs"></div><div class="frs" id="fw" hidden></div><p class="none" id="fz"></p>
<p class="nt">State reports from April 2023 to {dd(F["last"])}. <a href="https://www.publicgoodpolicy.org/who-is-funding-the-27-mayoral-race" target="_blank" rel="noopener">Institute for the Public Good</a>, <a href="https://illinoissunshine.org/mayoral-races/" target="_blank" rel="noopener">Illinois Sunshine</a>.</p></section>"""
# ---- the 14 people (each name opens their own page: plans, record, money)
JOB = dict(kelly='Lobbyist and business owner', giannoulias='Illinois secretary of state', brewer='Attorney, former housing authority chair', wilson='Medical supply company founder', quigley='Member of Congress', johnson='Mayor since 2023', mendoza='Illinois comptroller', nee='Cardiologist', quinlan='Attorney', pappas='Cook County treasurer', holberg='Financial advice company founder', ma='Real estate developer', carter='Small business owner', cardenas='County Board of Review commissioner')
assert set(JOB) == set(N); ORD = [c[0] for c in C]
ph = all(os.path.exists(P('mayor', 'photos', k + '.webp')) for k in N); pic = lambda k, z: f'<img class="pf" src="/mayor/photos/{k}.webp" alt="" width="{z}" height="{z}" loading="lazy">' if ph else ''
usd = lambda v: f'${v / 1e6:.1f}'.replace('.0', '') + ' million' if v >= 999500 else f'${round(v, -3) if v >= 1e4 else v:,.0f}'
WORD = 'no one two three four five six seven eight nine ten eleven twelve thirteen fourteen'.split()
names = lambda a: a[0] if len(a) == 1 else ', '.join(a[:-1]) + ' and ' + a[-1]
WHO = '<ul class="who">' + ''.join(f'<li><a href="/mayor/{k}/" data-k="{k}">{pic(k, 52)}<span class="wt"><b translate="no">{e(N[k])}</b><span>{e(JOB[k])}</span><small>{e(Y.BG[k][0])}</small></span><svg class="go" viewBox="0 0 10 16" aria-hidden="true"><path d="m2 2 6 6-6 6"/></svg></a></li>' for k in ORD) + '</ul>'
WRITE = f"""<section class="mc wn" id="write-in"><h3 class="ct">Running as write-ins</h3><p class="bd">These names won’t be printed. To vote for one, write it on the blank line under Mayor.</p><ul>{''.join(f'<li><a href="{e(u)}" target="_blank" rel="noopener"><b translate="no">{e(n)}</b><span>Campaign site</span></a></li>' for n, u in Y.WI)}</ul><p class="none">A write-in vote only counts if that person filed with the elections board by Dec. 24. The board hasn’t posted who did.</p></section>"""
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
<div class="ftr"><span class="fb2"><a class="sc-btn" href="/mayor/money/">Look up who gave</a><a class="sc-btn" href="/mayor/money/#out">See what’s been spent</a></span><p class="tp">Tap a name to follow their money.</p></div></section>"""
# ---- the contracts: 21 of the givers are unions that bargain with the city
G2 = {k: sum(o[2].get(k, 0) for o in CON) for k in N}; GOT = sorted(((v, k) for k, v in G2.items() if v >= 1), reverse=True); NOT = [k for k in ORD if G2[k] < 1]
bar = lambda n, v, m, extra='': f'<li>{n}<span class="gb am"><i style="width:{max(1, 100 * v / m):.1f}%"></i></span><em>{usd(v)}</em>{extra}</li>'
TALKS = f"""<section class="mc"><h2>The next mayor will bargain with {len(CON)} of the givers</h2>
<p class="bd">They’re unions with city workers, and they’ve given {usd(cash(CON))} so far.</p>
<ol class="tl"><li><b>Feb. 23</b><span>Chicago votes. A runoff, if needed, is April 6.</span></li><li><b>May 17</b><span>{glue('The new term starts.', src('termstart'))}</span></li><li class="am"><b>June 30</b><span>Contracts with 30 city trade unions {glue('run out.', src('trades30'))} So does {glue('the police contract.', src('fopcba'))}</span></li></ol>
<h3>Who got their money</h3>
<ul class="br">{''.join(bar(f'<a href="/mayor/{k}/#money" translate="no">{e(last(k))}</a>', v, GOT[0][0]) for v, k in GOT)}</ul><p class="none">We found nothing from them to the other {WORD[len(NOT)]}.</p></section>"""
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
MD = dict(ph=ph, f={k: fund(k) for k in N}, g=[[dict(un=3, bz=4, ot=6)[o[0]], o[1], o[2]] for o in F['orgs']], w=F['work'], p=F['place'], o=F['own'], u=F['unnamed'], n=F['count'], c=[[k, n, JOB[k], u] for k, n, j, u in C], m={k: [v['left'], v['spent'], v['owes'], short(v['asof'])] for k, v in CA.items()} if CA else None)
D = js(dict(MD, s=S, i=IT, x=R.X, ch=CHP, d=Y.REC, b=Y.BG, e=Y.BACK))
# ---- the race in brief: what is waiting, how it works, the dates (all dates from the Chicago Board of Elections; the forum from WTTW, the term from WTTW)
tile = lambda u, i, n, t: f'<a class="wi" href="{u}"><img src="/shape/art/icons/{i}.webp" alt="" width="64" height="64"><span><b>{n}</b><span>{t}</span></span></a>'
BRIEF = f"""<section class="mc" id="race"><h2>What’s waiting for the next mayor</h2><div class="wis">{tile('/budget/', 'b_spend', f'${Z.GAP:.0f} million', f'gap forecast in the {Z.GAP_YEAR} budget')}{tile('/pensions/', 'p_pay', '27 cents', 'saved for every $1 owed in city pensions')}{tile('/housing/', 'build', '54,000 homes', 'the city is short, by one estimate')}{tile('/mayor/money/', 'b_people', 'June 30', 'when the police contract and 30 other union contracts run out')}</div>
<h3>How the election works</h3><p class="bd">All 14 are on one ballot, with no party labels. If no one gets more than half the votes, the top two go to a runoff. The winner takes office on May 17 {glue('for four years.', src('termstart'))}</p>
<ol class="tm" id="tm"><li data-d="2027-01-21"><b>Jan. 21</b><span>Early voting opens downtown</span></li><li data-d="2027-01-26"><b>Jan. 26</b><span>Last day for regular registration</span></li><li data-d="2027-02-08"><b>Feb. 8</b><span>Early voting opens in every ward</span></li><li class="big" data-d="2027-02-23"><b>Feb. 23</b><span>Election Day</span></li><li data-d="2027-04-06"><b>April 6</b><span>Runoff, if needed</span></li></ol></section>"""
# ---- compare: pick two or three people, or one issue
COMPARE = f"""<section class="mc cp" id="cp"><div><h3 class="ct">Two or three people</h3><div class="ppl" id="ppl" role="group" aria-label="Pick two or three people">{''.join(f'<button type="button" data-k="{k}" aria-pressed="false" translate="no">{e(last(k))}</button>' for k in ORD)}</div><a class="sc-btn primary" id="cgo" aria-disabled="true"><span>Pick two people</span></a></div>
<div><h3 class="ct">All 14 on one issue</h3><div class="ish">{''.join(f'<a href="#{k}"><img src="/shape/art/icons/{i}.webp" alt="" width="64" height="64"><span>{e(SHORT[k])}</span></a>' for k, _, _, _, _, i in IT)}</div></div></section>"""
# ---- endorsements (who.py): alderpeople first, since there are exactly 50 of them
ALD = {k: next((len(L) for t, _, L in v if t == 'ald'), 0) for k, v in Y.BACK.items()}; AT = sum(ALD.values()); assert len({w for v in Y.BACK.values() for t, _, L in v if t == 'ald' for _, w in L}) == AT      # nobody counted twice
NOB = [k for k in ORD if k not in Y.BACK]
ENDS = f"""<section class="mc" id="ends"><h3 class="ct">Endorsements</h3><h2>{AT} of the 50 alderpeople have picked someone.</h2><ul class="br al">{''.join(f'<li><a href="/mayor/{k}/" translate="no">{e(last(k))}</a><span class="gb"><i style="width:{100 * n / max(ALD.values()):.0f}%"></i></span><em>{n}</em></li>' for n, k in sorted(((n, k) for k, n in ALD.items() if n), key=lambda x: -x[0]))}</ul>
<h3>Everyone who has endorsed</h3><div class="kd en" id="enl">{''.join(f'<details data-k="{k}"><summary><b translate="no">{e(N[k])}</b><small></small></summary><div></div></details>' for k in ORD if k in Y.BACK)}</div><p class="none">We found none for {lst([lnm(k) for k in NOB])} as of Dec.&nbsp;26.</p></section>"""
# ---- where to vote: the nearest of the board's early voting sites and vote centers, which any Chicago voter may use. The assigned polling place comes only from the board's own lookup
V = places.sites(quiet=True); import math; KX = math.cos(math.radians(41.85)); SC = 300 / (.425 * KX); XY = lambda lo, la: (round((lo + 87.945) * KX * SC, 1), round((42.03 - la) * SC, 1)); LOOK = 'https://chicagoelections.gov/voting/your-voter-information'
VOTE = f"""<section class="mc vt" id="vt"><div><p class="bd">Any Chicago voter can use any of these {len(V['s'])} places, wherever you live {glue('in the city.', f'<a class="sl" href="https://chicagoelections.gov/voting/election-day-voting" target="_blank" rel="noopener" title="Chicago Board of Elections" aria-label="Source: Chicago Board of Elections">{ARROW}</a>')}</p>
<form class="vf" id="vf" autocomplete="off"><label for="va">Your address</label><div class="vr"><span class="vi"><input id="va" type="text" placeholder="2150 N Milwaukee Ave"><span class="vsg" id="vs" role="listbox" aria-label="Matching addresses" hidden></span></span><button class="sc-btn primary" type="submit">Find the nearest</button></div><button type="button" class="sc-btn" id="vg">Use my location</button><p class="vht" id="vh" aria-live="polite"></p></form>
<ol class="vo" id="vo" aria-live="polite"></ol></div>
<div class="vm" aria-hidden="true"><img src="/shape/map/under.svg" alt="" width="1200" height="1480" loading="lazy"><img src="/shape/map/over.svg" alt="" width="1200" height="1480" loading="lazy"><svg id="vz" viewBox="0 0 300 370">{''.join('<circle cx="%s" cy="%s" r="3.1"/>' % XY(v[3], v[4]) for v in V['s'])}</svg></div>
<div><div class="vw" id="vw"></div>
<div class="own"><b>Want your own polling place?</b><span>On Election Day you can also vote at the one assigned to your address. Only the elections board can tell you which it is.</span><p class="mo"><a class="sc-btn" href="{LOOK}" target="_blank" rel="noopener">Look it up at the board</a><a class="sc-btn" href="https://chicagoelections.gov/voting" target="_blank" rel="noopener">Register to vote</a></p></div></div>
</section>"""
# ---- the polls: one at a time, never averaged. The lighter end of a bar is the margin of error, worked out for each number from the one the pollster published (it is widest at 50%)
def poll(p, second=False):
    r = p['r2'] if second else p['r']; un = p['un2'] if second else p['un']; rest = round(100 - sum(r.values()) - un, 1) if second else p.get('rest', 0); return r, un, rest
pc = lambda v: '&lt;1%' if v < .5 else f'{int(v + .5)}%'
def prow(k, v, moe, cls=''):
    m = moe and moe * 2 * (v / 100 * (1 - v / 100)) ** .5; a, b = (max(0, v - m), v + m) if m else (0, 0)
    return f'<li data-k="{k}"{cls}>' + (f'<a href="/mayor/{k}/" translate="no">{e(last(k))}</a>' if k in N else f'<span>{e(k)}</span>') + f'<span class="pb"><i style="width:{2 * (a if m else v):.1f}%"></i>' + (f'<u style="left:{2 * a:.1f}%;width:{2 * (b - a):.1f}%"></u><s style="left:{2 * v:.1f}%"></s>' if m else '') + f'</span><em>{pc(v)}</em></li>'
P0 = next(p for p in L.P if p.get('open')); PX = {p['id']: p for p in L.P}; r0, u0, _ = poll(P0); top0 = max(r0, key=r0.get)
SAY = dict(nov=['Nobody is near the 50% it takes to win outright.', f'{pc(P0["un"])} of voters aren’t sure yet. If no one tops 50% on Feb. 23, the top two go to a runoff.'],
           nov2=['Second choices look different.', 'The 679 voters who named someone were also asked for a backup. In a runoff, those votes are up for grabs.'],
           dec=['A second pollster finds the same top two.', 'Its write-ups don’t give the margin of error, so small gaps here may not mean much.'],
           sep=['In September, a third of voters weren’t sure.', 'This was before the ballot was set. It asked about two people who aren’t on it, and not about five who are.'])
assert len(set(N) - set(PX['sep']['r'])) == 5 and len(PX['dec']['r']) == 8
def pfacts(p): return f'<dt>Who ran it</dt><dd>{e(p["by"])}</dd><dt>Who paid</dt><dd>{e(p["paid"])}</dd><dt>Who was asked</dt><dd>{e(p["asked"])}</dd><dt>When</dt><dd>{e(p["when"])}</dd><dt>Margin of error</dt><dd>{glue(p["margin"], "".join(src(x) for x in p["src"].split()))}</dd>'
POLLS = f"""<section class="mc po" id="po"><div class="pch"><div class="ask" id="pt" role="group" aria-label="Pick a poll">{''.join(f'<button type="button" data-p="{p["id"]}" aria-pressed="{"true" if p is P0 else "false"}">{p["tab"]}</button>' for p in L.P)}</div>
<div id="ps" aria-live="polite"><h2>{SAY["nov"][0]}</h2><p class="bd">{SAY["nov"][1]}</p></div>
<div class="sc-seg" id="pw" role="group" aria-label="Which choice"><button type="button" data-v="1" aria-pressed="true">First choice</button><button type="button" data-v="2" aria-pressed="false">Second choice</button></div>
<div class="pax" aria-hidden="true"><span></span><span class="pal"><b>50% wins outright</b></span><span></span></div>
<ol class="pl" id="pl">{prow('Not sure', u0, None, ' class="ns"')}{''.join(prow(k, v, P0['moe']) for k, v in sorted(r0.items(), key=lambda x: (-x[1], ORD.index(x[0]))))}</ol><p class="nt" id="pn">The lighter part is the margin of error. The real number could be anywhere in it.</p></div>
<div class="pin"><dl class="pf0" id="pd">{pfacts(P0)}</dl><div class="own"><b>How much should you trust a poll?</b><span>{glue(L.THEN[0], src(L.THEN[1]))}</span></div>
<details class="old"><summary>Polls we left out</summary><ul class="ch">{''.join(f'<li><b>{e(d)}</b><span>{e(t)}</span></li>' for d, t in L.OLD)}</ul><p class="nt">We found these on a list kept by <a href="{L.SRC['pcheck'][1]}" target="_blank" rel="noopener">PollCheck</a> and in news reports. We don’t average polls.</p></details></div></section>"""
def pdat(p, second=False): r, un, rest = poll(p, second); return dict(r=r, u=un, o=rest, m=None if second else p['moe'], s=SAY[p['id'] + ('2' if second else '')])
PD = js({p['id']: dict(f=pfacts(p), a=pdat(p), b=pdat(p, True) if 'r2' in p else None, n=['Not asked about: ' + lst([lnm(k) for k in ORD if k not in p['r']]) + '.' if p['id'] == 'sep' else '', p.get('rest', 0) and len(N) - len(p['r'])]) for p in L.P})
# ---- the debates: what's next on the main page, everything on /mayor/debates/
WD = 'Mon. Tues. Wed. Thurs. Fri. Sat. Sun.'.split(); import datetime as DT; dow = lambda d: WD[DT.date.fromisoformat(d).weekday()]
soon = lambda u: f'<li data-d="{u["day"]}"><a href="/mayor/debates/#{u["id"]}"><b>{short(u["day"])}</b><span class="dn">{e(u["n"])}</span><span class="dw">{e(u["t"])}</span>' + (f'<span class="dw">{e(B.SHORTWHO[u["id"]])}</span>' if B.SHORTWHO[u['id']] else '') + '<em class="dl"></em></a></li>'
DEB = f"""<section class="mc db" id="db"><ol class="ds" id="ds">{''.join(soon(u) for u in B.UP)}</ol>
<a class="dx" href="/mayor/debates/#said"><img src="/shape/art/icons/m_vs.webp" alt="" width="84" height="84"><span><b>What they said on Nov. 12</b><span>Nine candidates on schools, crime, housing and more</span></span><svg class="go" viewBox="0 0 10 16" aria-hidden="true"><path d="m2 2 6 6-6 6"/></svg></a></section>"""
def ics(u):
    z = lambda t: (DT.datetime.fromisoformat(f'{u["day"]}T{t}') + DT.timedelta(hours=6)).strftime('%Y%m%dT%H%M%SZ'); q = lambda t: t.replace('\\', '\\\\').replace(',', '\\,').replace(';', '\\;')
    return '\r\n'.join(['BEGIN:VCALENDAR', 'VERSION:2.0', 'PRODID:-//Shape Chicago//Race for mayor//EN', 'BEGIN:VEVENT', f'UID:{u["id"]}-2027@shapechicago.city', f'DTSTAMP:20261226T180000Z', f'DTSTART:{z(u["a"])}', f'DTEND:{z(u["b"])}', f'SUMMARY:{q(u["cal"])}', f'LOCATION:{q(u.get("loc", u["at"]))}', f'DESCRIPTION:{q(u["see"] + ". " + B.SRC[u["id"]][1])}', 'BEGIN:VALARM', 'TRIGGER:-PT1H', 'ACTION:DISPLAY', f'DESCRIPTION:{q(u["cal"])}', 'END:VALARM', 'END:VEVENT', 'END:VCALENDAR', ''])
UPC = lambda u: f"""<li class="mc" id="{u['id']}" data-d="{u['day']}"><div class="dd"><b>{short(u['day'])}</b><span>{dow(u['day'])}</span><em class="dl"></em></div><div><h3>{e(u['n'])}</h3><dl class="bg"><dt>Time</dt><dd>{e(u['t'])}</dd><dt>Who</dt><dd>{e(u['who'])}</dd><dt>Where</dt><dd>{e(u['at'])}</dd><dt>Watch</dt><dd>{e(u['see'])}</dd></dl><p class="mo"><a class="sc-btn primary" href="/mayor/debates/{u['id']}.ics">Add to my calendar</a><a class="sc-btn" href="{e(B.SRC[u['id']][1])}" target="_blank" rel="noopener">{e(u['go'])}</a></p></div></li>"""
SAID = ''.join(f"""<section class="mc" id="said"><h2>What they said on {short(x['day'])}</h2><p class="bd">{glue(x['lede'], src(x['src']))}</p><div class="iss">{''.join(f'<section><h3><img src="/shape/art/icons/{ic}.webp" alt="" width="64" height="64">' + (f'<a href="/mayor/#{i}">{e(h)}</a>' if i else f'<span>{e(h)}</span>') + '</h3><ul>' + ''.join(f'<li><a class="nmk" href="/mayor/{k}/" translate="no">{e(last(k))}</a><span>{e(w)}</span></li>' for k, w in sorted(LL, key=lambda q: ORD.index(q[0]))) + '</ul></section>' for i, h, ic, LL in x['said'])}</div><p class="none">{x['out']}</p></section>""" for x in B.PAST)
# what no debate has settled: how many of the 14 we found nothing from, on each issue
NOP = sorted(((sum(1 for k in N if not d.get(k) and not R.X.get(i, {}).get(k)), i) for i, _, _, d, _, _ in IT), key=lambda x: -x[0])
ASKED = f"""<section class="mc"><h2>What we haven’t heard yet</h2><p class="bd">On {e(SHORT[NOP[0][1]].lower() if NOP[0][1] != 'cta' else 'the CTA')}, we found nothing from {NOP[0][0]} of the 14. Each bar shows how many of them we found no plan or position from.</p><ul class="br al an">{''.join(f'<li><a href="/mayor/#{i}">{e(SHORT[i])}</a><span class="gb"><i style="width:{100 * n / len(N):.0f}%"></i></span><em>{n} of 14</em></li>' for n, i in NOP)}</ul><p class="none">We read their sites, interviews and questionnaires through Dec. 26. Tap an issue for what the others said.</p></section>"""
# ---- money out: what each campaign has spent, has left and owes (from the quarterly reports), and what we know it bought
if CA:
    left = sorted(((CA[k]['left'], k) for k in N), reverse=True); rest_ = sum(v for v, _ in left[1:]); asof = max(CA[k]['asof'] for k in N); late = [k for k in ORD if CA[k]['asof'] != asof]; OUTS = {k: v for k, v in (F.get('outside') or {}).items() if v[0] or v[1]}
    OUTL = (f'{lst([f"{usd(v[0])} to help {lnm(k)}" for k, v in OUTS.items() if v[0]] + [f"{usd(v[1])} against {lnm(k)}" for k, v in OUTS.items() if v[1]])}. We found nothing for or against anyone else.' if OUTS else 'None reported so far.')
    SPENT = f"""<section class="mc sp" id="spent"><div><div class="ask" id="sk" role="group" aria-label="What to show"><button type="button" data-v="left" aria-pressed="true">Money left</button><button type="button" data-v="spent" aria-pressed="false">Spent so far</button><button type="button" data-v="owes" aria-pressed="false">Owed</button></div>
<h2 id="sh" aria-live="polite">{lnm(left[0][1])} has {usd(left[0][0])} left{f". The other 13 have {usd(rest_)} between them." if left[0][0] > rest_ else ", the most of the 14."}</h2><div class="frs" id="sr"></div><p class="none" id="sz"></p><p class="nt">These numbers run through {dd(asof)}{f", or {dd(CA[late[0]]['asof'])} for " + lst([lnm(k) for k in late]) if late else ""}. Money raised since then isn’t in here. <a href="https://www.publicgoodpolicy.org/who-is-funding-the-27-mayoral-race" target="_blank" rel="noopener">Institute for the Public Good</a></p></div>
<div class="bt"><h3>What it bought</h3><ul class="bl"><li><img src="/shape/art/icons/m_tv.webp" alt="" width="64" height="64"><span><b translate="no">Giannoulias</b> spent $5.7 million from July to September, mostly on TV ads{src('burn')}</span></li><li><img src="/shape/art/icons/m_door.webp" alt="" width="64" height="64"><span><b translate="no">Johnson</b> spent most of his in those months on consultants for his ground game, the people who meet voters in person. About $25,000 went to online ads and video{src('burn')}</span></li><li><img src="/shape/art/icons/m_fund.webp" alt="" width="64" height="64"><span><b>Outside groups</b> have spent {OUTL}<a class="sl" href="https://illinoissunshine.org/mayoral-races/" target="_blank" rel="noopener" title="Illinois Sunshine" aria-label="Source: Illinois Sunshine">{ARROW}</a></span></li></ul><p class="none">We couldn’t find a breakdown for the other 12.{' The next reports are due Jan. 15.' if asof == '2026-09-30' else ''}</p></div></section>"""
else: SPENT = ''
T = 'Who’s running for mayor of Chicago?'; DESC = 'All 14 candidates for mayor of Chicago: their background, record, plans, endorsements and money, side by side. The polls, the debates and where to vote.'
HEAD = lambda T, DESC, at, og='mayor', more='', body='': f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<link rel="icon" href="/shape/icon.svg" type="image/svg+xml"><link rel="icon" href="/favicon.ico" sizes="32x32"><link rel="apple-touch-icon" href="/shape/icon-180.png"><link rel="manifest" href="/site.webmanifest"><script src="/shape/guard.js"></script><meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{T} · Shape Chicago</title>
<meta name="description" content="{DESC}"><meta property="og:title" content="{T}"><meta property="og:description" content="{DESC}"><meta property="og:image" content="https://shapechicago.city/shape/art/og-{og}.jpg"><meta name="twitter:card" content="summary_large_image">
<link rel="canonical" href="https://shapechicago.city{at}">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Instrument+Sans:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/shape/shape.css"><link rel="stylesheet" href="/mayor/mayor.css">{more}
<script src="/shape/shape.js" defer></script>
</head>
<body class="my"{body}>
{header}
<main class="sc-main">
'''
open(P('mayor', 'index.html'), 'w').write(HEAD(T, DESC, '/mayor/') + f'''<div id="all">
<div class="sc-pghead"><div><p class="sc-trail"><a href="/">Home</a> › <a href="/progress/">Progress</a> › Race for mayor</p><h1>{T}</h1><p class="sc-lede">Fourteen people are on the ballot. Here’s who they are, what they’d do and who’s behind them.</p><p class="sc-updated">Checked Dec. 26, 2026 · money through {dd(F["last"])}</p></div><img class="sc-pgart" src="/shape/art/mayor.webp" alt="A ballot box"></div>
<nav class="mj" aria-label="On this page"><a href="#who">Who’s running</a><a href="#compare">Compare</a><a href="#polls">Polls</a><a href="#debates">Debates</a><a href="#backing">Who’s backing them</a><a href="#vote">Where to vote</a></nav>
<h2 class="h14" id="who">Who’s running</h2><p class="sub14">In ballot order. Tap a name for their background, record, plans and backers.</p>
{WHO}
{WRITE}
{BRIEF}
<h2 class="h14" id="compare">Compare them</h2>
{COMPARE}
<h2 class="h14" id="polls">Polls</h2>
{POLLS}
<h2 class="h14" id="debates">Debates</h2>
{DEB}
<h2 class="h14" id="backing">Who’s backing them</h2>
{ENDS}
{FLOWCARD}
<h2 class="h14" id="vote">Where to vote</h2>
{VOTE}
<a class="mc dx" href="/ballot/"><img src="/shape/art/icons/m_vote.webp" alt="" width="60" height="60"><span><b>What else is on your ballot?</b><span>Your alderperson, police district council and the yes-or-no questions, by address.</span></span></a>
<section class="mf"><details><summary>How we did this</summary><ul class="how"><li>Candidates are in the order the elections board put them on the ballot. Plans come from their own sites, interviews and questionnaires. Backgrounds come from their sites and news profiles, and we leave out family, age and health.</li><li>We list a write-in when their campaign, their own site or a news report says they’re running as one, as of {Y.WI_CHECKED}. We haven’t looked into their backgrounds or plans.</li><li>Endorsements come from each campaign’s own list or a news report, read Dec. 26, 2026. A campaign can list someone we couldn’t confirm. A gift isn’t an endorsement, and we don’t list private people.</li><li>The polls are the ones that asked Chicago voters whom they’d pick for mayor since people began running. Percentages are rounded. We work out the margin for each number from the one the pollster published, which is for a number near 50%.</li><li>Voting sites, dates and hours come from the <a href="{V["url"]}" target="_blank" rel="noopener">Chicago Board of Elections</a>, last read {dd(V["date"])}. Distances are straight lines. Your address and location stay on your device.</li><li>Campaign money comes from reports filed with the state, sorted by type of giver by the Institute for the Public Good. It starts the day after the 2023 election for mayor, so it includes money raised for other offices. Unions, businesses and political groups are named as they were reported. People aren’t, and neither are law firms or businesses that carry a person’s full name. Loans may be from the candidate, family or others. We leave out interest and refunds, so our totals run up to 6% below Illinois Sunshine’s. <span translate="no">Cardenas</span>’s is higher because we count both of his committees.</li><li>“Deals with City Hall” means one of three things: a labor contract covering <a href="{hall.CBA}" target="_blank" rel="noopener">city workers</a>, at least $20,000 <a href="{hall.PAY}" target="_blank" rel="noopener">paid</a> under a city contract since April 2023, or a <a href="{hall.LOB}" target="_blank" rel="noopener">registered lobbyist</a> since 2023. We matched names by hand. Law firms the city has paid are left out, because a settlement goes to the client’s lawyer first. Projects are often filed under a company made for that one building, so some ties won’t show.</li><li>“Groups” are the unions, companies, trade groups and political funds named in the reports. Money <span translate="no">Quigley</span> moved over from his fund for Congress is counted under political funds.</li><li>On each person’s page, a line is our short version of something they said or did, with a link to the original. There are at most three an issue. “Nothing found” doesn’t mean they have no opinion. Last read {CHECKED}.</li><li>People are in ballot order, except in the money charts, where the largest amount comes first. The names come from the <a href="https://cboeprod.blob.core.usgovcloudapi.net/prod/2026-12/Candidate%20List_20261222-1.pdf" target="_blank" rel="noopener">Board of Elections’ list of Dec. 22</a>. Challenges could still take names off.</li><li>We don’t endorse or score anyone, and no campaign has paid for or reviewed this page.</li><li>Joe Holberg’s answer on the employer tax comes from <a href="https://playpotus.com/il/chicago/joe-holberg" target="_blank" rel="noopener">a candidate guide</a> that quotes The Real Deal. We couldn’t open the original.</li></ul></details>
<p class="fix">Something wrong or missing? Write to <a href="mailto:hello@shapechicago.city?subject=Race%20for%20mayor">hello@shapechicago.city</a> with a link.</p></section>
</div>
<div id="one" hidden></div>
</main>
<footer class="sc-foot" data-sc-foot>Not affiliated with the City of Chicago.</footer>
<script id="md" type="application/json">{D}</script>
<script id="fd" type="application/json">{FLOW}</script>
<script id="vd" type="application/json">{js(dict(s=V["s"], ok=V["same"], u=V["url"]))}</script>
<script id="pj" type="application/json">{PD}</script>
<script src="/shape/addr.js"></script><script src="/mayor/mayor.js"></script><script src="/mayor/polls.js"></script><script src="/mayor/flow.js"></script><script src="/mayor/vote.js"></script>
</body>
</html>
''')
os.makedirs(P('mayor', 'money'), exist_ok=True); T2 = 'Campaign money'; DESC2 = 'Who gave to Chicago’s candidates for mayor, by name and amount, and what each campaign has spent and has left.'
open(P('mayor', 'money', 'index.html'), 'w').write(HEAD(T2, DESC2, '/mayor/money/') + f'''<div class="sc-pghead"><div><p class="sc-trail"><a href="/">Home</a> › <a href="/progress/">Progress</a> › <a href="/mayor/">Race for mayor</a> › Campaign money</p><h1>{T2}</h1><p class="sc-lede">Who gave to each campaign, and what’s been spent.</p></div><img class="sc-pgart" src="/shape/art/race.webp" width="1207" height="731" alt="A ballot box between stacks of coins"></div>
{'<nav class="mj" aria-label="On this page"><a href="#in">Who gave</a><a href="#out">What’s been spent</a></nav>' if SPENT else ''}
<h2 class="h14" id="in">Who gave</h2>
{FUND}
<div class="pair">{TALKS}{GIVE}</div>
{'<h2 class="h14" id="out">What’s been spent</h2>' if SPENT else ''}
{SPENT}
<section class="mf"><details><summary>How we did this</summary><ul class="how"><li>Campaign money comes from reports filed with the state, sorted by type of giver by the Institute for the Public Good. It starts the day after the 2023 election for mayor, so it includes money raised for other offices. Unions, businesses and political groups are named as they were reported. People aren’t, and neither are law firms or businesses that carry a person’s full name. Loans may be from the candidate, family or others. We leave out interest and refunds, so our totals run up to 6% below Illinois Sunshine’s. <span translate="no">Cardenas</span>’s is higher because we count both of his committees.</li><li>“Deals with City Hall” means one of three things: a labor contract covering <a href="{hall.CBA}" target="_blank" rel="noopener">city workers</a>, at least $20,000 <a href="{hall.PAY}" target="_blank" rel="noopener">paid</a> under a city contract since April 2023, or a <a href="{hall.LOB}" target="_blank" rel="noopener">registered lobbyist</a> since 2023. We matched names by hand. Law firms the city has paid are left out, because a settlement goes to the client’s lawyer first. Projects are often filed under a company made for that one building, so some ties won’t show.</li><li>What’s been spent, what’s left and what’s owed come from the state’s quarterly reports, as read by the Institute for the Public Good. Spending starts after the 2023 election for mayor, so for some it includes running for or holding another office.</li></ul></details>
<p class="fix">Something wrong or missing? Write to <a href="mailto:hello@shapechicago.city?subject=Race%20for%20mayor">hello@shapechicago.city</a> with a link.</p></section>
</main>
<footer class="sc-foot" data-sc-foot>Not affiliated with the City of Chicago.</footer>
<script id="md" type="application/json">{js(dict(MD, h=HF, ce=hall.END))}</script>
<script src="/mayor/mayor.js"></script>
</body>
</html>
''')
# ---- /mayor/<key>/: one person. The page carries only that person's part of the data; mayor.js draws it, with their campaign's own plan on top once it's published
def mine(k):
    st = {i: d.get(k) for i, _, _, d, _, _ in IT}; used = set()
    walk = lambda o: used.update(w for w in o.split() if w in S) if isinstance(o, str) else [walk(x) for x in (o.values() if isinstance(o, dict) else o)] if isinstance(o, (dict, list, tuple)) else None
    q = dict(x={i: {k: v[k]} for i, v in R.X.items() if k in v}, d={k: Y.REC[k]}, b={k: Y.BG[k]}, e={k: Y.BACK[k]} if k in Y.BACK else {}); walk(q); walk([v for v in st.values() if v])
    one = lambda key: {k: MD[key][k]} if MD.get(key) and k in MD[key] else {}
    return js(dict(ph=ph, c=MD['c'], f=one('f'), g=[[a, b, {k: c[k]}] for a, b, c in MD['g'] if c.get(k, 0) > 0], w=one('w'), p=one('p'), o=one('o'), u=one('u'), n=one('n'), m=one('m') or None, s={x: S[x] for x in S if x in used}, i=[[a, b, c, {k: d[k]} if d.get(k) else {}, f, g] for a, b, c, d, f, g in IT], ch={k: CHP[k]} if k in CHP else {}, **q))
for k in ORD:
    os.makedirs(P('mayor', k), exist_ok=True); c = next(c for c in MD['c'] if c[0] == k); D4 = f'{N[k]} is running for mayor of Chicago: background, record, plans, endorsements and campaign money.'
    open(P('mayor', k, 'index.html'), 'w').write(HEAD(e(N[k]), e(D4), f'/mayor/{k}/', more='<link rel="stylesheet" href="/campaign/plan.css">', body=f' data-who="{k}"') + f'''<div class="sc-pghead"><div><p class="sc-trail"><a href="/">Home</a> › <a href="/progress/">Progress</a> › <a href="/mayor/">Race for mayor</a> › <span translate="no">{e(N[k])}</span></p>{pic(k, 96)}<h1 translate="no">{e(N[k])}</h1><p class="sc-lede"><span>{e(c[2])}</span>. {f'<a href="{e(c[3])}" target="_blank" rel="noopener">Campaign site</a>' if c[3] else "We didn’t find a campaign site."}</p>
<label class="cw"><span>Compare with</span><select id="cw"><option value="">Pick someone</option>{"".join(f'<option value="{x}" translate="no">{e(N[x])}</option>' for x in ORD if x != k)}</select></label></div><img class="sc-pgart" src="/shape/art/mayor.webp" alt=""></div>
<div id="me"></div>
<section class="mf"><details><summary>How we did this</summary><ul class="how"><li>If a campaign sends us its own plan, it goes at the top, as they wrote it. The form is the same for all 14.</li><li>Everything else is from their own site, interviews, questionnaires, public records and news reports, each with its source. We leave out family, age and health.</li><li>Money comes from reports filed with the state through {dd(F["last"])}, as sorted by the Institute for the Public Good. We don’t name people who gave.</li></ul></details>
<p class="fix">Something wrong or missing? Write to <a href="mailto:hello@shapechicago.city?subject=Race%20for%20mayor">hello@shapechicago.city</a> with a link.</p></section>
</main>
<footer class="sc-foot" data-sc-foot>Not affiliated with the City of Chicago.</footer>
<script id="md" type="application/json">{mine(k)}</script>
<script src="/mayor/mayor.js"></script>
</body>
</html>
''')
# ---- /mayor/debates/
os.makedirs(P('mayor', 'debates'), exist_ok=True); T3 = 'Debates and forums'; DESC3 = 'When Chicago’s candidates for mayor debate, how to watch, and what each one said at the last forum.'
for f_ in os.listdir(P('mayor', 'debates')):
    if f_.endswith('.ics'): os.remove(P('mayor', 'debates', f_))
for u in B.UP: open(P('mayor', 'debates', u['id'] + '.ics'), 'w', newline='').write(ics(u))
open(P('mayor', 'debates', 'index.html'), 'w').write(HEAD(T3, DESC3, '/mayor/debates/', 'debates') + f'''<div class="sc-pghead"><div><p class="sc-trail"><a href="/">Home</a> › <a href="/progress/">Progress</a> › <a href="/mayor/">Race for mayor</a> › Debates</p><h1>{T3}</h1><p class="sc-lede">When to watch, and what they’ve said so far.</p></div><img class="sc-pgart" src="/shape/art/debate.webp" width="1207" height="646" alt="Five speakers on a stage in front of an audience"></div>
<h2 class="h14" id="next">Coming up</h2>
<ol class="up" id="ds">{''.join(UPC(u) for u in B.UP)}</ol>
<h2 class="h14">So far</h2>
{SAID}
{ASKED}
<section class="mf"><details><summary>How we did this</summary><ul class="how"><li>Dates, times and guests come from each host’s own page, last read Dec. 26, 2026. Plans change, so check before you go.</li><li>What people said comes from news reports, in our words. We’ll add each debate after it happens. We don’t say who won.</li></ul></details>
<p class="fix">Something wrong or missing? Write to <a href="mailto:hello@shapechicago.city?subject=Race%20for%20mayor">hello@shapechicago.city</a> with a link.</p></section>
</main>
<footer class="sc-foot" data-sc-foot>Not affiliated with the City of Chicago.</footer>
<script src="/mayor/polls.js"></script>
</body>
</html>
''')
print('law firms counted, not named:', len(OUT_), OUT_)
print(sum(len(l) for *_, d in I for l in d.values()), 'statements', 'sites', W and W['date'], 'money', F['date'])
