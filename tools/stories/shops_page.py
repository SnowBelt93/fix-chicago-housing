"""Writes /stories/shops/index.html, scene.json and shops.csv from the rows tools/stories/shops.py leaves in /tmp/shops.pkl.
Edit the words here, never in the page.   python3 tools/stories/shops.py ../fch-main && python3 tools/stories/shops_page.py"""
import json, math, os, re, sys, html, pickle, csv, gzip, struct, collections
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); sys.path.insert(0, os.path.join(ROOT, 'tools', 'site')); from nav import nav_for
P_ = lambda *a: os.path.join(ROOT, *a); os.makedirs(P_('stories', 'shops'), exist_ok=True); f = lambda n: f'{n:,}'; pc = lambda a, b: round(100 * a / b)
R = pickle.load(open('/tmp/shops.pkl', 'rb')); N = len(R)
for r in R: r['ca'] = {'Mckinley Park': 'McKinley Park', 'Ohare': 'O’Hare'}.get(r['ca'], r['ca'])
KX, KY = 111319.49 * math.cos(math.radians(41.85)), 111319.49
none = [r for r in R if not r['now']]; never = [r for r in R if not r['ever']]; foot = lambda r: r['ppl'] + r['jobs'] + r['l'] + r['bus']
def quarters(k):
    s = sorted(R, key=k); q = [s[round(N * i / 4):round(N * (i + 1) / 4)] for i in range(4)]
    return s, [(sum(not r['now'] for r in x), len(x), pc(sum(not r['now'] for r in x), len(x)), (k(x[0]), k(x[-1]))) for x in q]
