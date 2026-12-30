"""Writes /stories/approved/index.html and scene.json from stories/approved/data.json (tools/stories/approved.py), so every number in the
text comes from the data. Edit the words here, never in the page.   python3 tools/stories/approved_page.py"""
import json, math, os, re, sys, html
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); sys.path.insert(0, os.path.join(ROOT, 'tools', 'site')); from nav import nav_for
P_ = lambda *a: os.path.join(ROOT, *a); D = json.load(open(P_('stories', 'approved', 'data.json'))); R = D['rows']; f = lambda n: f'{n:,}'; pc = lambda a, b: round(100 * a / b)
NEW, OLD, UNC, NO = D['out']; N = D['n']; hn = D['outh'][3]; assert NEW + OLD + UNC + NO == N
no = sorted((r for r in R if r[3] == 3), key=lambda r: -r[2]); big = no[:3]; bigh = sum(r[2] for r in big); assert all(r[6] == 'Near West Side' for r in big) and .45 < bigh / hn < .55
first = next(r for r in R if r[0].startswith('1300-1328 W Lake')); assert first[3] == 3 and first[2] == 593
MON = ['Jan.', 'Feb.', 'March', 'April', 'May', 'June', 'July', 'Aug.', 'Sept.', 'Oct.', 'Nov.', 'Dec.']; day = lambda s: f'{MON[int(s[5:7]) - 1]} {int(s[8:])}, {s[:4]}'
A = D['area']; up, nc, nw = A['Uptown'], A['North Center'], A['Near West Side']; assert up[0] == sum(up) and nc[0] >= .8 * sum(nc)
num = lambda n: ['no', 'one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine', 'ten'][n] if n <= 10 else str(n)
ys = D['year']; yb = lambda y: (ys[y][3], sum(ys[y])); worst = max(ys, key=lambda y: yb(y)[0] / yb(y)[1]); lasty = '2024'

# ---- the drawing: city shapes in the shared map's units, the block around 1300 W. Lake in meters, the circles for the homes view
W = 300; LON0, LAT1 = -87.945, 42.03; K = math.cos(math.radians(41.85)); SC = W / ((-87.52 - LON0) * K); XY = lambda lon, lat: (round((lon - LON0) * K * SC, 2), round((LAT1 - lat) * SC, 2))
M = json.load(open(P_('meta.json')))
def simp(p, tol):
    if len(p) < 3: return p
    (x0, y0), (x1, y1) = p[0], p[-1]; L = math.hypot(x1 - x0, y1 - y0); best, bi = 0, 0
    for i in range(1, len(p) - 1):
        d = abs((x1 - x0) * (y0 - p[i][1]) - (x0 - p[i][0]) * (y1 - y0)) / L if L > 1e-6 else math.hypot(p[i][0] - x0, p[i][1] - y0)
        if d > best: best, bi = d, i
    return [p[0], p[-1]] if best < tol else simp(p[:bi + 1], tol)[:-1] + simp(p[bi:], tol)
city = ''; hl = {}
for ft in M['outlines']['features']:
    g = ft['geometry']
    for poly in (g['coordinates'] if g['type'] == 'MultiPolygon' else [g['coordinates']]):
        d_ = 'M' + ' '.join(f'{x:.1f},{y:.1f}' for x, y in simp([XY(*q[:2]) for q in poly[0]], .25)) + 'Z'; city += d_
        if ft['properties']['name'] in ('Uptown', 'North Center', 'Near West Side'): xs, ys_ = zip(*[XY(*q[:2]) for q in poly[0]]); hl[ft['properties']['name']] = [d_, round((min(xs) + max(xs)) / 2, 1), round((min(ys_) + max(ys_)) / 2, 1)]
