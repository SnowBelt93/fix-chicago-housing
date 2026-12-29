"""Writes /stories/two-flats/index.html from stories/two-flats/data.json (tools/stories/twoflats.py), so every number in
the text comes from the data. Edit the words here, never in the page.   python3 tools/stories/page.py
The numbers refresh every Monday: tools/stories/update.py, run by .github/workflows/stories.yml on main."""
import json, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, 'tools', 'site')); from nav import nav_for
D = json.load(open(os.path.join(ROOT, 'stories', 'two-flats', 'data.json'))); C = D['city']; A = {a['name']: a for a in D['areas'].values()}
f = lambda n: f'{n:,}'; pc = lambda a, b: round(100 * a / b)
def four(a): o = a['out']; return [o[0], o[1], o[3] + o[4], o[2] + o[5]]                 # empty, one house, as many or more, something else
S = four(C); n = C['n']; assert sum(S) == n
NAMES = ['Empty lot', 'One house', 'As many homes or more', 'Something else']
def bar(a, big=False):
    q = four(a); t = sum(q)
    return '<span class="sb' + (' big' if big else '') + '">' + ''.join(f'<i class="c{i}" style="flex:{v}"{" data-n=" + chr(34) + f(v) + chr(34) if v / t > (.07 if big else .16) else ""}></i>' for i, v in enumerate(q) if v) + '</span>'
top = sorted(A.values(), key=lambda a: -a['n'])[:14]
rows = ''.join(f'<button type="button" class="rw" data-area="{a["name"]}"><span translate="no">{a["name"]}</span>{bar(a)}<b>{a["n"]}</b></button>' for a in top)
tbl = sorted((a for a in A.values() if a['n']), key=lambda a: (-a['n'], a['name'])); none = sum(1 for a in A.values() if not a['n'])
ALL = ('<table class="tft"><thead><tr><th scope="col">Neighborhood</th><th scope="col">Torn down</th><th scope="col">Empty</th><th scope="col">One house</th><th scope="col">Same or more homes</th><th scope="col">Other</th></tr></thead><tbody>'
       + ''.join(f'<tr><th scope="row" translate="no">{a["name"]}</th><td>{f(a["n"])}</td>' + ''.join(f'<td>{f(v)}</td>' for v in four(a)) + '</tr>' for a in tbl)
       + f'<tr class="t"><th scope="row">All of Chicago</th><td>{f(n)}</td>' + ''.join(f'<td>{f(v)}</td>' for v in S) + '</tr></tbody></table>')
cv = sorted(A.values(), key=lambda a: -a['conv'])[:6]; cm = cv[0]['conv']
conv = ''.join(f'<div><span translate="no">{a["name"]}</span><span class="tr"><i style="width:{100 * a["conv"] / cm:.0f}%"></i></span><b>{a["conv"]}</b></div>' for a in cv)
NC, EN = A['North Center'], A['Englewood']; en, nc = four(EN), four(NC)
# the job reruns this every week, so the sentences follow the numbers
SAY = ('Four in ten are empty.' if 36 <= pc(S[0], n) <= 44 else f'{pc(S[0], n)}% are empty.') + ' ' + ('One in three holds a single house.' if 31 <= pc(S[1], n) <= 36 else f'{pc(S[1], n)}% hold a single house.')
assert C['zno'] > .52 * C['z'] and NC['n'] > 200 and EN['n'] > 200, 'a heading on the page is no longer true: change the words in page.py'
hd = open(os.path.join(ROOT, 'press', 'index.html')).read(); header = re.search(r'<header class="sc-head">.*?</header>', hd, re.S).group(0)
header = re.sub(r'<nav class="sc-nav".*?</nav>', lambda m: nav_for('/stories/two-flats/'), header, flags=re.S)
import datetime
thr = datetime.date.fromisoformat(D['through']); MON = ['Jan.', 'Feb.', 'March', 'April', 'May', 'June', 'July', 'Aug.', 'Sept.', 'Oct.', 'Nov.', 'Dec.']
through = f'{MON[thr.month - 1]} {thr.day}, {thr.year}'
opts = ''.join(f'<option>{a}</option>' for a in sorted(k for k, v in A.items() if v['all']))
# two real blocks, 2013 and today (pictures and counts from tools/art/block.py; run it again if the lots change)
BK = json.load(open(os.path.join(ROOT, 'stories', 'two-flats', 'blocks.json')))
def said(b):
    k, t = b['flats'], []
    if b['empty']: t.append(f'All {k} lots are empty.' if b['empty'] == k else f'{b["empty"]} lots are empty.')
    if b['house']: t.append(f'{b["house"]} of the {k} lots now hold one house each.')
    return f'<b>{k} small flats came down here.</b> ' + ' '.join(t)
