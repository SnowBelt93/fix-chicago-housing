"""/ballot/: what's on your ballot (owner, Dec. 28, 2026: yes to an address lookup of every race, who's running in each ward beside the ward's record, and what each job does).
One page, in ballot order: mayor, clerk, treasurer, alderperson, police district council, the yes-or-no questions. Every candidate is treated the same: ballot order, name and status only, no scores and no pick.
Reads names.py (the board's list), questions.py, areas.json (areas.py), the ward record and the voting sites.   python3 tools/elections/page.py"""
import html, json, math, os, re, sys
H = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(H)); sys.path[:0] = [H, os.path.join(ROOT, 'tools', 'site'), os.path.join(ROOT, 'tools', 'mayor')]
from nav import nav_for
from data import C
import names as N, places
from questions import Q
P = lambda *a: os.path.join(ROOT, *a); e = html.escape; js = lambda o: json.dumps(o, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
LIST = 'https://cboeprod.blob.core.usgovcloudapi.net/prod/2026-12/Candidate%20List_20261222-1.pdf'; LOOK = 'https://chicagoelections.gov/voting/your-voter-information'
WB = 'https://www.wbez.org/stories/what-does-the-city-clerk-do-anyway/3cb1749b-fee0-4f83-bf81-e9b821fabd55'
JOB = {   # icon, title, one line, what it's in charge of, what it isn't, term, sources
 'mayor': ('b_civic', 'Mayor', 'Runs the city’s departments, writes the budget each fall and picks who leads the police.', ['Writing the budget', 'Picking the heads of departments, such as the police superintendent'], ['Passing the budget or a law. That takes the City Council.', 'The schools. An elected board takes over in January 2027.'], 'Four years, with no limit on terms', [('WBEZ', WB), ('Chalkbeat on the school board', 'https://www.chalkbeat.org/chicago/2026/11/21/mayoral-control-of-chicago-public-schools-ends/')]),
 'clerk': ('permits', 'City clerk', 'Keeps the city’s records and sells city stickers.', ['Laws and records from the City Council', 'City stickers and residential parking permits', 'The city’s ID card and dog registration'], ['City laws. The clerk keeps them but doesn’t vote on them.'], 'Four years, with no limit on terms', [('City Clerk', 'https://www.chicityclerk.com/about-office-city-clerk'), ('WBEZ', WB)]),
 'treasurer': ('m_fund', 'City treasurer', 'Manages the city’s cash and investments.', ['The city’s bank accounts and investments', 'A seat on the boards that invest workers’ pensions'], ['Taxes and spending. The mayor and City Council decide those.'], 'Four years, with no limit on terms', [('WBEZ', 'https://www.wbez.org/stories/what-does-chicagos-city-treasurer-do/9a04f87b-d948-49b5-bb40-216a83e85e42')]),
 'alder': ('m_door', 'Alderperson', 'Votes on the budget and city laws, and has the most influence over what gets built in the ward.', ['One of 50 votes on the budget, city laws and the mayor’s picks', 'Zoning changes in the ward', '$1.5 million a year for the ward’s streets and sidewalks', 'Help with city services such as potholes and snow'], ['City departments. They answer to the mayor.'], 'Four years, with no limit on terms', [('WBEZ', WB), ('City money', '/progress/capital/')]),
 'police': ('m_police', 'Police district council', 'Three people who meet with neighbors and police commanders every month.', ['A public meeting on policing at least once a month', 'Neighborhood safety programs with the district commander', 'Nominating people for the city’s police oversight commission'], ['Police officers, budgets or discipline'], 'Four years, and no more than 12 years in all', [('City law on district councils', 'https://codelibrary.amlegal.com/codes/chicago/latest/chicago_il/0-0-0-2693661'), ('WBEZ', WB)]),
 'ask': ('b_people', 'Yes-or-no questions', 'They ask for your opinion. The result doesn’t change a law.', [], [], '', []),
}
W = json.load(open(P('wards', 'data', 'wards.json')))['wards']; M = {r[0]: r for r in json.load(open(P('wards', 'data', 'menu.json')))['rows']}
def flip(n): a = n.split(', '); return (a[1] + ' ' + a[0]) if len(a) == 2 else n
plain = lambda t: re.sub(r'[^a-z]', '', re.sub('[áàä]', 'a', re.sub('[éè]', 'e', re.sub('í', 'i', re.sub('[óö]', 'o', t.lower())))))
wd = {}
for w in W:
    n = w['w']; last = w['ald']['name'].split(',')[0].replace(' Jr.', ''); now = [i for i, x in enumerate(N.W[n]) if plain(last) in plain(x[0])]; first = plain(w['ald']['name'].split(', ')[1].split(' ')[0])[:3]
    if len(now) > 1: now = [i for i in now if plain(N.W[n][i][0]).startswith(first)]
    assert len(now) < 2, (n, now); t = w['term']; wd[n] = [N.W[n], now[0] if now else -1, w['ald']['name'].split(',')[0], w['permits']['homes'], t['up'] + t['down'] + t['pd'] + t['same'] + t['other'], round(M[n][2])]
MO = 'Jan. Feb. March April May June July Aug. Sept. Oct. Nov. Dec.'.split()
OPEN = [n for n, x in wd.items() if x[1] < 0]; assert len(OPEN) == 3, OPEN
V = places.sites(quiet=True); DAY = f"{MO[int(V['date'][5:7]) - 1]} {int(V['date'][8:10])}, {V['date'][:4]}"
DATA = dict(w={str(k): v for k, v in wd.items()}, p={str(k): v for k, v in N.D.items()}, q=[[q['t'], q['yes'], {str(k): v for k, v in q['where'].items()}, list(q.get('go', []))] for q in Q], s=V['s'], ok=V['same'], u=V['url'], jobs={k: [v[1], v[3], v[4], v[5], v[6]] for k, v in JOB.items() if v[3]})
NOW = '<em>Incumbent</em>'; nm = lambda L, now: ''.join(f'<li><span translate="no">{e(n)}</span>{NOW if i == now else ""}{"<em>Challenged</em>" if c else ""}</li>' for i, (n, c) in enumerate(L))      # clerk and treasurer: the first name on each list holds the office
assert N.CLERK[0][0].endswith('Valencia') and N.TREAS[0][0].endswith('Ervin')
def card(k, sub, body, id_=''): i, t, line, *_r = JOB[k]; ib = f' <button class="ib" type="button" data-job="{k}" aria-label="What the {e(t.lower())} does">i</button>' if _r[0] else ''; return f'<details id="b-{k}"><summary><img src="/shape/art/icons/{i}.webp" alt="" width="60" height="60"><span class="rt"><b>{t}</b><span id="s-{k}">{sub}</span></span></summary><div class="rb"><p class="jb">{line}{ib}</p><div class="bb"{id_}>{body}</div></div></details>'
# where to vote: the nearest of the board's early voting sites and vote centers, which any Chicago voter may use. The assigned polling place comes only from the board's own lookup
KX = math.cos(math.radians(41.85)); SC = 300 / (.425 * KX); XY = lambda lo, la: (round((lo + 87.945) * KX * SC, 1), round((42.03 - la) * SC, 1))
STAR = 'M12 1 L14.4 7.84 L21.53 6.5 L16.8 12 L21.53 17.5 L14.4 16.16 L12 23 L9.6 16.16 L2.47 17.5 L7.2 12 L2.47 6.5 L9.6 7.84 Z'
VOTE = f"""<details id="where"><summary><img src="/shape/art/icons/m_vote.webp" alt="" width="60" height="60"><span class="rt"><b>Where to vote</b><span id="s-where">Early voting starts Jan. 21 downtown</span></span></summary><div class="rb vt"><div><p class="bd">Any Chicago voter can use any of these {len(V['s'])} places, wherever you live in the city.</p>
<ol class="vo" id="vo" aria-live="polite"></ol><div id="hrs"></div>
<div class="own"><b>Want your own polling place?</b><span>On Election Day you can also vote at the one assigned to your address. Only the elections board can tell you which it is.</span><p class="mo"><a class="sc-btn" href="{LOOK}" target="_blank" rel="noopener">Check with the elections board</a><a class="sc-btn" href="https://chicagoelections.gov/voting" target="_blank" rel="noopener">Register to vote</a></p></div></div>
<div><div class="vm" role="img" aria-label="Map of the places to vote early"><img src="/shape/map/under.svg" alt="" width="1200" height="1480" loading="lazy"><img src="/shape/map/over.svg" alt="" width="1200" height="1480" loading="lazy"><svg id="vz" viewBox="0 0 300 370">{''.join('<circle cx="%s" cy="%s" r="3.1"/>' % XY(v[3], v[4]) for v in V['s'])}</svg></div>
<p class="vk"><span><i></i>A place to vote early</span><span id="vk1" hidden><i class="on"></i>The three nearest you</span><span id="vk2" hidden><svg viewBox="0 0 24 24" aria-hidden="true"><path d="{STAR}"/></svg>You</span></p></div></div></details>"""
hd = open(P('press', 'index.html')).read(); header = re.sub(r'<nav class="sc-nav".*?</nav>', lambda m: nav_for('/mayor/'), re.search(r'<header class="sc-head">.*?</header>', hd, re.S).group(0), flags=re.S)
MAY = ''.join(f'<li><a href="/mayor/{c[0]}/" translate="no">{e(c[1])}</a>{NOW if c[0] == "johnson" else ""}</li>' for c in C)
T = 'What’s on your ballot?'; DESC = 'Type a Chicago address to see every race and question on your Feb. 23, 2027 ballot, who’s running and what each job does.'
qs = lambda q: f'<li><b>{e(q["t"])}</b><span><i>Yes:</i> {e(q["yes"])}</span></li>'
opt = ''.join(f'<option value="{n}">Ward {n}</option>' for n in range(1, 51))
os.makedirs(P('ballot'), exist_ok=True)
open(P('ballot', 'index.html'), 'w').write(f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<link rel="icon" href="/shape/icon.svg" type="image/svg+xml"><link rel="icon" href="/favicon.ico" sizes="32x32"><link rel="apple-touch-icon" href="/shape/icon-180.png"><link rel="manifest" href="/site.webmanifest"><script src="/shape/guard.js"></script><meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{T} · Shape Chicago</title>
<meta name="description" content="{DESC}"><meta property="og:title" content="{T}"><meta property="og:description" content="{DESC}"><meta property="og:image" content="https://shapechicago.city/shape/art/og-ballot.jpg"><meta name="twitter:card" content="summary_large_image">
<link rel="canonical" href="https://shapechicago.city/ballot/">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Instrument+Sans:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/shape/shape.css"><link rel="stylesheet" href="/ballot/ballot.css">
<script src="/shape/shape.js" defer></script>
</head>
<body class="bal">
{header}
<main class="sc-main">
<div class="sc-pghead"><div><p class="sc-trail"><a href="/">Home</a> › <a href="/mayor/">Race for mayor</a> › Your ballot</p><h1>{T}</h1><p class="sc-lede">Chicago votes on Tuesday, Feb. 23. Enter your address to see every race and question on your ballot.</p></div><img class="sc-pgart" src="/shape/art/ballot.webp" alt="A paper ballot and a pencil"></div>
<div class="bg2">
<aside class="ba"><form id="bf"><label for="va">Type your address</label><div class="br"><div class="bi"><input id="va" type="text" placeholder="2300 N Milwaukee Ave" autocomplete="off"><div id="vs"></div></div><button class="sc-btn primary" type="submit">Show my ballot</button></div><button type="button" class="tx" id="vg">Use my location</button><p class="hint" id="vh" role="status"></p><p class="or"><span>or</span></p><label for="vw">Choose your ward</label><select id="vw"><option value="">Pick a ward</option>{opt}</select></form>
<div class="me" id="me" hidden></div>
</aside>
<div class="sc-rows">
{card('mayor', f'Pick 1 of {len(C)}', f'<ol class="nm two">{MAY}</ol><p class="mo"><a href="/mayor/#compare">Compare candidates</a><a href="/mayor/#write-in">Write-in candidates</a></p>')}
{card('clerk', 'One person is running.', f'<ol class="nm n1">{nm(N.CLERK, 0)}</ol>')}
{card('treasurer', f'Pick 1 of {len(N.TREAS)}', f'<ol class="nm">{nm(N.TREAS, 0)}</ol>')}
{card('alder', 'Add your address to see who’s running', '<p class="nt">Add your address to see who’s running in your ward.</p>', ' id="ba"')}
{card('police', 'Add your address to see who’s running', '<p class="nt">Add your address to see who’s running in your police district.</p>', ' id="bp"')}
{card('ask', f'{len([q for q in Q if not q["where"]])} for the whole city', f'<ul class="qs" id="bq">{"".join(qs(q) for q in Q if not q["where"])}</ul>')}
{VOTE}
</div></div>
<section class="mf"><details><summary>Methodology and sources</summary><ul class="how"><li>The names and questions come from the <a href="{LIST}" target="_blank" rel="noopener">Board of Elections’ list of Dec. 22, 2026</a>, in ballot order. We left out people the board lists as removed or withdrawn. “Challenged” means someone has asked the board to take that name off, so the list can still change.</li><li>We mark incumbents, except on the police district councils, where we haven’t checked.</li><li>The questions are summarized here. The ballot has the full wording.</li><li>We match your address to the city’s maps of wards, <a href="https://data.cityofchicago.org/d/fthy-xz3r" target="_blank" rel="noopener">police districts</a> and <a href="https://data.cityofchicago.org/d/i8fv-xe4b" target="_blank" rel="noopener">precincts</a>. If you live on a boundary, confirm with the <a href="{LOOK}" target="_blank" rel="noopener">elections board’s lookup</a>.</li><li>Homes permitted cover the last three full years and this one. Zoning changes are since May 2023, when this Council took office. Street funding is what the ward has committed in 2026.</li><li>Voting places, dates and hours come from the <a href="{V["url"]}" target="_blank" rel="noopener">elections board</a>, last read {DAY}. Distances are straight lines.</li><li>We don’t endorse or score anyone.</li></ul></details><p class="fix">To report an error or omission, email <a href="mailto:hello@shapechicago.city?subject=Ballot">hello@shapechicago.city</a>.</p></section>
</main>
<footer class="sc-foot" data-sc-foot>Not affiliated with the City of Chicago.</footer>
<script id="bd" type="application/json">{js(DATA)}</script>
<script src="/shape/addr.js"></script><script src="/ballot/vote.js"></script><script src="/ballot/ballot.js"></script>
</body>
</html>
''')
json.dump({str(k): v[:3] for k, v in wd.items()}, open(P('ballot', 'names.json'), 'w'), ensure_ascii=False, separators=(',', ':'))      # Your ward's card reads this
print('open seats', OPEN, '|', len(DATA['s']), 'voting sites |', os.path.getsize(P('ballot', 'index.html')) // 1024, 'KB')
json.dump({'w': DATA['w'], 'p': DATA['p'], 'q': DATA['q'], 's': DATA['s']}, open(P('ballot', 'all.json'), 'w'), ensure_ascii=False, separators=(',', ':'))      # /address/ reads this: every ward's and police district's races, the questions, the voting sites