un = open(P_('shape', 'map', 'under.svg')).read(); ov = open(P_('shape', 'map', 'over.svg')).read(); dd = lambda s: re.findall(r'd="([^"]*)"', s)
site = (-87.6595, 41.8858); mx = lambda lon, lat: (round((lon - site[0]) * 82900), round((lat - site[1]) * -111320))
bld, st = [], []
for ix in (33, 34, 35, 36):
    for iy in (87, 88, 89):
        x0, y0 = ix / 100 - 88, iy / 100 + 41; T = json.load(open(P_('lot', 'data', 't', f'{ix}_{iy}.json')))
        for b in T['b']:
            q = b[4] if isinstance(b[4], list) else None
            if q:
                p = [mx(x0 + q[i] / 1e6, y0 + q[i + 1] / 1e6) for i in range(0, len(q), 2)]
                if abs(p[0][0]) < 900 and abs(p[0][1]) < 1050: bld.append([v for a in p for v in a])
        for w in json.load(open(P_('street', 'data', 't', f'{ix}_{iy}.json')))['w']:
            q = w[13]; p = [mx(x0 + q[i] / 1e6, y0 + q[i + 1] / 1e6) for i in range(0, len(q), 2)]
            if any(abs(a) < 950 and abs(b) < 1100 for a, b in p): st.append([v for a in p for v in a])
lot = [mx(34 / 100 - 88 + a / 1e6, 41.88 + b / 1e6) for a, b in ((-20, 5626), (1062, 5640), (1062, 5978), (-20, 5964))]
circ = []                                                                     # each empty approval as a circle, area = homes, packed from the middle out
for r in no:
    rr = math.sqrt(r[2]); a = 0.0
    while True:
        d = .32 * a; x, y = d * math.cos(a) * 1.25, d * math.sin(a)
        if all((x - c[0]) ** 2 + (y - c[1]) ** 2 >= (rr + c[2] + .8) ** 2 for c in circ): break
        a += .12 if a < 40 else .05
    circ.append((round(x, 1), round(y, 1), round(rr, 1)))
ci = {id(r): c for r, c in zip(no, circ)}
json.dump(dict(city=city, hl=hl, lake=dd(un)[2], road=dd(un)[1], river=dd(ov)[0], bld=bld, st=st, lot=[v for a in lot for v in a], site=XY(*site), m=SC / 111320,
               rows=[[r[0], r[1], r[2], r[3], *(XY(r[4], r[5]) if r[4] else (None, None)), r[6] or '', r[7], *(ci.get(id(r)) or ())] for r in R]), open(P_('stories', 'approved', 'scene.json'), 'w'), separators=(',', ':'))

LAB = ['New building permitted', 'Homes being added to the old building', 'Not clear', 'Nothing on file']
def bar(v): t = sum(v); return '<span class="sb big">' + ''.join(f'<i class="q{i}" style="flex:{x}"{f" data-n={chr(34)}{x}{chr(34)}" if x / t > .06 else ""}></i>' for i, x in enumerate(v) if x) + '</span>'
key = '<ul class="lg">' + ''.join(f'<li class="q{i}">{t}</li>' for i, t in enumerate(LAB)) + '</ul>'
sizes = ['1 to 3 homes', '4 to 9', '10 to 24', '25 to 99', '100 or more']; SZ = D['size']; g = lambda k: SZ[str(k)]
rows = lambda items: '<div class="yrs">' + ''.join(f'<div><span>{a}</span>{bar(v)}<b>{sum(v)}</b></div>' for a, v in items) + '</div>'
table = lambda h, B: '<div class="tw"><table><thead><tr>' + ''.join(f'<th{" class=n" if i else ""}>{x}</th>' for i, x in enumerate(h)) + '</tr></thead><tbody>' + ''.join('<tr>' + ''.join(f'<td{" class=n" if i else ""}>{x}</td>' for i, x in enumerate(b)) + '</tr>' for b in B) + '</tbody></table></div>'
HD = ['', 'New building', 'Old building', 'Not clear', 'Nothing', 'All']
opts = ''.join(f'<option>{html.escape(a)}</option>' for a in sorted(A))
hd = open(P_('press', 'index.html')).read(); header = re.sub(r'<nav class="sc-nav".*?</nav>', lambda m: nav_for('/stories/approved/'), re.search(r'<header class="sc-head">.*?</header>', hd, re.S).group(0), flags=re.S)
STEPS = [('lot', 'It starts with a vote', f'On June 21, 2023, the City Council said yes to <a href="https://chicagoyimby.com/?p=53346">a 46-story tower at 1300 W. Lake St.</a> The plan had 593 apartments. Three and a half years later, the city has no permit on file to build it.'),
         ('all', 'It wasn’t the only one', f'From 2021 through 2024, the Council approved plans for homes at {f(N)} places around Chicago. Some were towers. Most were a few apartments. Each dot is one of them.'),
         ('out', 'Most of those votes led somewhere', f'At {NEW} places, someone got a permit for a new building. At {OLD} more, the permits say they’re adding homes to the building that was already there.'),
         ('groups', f'Then there are the other {NO}', f'Every one has had at least two years. We checked each address for a permit that adds even one home, and found none. Another {UNC} have permits too vague to call.'),
         ('homes', f'Together they would hold {f(hn)} homes', f'Here is each of the {NO}, drawn by how many homes it promised. Half of those homes were in just three plans, all in Fulton Market.'),
         ('where', 'A yes goes further in some neighborhoods', f'All {num(up[0])} approvals in Uptown have a new building permit. So do {num(nc[0])} of the {sum(nc)} in North Center. On the Near West Side, {num(nw[3])} of {sum(nw)} have nothing.')]