REAL = ('<div class="bks" id="bks"><div class="sc-seg" role="group" aria-label="Pick a block">' + ''.join(f'<button type="button" aria-pressed="{str(i == 0).lower()}" data-k="{b["id"]}">{b["name"]}</button>' for i, b in enumerate(BK)) + '</div>'
        '<div class="bkw" style="--x:50%"><img class="nw" src="/shape/art/stories/block-' + BK[0]['id'] + '-now.webp" width="1600" height="896" alt="The same block today"><div class="th"><img src="/shape/art/stories/block-' + BK[0]['id'] + '-then.webp" width="1600" height="896" alt="A Chicago block in 2013, with the small flats that later came down in brick red"></div>'
        '<span class="yl">2013</span><span class="yr_">Today</span><input type="range" min="0" max="100" value="50" aria-label="Slide between 2013 and today"></div>'
        + ''.join(f'<p class="bkc" data-k="{b["id"]}"{"" if i == 0 else " hidden"}>{said(b)} <span>{b["where"]}</span></p>' for i, b in enumerate(BK))
        + '<p class="bkk"><span><i style="background:#b8694c"></i>Small flat, since torn down</span><span><i style="background:#c8354a"></i>One house</span><span><i style="background:#e09a2b"></i>Empty lot</span></p></div>')
HTML = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<link rel="icon" href="/shape/icon.svg" type="image/svg+xml"><link rel="icon" href="/favicon.ico" sizes="32x32"><link rel="apple-touch-icon" href="/shape/icon-180.png"><link rel="manifest" href="/site.webmanifest"><script src="/shape/guard.js"></script><meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>What happened to Chicago’s two-flats? · Shape Chicago</title>
<meta name="description" content="Chicago tore down {f(n)} two-, three- and four-flats from 2013 to {D['last']}. We checked every lot. {pc(S[0], n)}% are still empty and {pc(S[1], n)}% hold one house.">
<meta property="og:title" content="What happened to Chicago’s two-flats?"><meta property="og:description" content="{f(n)} came down in ten years. We checked every lot: {pc(S[0], n)}% are empty, {pc(S[1], n)}% hold one house."><meta property="og:type" content="article"><meta property="og:image" content="https://shapechicago.city/shape/art/og-two-flats.jpg"><meta name="twitter:card" content="summary_large_image">
<link rel="canonical" href="https://shapechicago.city/stories/two-flats/">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Instrument+Sans:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/shape/shape.css"><link rel="stylesheet" href="/progress/progress.css"><link rel="stylesheet" href="/stories/story.css">
<script src="/shape/shape.js" defer></script><script src="/shape/draw.js" defer></script>
</head>
<body class="pg st">
{header}
<main class="sc-main">
<div class="shead"><div><p class="sc-trail"><a href="/">Home</a> › <a href="/stories/">Stories</a></p>
<h1>What happened to Chicago’s two-flats?</h1>
<p class="sc-lede">From 2013 to {D['last']}, Chicago tore down {f(n)} two-, three- and four-flats. We checked what stands on every lot now. {SAY}</p>
<p class="sc-updated">A Shape Chicago analysis · permits through {through}</p></div>
{REAL}</div>