sc, qc = quarters(lambda r: r['cars']); sp, qp = quarters(foot); print('cars', qc); print('people', qp)
half = lambda k, S: (lambda s: [pc(sum(not r['now'] for r in x), len(x)) for x in (s[:len(s) // 2], s[len(s) // 2:])])(sorted(S, key=k))
old = [r for r in R if r['d'] < '2022']; out = [r for r in R if r['ca'] not in ('Loop', 'Near North Side', 'Near West Side', 'Near South Side')]
print('halves, permits to 2021', half(foot, old), half(lambda r: r['cars'], old), 'outside downtown', half(foot, out), half(lambda r: r['cars'], out))
assert qp[0][2] > 1.8 * qp[3][2] and qc[3][2] >= max(q[2] for q in qc[1:3])                 # the two findings the page is written around
Z = collections.Counter(r['zone'].split('-')[0].split(' ')[0] for r in R); need = sum(Z[k] for k in ('B1', 'B3', 'C1', 'C2', 'DX', 'DC')); pd = Z['PD']; print(Z, need)
b2 = [r for r in R if r['zone'].startswith('B2')]; ped = [r for r in R if r['ped']]

# ---- the drawing: dots in the city map's units, and the two corners in meters
W = 300; LON0, LAT1 = -87.945, 42.03; K = math.cos(math.radians(41.85)); SC = W / ((-87.52 - LON0) * K); XY = lambda lon, lat: (round((lon - LON0) * K * SC, 2), round((LAT1 - lat) * SC, 2))
rc = {id(r): i for i, r in enumerate(sc)}; rp = {id(r): i for i, r in enumerate(sp)}
nice = lambda a: re.sub(r'(?<=\d )([NSEW])(?= )', r'\1.', re.sub(r'\b(\d*)([A-Z]+)\b', lambda m: m[1] + (m[2].lower() if m[1] else m[2] if m[2] in 'NSEW' else m[2].title()), a).replace(' Ave', ' Ave.').replace(' St', ' St.').replace(' Rd', ' Rd.').replace(' Blvd', ' Blvd.').replace(' Dr', ' Dr.').replace(' Pl', ' Pl.')) if a else a
def nice(a):
    p = a.split(); q = [x if x in ('N', 'S', 'E', 'W') else x.lower() if x[:1].isdigit() else x.title() for x in p]
    if q[-1] in ('Ave', 'St', 'Rd', 'Blvd', 'Dr', 'Pl', 'Ct', 'Pkwy'): q[-1] += '.'
    return ' '.join(q)
E_ = [('2402 W CARMEN AVE', 0), ('3160 N BROADWAY', 1)]; ex = [next(r for r in R if r['addr'] == a) for a, _ in E_]; assert [r['now'] for r in ex] == [False, True]
raw = gzip.open(P_('tools', 'raw', 'cook_bldg_2022.bin.gz')).read(); n = struct.unpack('<I', raw[4:8])[0]; o = 8; bl = [[], []]
for _ in range(n):
    h, a, m, lo, la = struct.unpack_from('<ffHii', raw, o); o += 18; x, y = lo / 1e6 * KX, la / 1e6 * KY
    for i, r in enumerate(ex):
        if abs(x - r['x']) < 210 and abs(y - r['y']) < 170 and a > 250:
            d = np.frombuffer(raw, '<i2', 2 * (m - 1), o).reshape(-1, 2); q = [(x, y)] + [(x + u / 1e6 * KX, y + v / 1e6 * KY) for u, v in d]
            bl[i].append([v for u in q for v in (round(u[0] - r['x'], 1), round(r['y'] - u[1], 1))])
    o += 4 * (m - 1)
st = [[], []]
for i, r in enumerate(ex):
    lo, la = r['x'] / KX, r['y'] / KY; seen = set()
    for ix in {math.floor((lo + 88 + e) * 100) for e in (-.003, 0, .003)}:
        for iy in {math.floor((la - 41 + e) * 100) for e in (-.003, 0, .003)}:
            p = P_('street', 'data', 't', f'{ix}_{iy}.json')
            if not os.path.exists(p): continue
            for w in json.load(open(p))['w']:
                q = w[13]; pts = [(round((ix / 100 - 88 + q[j] / 1e6) * KX - r['x'], 1), round(r['y'] - (iy / 100 + 41 + q[j + 1] / 1e6) * KY, 1)) for j in range(0, len(q), 2)]
                if any(abs(a) < 230 and abs(b) < 190 for a, b in pts) and str(pts) not in seen: seen.add(str(pts)); st[i].append([w[1] or '', w[2], [v for a in pts for v in a]])
M = json.load(open(P_('stories', 'approved', 'scene.json')))
json.dump(dict(city=M['city'], lake=M['lake'], river=M['river'], road=M['road'],
               dots=[[nice(r['addr']), int(r['d'][:4]), r['homes'], r['ca'], 1 if r['now'] else 0, rc[id(r)], rp[id(r)], r['cars'], r['ppl'], *XY(r['x'] / KX, r['y'] / KY), 1 if r['ever'] else 0] for r in R],
               ex=[dict(n=[('Western Ave.', 'Broadway')[i]], b=bl[i], s=st[i], cars=r['cars'], people=foot(r), ok=int(r['now'])) for i, r in enumerate(ex)]), open(P_('stories', 'shops', 'scene.json'), 'w'), separators=(',', ':'))
with open(P_('stories', 'shops', 'shops.csv'), 'w', newline='') as fh:
    w = csv.writer(fh); w.writerow(['address', 'first permit', 'homes in the permit', 'community area', 'business found today', 'ever had one since it was built', 'vehicles a day on the busiest street it faces', 'residents within a quarter mile', 'jobs within a quarter mile', 'zoning'])
    for r in sorted(R, key=lambda r: r['addr']): w.writerow([nice(r['addr']), r['d'], r['homes'] or '', r['ca'], 'yes' if r['now'] else 'no', 'yes' if r['ever'] else 'no', r['cars'] or '', r['ppl'], r['jobs'], r['zone']])

A = collections.defaultdict(lambda: [0, 0])
for r in R: A[r['ca']][0] += 1; A[r['ca']][1] += not r['now']
opts = ''.join(f'<option value="{html.escape(a)}">{html.escape(a)} ({v[0]})</option>' for a, v in sorted(A.items()))
table = lambda h, B: '<div class="tw"><table><thead><tr>' + ''.join(f'<th{" class=n" if i else ""}>{x}</th>' for i, x in enumerate(h)) + '</tr></thead><tbody>' + ''.join('<tr>' + ''.join(f'<td{" class=n" if i else ""}>{x}</td>' for i, x in enumerate(b)) + '</tr>' for b in B) + '</tbody></table></div>'
hd = open(P_('press', 'index.html')).read(); header = re.sub(r'<nav class="sc-nav".*?</nav>', lambda m: nav_for('/stories/shops/'), re.search(r'<header class="sc-head">.*?</header>', hd, re.S).group(0), flags=re.S)
T = 'Why is the shop downstairs empty?'; DESC = f'Chicago’s new apartment buildings keep coming with a shop on the ground floor. We checked {N} of them. {len(none)} have no business today.'
a, b = ex; hood = lambda r: round(r['ppl'], -2)
NV, RD = '#2b5da0', '#e4002b'
corner = lambda r, i, t, x: (f'<figure class="cn {"ok" if r["now"] else "no"}"><canvas data-ex="{i}" role="img" aria-label="Map of the block around {nice(r["addr"])}, with cars passing on the main street and people on the sidewalks."></canvas><figcaption><h3>{t}</h3>'
    f'<dl><div><dt>{f(r["cars"])}</dt><dd>cars a day</dd></div><div><dt>{f(hood(r))}</dt><dd>neighbors within a 5-minute walk</dd></div></dl><p>{x}</p><ul class="sc-ky"><li><i class="dot" style="--k:{NV if r["now"] else RD}" aria-hidden="true"></i><span>The shop</span></li><li><i class="line" style="--k:#5f7d8c" aria-hidden="true"></i><span>Cars, in proportion</span></li><li><i class="dot" style="--k:#2e8f58;width:8px;height:8px" aria-hidden="true"></i><span>People, in proportion</span></li></ul></figcaption></figure>')
dots = lambda k, t, l, r: (f'<div class="dc" data-by="{k}"><canvas role="img" aria-label="{t}"></canvas><div class="tip" hidden></div></div><ol class="qts">' + ''.join(f'<li{" class=hi" if i == 3 else ""}><b>{q[2]}%</b><span>{(l, "", "", r)[i] or "&nbsp;"}</span></li>' for i, q in enumerate(qc if k == 'cars' else qp)) + '</ol>')
rest = N - need - pd - len(b2); bar = [(need, 'need a shop, or a special exception', 'a'), (pd, 'follow rules written for that one project', 'b'), (len(b2) + rest, 'allow homes on the ground floor', 'c')]
HTML = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<link rel="icon" href="/shape/icon.svg" type="image/svg+xml"><link rel="icon" href="/favicon.ico" sizes="32x32"><link rel="apple-touch-icon" href="/shape/icon-180.png"><link rel="manifest" href="/site.webmanifest"><script src="/shape/guard.js"></script><meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{T} · Shape Chicago</title>
<meta name="description" content="{DESC}">
<meta property="og:title" content="{T}"><meta property="og:description" content="{DESC}"><meta property="og:type" content="article"><meta property="og:image" content="https://shapechicago.city/shape/art/og-shops.jpg"><meta name="twitter:card" content="summary_large_image">
<link rel="canonical" href="https://shapechicago.city/stories/shops/">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Instrument+Sans:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/shape/shape.css"><link rel="stylesheet" href="/progress/progress.css"><link rel="stylesheet" href="/stories/story.css"><link rel="stylesheet" href="/stories/shops/shops.css">
<script src="/shape/shape.js" defer></script>
</head>
<body class="pg st sp">
{header}
<main class="sc-main">
<section class="gs" id="guess"><div class="gt"><p class="sc-trail"><a href="/">Home</a> › <a href="/stories/">Stories</a></p><h1>{T}</h1>
<p class="sc-lede">Hundreds of Chicago’s new apartment buildings came with a shop on the ground floor. We checked {N} of them. {len(none)} have no business today.</p></div>
<div class="gp"><img class="on" src="/shape/art/stories/shops_guess.webp" width="1538" height="851" alt="Two identical apartment buildings with ground-floor shops. Cars pass one. People walk by the other."><img id="now" src="/shape/art/stories/shops_now.webp" width="1538" height="851" alt=""></div>
<div class="gq" id="gq"><h2>You’re opening a shop. Which building do you want?</h2><div class="gb"><button type="button" data-g="cars"><b>The one on the busy street</b><span>More cars go by every day</span></button><button type="button" data-g="people"><b>The one with people around</b><span>More neighbors and workers nearby</span></button></div></div>
<div class="ga" id="ga" hidden><p class="gr" id="gr"></p><p>With the most people nearby, {qp[3][2]}% of the shops are empty. On the busiest streets, {qc[3][2]}% are.</p></div></section>

<section class="ch" aria-labelledby="h1c"><div class="hd2"><h2 id="h1c">Traffic doesn’t fill a shop</h2><p>We put all {N} shops into four equal groups, from the quietest streets to the busiest. The busiest have the most empty ones.</p></div>
<div class="bd"><div class="cc"><ul class="lgd"><li class="x">No business today</li><li class="o">Business open</li></ul>{dots('cars', 'Every shop as a dot, in four groups by traffic. The share with no business is under each group.', 'Fewest cars', 'Most cars')}</div>{corner(a, 0, 'Western and Carmen', 'We found no business license here since the building went up in 2022.')}</div></section>

<section class="ch" aria-labelledby="h2c"><div class="hd2"><h2 id="h2c">People nearby do</h2><p>Now the same shops, grouped by how many people live, work or catch a train or bus close by. The empty ones pile up where there are few. It’s a pattern, not proof: rent and size matter too.</p></div>
<div class="bd"><div class="cc"><ul class="lgd"><li class="x">No business today</li><li class="o">Business open</li></ul>{dots('people', 'The same shops in four groups by people nearby. The share with no business is under each group.', 'Fewest people', 'Most people')}</div>{corner(b, 1, 'Broadway near Belmont', 'A quarter of the cars, nearly three times the neighbors. A restaurant took the space.')}</div></section>

<section class="ch ru" aria-labelledby="h3c"><div class="hd2"><h2 id="h3c">So why do we keep building them?</h2><p>Mostly because the zoning says so. Here is what the rules call for at the {N} addresses today.</p></div>
<div class="zb" role="img" aria-label="{'; '.join(f'{n} {t}' for n, t, _ in bar)}">{''.join(f'<i class="{c}" style="flex:{n}"></i>' for n, t, c in bar)}</div><ul class="zl">{''.join(f'<li class="{c}"><b>{n}</b><span>{t}</span></li>' for n, t, c in bar)}</ul>
<p class="ex">The rule is loosening. Since 2025, owners can ask to turn an empty shop into a home <a href="https://www.chicagocityscape.com/blog/the-zoning-codes-two-new-ways-to-convert-retail-to-residential-8623e66b31">without a public hearing</a>. In October, the Metropolitan Planning Council said the shop <a href="https://metroplanning.org/wp-content/uploads/2026/10/mpc-ZoningAssessment-Report2026.pdf">should be optional near transit</a>.</p></section>

<section class="ch fd" id="find" aria-labelledby="h4c"><div><h2 id="h4c">How’s your neighborhood doing?</h2>
<select id="hood" aria-label="Neighborhood"><option value="">All of Chicago</option>{opts}</select><p class="fs" id="fs"></p><ul class="fl" id="fl"></ul><p class="go"><a class="sc-btn primary" href="/lot/">See what your block requires</a></p></div><div><div class="fm"><canvas id="map" role="img" aria-label="Map of the buildings. The list beside it says the same."></canvas></div><ul class="sc-ky" style="margin-top:12px"><li><i class="dot" style="--k:#e4002b" aria-hidden="true"></i><span>No business today</span></li><li><i class="dot" style="--k:#6f9ad0" aria-hidden="true"></i><span>Business open</span></li><li><i class="line" style="--k:#c9d1d8" aria-hidden="true"></i><span>Expressway</span></li><li><i class="line" style="--k:#a9cfe6" aria-hidden="true"></i><span>River</span></li></ul></div></section>

<a class="ns" href="/stories/approved/"><span>Next story</span><b>The City Council said yes. Then what?</b></a>

<section class="tell nums" id="numbers"><h2>All the numbers</h2>
<details><summary>Shops with no business, by cars and by people</summary><div class="nb">{table(['', 'Shops', 'No business', 'Share'], [[f'<b>Cars: {l}</b>', q[1], q[0], f'{q[2]}%'] for l, q in zip(('quietest quarter', 'second', 'third', 'busiest quarter'), qc)] + [[f'<b>People: {l}</b>', q[1], q[0], f'{q[2]}%'] for l, q in zip(('fewest', 'second', 'third', 'most'), qp)])}</div></details>
<details><summary>By neighborhood</summary><div class="nb">{table(['Neighborhood', 'Shops', 'No business'], [[k, *v] for k, v in sorted(A.items(), key=lambda t: -t[1][0])])}</div></details>
<details><summary>Every building</summary><div class="nb"><p class="fine">{N} rows: address, permit date, homes, traffic, people nearby and what we found.</p><a class="sc-btn csv" href="shops.csv" download>Download as CSV</a></div></details>
<details><summary>How we count, and sources</summary><div class="nb hc"><ol>
<li><b>The buildings.</b> New-construction permits from 2014 through 2023 that name both homes and a shop, store, restaurant or commercial space, for buildings the city lists as finished. We checked them against Cook County’s 2022 building outlines and left out one that was never built.</li>
<li><b>A business is open.</b> An active city business license at the address, inside the building’s outline or around its corner, or a business shown there on OpenStreetMap. Licenses for home businesses and upstairs units don’t count.</li>
<li><b>No business today.</b> None of those as of December 2026. {len(never)} of the {len(none)} never had one that we could find. Some offices, clinics and nonprofits need no city license, so a few of these spaces may be in use. We checked every one a second time and moved the ones we could see were open.</li>
<li><b>Left out.</b> Nine buildings where the only license could belong to the place next door.</li>
<li><b>Cars.</b> The state’s newest count for the busiest street the building faces, not counting expressways. Side streets with no state count are at the low end.</li>
<li><b>People.</b> Residents and jobs within a quarter mile, plus riders at the CTA stations and bus stops nearby. The bus stop counts are from 2012, the last the CTA published by stop.</li>
<li><b>Does it hold up?</b> The pattern is the same for buildings from 2021 and earlier (the half with fewer people: {half(foot, old)[0]}% empty; the half with more: {half(foot, old)[1]}%) and outside downtown ({half(foot, out)[0]}% and {half(foot, out)[1]}%). This shows where shops stay empty. It doesn’t prove why. Rent, size and parking matter too, and we have no data on them.</li>
<li><b>The zoning count.</b> Today’s zoning at each address: B1, B3, C1, C2, DX or DC. Those zones allow an apartment on the ground floor only with <a href="https://help.chicagocityscape.com/groundfloorconversion">a special exception</a>. Another {pd} are in planned developments with their own rules. The other {len(b2) + rest} are in B2 and other zones where ground-floor homes are allowed.</li></ol>
<p>Sources: <a href="https://data.cityofchicago.org/Buildings/Building-Permits/ydr8-5enu">City of Chicago building permits</a> and <a href="https://data.cityofchicago.org/Community-Economic-Development/Business-Licenses/r5kz-chrr">business licenses</a>, <a href="https://idot.illinois.gov/transportation-system/network-overview/highway-system/illinois-travel-statistics.html">Illinois Department of Transportation traffic counts</a>, 2020 Census, Census LEHD jobs, CTA ridership, <a href="https://www.openstreetmap.org/copyright">OpenStreetMap contributors</a>, Cook County building outlines.</p></div></details></section>
</main>
<footer class="sc-foot" data-sc-foot>Not affiliated with the City of Chicago.</footer>
<script src="/stories/shops/shops.js" defer></script>
</body>
</html>
'''
open(P_('stories', 'shops', 'index.html'), 'w').write(HTML); print(N, len(none), len(never), 'need', need, 'pd', pd, 'b2', len(b2), sum(not r['now'] for r in b2), 'ped', len(ped), sum(not r['now'] for r in ped), os.path.getsize(P_('stories', 'shops', 'scene.json')), ex[0]['cars'], ex[1]['cars'], hood(a), hood(b))