steps = ''.join(f'<section class="step" data-s="{k}"><div class="stx"><h2>{h}</h2><p>{t}</p></div></section>' for k, h, t in STEPS)
T = 'The City Council said yes. Then what?'; DESC = f'From 2021 through 2024, the City Council approved plans for homes at {f(N)} places in Chicago. We looked for a permit at every one. At {NO}, there’s nothing.'
HTML = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<link rel="icon" href="/shape/icon.svg" type="image/svg+xml"><link rel="icon" href="/favicon.ico" sizes="32x32"><link rel="apple-touch-icon" href="/shape/icon-180.png"><link rel="manifest" href="/site.webmanifest"><script src="/shape/guard.js"></script><meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{T} · Shape Chicago</title>
<meta name="description" content="{DESC}">
<meta property="og:title" content="{T}"><meta property="og:description" content="{DESC}"><meta property="og:type" content="article"><meta property="og:image" content="https://shapechicago.city/shape/art/og-approved.jpg"><meta name="twitter:card" content="summary_large_image">
<link rel="canonical" href="https://shapechicago.city/stories/approved/">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Instrument+Sans:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/shape/shape.css"><link rel="stylesheet" href="/progress/progress.css"><link rel="stylesheet" href="/stories/story.css"><link rel="stylesheet" href="/stories/scroll.css">
<script src="/shape/shape.js" defer></script><script src="/shape/draw.js" defer></script>
</head>
<body class="pg st sy">
{header}
<main class="sc-main">
<div class="scr" id="scr"><div class="fig" id="fig"><canvas id="cv" role="img" aria-label="A map of {f(N)} approved sites. The text beside it says what each view shows."></canvas>
<ol class="pgs" id="pgs" aria-hidden="true">{'<li></li>' * (len(STEPS) + 1)}</ol>
<ul class="leg" id="leg" aria-hidden="true"><li class="lh">Each dot is one approval</li><li class="lh lc">Each circle is one approval. Bigger circle, more homes</li>{''.join(f'<li class="q{i}"><b>{n}</b>{t}</li>' for i, n, t in ((0, NEW, 'New building'), (1, OLD, 'Added to the old one'), (3, NO, 'Nothing on file'), (2, UNC, 'Not clear')))}<li class="hl"><b></b>Neighborhoods in the text</li></ul><div id="tip" hidden></div></div>
<div class="steps"><section class="step open" data-s="intro"><div class="stx ttl"><p class="sc-trail"><a href="/">Home</a> › <a href="/stories/">Our analysis</a></p><h1>{T}</h1><p>A vote at City Hall can allow new homes. It can’t build them. We went looking for every home the Council approved over four years.</p><p class="by">A Shape Chicago analysis. Permits through {day(D['through'])}.</p><p class="cue"><svg viewBox="0 0 16 16" aria-hidden="true"><path d="M8 3v10M4 9l4 4 4-4" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>Scroll</p></div></section>{steps}</div></div>

<div class="after"><div class="aft">
<section class="tell" id="find"><h2>Results by neighborhood</h2>
<p>Each bar is one neighborhood’s approvals. Open one to see every address.</p>{key}
<div class="hoods" id="hoods"></div><button type="button" class="sc-btn" id="allh">Show all {len(A)} neighborhoods</button></section>