<section class="ex card pad" aria-label="What replaced them"><div class="hd"><h2>What replaced them</h2></div><div class="exp" id="exp"><img src="/shape/art/stories/tf_before.webp" class="on" alt="A two-flat between its neighbors on a Chicago block" width="1600" height="860"><img data-src="/shape/art/stories/tf_empty.webp" alt="The same block with an empty lot where the two-flat stood"><img data-src="/shape/art/stories/tf_house.webp" alt="The same block with one large new house where the two-flat stood"><img data-src="/shape/art/stories/tf_more.webp" alt="The same block with a new apartment building where the two-flat stood"></div>
<div class="exb" role="group" aria-label="See each outcome"><button type="button" aria-pressed="true"><b>Before</b><span>A two-flat</span></button><button type="button" aria-pressed="false" class="c0"><b>{pc(S[0], n)}%</b><span>Empty lot</span></button><button type="button" aria-pressed="false" class="c1"><b>{pc(S[1], n)}%</b><span>One house</span></button><button type="button" aria-pressed="false" class="c2"><b>{pc(S[2], n)}%</b><span>As many homes or more</span></button></div>
<p class="fine">The other {pc(S[3], n)}% became something else, like a shop, part of a rail yard or a building with fewer homes.</p>
</section>

<section class="card pad" id="map"><div class="hd"><h2>Find your neighborhood</h2><p class="cap">Every small flat torn down since 2013. Tap a neighborhood to see it building by building.</p></div>
<div class="mw"><div class="mc"><canvas id="cv" tabindex="0" aria-label="Map of every two- to four-flat torn down since 2013. Pick a neighborhood from the list to read its numbers."></canvas>
<div class="mb"><button type="button" class="sc-btn" id="back" hidden>Whole city</button></div><div class="mz"><button type="button" id="zi" aria-label="Zoom in">+</button><button type="button" id="zo" aria-label="Zoom out">−</button></div>
<div class="yr"><button type="button" id="play" aria-label="Play the years"></button><b id="yv">{thr.year}</b><input type="range" id="ys" min="2013" max="{thr.year}" value="{thr.year}" step="1" aria-label="Year"></div></div>
<div class="sd"><label class="vh" for="pick">Neighborhood</label><select id="pick" translate="no"><option value="">All of Chicago</option>{opts}</select><div id="info" aria-live="polite"></div><div id="lot" aria-live="polite"></div></div></div></section>

<section class="card pad" id="two"><div class="hd"><h2>The same building meets a different end north and south</h2><p class="cap">North Center and Englewood each lost more than 200.</p></div>
<div class="duo"><div><h3 translate="no">North Center</h3>{bar(NC, True)}<p>{nc[1]} of {NC['n']} became one house.</p></div><div><h3 translate="no">Englewood</h3>{bar(EN, True)}<p>{en[0]} of {EN['n']} are empty lots. {'None' if not en[1] else en[1]} became one house, and {en[2]} got as many homes back.</p></div></div>
<ul class="lg"><li class="c0">Empty lot</li><li class="c1">One house</li><li class="c2">As many homes or more</li><li class="c3">Something else</li></ul>
<h3 class="gap">Where the most came down</h3><div class="rws">{rows}</div></section>

<section class="card pad" id="rules"><div class="hd"><h2>Most of these lots can’t hold what stood on them</h2><p class="cap">Homes the zoning allows on each lot today, next to the homes that were there.</p></div>
<div class="rl"><p class="bn">{pc(C['zno'], C['z'])}%</p><div><span class="sb big solo"><i class="cx" style="flex:{C['zno']}"></i><i class="cy" style="flex:{C['z'] - C['zno']}"></i></span><p>of the lots are zoned for fewer homes than were torn down. In RS-3, the most common zone here, a standard lot gets one house. A two-flat is allowed only if most of the block already has flats.</p></div></div>
<p class="go"><a class="sc-btn primary" href="/lot/">Check your lot</a><a class="sc-btn" href="/housing/">Allow more homes and see what happens</a></p></section>

<section class="card pad" id="conv"><div class="hd"><h2>Another {f(C['conv'])} became one house without being torn down</h2><p class="cap">Permits since 2019 to turn a building with several homes into a single house.</p></div><div class="hb cvb">{conv}</div></section>