<section class="tell"><h2>Why would anyone stop after a yes?</h2>
<p>A zoning vote is permission. Whoever owns the land still needs a loan, investors and a building permit, and any of those can fall through. A Chicago Tribune editorial <a href="https://www.aol.com/articles/editorial-chicago-white-hot-fulton-110000190.html">counted at least 21 big projects</a> in Fulton Market alone that had the city’s approval and no financing.</p>
<div class="two2"><div class="sc-seg" role="group" aria-label="Compare by"><button type="button" aria-pressed="true" data-v="bs">Size of the plan</button><button type="button" aria-pressed="false" data-v="by">Year of the vote</button></div>
<div id="bs">{rows(list(zip(sizes, [g(i) for i in range(5)])))}<p class="cap3">Mid-size plans did best. {pc(g(3)[0], sum(g(3)))}% of those for 25 to 99 homes have a new building permit. Of the {num(sum(g(4)))} plans for 100 homes or more, {num(g(4)[0])} does.</p></div>
<div id="by" hidden>{rows([(y, ys[y]) for y in ys])}<p class="cap3">The {worst} votes did worst: {yb(worst)[0]} of {yb(worst)[1]} have nothing on file. {lasty} is already doing better, even though those plans have had less time.</p></div></div></section>

<section class="tell nx"><div><h2>Some homes don’t need a vote at all</h2>
<p>Today’s zoning already allows about 110,000 homes on empty private lots outside downtown, mostly on the South and West sides. What does it allow on your block?</p>
<p class="go"><a class="sc-btn primary" href="/lot/">Check your address</a></p></div><img src="/shape/art/learn/cards/zoning.webp" alt="" loading="lazy" decoding="async"></section>

<a class="ns" href="/stories/two-flats/"><span>Next story</span><b>What happened to Chicago’s two-flats?</b></a>

<section class="tell nums" id="numbers"><h2>All the numbers</h2>
<details><summary>By size of the plan</summary><div class="nb">{table(['Homes planned'] + HD[1:], [[a, *g(i), sum(g(i))] for i, a in enumerate(sizes)])}</div></details>
<details><summary>By year of the vote</summary><div class="nb">{table(['Year'] + HD[1:], [[y, *v, sum(v)] for y, v in ys.items()])}</div></details>
<details><summary>By neighborhood</summary><div class="nb">{table(['Neighborhood'] + HD[1:], [[a, *v, sum(v)] for a, v in A.items()])}</div></details>
<details><summary>Every approval</summary><div class="nb"><p class="fine">{f(N)} rows: address, date of the vote, homes planned and what we found.</p><a class="sc-btn csv" href="approved.csv" download>Download as CSV</a></div></details>
<details><summary>Methodology and sources</summary><div class="nb hc">
<ol><li><b>The list.</b> Every zoning change the Council passed from Jan. 2021 to {day(D['cut'])}, when the application gives a number of homes. We read that number from the application by computer. In a separate check of 50, it was right 46 times. A place approved twice counts once, by its latest vote.</li>
<li><b>New building permitted.</b> A city permit for new homes on the rezoned land, at the same address, or right around the corner for about the same number of homes. Three were matched by hand.</li>
<li><b>Homes being added to the old building.</b> No new-building permit, but a renovation permit after the vote that says it adds homes, converts space to homes or builds an addition. Our copy of renovation permits ends Nov. 6, 2026.</li>
<li><b>Not clear.</b> A renovation permit that doesn’t say whether it adds homes.</li>
<li><b>Nothing on file.</b> None of the above. It doesn’t mean the plan is dead. It could still be waiting on money or a permit, and a permit under a different address could slip past us.</li></ol>
<p>Sources: <a href="https://chicityclerkelms.chicago.gov/">City Clerk legislation records</a>, <a href="https://data.cityofchicago.org/Buildings/Building-Permits/ydr8-5enu">City of Chicago building permits</a>, <a href="https://data.cityofchicago.org/">Chicago zoning map</a>, <a href="https://datacatalog.cookcountyil.gov/">Cook County Assessor</a>.</p></div></details></section>
</div></div>
</main>
<footer class="sc-foot" data-sc-foot>Not affiliated with the City of Chicago.</footer>
<script src="/stories/approved/scene.js" defer></script>
</body>
</html>
'''
open(P_('stories', 'approved', 'index.html'), 'w').write(HTML); print(len(HTML), os.path.getsize(P_('stories', 'approved', 'scene.json')), len(bld), len(st), max(abs(c[0]) + c[2] for c in circ), max(abs(c[1]) + c[2] for c in circ))