<section class="card pad" id="sum"><div class="hd"><h2>What the city lost</h2></div><p class="big">{f(C['before'])} homes came down on the lots we could trace. About {f(round(C['after'], -1))} went back up.</p><p class="cap2">Two- to four-flats hold about a third of the homes in the city’s 2013 building records. Researchers at DePaul University call them <a href="https://www.aol.com/news/chicago-two-three-four-flats-182100017.html">a key source of lower-cost apartments big enough for families</a>, and a way to buy a home with rent coming in.</p></section>

<details class="howc tfd"><summary>Every neighborhood in a table</summary><div><p>Small flats torn down from 2013 to {D['last']}, and what stands on the lots now.</p><div class="tfs" tabindex="0" role="region" aria-label="Every neighborhood in a table">{ALL}</div><p><a href="two-flats.csv" download>Download every lot (CSV)</a></p></div></details>

<a class="ns" href="/stories/shops/"><span>Next story</span><b>Why is the shop downstairs empty?</b></a>

<details class="howc"><summary>How we count, and sources</summary><div>
<ol><li><b>What came down.</b> Every city demolition permit since 2013, matched to the building it names in the city’s 2013 building map. We kept buildings listed with two, three or four homes. {C['out'][6]} permits are left out because the old building still appears in later records.</li>
<li><b>What’s there now.</b> New housing permits at the same address or within 12 meters. Where there was none, we used the Cook County Assessor’s 2026 class and year built for the lot, and the county’s 2022 building map.</li>
<li><b>Why the shares stop at {D['last']}.</b> Lots cleared since then haven’t had much time to be rebuilt. The map shows them, but the percentages leave them out.</li>
<li><b>What zoning allows.</b> The lot’s size divided by the zoning district’s minimum lot area per home. We use the Assessor’s lot size when it has one, and an estimate when it doesn’t. If every RS-3 lot big enough for the two-flat exception qualified, the share would be {pc(C['znox'], C['z'])}%.</li>
<li><b>What this misses.</b> A permit isn’t proof a building came down or went up. The 2013 records can miscount homes, and conversions done without a permit aren’t here.</li></ol>
<p>DePaul University’s Institute for Housing Studies described this pattern <a href="https://planetizen.com/node/113384">in 2021</a>, using Assessor records through 2019, and <a href="https://www.huduser.gov/PORTAL/periodicals/cityscape/vol26num1/ch7.pdf">in more depth later</a>. It counts conversions too, so its totals are higher.</p>
<p>Sources: <a href="https://data.cityofchicago.org/Buildings/Building-Permits/ydr8-5enu">City of Chicago building permits</a>, <a href="https://github.com/Chicago/osd-building-footprints">2013 building footprints</a>, <a href="https://datacatalog.cookcountyil.gov/">Cook County Assessor and GIS</a>, <a href="https://codelibrary.amlegal.com/codes/chicago/latest/chicagozoning_il/0-0-0-48935">Chicago Zoning Ordinance §17-2-0303</a>.</p>
<p><a href="two-flats.csv" download>Download every lot (CSV)</a>. Free to use with credit to Shape Chicago.</p></div></details>
</main>
<footer class="sc-foot" data-sc-foot>Not affiliated with the City of Chicago.</footer>
<script src="/stories/two-flats/map.js" defer></script>
</body>
</html>
'''
open(os.path.join(ROOT, 'stories', 'two-flats', 'index.html'), 'w').write(HTML)
print('wrote', len(HTML))

# the same numbers on the home page's story card
h = os.path.join(ROOT, 'index.html'); s = open(h).read(); i, j = s.index('<!--story-->'), s.index('<!--/story-->'); b = s[i:j]
b = re.sub(r'<p>[\d,]+ small', f'<p>{f(n)} small', b)
b = re.sub(r'<div class="stb".*?</div>', '<div class="stb" aria-hidden="true">' + ''.join(f'<i style="flex:{v};background:{c}"></i>' for v, c in zip(S, ('#e09a2b', '#c8354a', '#2b5da0', '#8a97a6'))) + '</div>', b)
b = re.sub(r'<ul>.*?</ul>', f'<ul><li><b>{pc(S[0], n)}%</b> empty lots</li><li><b>{pc(S[1], n)}%</b> one house</li><li><b>{pc(S[2], n)}%</b> as many homes or more</li></ul>', b)
open(h, 'w').write(s[:i] + b + s[j:])
