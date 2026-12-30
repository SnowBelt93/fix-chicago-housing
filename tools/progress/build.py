"""Progress: the overview and one page per section, written as plain HTML into progress/.

  python3 tools/progress/build.py

Live numbers: Homes permitted comes from tracker/data.json, which the daily tracker job refreshes (that job runs this
script afterwards, so the pages follow the data). Everything else is a snapshot from the one-time analyses of
Nov. 9, 2026 (SNAP below, each with the date its data runs through) until those get their own daily jobs.
Homes per ward come from the 2020 Census blocks in bears/data/blocks.bin.
Every figure here was checked in the Nov. 9 review (Claude Docs "Shape Chicago - Progress review")."""
import math, json, math, os, re, struct, sys, collections, datetime as dt

import sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from mapbase import CSS as MAP_CSS, MORE_CSS   # the look of the ward maps
import story; from story import NAVY, LIGHT, AMBER, RED3, GRAY, SEQ, nxt   # the page form and the site's one chart palette
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.join(ROOT, 'progress')
sys.path.insert(0, os.path.join(ROOT, 'tools', 'checks')); import clean; clean.run()   # known mistakes in the source data, fixed before anything reads it
T = json.load(open(os.path.join(ROOT, 'tracker', 'data.json')))
WARDS = json.load(open(os.path.join(ROOT, 'wards.json')))
MUTE, INK, INK2, RED = '#5a6069', '#1a1d21', '#3d434b', '#b3001e'
f = lambda n: f'{n:,.0f}'
MON = ['Jan.', 'Feb.', 'March', 'April', 'May', 'June', 'July', 'Aug.', 'Sept.', 'Oct.', 'Nov.', 'Dec.']
def day(iso, year=False):
    d = dt.date.fromisoformat(iso[:10]); return f'{MON[d.month - 1]} {d.day}' + (f', {d.year}' if year else '')
esc = lambda s: str(s).replace('&', '&amp;').replace('<', '&lt;').replace('"', '&quot;')

# yearly federal tables (HUD, Census, FHFA), cut to Chicago by tools/progress/data.py; cards that use them are left out if the file is missing
try: SRC = json.load(open(os.path.join(ROOT, 'progress', 'data', 'src.json')))
except Exception: SRC = {}

# daily files from the tracker job on main (tools/tracker/streets_daily.py); the fixed numbers in streets() and affordable() are only the fallback
def _load(n):
    try: return json.load(open(os.path.join(ROOT, 'tracker', n + '.json')))
    except Exception: return None
STR = _load('streets'); AFF = _load('affordable'); TL = _load('timelines'); RN = _load('rents')
ZF = (T.get('zoning') or {}).get('follow')          # every zoning change passed since 2021 with a home count: [date, homes, first permit, homes permitted, homes finished]
try: WJ = json.load(open(os.path.join(ROOT, 'wards', 'data', 'wards.json')))
except Exception: WJ = None

# ---------------------------------------------------------------- snapshot (Nov. 9, 2026 analyses)
SNAP = 'Nov. 9, 2026'
TODAY = __import__('time').strftime('%Y-%m-%d')
# homes in buildings with a demolition permit, by year: counted every morning by tools/tracker/teardowns.py (main) into
# tracker/teardowns.json; the fixed numbers below (through Nov. 6, 2026) are only the fallback when that file is missing
DEMO = dict(zip(range(2013, 2027), [1913, 1607, 1564, 1855, 1417, 1434, 1417, 856, 958, 875, 692, 665, 803, 677])); DEMO_THRU = '2026-11-06'
try:
    _td = json.load(open(os.path.join(ROOT, 'tracker', 'teardowns.json')))
    if _td.get('years', {}).get('2025'): DEMO = {int(y): int(n) for y, n in _td['years'].items()}; DEMO_THRU = _td['through']
except Exception: pass
ROOM_BIN = None   # filled from ROOM_FILLS below
# empty-lot room by ward, in wards.json order, as the five map classes (0 = under 500 ... 4 = 4,000+)
ROOM_CLASS = None
PROJ = [('The 78', 10000, 0, 'Under way', 'Fire stadium broke ground Mar. 3, 2026, to open for the 2028–29 season; no date yet for homes', 'Chicago Sun-Times', 'Mar. 3, 2026', 'https://chicago.suntimes.com/real-estate/2026/03/03/chicago-fire-football-club-breaks-ground-650-million-stadium-78'),
        ('1901 Project', 9463, 0, 'Under way', 'Construction began summer 2026 with a music hall due in 2028. The zoning allows 9,463 homes around the United Center; no date yet for them. <a href="https://gisapps.chicago.gov/gisimages/zoning_pds/PD522.pdf" target="_blank" rel="noopener">City zoning file</a>', 'Chicago Sun-Times', 'Sept. 18, 2026', 'https://chicago.suntimes.com/real-estate/2026/09/18/music-venue-expected-to-be-centerpiece-of-7-billion-development-project-near-united-center'),
        ('Bronzeville Lakefront', 6800, 0, 'Planning', 'On Nov. 12, 2026 the owners and Capri Investment Group pitched a $10 billion plan around a domed 75,000-seat Bears stadium, with 5,000+ homes on and near the site. An updated infrastructure plan was due to the city Dec. 14. The Bears declined to comment. The picture shows the plan the city approved, without a stadium', 'Chicago Sun-Times', 'Nov. 12, 2026', 'https://chicago.suntimes.com/bears-stadium/2026/11/12/michael-reese-hospital-developers-10-billion-stadium-bears'),
        ('Cabrini-Green (Chicago Housing Authority)', 4080, 0, 'Planning', 'Final plan presented Oct. 2026: about 4,100 homes on 16 sites; rezoning comes next, no date yet for developers', 'Chicago YIMBY', 'Oct. 10, 2026', 'https://chicagoyimby.com/2026/10/city-presents-final-version-of-cabrini-now-framework-plan.html'),
        ('Foundry Park', 3737, 0, 'Under way', 'Broke ground Oct. 21, 2026. The first tower crane permit came in December, for an eight-story building with 252 homes. Council approved its $201.6M property-tax subsidy (TIF) in the fall', 'Chicago YIMBY', 'Dec. 12, 2026', 'https://chicagoyimby.com/2026/12/foundry-park-forges-ahead-with-its-first-tower-crane-permit.html'),
        ('North Union', 2656, 649, 'Partly built', '920 N. Wells (238 homes) and 868 N. Wells (411) are finished. A permit issued Dec. 9, 2026 lets work restart on 220 W. Chestnut, with 80 homes', 'Chicago YIMBY', 'Dec. 11, 2026', 'https://chicagoyimby.com/2026/12/north-unions-220-west-chestnut-lands-its-construction-permit.html'),
        ('Halsted Pointe', 2650, 0, 'Under way', 'The first of six buildings, 46 stories with 464 homes, is going up at 931 N. Halsted, due in 2028. The developer, Onni, showed a new design for the rest on Nov. 19, 2026 and expects to finish in 2033', 'Chicago Sun-Times', 'Nov. 20, 2026', 'https://chicago.suntimes.com/real-estate/2026/11/20/towers-redesigned-onni-group-developer-exhibits-fresh-plan-goose-island'),
        ('Halsted Landing', 2451, 0, 'Stalled', 'Also by Onni. The Zoning Committee passed it July 15, 2025, but the full City Council put off its vote and hasn’t taken it up since. Universal has a 10-year deal to use part of the site. <a href="https://gisapps.chicago.gov/gisimages/zoning_pds/PD1399.pdf" target="_blank" rel="noopener">City zoning file</a>', 'Chicago Sun-Times', 'Nov. 20, 2026', 'https://chicago.suntimes.com/real-estate/2026/11/20/towers-redesigned-onni-group-developer-exhibits-fresh-plan-goose-island'),
        ('NOMA', 2269, 0, 'Planning', 'City Council approved four towers and a hotel in River West on Oct. 26, 2022. The lead developer sold its share to its investors in 2025; no start date yet', 'The Real Deal', 'Nov. 12, 2025', 'https://therealdeal.com/chicago/2025/11/12/jeff-shapack-exits-big-development-with-alec-litowitz-buyout/')]
BOND = 'https://www.chicago.gov/content/dam/city/sites/business-and-neighborhood-development-strategy/pdf/Housing-and-Economic-Development-Bond-Book-(Updated-2024.07.03).pdf'
RENT = dict(zip(range(2019, 2027), [1606, 1656, 1574, 1743, 1871, 1964, 2056, 2190]))          # Zillow ZORI, each January
CPI = {int(k): v for k, v in json.load(open(os.path.join(ROOT, 'budget', 'data', 'budget.json')))['cpi'].items()}   # CPI-U annual averages; 2026 = months published so far

# ---------------------------------------------------------------- live numbers
ytd, goal_, l12 = T['ytd'], T['goal'], T['last12']
Y = {y['year']: y for y in T['years']}
THRU = day(T['through']); UPDATED = day(T['updated'], True); TD_THRU = day(DEMO_THRU)
pct = round(100 * ytd['homes'] / ytd['needed_so_far']); vs = round(100 * (ytd['homes'] / ytd['prev'] - 1))
net26 = round((ytd['homes'] - DEMO[2026]) / 10) * 10
behind = ytd['homes'] < ytd['needed_so_far']

def ward_homes():
    """2020 Census homes per ward: block centers from the Bears data, placed in the 2023 wards."""
    B = open(os.path.join(ROOT, 'bears', 'data', 'blocks.bin'), 'rb').read(); n = struct.unpack('<I', B[:4])[0]; o = 4
    xs = struct.unpack('<%dh' % n, B[o:o + 2 * n]); o += 2 * n; ys = struct.unpack('<%dh' % n, B[o:o + 2 * n]); o += 4 * n
    ho = struct.unpack('<%dH' % n, B[o:o + 2 * n])
    lat0, lon0, K = 41.85, -87.65, 111319.49; kx = K * math.cos(math.radians(lat0))
    polys = []
    for w in WARDS:
        for p in w['polys']:
            r = p[0]; X = [c[0] for c in r]; Yc = [c[1] for c in r]; polys.append((w['ward'], r, min(X), max(X), min(Yc), max(Yc)))
    def inside(x, y, r):
        c = False; j = len(r) - 1
        for i in range(len(r)):
            xi, yi = r[i]; xj, yj = r[j]
            if (yi > y) != (yj > y) and x < (xj - xi) * (y - yi) / (yj - yi) + xi: c = not c
            j = i
        return c
    out = {}
    for i in range(n):
        if not ho[i]: continue
        lon = lon0 + xs[i] * 10 / kx; lat = lat0 + ys[i] * 10 / K
        if not (-87.95 < lon < -87.5 and 41.62 < lat < 42.05): continue
        for w, r, a, b, c, d in polys:
            if a <= lon <= b and c <= lat <= d and inside(lon, lat, r): out[w] = out.get(w, 0) + ho[i]; break
    return out
WH = ward_homes()
WR = sorted(((w['ward'], w['last12'], WH[w['ward']], 1000 * w['last12'] / WH[w['ward']]) for w in T['wards']), key=lambda r: -r[3])
CITY = 1000 * sum(r[1] for r in WR) / sum(r[2] for r in WR); LOW = sum(1 for r in WR if r[3] < 1); ZERO = [r[0] for r in sorted(WR) if r[1] == 0]

# ---------------------------------------------------------------- pieces
SECTIONS = [('homes', 'Homes'), ('zoning', 'Zoning'), ('affordable', 'Affordable'),
            ('rents', 'Rents and prices'), ('transit', 'Transit'), ('streets', 'Streets'), ('capital', 'City money'), ('projects', 'Big projects'), ('springfield', 'In Springfield')]
HATCH = lambda c, bg: f'repeating-linear-gradient(135deg, {c} 0 3px, {bg} 3px 6px)'

def bars(vals, labels, fmt=f, short=None, refs=(), partial=False, plabel='', top=None, caps=None, aria='', h=210, color=NAVY, hi=None):
    """Vertical bars with the value on every bar. hi = the bars the heading talks about; the others go light. caps = a hatched cap on each bar (homes torn down); refs = dashed lines."""
    top = top or max(vals) * 1.12; n = len(vals); cols = ''
    for i, v in enumerate(vals):
        last = partial and i == n - 1
        c_ = color if hi is None or i in hi else LIGHT
        solid = HATCH(c_, '#fff' if hi is None or i in hi else '#e3edf7') if last else c_
        ht = lambda x: f'calc(var(--ch) * {x / top:.4f})'
        lab = f'<span class="bv"><span class="vl">{fmt(v)}</span><span class="vs">{(short or fmt)(v)}</span></span>'
        if caps: body = f'<i class="cap" style="height: {ht(caps[i])};"></i><i style="height: {ht(v - caps[i])}; background: {solid};"></i>'
        else: body = f'<i style="height: {ht(v)}; background: {solid}; border-radius: 3px 3px 0 0;"></i>'
        cols += f'<div class="bc">{lab}{body}</div>'
    rf = ''.join(f'<div class="ref" style="bottom: calc(var(--ch) * {v / top:.4f}); border-color: {c};"></div><span class="reft" style="bottom: calc(var(--ch) * {v / top:.4f} + 3px); color: {c};"><span class="vl">{t}</span><span class="vs">{ts}</span></span>' for v, t, ts, c in refs)
    labs = ''.join(f'<span>{l}</span>' for l in labels[:-1]) + f'<span>{labels[-1]}{"<br>" + plabel if partial and plabel else ""}</span>'
    return f'<div class="chart" role="img" aria-label="{esc(aria)}" style="--n: {n}; --ch: {h}px;"><div class="plot">{rf}{cols}</div><div class="xl">{labs}</div></div>'

def hbars(rows, unit='', maxv=None, w=62, me=None, hi=None):
    m = maxv or max(abs(r[1]) for r in rows)
    return '<div class="hb">' + ''.join(f'<div{(" data-w=" + n[5:]) if n.startswith("Ward ") else ""}{" class=me" if n == me else ""}{" class=lo" if hi is not None and k_ not in hi else ""} style="grid-template-columns: minmax(0, {w}px) minmax(0, 1fr) auto;"><span>{esc(n)}</span><div class="tr"><i style="width: {max(1.5, 100 * abs(v) / m) if v else 0:.0f}%;"></i></div><b>{t}</b></div>' for k_, (n, v, t) in enumerate(rows)) + '</div>'

def split(parts, labels=True):
    tot = sum(p[1] for p in parts)
    bar = '<div class="split" aria-hidden="true">' + ''.join(f'<i style="width: {100 * v / tot:.1f}%; background: {c};"></i>' for _, v, c, *_ in parts) + '</div>'
    key = '<div class="key">' + ''.join(f'<span><i style="background: {c};"></i>{esc(n)} · <b>{t[0] if t else f(v)}</b></span>' for n, v, c, *t in parts) + '</div>' if labels else ''
    return bar + key

SHAPES = json.load(open(os.path.join(ROOT, 'shape', 'wardshapes.json')))   # the city's 2023 ward map snapped to one grid, so neighbors share exact borders
PLACES = [('O’Hare', -87.905, 41.982), ('Uptown', -87.662, 41.966), ('Lake View', -87.655, 41.943), ('Logan Square', -87.704, 41.923), ('Austin', -87.763, 41.894), ('Loop', -87.627, 41.881), ('Pilsen', -87.663, 41.853), ('Midway', -87.752, 41.786), ('Englewood', -87.649, 41.777), ('Hyde Park', -87.593, 41.794), ('Beverly', -87.675, 41.713), ('Pullman', -87.607, 41.700)]
def wardmap(color_of, aria, info, w=300, dots=(), spots=None):
    """Ward map over the lake, with the river, expressways and L lines on top (shape/map/, from mapbase.py). info = {ward: text shown when the ward is tapped or hovered}; dots = (lon, lat, radius)."""
    q = SHAPES['q']; lon0, lon1, lat0, lat1 = -87.945, -87.52, 41.64, 42.03; k = math.cos(math.radians(41.85)); sc = w / ((lon1 - lon0) * k); h = round((lat1 - lat0) * sc)
    d = ''; P = lambda lon, lat: ((lon - lon0) * k * sc, (lat1 - lat) * sc)
    for wd, rings in SHAPES['wards'].items():
        path = ''.join('M' + ' '.join(f'{(r[i] * q - lon0) * k * sc:.1f},{(lat1 - r[i + 1] * q) * sc:.1f}' for i in range(0, len(r), 2)) + 'Z' for r in rings)
        d += f'<path d="{path}" fill="{color_of(int(wd))}" data-w="{wd}" data-t="{esc(info[int(wd)])}" tabindex="0" role="button" aria-label="Ward {wd}: {esc(info[int(wd)])}"/>'
    im = lambda n: f'<image href="/shape/map/{n}.svg" width="{w}" height="{h}"/>'
    nm = ''.join('<text x="{:.1f}" y="{:.1f}">{}</text>'.format(*P(x, y), n) for n, x, y in PLACES) + '<text class="lk_" x="262" y="96">Lake</text><text class="lk_" x="262" y="105">Michigan</text>'
    dt = ''.join('<circle cx="{:.1f}" cy="{:.1f}" r="{}"/>'.format(*P(x, y), r) for x, y, r in dots)
    if spots:                                    # many small dots: two paths of round-capped points instead of thousands of circles. spots = (rows, is this one a big dot?)
        z = lambda big: ''.join('M{:.1f},{:.1f}h0'.format(*P(r[0], r[1])) for r in spots[0] if spots[1](r) == big)
        dt = f'<path class="s0" d="{z(False)}"/><path class="s1" d="{z(False)}"/><path class="k0" d="{z(True)}"/><path class="k1" d="{z(True)}"/>'
    return (f'<svg class="wmap" viewBox="0 0 {w} {h}" role="group" aria-label="{esc(aria)}">{im("under")}<g class="ws">{d}</g>{im("over")}<g class="dt" aria-hidden="true">{dt}</g><g class="nm" aria-hidden="true">{nm}</g></svg>'
            '<p class="winfo" aria-live="polite">Tap or point at a ward to see its numbers.</p>')
GOALN = {'t': ''}
def goal(title, text, label=None, url=None, none=False):
    """What the section is measured against: a city program with a target gets a card; where there is none, it is a line in How we count."""
    link = f' <a href="{url}" target="_blank" rel="noopener">{label} ›</a>' if url else ''
    if none: GOALN['t'] = f'<p class="fine note"><b>{title}.</b> {text}{link}</p>'; return ''
    return f'<section class="card pad goalc"><span class="tag">The official goal</span><h2>{title}</h2>{more("What it says", '<p class="sub">' + text + link + '</p>')}</section>'

def tiles(items, cols=4):
    return f'<section class="strip c{cols}">' + ''.join((f'<a class="card tile" href="{u[0]}"><b>{b}</b><span>{s} ›</span></a>' if u else f'<div class="card tile"><b>{b}</b><span>{s}</span></div>') for b, s, *u in items) + '</section>'
EMB, PINFO = {}, {}   # embeddable cards (id -> section, title, html) and each section's dates and sources, for /embed/
def card(title, cap, body, cls='', emb=None):
    # title: the chart's name, or (name, finding). The finding is the heading readers see; the name lists the chart on /press/ (owner, Dec. 25, 2026: say what the numbers mean)
    name, title = title if isinstance(title, tuple) else (title, title)
    btn = f'<button type="button" class="embb" data-emb="{emb}" aria-label="Embed or link to this chart">Embed</button>' if emb else ''
    hd = f'<div class="hd">{btn}<h2>{title}</h2>' + (f'<p class="cap">{cap}</p>' if cap else '') + '</div>' if title else ''
    if emb: EMB[emb] = (emb.split('-')[0], name, f'<section class="card pad {cls}"><div class="hd"><h2>{title}</h2>' + (f'<p class="cap">{cap}</p>' if cap else '') + f'</div>{body}</section>')
    idat = f' id="{emb}"' if emb else ''
    return f'<section class="card pad {cls}"{idat}>{hd}{body}</section>'
CSVS = {}   # chart -> its spreadsheet file
def mapfig(m, k, extra=''):
    """A map with its reading, legend and controls in a column beside it."""
    svg, _, info = m.partition('<p class="winfo"'); return f'<div class="mapr mapb"><div class="mp"><div class="wrapm">{svg}</div></div><div class="mside">{"<p class=" + chr(34) + "winfo" + chr(34) + info if info else ""}{k}{extra}</div></div>'
def beat(title, say, fig, emb=None, data=None, cls='', side=''):
    """One step of the story: the finding, a sentence or two, one chart. title may be (name, finding); data = (file name, head, rows) puts a CSV next to it. side = a short list under the words."""
    name, title = title if isinstance(title, tuple) else (title, title); a = ''
    if data: a += f'<a href="{story.csv_file(ROOT, data[0], data[1], data[2])}" download>Download the data</a>'
    if emb:
        a += f'<button type="button" class="embb" data-emb="{emb}" aria-label="Embed or link to this chart">Embed</button>'
        EMB[emb] = (emb.split('-')[0], name, f'<section class="card pad"><div class="hd"><h2>{title}</h2><p class="cap">{say}</p></div>{fig}{side}</section>')
    return (f'<section class="card pad beat {cls}"' + (f' id="{emb}"' if emb else '') + f'><div class="btx"><h2>{title}</h2><p class="say">{say}</p>{side}' + (f'<p class="bacts">{a}</p>' if a else '') + f'</div><div class="bf">{fig}</div></section>')
def numbers(items, go=''):
    """Everything behind the page, closed. items = (label, file name or '', head, rows, note or extra html, right-aligned columns)."""
    o = ''
    for label, fn, head, rows, extra, right in items:
        t = table(head, rows, right=right) if head else ''
        o += f'<details><summary>{label}' + (f'<span>{f(len(rows))} rows</span>' if head and len(rows) > 12 else '') + f'</summary><div class="nb">{t}{extra}' + (f'<a class="sc-btn csv" href="{story.csv_file(ROOT, fn, head, rows)}" download>Download as CSV</a>' if fn else '') + '</div></details>'
    return f'<section class="card pad nums" id="numbers"><div class="hd"><h2>All the numbers</h2><p class="cap">Every table behind this page. Each one downloads as a spreadsheet file.</p></div>{o}{go}</section>'
def toggle(a, b):   # the same chart two ways: (label, html) twice
    return (f'<div class="tog"><div class="sc-seg" role="group"><button type="button" aria-checked="true" role="radio" data-k="0">{a[0]}</button><button type="button" aria-checked="false" role="radio" data-k="1">{b[0]}</button></div><div data-v="0">{a[1]}</div><div data-v="1" hidden>{b[1]}</div></div>')
def more(label, html): return f'<details class="all"><summary>{label}</summary><div class="mbody">{html}</div></details>'   # detail that waits behind a tap
def prow(name, status, cls, due, text, budget, sname, sdate, url):   # one project, one line; the rest opens
    return (f'<details class="prow"><summary><b>{name}</b><span class="chip {cls}">{status}</span><span class="due">{due}</span></summary><p class="sub">{text} Budget: {budget}. <a href="{url}" target="_blank" rel="noopener">{sname}, {sdate}</a></p></details>')
def key(items): return '<div class="key">' + ''.join(f'<span><i style="background: {c};{x}"></i>{t}</span>' for t, c, x in items) + '</div>'
KLINES = [('road', '#7a8694', 'Expressway'), ('dash', '#1a1d21', 'L line'), ('line', '#8fc3de', 'River')]
def ky(rows, cls=''):
    """The shared map key (scKy in shape/guard.js, "ONE MAP KEY" in shape.css): rows = (kind, color, words) or ('h', heading)."""
    li = lambda r: f'<li class="h">{r[1]}</li>' if r[0] == 'h' else f'<li><i class="{r[0]}" style="--{"g" if r[0] == "ramp" else "k"}:{r[1]}" aria-hidden="true">{"1" if r[0] == "num" else ""}</i><span>{r[2]}</span></li>'
    return f'<ul class="sc-ky {cls}">' + ''.join(li(r) for r in rows) + '</ul>'
def mapkey(title, shades, lines=KLINES):
    """Under or beside a map: what the shades count, then what the dots and lines are (owner, Dec. 29, 2026: every map says what its dots, icons and colors mean)."""
    return f'<div class="mky"><b>{title}</b>{shades}{ky(lines)}</div>'
def meter(p): return f'<div class="meter" role="img" aria-label="{p} percent of the homes needed by now"><i style="width: {min(100, p)}%;"></i></div>'
def table(head, rows, right=(), cls=''):
    th = ''.join(f'<th{" class=n" if i in right else ""}>{h}</th>' for i, h in enumerate(head))
    tr = ''.join('<tr>' + ''.join(f'<td{" class=n" if i in right else ""} data-l="{esc(re.sub("<[^>]+>", "", head[i]))}">{c}</td>' for i, c in enumerate(r)) + '</tr>' for r in rows)
    return f'<div class="tw"><table class="{cls}"><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table></div>'

def spark(vals, partial=False, rng=None):
    m = max(vals); out = ''
    for i, v in enumerate(vals):
        last = i == len(vals) - 1
        bg = HATCH(NAVY, '#fff') if (partial and last) else (NAVY if last else '#c5d4ea')
        out += f'<i style="height: {max(6, round(100 * v / m))}%; background: {bg};"></i>'
    return f'<div class="spark" aria-hidden="true"><div>{out}</div><p><span>{rng[0]}</span><span>{rng[1]}</span></p></div>'
def minisplit(parts, cap):
    tot = sum(v for v, _ in parts)
    return '<div class="spark" aria-hidden="true"><div class="ms">' + ''.join(f'<i style="width: {100 * v / tot:.1f}%; background: {c};"></i>' for v, c in parts) + f'</div><p><span>{cap}</span></p></div>'

# ---------------------------------------------------------------- page shell
HEAD = open(os.path.join(ROOT, 'wards', 'index.html')).read()
HEADER = re.search(r'<header class="sc-head">.*?</header>', HEAD, flags=re.S).group(0)
sys.path.insert(0, os.path.join(ROOT, 'tools', 'site')); from nav import nav_for, NAV_RE   # the one nav definition
def header(slug):
    return NAV_RE.sub(lambda m: nav_for('/progress/' + (slug + '/' if slug else '')), HEADER, count=1)
def pills(slug):
    return ('<nav class="pills" aria-label="Progress sections"><a class="back" href="/progress/">‹ Progress</a>'
            + ''.join(f'<a href="/progress/{s}/"{" aria-current=page" if s == slug else ""}>{t}</a>' for s, t in SECTIONS) + '</nav>')
def page(slug, title, desc, main):
    path = '/progress/' + (slug + '/' if slug else '')
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<link rel="icon" href="/shape/icon.svg" type="image/svg+xml"><link rel="icon" href="/favicon.ico" sizes="32x32"><link rel="apple-touch-icon" href="/shape/icon-180.png"><link rel="manifest" href="/site.webmanifest"><script src="/shape/guard.js"></script>
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{esc(title) + ' · ' if slug else ''}Progress · Shape Chicago</title>
<meta name="description" content="{esc(desc)}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:image" content="https://shapechicago.city/shape/art/og-{'decisions' if slug.startswith('decisions') else 'progress'}.jpg">
<meta name="twitter:card" content="summary_large_image">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Instrument+Sans:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/shape/shape.css">
<link rel="stylesheet" href="/progress/progress.css">
</head>
<body class="pg">
{header(slug)}
<main class="sc-main">
{main}
</main>
<footer class="sc-foot" data-sc-foot>Not affiliated with the City of Chicago.</footer>
<script src="/shape/shape.js"></script><script src="/shape/draw.js" defer></script>
<script>
/* "In N days" on the decisions coming up */
/* ward maps: point at or tap a ward (or a ward in the lists beside it) */
document.querySelectorAll(".mapr").forEach(mp => {{ const box = mp.closest(".beat") || mp.closest(".card") || mp;
  const info = box.querySelector(".winfo"), svg = box.querySelector(".wmap"); if (!svg) return; let pinned = null;
  const show = w => {{ const p = svg.querySelector('path[data-w="' + w + '"]'); if (!p) return;
    svg.querySelectorAll("path.on").forEach(e => e.classList.remove("on")); box.querySelectorAll(".hb .on").forEach(e => e.classList.remove("on"));
    p.classList.add("on"); p.parentNode.appendChild(p); box.querySelectorAll('.hb [data-w="' + w + '"]').forEach(e => e.classList.add("on"));
    info.innerHTML = "<b>Ward " + w + "</b> · " + p.dataset.t + ' · <a href="/wards/#' + w + '">Ward ' + w + "’s record ›</a>"; }};
  const over = e => {{ const t = e.target.closest("[data-w]"); if (t && pinned === null) show(t.dataset.w); }};
  const pick = e => {{ const t = e.target.closest("[data-w]"); if (!t || e.target.closest("a")) return; pinned = t.dataset.w; show(pinned); }};
  box.addEventListener("pointerover", over); box.addEventListener("focusin", over); box.addEventListener("click", pick);
  box.addEventListener("keydown", e => {{ if (e.key === "Enter" || e.key === " ") {{ pick(e); if (e.target.matches("path")) e.preventDefault(); }} }});
}});
document.querySelectorAll("ol.dl li[data-date]").forEach((e, i, all) => {{ const past = new Date(e.dataset.date + "T23:59:59") < Date.now(), next = !past && (i === 0 || new Date(all[i - 1].dataset.date + "T23:59:59") < Date.now());
  e.classList.add(past ? "past" : next ? "next" : "later"); e.querySelector(".st").textContent = past ? "Date passed" : next ? "Next" : ""; }});
(function(){{ const sel = document.getElementById("zipSel"), out = document.getElementById("zipOut"); if (!sel) return;
  const D = JSON.parse(document.getElementById("zipData").textContent), usd = v => v == null ? "–" : "$" + v.toLocaleString("en-US"), BR = ["Studio", "One bedroom", "Two bedrooms", "Three bedrooms", "Four bedrooms"];
  const show = () => {{ const d = D[sel.value]; if (!d) return; const up = Math.round(100 * (d.r[2] / d.r19 - 1));
    out.innerHTML = '<h3>Rent in ' + sel.value + ', fiscal 2027</h3><div class="hb">' + d.r.map((v, i) => '<div style="grid-template-columns: minmax(0, 118px) minmax(0, 1fr) auto;"><span>' + BR[i] + '</span><div class="tr"><i style="width: ' + Math.round(100 * v / Math.max(...d.r)) + '%;"></i></div><b>' + usd(v) + '</b></div>').join("") + "</div>"
      + '<p class="sub" style="margin-top:12px">A two-bedroom in ' + sel.value + " was figured at " + usd(d.r19) + " for fiscal 2019, so the figure is " + (up >= 0 ? "up " : "down ") + Math.abs(up) + "% in eight years."
      + (d.p == null ? " There is no house price index for this ZIP code." : " House prices there " + (d.p >= 0 ? "rose " : "fell ") + Math.abs(d.p) + "% from 2019 to 2025.") + "</p>"; }};
  const Z = [...document.querySelectorAll(".zmap [data-z]")], mark = () => Z.forEach(p => {{ const on = p.dataset.z === sel.value; p.classList.toggle("on", on); if (on) p.parentNode.appendChild(p); }}); let tap = null; const keep = () => {{ try {{ localStorage.setItem("sc-zip", sel.value); }} catch (e) {{}} }};
  try {{ const z = localStorage.getItem("sc-zip"); if (z && D[z]) sel.value = z; }} catch (e) {{}}
  Z.forEach(p => {{ const go = () => {{ sel.value = p.dataset.z; show(); mark(); keep(); }}; p.addEventListener("click", go); p.addEventListener("keydown", e => {{ if (e.key === "Enter" || e.key === " "){{ e.preventDefault(); go(); }} }}); }});
  sel.addEventListener("change", () => {{ show(); mark(); keep(); }}); show(); mark(); }})();
/* what affordable means for your household */
(function(){{ const o = document.getElementById("afOut"), J = document.getElementById("afData"); if (!o || !J) return; const D = JSON.parse(J.textContent), usd = v => "$" + v.toLocaleString("en-US"), B = document.querySelectorAll(".afp [data-n]");
  B.forEach(b => b.addEventListener("click", () => {{ B.forEach(x => x.setAttribute("aria-pressed", String(x === b))); const r = D.d[+b.dataset.n], top = Math.max(D.ask, ...r.map(x => x[1]));
    [...o.querySelectorAll(".hb > div")].forEach((e, i) => {{ const v = i < 3 ? r[i][1] : D.ask; if (i < 3) e.querySelector("span").textContent = "Earning up to " + usd(r[i][0]); e.querySelector("i").style.width = Math.round(100 * v / top) + "%"; e.querySelector("b").textContent = usd(v); }}); }})); }})();
/* the crash map: show everyone or one way of getting around, and look up a street (its crashes stay dark, the rest fade) */
(function(){{ const q = document.getElementById("stQ"), o = document.getElementById("stOut"), card = document.getElementById("streets-crashes"), svg = card && card.querySelector("svg.wmap"); if (!q || !svg) return;
  const P = [...document.querySelectorAll("#stL option")], g = svg.querySelector(".dt"), base = [...g.children].map(e => e.getAttribute("d")), wards = [...svg.querySelectorAll(".ws path")].map(e => [e, e.getAttribute("fill"), e.dataset.t]), list = card.querySelector(".blist .hb"), list0 = list && list.innerHTML, keys = [...card.querySelectorAll(".mside .key > span")], key0 = keys.map(k => k.innerHTML);
  const wd = document.getElementById("wfD"), D = wd && JSON.parse(wd.textContent), wo = document.getElementById("wfOut"), B = [...card.querySelectorAll(".wf .chip")]; let C = null, on = null, way = "";
  const say = t => {{ o.textContent = t; }}, clear = () => {{ if (on) on.remove(); on = null; svg.classList.remove("one"); }}, norm = t => t.toLowerCase().replace(/[^a-z0-9 ]/g, "").replace(/\\b(north|south|east|west|n|s|e|w)\\b (?=.{{3}})/, "").trim();
  const load = async () => C = C || await fetch("/tracker/crashes.json").then(r => r.json()).catch(() => null), lo = -87.945, la = 42.03, c = Math.cos(41.85 * Math.PI / 180), sc = 300 / ((-87.52 - lo) * c);
  const rows = () => C.rows.map((r, n) => {{ if (!way) return [r[0], r[1], r[2], r[3], C.on[n]]; const m = C.who[n].match(new RegExp(way + "(\\\\d)(\\\\d)")); return m && [r[0], r[1], +m[1], +m[2], C.on[n]]; }}).filter(Boolean);
  const z = (R, d) => R.filter(r => (r[2] > 0) === d).map(r => "M" + ((r[0] - lo) * c * sc).toFixed(1) + "," + ((la - r[1]) * sc).toFixed(1) + "h0").join(""), num = (k, u) => (k ? k + (k === 1 ? " person" : " people") + " killed" + (u ? " and " : "") : "") + (u ? u + " seriously hurt" : "") + " in 12 months";
  const go = async () => {{ const t = norm(q.value); clear(); if (!t) return say(""); const h = P.find(x => norm(x.value) === t) || P.find(x => norm(x.value).startsWith(t));
    if (!h) return say("No one was killed or seriously hurt on that street in these 12 months, or it goes by another name."); q.value = h.value; await load(); if (!C || !C.names) return say("Couldn’t load the crash list. Try again.");
    const i = C.names.indexOf(h.dataset.r), H = rows().filter(r => r[4] === i), [k, u] = way ? H.reduce((a, r) => [a[0] + r[2], a[1] + r[3]], [0, 0]) : C.by[i];
    on = document.createElementNS("http://www.w3.org/2000/svg", "g"); on.setAttribute("class", "dt hit"); on.innerHTML = '<path class="s0" d="' + z(H, false) + '"/><path class="s1" d="' + z(H, false) + '"/><path class="k0" d="' + z(H, true) + '"/><path class="k1" d="' + z(H, true) + '"/>'; g.after(on); svg.classList.add("one");
    o.innerHTML = '<b translate="no"></b><span></span>'; o.firstChild.textContent = h.value; o.lastChild.textContent = k + u ? num(k, u) : "No one in these 12 months"; }};
  const pick = async w => {{ if (w) {{ await load(); if (!C || !C.who) return; }} way = w; B.forEach(b => b.setAttribute("aria-pressed", String(b.dataset.g === w)));
    if (!w) {{ [...g.children].forEach((e, i) => e.setAttribute("d", base[i])); wards.forEach(([e, f, t]) => {{ e.setAttribute("fill", f); e.dataset.t = t; }}); keys.forEach((k, i) => k.innerHTML = key0[i]); keys.forEach(k => k.hidden = false); if (list) list.innerHTML = list0; wo.textContent = ""; }}
    else {{ const R = rows(), s0 = z(R, false), k0 = z(R, true); [...g.children].forEach((e, i) => e.setAttribute("d", i < 2 ? s0 : k0));
      const W = D.w[w], tot = n => W[n] ? W[n][0] + W[n][1] : 0, m = Math.max(...wards.map(([e]) => tot(e.dataset.w))), cut = [...new Set([0, 1, 2, 3, 4].map(i => Math.round(i * (m + 1) / 5)))], shade = [0, 1, 2, 3, 4].map(i => key0[4 - i].match(/background: ([^;"]+)/)[1]);
      wards.forEach(([e]) => {{ const n = e.dataset.w, v = W[n] || [0, 0], t = tot(n); let i = cut.length - 1; while (cut[i] > t) i--; e.setAttribute("fill", shade[i]); e.dataset.t = v[0] + " killed, " + v[1] + " seriously hurt in 12 months"; }});
      keys.slice(0, 5).forEach((k, j) => {{ const i = 4 - j; k.hidden = i >= cut.length; if (k.hidden) return; const a = cut[i], b = cut[i + 1]; k.innerHTML = '<i style="background: ' + shade[i] + ';"></i>' + (i === cut.length - 1 ? a + " or more" : b - 1 > a ? a + "–" + (b - 1) : a); }});
      if (list) {{ const S = {{}}; R.forEach(r => {{ if (r[4] >= 0) S[r[4]] = (S[r[4]] || 0) + r[2] + r[3]; }}); const T = Object.entries(S).sort((a, b) => b[1] - a[1] || C.names[a[0]].localeCompare(C.names[b[0]])).slice(0, 8), nm = i => (P.find(x => x.dataset.r === C.names[i]) || {{value: C.names[i]}}).value, row = list.firstElementChild.style.gridTemplateColumns;
        list.innerHTML = T.map(([i, n]) => '<div style="grid-template-columns: ' + row + ';"><span></span><div class="tr"><i style="width: ' + Math.round(100 * n / T[0][1]) + '%;"></i></div><b>' + n + '</b></div>').join(""); [...list.children].forEach((e, j) => e.firstElementChild.textContent = nm(T[j][0])); }}
      wo.textContent = num(D.n[w][0], D.n[w][1]); }}
    if (q.value.trim()) go(); }};
  B.forEach(b => b.addEventListener("click", () => pick(b.dataset.g))); q.addEventListener("change", go); q.form.addEventListener("submit", e => {{ e.preventDefault(); go(); }}); }})();
/* two ways to see one chart */
document.querySelectorAll(".tog").forEach(t => t.querySelectorAll(".sc-seg button").forEach(b => b.addEventListener("click", () => {{ t.querySelectorAll(".sc-seg button").forEach(x => x.setAttribute("aria-checked", String(x === b))); t.querySelectorAll("[data-v]").forEach(v => v.hidden = v.dataset.v !== b.dataset.k); }})));
/* Embed: copy an iframe or a link for this chart */
document.querySelectorAll(".embb").forEach(b => b.addEventListener("click", () => {{
  const id = b.dataset.emb, card = b.closest(".card"), src = location.origin + "/embed/" + id + "/", h = Math.max(320, Math.round(card.offsetHeight + 70));
  const code = '<iframe src="' + src + '" title="' + card.querySelector("h2").textContent.replace(/"/g, "&quot;") + ' (Shape Chicago)" width="100%" height="' + h + '" style="border:0;max-width:820px" loading="lazy"></iframe>';
  const d = scInfo("Embed this chart", '<p>Free to use with credit to Shape Chicago. It updates itself when the numbers change.</p>'
    + '<label for="embc">Embed code</label><textarea id="embc" rows="4" readonly></textarea><label for="embl">Link to this chart</label><input id="embl" readonly>'
    + '<div class="row"><button type="button" class="sc-btn primary" id="embcp">Copy code</button><button type="button" class="sc-btn" id="emblc">Copy link</button><a class="sc-btn" href="' + src + '" target="_blank" rel="noopener">See it</a></div>'
    + '<p class="learnmore"><a href="/press/">More charts, and how to cite them</a></p>'); d.classList.add("embd");
  d.querySelector("#embc").value = code; d.querySelector("#embl").value = location.origin + location.pathname + "#" + id;
  const cp = (t, btn) => navigator.clipboard.writeText(t).then(() => {{ const o = btn.textContent; btn.textContent = "Copied"; setTimeout(() => btn.textContent = o, 1400); }});
  d.querySelector("#embcp").onclick = e => cp(code, e.target); d.querySelector("#emblc").onclick = e => cp(d.querySelector("#embl").value, e.target); }}));
{{ const now = new Date(Date.now() - 6 * 36e5).toISOString().slice(0, 10); document.querySelectorAll(".mtg li[data-date]").forEach(e => {{ if (e.dataset.date < now) e.remove(); }}); }}   /* meetings that have passed since this page was built */
document.querySelectorAll("[data-until]").forEach(e => {{ const n = new Date(), d = Math.round((new Date(e.dataset.until + "T12:00:00") - new Date(n.getFullYear(), n.getMonth(), n.getDate(), 12)) / 864e5); if (d >= 0 && d <= 3) e.classList.add("soon"); e.textContent = d > 1 ? "In " + d + " days" : d === 1 ? "Tomorrow" : d === 0 ? "Today" : "Passed"; }});
</script>
</body>
</html>
'''
ART = {k: os.path.exists(os.path.join(ROOT, 'shape', 'art', 'progress', k + '.webp')) for k in ('homes', 'zoning', 'affordable', 'rents', 'transit', 'streets', 'capital', 'projects', 'springfield', 'decisions')}
def webp_size(fn):
    """Width and height of a WebP file from its header (standard library only: the Actions runner has no Pillow)."""
    d = open(fn, 'rb').read(40); k = d[12:16]
    if k == b'VP8X': return 1 + int.from_bytes(d[24:27], 'little'), 1 + int.from_bytes(d[27:30], 'little')
    if k == b'VP8L': b = int.from_bytes(d[21:25], 'little'); return 1 + (b & 0x3FFF), 1 + ((b >> 14) & 0x3FFF)
    return int.from_bytes(d[26:28], 'little') & 0x3FFF, int.from_bytes(d[28:30], 'little') & 0x3FFF
def pic(name):
    """Any clay picture (shape/art/<name>.webp) beside a page's name."""
    w, h = webp_size(os.path.join(ROOT, 'shape', 'art', name + '.webp'))
    return f'<img class="sc-pgart" src="/shape/art/{name}.webp" width="{w}" height="{h}" alt="" decoding="async">'
def art(slug):
    """The section's clay picture beside the headline (tools/art/learn2.py p_<slug>), or nothing."""
    if not ART.get(slug): return ''
    w, h = webp_size(os.path.join(ROOT, 'shape', 'art', 'progress', slug + '.webp'))
    return f'<img class="sc-pgart" src="/shape/art/progress/{slug}.webp" width="{w}" height="{h}" alt="" decoding="async">'
def top(slug, name, q, a, thru):
    """The page top: the question the page answers, and the answer."""
    PINFO.setdefault(slug, {}).update(name=name, thru=thru); QA[slug] = q
    t = (f'<p class="sc-trail"><a href="/">Home</a> › <a href="/progress/">Progress</a> › {name}</p><h1>{q}</h1>'
         f'<p class="sc-lede">{a}</p><p class="sc-updated">{thru}</p>')
    pic = art(slug)
    return f'<div class="top sc-pghead"><div>{t}</div>{pic}</div>' if pic else f'<div class="top sc-pghead noart"><div>{t}</div></div>'
QA = {}   # section -> its question, for the overview
def bottom(slug, note, src):
    PINFO.setdefault(slug, {}).update(src=src)
    i = [s for s, _ in SECTIONS].index(slug); prv = SECTIONS[i - 1] if i else None; nxt = SECTIONS[i + 1] if i + 1 < len(SECTIONS) else None
    nav = '<nav class="pn" aria-label="More sections">' + (f'<a class="card" href="/progress/{prv[0]}/"><span>Previous</span><b>‹ {prv[1]}</b></a>' if prv else '<span></span>') + (f'<a class="card nx" href="/progress/{nxt[0]}/"><span>Next</span><b>{nxt[1]} ›</b></a>' if nxt else '') + '</nav>'
    gn, GOALN['t'] = GOALN['t'], ''
    return f'<details class="how"><summary>How we count, and sources</summary>{gn}<p class="fine note">{note}</p><p class="fine src"><b>Sources:</b> {src}</p></details>{nav}'

# ---------------------------------------------------------------- Homes permitted (live)
YEARS = list(range(2016, 2027))
def yearchart(net, h=210):
    vals = [ytd['homes'] if y == 2026 else Y[y]['homes'] for y in YEARS]
    return bars(vals, [str(y) if True else '' for y in YEARS], short=lambda v: f'{v / 1000:.1f}k', top=11000, partial=True, plabel='so far', h=h,
                caps=[DEMO[y] for y in YEARS] if net else None,
                refs=[(goal_['close'], f'{f(goal_["close"])} a year closes the gap by 2041', f'{f(goal_["close"])} closes the gap', RED), (goal_['hold'], f'{f(goal_["hold"])} keeps it from growing', f'{f(goal_["hold"])} holds it', MUTE)],
                aria=f'Homes permitted each year, 2016 to 2026: {f(Y[2016]["homes"])} in 2016, {f(Y[2025]["homes"])} in 2025 and {f(ytd["homes"])} so far in 2026. Every year is below the {f(goal_["close"])} a year needed.')
PACE = f'<span class="chip {"bad" if behind else "good"}">{"▼ Behind pace" if behind else "▲ On pace"}</span>'
def homes():
    d26 = round(DEMO[2026] / 10) * 10
    fy = max(y for y in YEARS if y < 2026); pk = max(YEARS[:-1], key=lambda y: Y[y]['homes']); dn = round(100 * (1 - Y[fy]['homes'] / Y[pk]['homes']))
    held = [y for y in YEARS if y <= fy and Y[y]['homes'] >= goal_['hold']]
    a = (f'{"Not yet" if behind else "Yes, this year"}. The city has permitted <b>{f(ytd["homes"])}</b> homes so far in 2026. Closing the housing shortage by 2041 would take about <b>{f(goal_["close"])}</b> a year.')
    say1 = (f'It takes about {f(goal_["hold"])} homes a year just to keep the shortage from growing' + (f', and Chicago last did that in {held[-1]}.' if held else '.')
            + f' Homes also come down: about {f(d26)} this year, which leaves a net gain of about {f(net26)}.')
    yh = ['Year', 'Homes permitted', 'Torn down (estimate)', 'Finished so far', 'Permit expired']
    yr = [[str(y), f(ytd['homes'] if y == 2026 else Y[y]['homes']), f(DEMO[y]) if y in DEMO else '', f(Y[y]['finished']), f(Y[y]['expired'])] for y in sorted(Y)]
    b1 = beat(('Homes permitted each year', f'Chicago permitted {dn}% fewer homes in {fy} than in {pk}' if dn > 5 else f'{fy} was Chicago’s best year for new homes since {YEARS[0]}'), say1,
              yearchart(True, 260) + key([('Net gain', NAVY, ''), ('Torn down (estimate)', HATCH('#8a9099', '#fff'), ' border: 1px solid #c9ced6; box-sizing: border-box;'), ('2026 so far', HATCH(NAVY, '#fff'), ' border: 1px solid #c9ced6; box-sizing: border-box;')]),
              emb='homes-years', data=('homes-by-year', yh, yr))
    # where
    BIN = [(6, SEQ[4], '6 or more'), (3, SEQ[3], '3–6'), (1, SEQ[2], '1–3'), (0.0001, SEQ[0], 'Under 1'), (-1, '#eceff2', 'None')]
    rate = {r[0]: r[3] for r in WR}; col = lambda w: next(c for t, c, _ in BIN if rate[w] >= t)
    raw = sorted(WR, key=lambda r: -r[1]); t5 = round(100 * sum(r[1] for r in raw[:5]) / max(1, sum(r[1] for r in raw)))
    info = {r[0]: f'{f(r[1])} homes permitted in the last 12 months · {r[3]:.1f} for every 1,000 homes there' for r in WR}
    wh = ['Ward', 'Homes permitted, last 12 months', 'Per 1,000 homes there', 'Homes in the ward (2020 Census)']; wr = [[f'<a href="/wards/#{r[0]}">Ward {r[0]}</a>', f(r[1]), f'{r[3]:.1f}', f(r[2])] for r in raw]
    b2 = beat(('Where the homes are going', f'Five of the 50 wards got {t5}% of the new homes'), f'{LOW} wards permitted less than one new home for every 1,000 they already have, and {len(ZERO)} permitted none. Darker wards are adding homes faster for their size.',
              mapfig(wardmap(col, 'Map of Chicago’s 50 wards shaded by homes permitted per 1,000 existing homes in the last 12 months. The highest rates are near downtown and on the Near West and Near Northwest sides.', info), mapkey('New homes for every 1,000 already there, last 12 months', key([(t, c, '') for _, c, t in BIN]))), side='<div class="blist"><h3>Most new homes, last 12 months</h3>' + hbars([(f'Ward {r[0]}', r[1], f(r[1])) for r in raw[:8]], hi=range(5)) + '</div>',
              emb='homes-wards', data=('homes-by-ward', wh, wr))
    # finished
    rows = ''
    for y in range(2019, 2027):
        r = Y[y]; v = ytd['homes'] if y == 2026 else r['homes']; fi, ex = r['finished'], r['expired']; bu = max(0, v - fi - ex); p = lambda x: 100 * x / v
        rows += (f'<div><span class="y">{y}</span><div class="st"><i style="width: {p(fi):.1f}%; background: {NAVY};"></i><i style="width: {p(bu):.1f}%; background: {LIGHT};"></i><i style="width: {p(ex):.1f}%; background: #d3d9df;"></i></div>'
                 f'<span class="v"><b>{round(p(fi))}%</b> finished<span class="vl"> of {f(v)}</span></span></div>')
    fs = lambda y: round(100 * Y[y]['finished'] / Y[y]['homes']); tl = TL['years'][sorted(TL['years'])[-1]] if TL and TL.get('years') else None
    b3 = beat(('A permit is not a finished home', f'Most homes permitted by 2022 are finished. {fs(2024)}% of 2024’s are'), 'A permit isn’t a home yet.' + (f' Getting the permit takes about {tl["1"]["med"]} days for a house and {tl["50+"]["med"]} for a building with 50 or more homes. Then construction starts.' if tl and '50+' in tl and '1' in tl else ''),
              f'<div class="fin" role="img" aria-label="Share of each year\'s permitted homes that are finished today, 2019 to 2026">{rows}</div>' + key([('Finished', NAVY, ''), ('Still under way', LIGHT, ''), ('Permit expired', '#d3d9df', '')]), emb='homes-finished')
    # other cities
    b4 = ''; N = []; cnote = ''
    C = (SRC.get('bps') or {}).get('cities') or {}
    if 'Chicago' in C:
        rt = lambda c, y='2025': 1000 * C[c][y]['u'] / C[c][y]['pop']
        rk = sorted(C, key=lambda c: -rt(c)); pos = rk.index('Chicago') + 1; x = rt(rk[0]) / rt('Chicago')
        ch = ['City', 'Homes permitted per 1,000 residents, 2025', 'Homes permitted, 2025', 'Residents']; cr = [[c, f'{rt(c):.1f}', f(C[c]['2025']['u']), f(C[c]['2025']['pop'])] for c in rk]
        b4 = beat(('Chicago next to other big cities', f'Of {len(C)} big cities, Chicago permits the fewest homes for its size' if pos == len(C) else f'Chicago ranks {pos} of {len(C)} big cities for new homes, by size'),
                  f'Homes permitted in 2025 for every 1,000 residents. {rk[0]} permitted about {round(x)} times as many as Chicago.', hbars([(c, rt(c), f'{rt(c):.1f}') for c in rk], w=96, me='Chicago', hi=[pos - 1]), emb='homes-cities', data=('homes-by-city', ch, cr))
        sub = (SRC['bps'].get('suburbs') or {}); st = sorted(sub.items(), key=lambda kv: -kv[1]['2025']['u'])
        N.append(('Suburbs, homes permitted in 2025', 'homes-by-suburb', ['Suburb', 'Homes permitted'], [[n, f(v['2025']['u'])] for n, v in st], '', (1,)))
        cnote = ' The city comparison covers Chicago and 12 of the other 14 largest U.S. cities and uses the Census Building Permits Survey’s yearly place file and the population it carries for each place; Jacksonville, Indianapolis and Charlotte are filed under their county governments there and are left out. New York is its five boroughs added together. Suburbs are Illinois places of 25,000 or more people in the Chicago metro area.'
    big = sorted((p for p in T['projects'] if p['date'][:4] == '2026'), key=lambda p: -p['homes'])[:25]
    items = [('Every year since 2010', 'homes-by-year', yh, yr[::-1], '', (1, 2, 3, 4)), ('All 50 wards', 'homes-by-ward', wh, wr, '', (1, 2, 3)),
             ('The biggest projects permitted this year', 'homes-biggest', ['Address', 'Neighborhood', 'Homes', 'Permitted'], [[esc(p['addr']), esc(p['ca']), f(p['homes']), day(p['date'], True)] for p in big], '<p class="fine"><a href="/tracker/">Search every permit ›</a></p>', (2, 3))]
    if tl:
        B = [('1', 'Single-family homes'), ('2-4', '2 to 4 homes'), ('5-49', '5 to 49 homes'), ('50+', '50 or more homes')]
        items.append(('How long a permit takes', 'homes-permit-days', ['Building', 'Middle case, days', 'Permits counted'], [[l, str(tl[k]['med']), f(tl[k].get('n', 0))] for k, l in B if k in tl], timelines_more(), (1, 2)))
        timelines_card()
    lost = [['Homes lost to renovations since 2019', 'at least 688'], ['Homes added by renovations since 2019', 'at least 379'], ['Registered short-term rentals', '3,767'], ['Coach houses and basement homes past the city’s first step', '580']]
    items += N + [('Other ways homes come and go', 'homes-other', ['', 'Homes'], lost, '', (1,))]
    goal('The city has not set a citywide target for new homes', f'The pace on this page is our own yardstick: Chicago’s share of the region’s housing shortage, closed by 2041 ({f(goal_["close"])} homes a year). The nearest official plan is the 2024–2028 Housing and Economic Development Bond, which projects 600 to 1,000 affordable rental homes, 750 homes on empty lots in neighborhoods and 600 or more mixed-income homes every five years from a new city fund.', 'The bond plan', BOND, none=True)
    note = ('The pace is the housing simulator’s goal, an estimate: Chicago’s share of the regional shortage, closed by 2041. Over 2010–2025 our permit total is within 1% of the Census permit survey; single years differ by 8% on average. '
            f'Torn-down homes are an estimate, counted every morning through the newest demolition permit ({TD_THRU}): each permit is matched to the building at its address in the city’s 2013 footprints (the one its point falls in, or the nearest within 12 m) to read how many homes it held. Permits for only a garage or porch are left out, and so are matches to a building much bigger than the one the permit describes. Looser or tighter matching moves a year’s figure by about a tenth. Most teardowns are followed by a new building, which the permit count includes. '
            'Renovation figures come from permits whose wording states the change (for example “convert from 3 units to 2”), leaving out permits that expired or were cancelled. We catch roughly half of the cuts and fewer of the additions, so both are floors, and neither is subtracted or added in the net figure. '
            'In all, at least 525 buildings lost homes (374 became single-family homes; 331 had been two-flats) and at least 281 gained them. About 1 in 4 demolition permits mention fire damage, a court order or a vacant building. Homes per ward come from the 2020 Census. “Finished” means the city marked the permit complete or issued a certificate of occupancy. Coach house applications are counted from Mar. 31, 2026; the 2021–2025 pilot cleared 907; cleared is not built.' + cnote)
    d1 = f'So far this year: {f(ytd["homes"])} homes permitted, about {f(d26)} torn down, a net gain of about {f(net26)}.'
    return page('homes', 'Homes', d1, top('homes', 'Homes', 'Is Chicago building enough homes?', a, f'Permits through {THRU}, 2026, updated every morning · teardowns through {TD_THRU}') + b1 + b2 + b3 + b4
                + nxt('What would it take?', 'Allow more homes near the L, on main streets or in your own neighborhood, then watch 15 years go by and see how close you get.', [('Open the housing simulator', '/housing/'), ('See your ward', '/wards/')], 'learn/cards/shortage.webp')
                + '<a id="lost"></a>' + numbers(items)
                + bottom('homes', note, 'City of Chicago building permits (new construction, demolition and renovation); City of Chicago 2013 building footprints; Census Building Permits Survey; 2020 Census housing counts by block; City of Chicago ADU pre-approval applications and shared housing registrations.') + '<script src="/progress/homesmap.js" defer></script>')

def timelines_more():
    ys = sorted(TL['years']); a = TL['years'][ys[-1]]['all']; rv = TL.get('review') or {}
    rvn = {'Self Cert': 'Self-certified by an architect', 'Standard Plan Review': 'Standard city plan review', 'Direct Developer Services': 'Developer Services (large projects)', 'Traditional Developer Services': 'Developer Services (traditional)'}
    rvt = ''.join(f'<li><b>{v["med"]} days</b> {rvn.get(k, k)} <span>({v["n"]} permits)</span></li>' for k, v in rv.items())
    return f'<h3>By type of review</h3><ul class="dot">{rvt}</ul><p class="sub">Half of all new home permits took between {a["p25"]} and {a["p75"]} days. This is only the city’s part: design, zoning changes and financing come first. The city changed how it records application dates in late 2023, so earlier years aren’t compared.</p>'
def timelines_card():
    """How long a housing permit takes, from tracker/timelines.json (main's daily job): the embeddable chart."""
    cur = sorted(TL['years'])[-1]; B = [('1', 'Single-family homes'), ('2-4', '2 to 4 homes'), ('5-49', '5 to 49 homes'), ('50+', '50 or more homes')]
    rows = [(l, TL['years'][cur][k]['med'], f"{TL['years'][cur][k]['med']} days") for k, l in B if k in TL['years'][cur]]
    return card(('How long a housing permit takes', f'A permit for a big building takes {rows[-1][1]} days. A house takes {rows[0][1]}'), f'Days from applying to approval, the middle case in {cur}.', hbars(rows, w=150), emb='homes-timelines')

# ---------------------------------------------------------------- the snapshot sections
def follow_rows():
    """Per year passed: zoning changes with a home count, share with a permit within 12 and 24 months, homes permitted so far, homes finished."""
    today = dt.date.fromisoformat(TODAY); out = []
    for y in range(2021, today.year + 1):
        R = [r for r in ZF if r[0][:4] == str(y)]
        if not R: continue
        def share(days):
            ripe = [r for r in R if dt.date.fromisoformat(r[0]) + dt.timedelta(days=days) <= today]
            if len(ripe) < max(5, len(R) // 2): return None, len(ripe)
            ok = sum(1 for r in ripe if r[2] and 0 <= (dt.date.fromisoformat(r[2]) - dt.date.fromisoformat(r[0])).days <= days)
            return round(100 * ok / len(ripe)), len(ripe)
        out.append(dict(y=y, n=len(R), s12=share(365), s24=share(730), homes=sum(r[3] for r in R), fin=sum(r[4] for r in R), planned=sum(r[1] for r in R)))
    return out

def term_classes():
    """This Council term's zoning changes by what the new zoning allows, from the ward records (wards/data/wards.json)."""
    C = collections.Counter()
    for w in WJ['wards']:
        for z in w.get('z', []):
            if z.get('d', '') >= '2023-05-15': C[z.get('k') or 'none'] += 1
    return C

def zoning():
    FR = follow_rows(); TBD = '<span class="tbd">too early to tell</span>'
    full = [r for r in FR if r['s12'][0] is not None]; vv = [(r['s12'][0], r['y']) for r in full]; last = vv[-1]; lo_ = min(vv)
    better = last[0] > lo_[0] + 5
    a = (f'{"More often than before" if better else "Not often"}. <b>{last[0]}%</b> of the zoning changes for homes that the City Council passed in {last[1]} had a building permit within a year' + (f', up from {lo_[0]}% for {lo_[1]}.' if better else '.'))
    pc = lambda t: TBD if t[0] is None else f'{t[0]}%'
    fh = ['Year passed', 'Zoning changes with homes', 'Permit within 12 months', 'Within 24 months', 'Homes planned', 'Homes permitted so far', 'Of those, finished']
    fr = [[str(r['y']), f(r['n']), pc(r['s12']), pc(r['s24']), f(r['planned']), f(r['homes']), f(r['fin'])] for r in FR]
    b1 = beat(('What followed each year’s votes', f'More zoning votes are turning into permits: {last[0]}% within a year, up from {lo_[0]}% for {lo_[1]}' if better else 'What followed each year’s votes'),
              'A zoning change allows a building. It doesn’t build one. We follow every change the Council passes until a permit shows up at that address.',
              bars([r['s12'][0] for r in full], [str(r['y']) for r in full], fmt=lambda v: f'{v}%', top=max(v for v, _ in vv) + 6, h=210, hi=[len(full) - 1],
                   aria='Share of zoning changes for homes with a building permit within 12 months, by year passed: ' + ', '.join(f'{r["s12"][0]}% for {r["y"]}' for r in full) + '.'), emb='zoning-follow', data=('zoning-follow-through', fh, fr))
    rec = (T.get('zoning') or {}).get('recent') or []; lastd = rec[0]['final'] if rec else None
    newest = sorted([r for r in rec if r['final'] == lastd], key=lambda r: -r['homes'])[:5]; b2 = ''
    if WJ:
        C = term_classes(); tot = sum(C.values()); up, dn_ = C.get('up', 0), C.get('down', 0)
        b2 = beat(('This Council term, since May 15, 2023', f'This Council allowed more homes {f(up)} times and fewer {f(dn_)} times'),
                  f'That’s out of {f(tot)} zoning changes since May 15, 2023. The rest allow the same number, are plans for one big site, or don’t say.',
                  split([('More homes per lot', up, NAVY), ('Same', C.get('same', 0), LIGHT), ('Fewer', dn_, RED3), ('Big-site plans', C.get('pd', 0), GRAY)])
                  + (f'<div class="plain2"><h3>Newest approvals, {day(lastd, True)}</h3>' + hbars([(esc(r['title'][:40]), r['homes'], f'{f(r["homes"])} homes') for r in newest], w=190) + '</div>' if newest else ''))
    fill = {w['ward']: ROOM_FILLS[i] for i, w in enumerate(WARDS)}
    b3 = beat(('Room on empty lots, by ward', 'Empty lots have room for 110,000 homes, mostly on the South and West sides'),
              'That is what today’s zoning allows on the 33,327 empty private lots outside downtown. No vote needed.',
              mapfig(wardmap(lambda w: fill[w], 'Map of Chicago’s 50 wards shaded by how many homes today’s zoning allows on empty lots. Most room is on the South and West sides.', {w: 'room for ' + ROOM_BAND[fill[w]] + ' homes on empty lots' for w in fill}), mapkey('Homes the zoning allows on empty lots', key([(t, c, '') for t, c in zip(['Under 500', '500–1,000', '1,000–2,000', '2,000–4,000', '4,000+'], SEQ)][::-1]))), side='<div class="blist"><h3>Most room</h3>' + hbars([(f'Ward {w}', n, f(n)) for w, n in ROOM_TOP[:5]]) + '</div>')
    items = [('Every year’s votes', 'zoning-follow-through', fh, fr, '<p class="fine">At least 46% of the homes permitted from 2014 to 2025 are on land rezoned in the five years before.</p>', (1, 2, 3, 4, 5, 6)),
             ('Recent zoning changes with homes', 'zoning-recent', ['Passed', 'Where', 'Homes planned'], [[day(r['final'], True), esc(r['title'][:60]), f(r['homes'])] for r in rec[:60]], '<p class="fine"><a href="/wards/">See every zoning change in your ward ›</a></p>', (2,)),
             ('Room under today’s zoning, outside downtown', 'zoning-room', ['Kind of lot', 'More homes allowed, on paper'], [['Empty lots', '110,000'], ['Lots with a shop or other building, no homes', '171,000'], ['Lots that already have homes', '203,000']], '<p class="fine">About 1 in 4 lots with homes hold more than today’s rules allow.</p>', (1,)),
             ('Room on empty lots: most and least', 'zoning-room-wards', ['Ward', 'Homes allowed on empty private lots'], [[f'Ward {w}', f(n)] for w, n in ROOM_TOP], '', (1,))]
    goal('The city has no target for how fast a rezoning turns into homes', 'Its Cut the Tape initiative, begun in 2024, is the program meant to speed approvals and permits. It reports steps taken, not a number to hit.', 'Cut the Tape', 'https://www.chicago.gov/city/en/depts/mayor/press_room/press_releases/2025/may/Cut-the-Tape-Year-of-Progress.html', none=True)
    note = ('Over 2014–2025, 69,927 homes were permitted and 56% of those on rezoned land were in planned developments, which the Council approves one by one. In this Council term’s count, changes whose before-and-after zoning couldn’t be read from the paperwork are left out; “more homes per lot” compares what the zoning allows, not what was proposed.</p><p class="fine note">A zoning change is the Council changing what can be built on a lot. Why “at least 46%”: the zoning map keeps only the latest change on each site, so earlier ones are lost and the true share is higher; that figure and the 56% come from our Nov. 9, 2026 analysis of permits 2014–2025. '
            'The yearly chart counts zoning changes since 2021 whose application gives a number of homes. A permit counts if it is for new homes inside the area the change rezoned (from the city’s zoning map, matched by ordinance number), or on the same street within 8 house numbers of the rezoned address on the same side, on or after the vote. '
            'A year shows a share only once at least half its zoning changes are 12 (or 24) months old; the share counts only those. Room to grow: ' + ROOM_NOTE)
    d1 = f'Of the zoning changes the City Council passed in {last[1]} for buildings with homes, {last[0]}% had a building permit within a year.'
    return page('zoning', 'Zoning', d1, top('zoning', 'Zoning', 'Do zoning votes turn into homes?', a, f'Permits through {THRU} · zoning votes through {day(lastd) if lastd else "–"} · updated every morning') + story.ask('What can be built on your block?', 'See how many homes the zoning allows on any lot in Chicago.') + b1 + b2 + '<a id="room"></a>' + b3
                + nxt('What happened to Chicago’s two-flats?', 'Thousands came down in ten years, most of them on lots now zoned for fewer homes. We checked what replaced them.', [('Read the story', '/stories/two-flats/')], 'stories/tf_house.webp')
                + numbers(items) + bottom('zoning', note, 'City Clerk legislation records and zoning applications; City of Chicago building permits; ward records on this site. Chicago zoning map; Chicago Zoning Ordinance §17-2-0303 and downtown floor-area rules; Cook County Assessor parcels and characteristics; City of Chicago building footprints.'))

ROOM_FILLS = ['#7fa3d1', '#7fa3d1', '#1f4d8f', '#7fa3d1', '#4f7cb8', '#1f4d8f', '#4f7cb8', '#4f7cb8', '#1f4d8f', '#4f7cb8', '#7fa3d1', '#b3c9e6', '#b3c9e6', '#b3c9e6', '#4f7cb8', '#1f4d8f', '#1f4d8f', '#b3c9e6', '#b3c9e6', '#1f4d8f', '#4f7cb8', '#4f7cb8', '#b3c9e6', '#1f4d8f', '#7fa3d1', '#7fa3d1', '#1f4d8f', '#1f4d8f', '#4f7cb8', '#b3c9e6', '#dbe6f3', '#b3c9e6', '#dbe6f3', '#4f7cb8', '#dbe6f3', '#b3c9e6', '#4f7cb8', '#dbe6f3', '#b3c9e6', '#b3c9e6', '#b3c9e6', '#dbe6f3', '#b3c9e6', '#b3c9e6', '#b3c9e6', '#b3c9e6', '#b3c9e6', '#b3c9e6', '#7fa3d1', '#b3c9e6']
ROOM_BAND = dict(zip(SEQ, ['under 500', '500 to 1,000', '1,000 to 2,000', '2,000 to 4,000', 'more than 4,000']))
ROOM_TOP = [(28, 6979), (20, 6948), (16, 6557), (27, 5334), (24, 5201), (31, 486), (35, 428), (33, 352), (38, 334), (42, 0)]   # the five wards with the most room and the five with the least
ROOM_NOTE = ('This counts homes per lot only: height limits, parking rules and what is worth building all cut the real number. Downtown zoning limits floor area instead, and its unused floor area works out to roughly 46,000 to 80,000 more homes at 900 sq ft each; Ward 42 shows no empty-lot room because nearly all of it is downtown zoning. For each lot: the homes its zoning district allows (lot size ÷ the district’s minimum lot area per home) minus the homes there now. Lot sizes are the Cook County Assessor’s; 51,854 of the 110,000 are on lots with a measured size and the rest assume a standard 3,125 sq ft lot. '
             'City-owned and other tax-exempt land, railroads, planned developments, manufacturing districts and parks are left out. Two-flats that an exception allows in some single-family districts are counted as over.')

AFF_WARD = {1: 490, 2: 202, 3: 3921, 4: 2390, 5: 436, 6: 382, 7: 280, 8: 308, 9: 885, 10: 257, 11: 287, 12: 30, 13: 87, 14: 239, 15: 196, 16: 766, 17: 308, 18: 250, 19: 0, 20: 1877, 21: 462, 22: 180, 23: 89, 24: 1063, 25: 359,
            26: 1212, 27: 3427, 28: 2051, 29: 480, 30: 0, 31: 412, 32: 344, 33: 187, 34: 242, 35: 199, 36: 175, 37: 133, 38: 131, 39: 477, 40: 110, 41: 85, 42: 34, 43: 68, 44: 333, 45: 208, 46: 1016, 47: 229, 48: 842, 49: 1178, 50: 233}   # homes on the city list (dated Dec. 30, 2024) by 2023 ward
def in_ring(x, y, r):
    ins = False
    for i in range(len(r)):
        (x1, y1), (x2, y2) = r[i], r[(i + 1) % len(r)]
        if (y1 > y) != (y2 > y) and x < x1 + (y - y1) * (x2 - x1) / (y2 - y1): ins = not ins
    return ins
def ward_at(lon, lat):
    """Ward on the root wards.json (the city's 2023 map, simplified ward by ward); this matches the Nov. 9 count exactly."""
    for w in WARDS:
        for poly in w['polys']:
            if in_ring(lon, lat, poly[0]) and not any(in_ring(lon, lat, h) for h in poly[1:]): return w['ward']
def affword():
    """What "affordable" means in Chicago for each household size: HUD's income limits and 30% of that as rent. The buttons fill #afOut from the JSON beside it."""
    try: L = json.load(open(os.path.join(ROOT, 'grants', 'data', 'limits.json')))
    except Exception: return ''
    l50 = L['l50'][:6]; ask = 2254
    if RN and RN.get('rent'): S = RN['rent']['series']; ask = S[max(S)]
    D = [[[round(v * k / 50), round(v * k / 50 / 12 * .3)] for k in (30, 60, 80)] for v in l50]; inc, rent = D[2][1]
    ppl = ''.join(f'<button type="button" class="chip" aria-pressed="{str(i == 2).lower()}" data-n="{i}">{i + 1}</button>' for i in range(6))
    fig = (f'<div class="afp" role="group" aria-label="People in your home"><span>People in your home</span><div class="chips">{ppl}</div></div><div id="afOut" aria-live="polite">{hbars([(f"Earning up to ${f(i)}", r, f"${f(r)}") for i, r in D[2]] + [("The typical asking rent", ask, f"${f(ask)}")], w=160, hi=[1])}</div>'
           f'<p class="fine">Monthly rent with utilities. The dark bar is the usual limit: 60% of the area’s middle income.</p><script type="application/json" id="afData">{json.dumps(dict(d=D, ask=ask), separators=(",", ":"))}</script>')
    return beat('What does “affordable” mean here?', f'Rent and utilities that take no more than 30% of income, for people under an income limit. For a home of three, the usual limit is <b>${f(inc)}</b> a year, so rent tops out near <b>${f(rent)}</b> a month.', fig)

def affordable():
    global AFF_WARD
    tot, nb, sen, upd = 29550, 598, 10759, 'Dec. 30, 2024'; aro_h = 1727; R = []
    if AFF and AFF.get('rows'):
        R = AFF['rows']; tot = sum(r[0] for r in R); nb = len(R)
        sen = sum(r[0] for r in R if 'senior' in r[1].lower() or '65+' in r[1]); aro_h = sum(r[0] for r in R if r[1].strip().upper() == 'ARO')
        if AFF.get('updated', '')[:4].isdigit(): upd = day(AFF['updated'], True)
        AFF_WARD = {int(w): n for w, n in AFF['wards'].items()}   # added up in tools/checks/clean.py
    LIVE['affordable'] = (tot, sen, upd)
    BIN = [(2000, SEQ[4], '2,000 or more'), (1000, SEQ[3], '1,000–2,000'), (250, SEQ[2], '250–1,000'), (1, SEQ[0], 'Under 250'), (0, '#eceff2', 'None')]
    col = lambda w: next(c for t, c, _ in BIN if AFF_WARD[w] >= t)
    rk = sorted(AFF_WARD.items(), key=lambda r: -r[1]); t5 = round(100 * sum(v for _, v in rk[:5]) / tot); LIVE['aff5'] = t5
    a = f'Mostly in a few places. The city’s list has <b>{f(tot)}</b> affordable rental homes, and five of the 50 wards hold <b>{t5}%</b> of them.' if t5 >= 35 else f'The city’s list has <b>{f(tot)}</b> affordable rental homes in {f(nb)} buildings.'
    ah = ['Ward', 'Homes on the city’s list']; ar = [[f'<a href="/wards/#{w}">Ward {w}</a>', f(v)] for w, v in rk]
    b1 = beat(('Where they are', f'Five wards hold {t5}% of the city’s affordable homes'), f'The list covers buildings the city helped pay for. About 1 in {round(tot / sen)} homes on it are for seniors. The city last updated it {upd}.',
              mapfig(wardmap(col, 'Map of Chicago’s 50 wards shaded by affordable rental homes on the city’s list. The most are on the Near South, Near West and West sides.', {w: f'{f(v)} homes on the city’s list' for w, v in AFF_WARD.items()}), mapkey('Affordable homes on the city’s list', key([(t, c, '') for _, c, t in BIN]))), side='<div class="blist"><h3>Most homes on the list</h3>' + hbars([(f'Ward {w}', v, f(v)) for w, v in rk[:8]], hi=range(5)) + '</div>', emb='affordable-wards', data=('affordable-by-ward', ah, ar))
    b2 = ''; items = [('All 50 wards', 'affordable-by-ward', ah, ar, '', (1,))]
    kinds = collections.Counter()
    def kind(k):                                                                  # the city's 28 spellings, put into eight groups
        k = k.lower()
        for words, name in ((('senior', '65+'), 'Seniors'), (('support', 'homeless', 'disab', 'veteran'), 'Supportive housing, veterans and people with disabilities'), (('sro',), 'Single rooms (SRO)'), (('aro',), 'Set aside in new market-rate buildings (ARO)'), (('artist',), 'Artists and families'), (('mul', 'mut'), 'Apartments open to anyone who qualifies')):
            if any(w in k for w in words): return name
        return 'Other or not stated'
    for r in R: kinds[kind(r[1])] += r[0]
    if kinds: items.append(('What kind of homes they are', 'affordable-by-kind', ['Kind', 'Homes'], [[esc(k), f(v)] for k, v in kinds.most_common()], '', (1,)))
    H = SRC.get('hud') or {}
    if '2025' in H:
        ys = sorted(int(y) for y in H); x, b = H[str(ys[0])], H[str(ys[-1])]; other = b['all'] - b.get('hcv', 0) - b.get('s8', 0) - b.get('ph', 0); ch = round(100 * (b['all'] / x['all'] - 1))
        hh = ['Year', 'All homes with federal rent help', 'Rent vouchers', 'Subsidized buildings', 'Public housing']; hr = [[str(y), f(H[str(y)]['all']), f(H[str(y)].get('hcv', 0)), f(H[str(y)].get('s8', 0)), f(H[str(y)].get('ph', 0))] for y in ys[::-1]]
        b2 = beat(('Homes with federal rent help', f'Homes with federal rent help are {"up" if ch > 0 else "down"} {abs(ch)}% since {ys[0]}'), f'About {f(round(b["all"], -2))} Chicago homes get it: rent vouchers, public housing and subsidized buildings. Over the same years, the kinds have shifted from public housing to vouchers.' if b['ph'] < x['ph'] and b['hcv'] > x['hcv'] else f'About {f(round(b["all"], -2))} Chicago homes get it: rent vouchers, public housing and subsidized buildings.',
                  bars([H[str(y)]['all'] for y in ys], [f'’{str(y)[2:]}' for y in ys], short=lambda v: f'{v / 1000:.0f}k', h=190, hi=[0, len(ys) - 1],
                       aria=f'Homes with federal rent help in Chicago each year: {f(x["all"])} in {ys[0]} and {f(b["all"])} in {ys[-1]}.')
                  + f'<h3 style="margin-top:8px">What they are, {ys[-1]}</h3>' + split([('Rent vouchers', b['hcv'], NAVY), ('Subsidized buildings', b['s8'], LIGHT), ('Public housing', b['ph'], AMBER), ('Other', other, GRAY)]), data=('federal-rent-help', hh, hr))
        items.append(('Federal rent help, every year', 'federal-rent-help', hh, hr, '', (1, 2, 3, 4)))
    note = ('The city says its list is not complete. It leaves out public housing (CHA) and rent vouchers, gives no opening dates, and keeps only its current version, so it can’t show growth by itself. A ward with none on the list can still have affordable homes.</p><p class="fine note">The list is the Department of Housing’s “Affordable Rental Housing Developments”: buildings the city financed, plus those built under its affordable requirements rule. The city describes it as among the thousands of homes it supports and provides it as a courtesy. '
            f'Ward totals place each building by its map location on the 2023 ward map. The city’s file repeats {(AFF or {}).get("repeats", 3)} buildings; we count each once. One building has no number of homes on the list. '
            'The federal count is HUD’s “Picture of Subsidized Households” for Chicago: homes under contract or available in each federal program at the end of each year. A voucher counts as one home wherever it is used. Income limits are HUD’s for the Chicago area, fiscal 2026: 30%, 60% and 80% are worked out from the 50% limit for each household size, and the rent is 30% of that income. Programs set their own limits, so a building’s can differ. It leaves out buildings financed only with tax credits or city money, so it overlaps the city’s list but is not the same thing.')
    d1 = f'The city’s list shows {f(tot)} affordable rental homes in {f(nb)} buildings. It was last updated {upd}.'
    g = goal('600 to 1,000 more affordable rentals by 2028', 'That is what the city’s Housing and Economic Development Bond plan projects, built or preserved, plus 600 or more mixed-income homes every five years from its Green Social Housing fund. The city hasn’t published a running count.', 'The bond plan', BOND)
    return page('affordable', 'Affordable', d1, top('affordable', 'Affordable', 'Where are the affordable homes?', a, f'City list last updated {upd} · federal count through 2025 · checked {day(TODAY, True) if AFF else SNAP}') + b1 + affword() + b2 + g
                + nxt('Looking for help with rent or a down payment?', 'Answer a few questions and see which city, county and state programs you likely fit. Nothing you type leaves your browser.', [('Find programs', '/grants/'), ('How the affordable rule works', '/learn/#aro')], 'grants.webp') + numbers(items)
                + bottom('affordable', note, 'City of Chicago Department of Housing, Affordable Rental Housing Developments (Chicago Data Portal, updated ' + upd + '); 2023 ward boundaries; Housing and Economic Development Bond Book (July 2024); U.S. Department of Housing and Urban Development, Picture of Subsidized Households, 2014–2025.'))

LIVE = {}   # each section leaves its newest headline figures here, so the overview can't fall behind the section pages (Dec. 21, 2026)
def SALE_ROWS(SL):
    rows = []
    for k, lab in (('house', 'House'), ('condo', 'Condo'), ('flats', '2- to 6-flat')):
        m = SL['median'][k]; v = [m.get(y) for y in ('2019', '2025')]
        rows.append([lab] + [f'${f(x)}' if x else '–' for x in v] + ([f'<b>{"+" if v[1] >= v[0] else "−"}{abs(round(100 * (v[1] / v[0] - 1)))}%</b>'] if v[0] and v[1] else ['–']))
    return rows

ZBIN = [(2700, SEQ[4], '$2,700 or more'), (2200, SEQ[3], '$2,200–2,699'), (1900, SEQ[2], '$1,900–2,199'), (1650, SEQ[1], '$1,650–1,899'), (0, SEQ[0], 'Under $1,650')]
def zipmap(Z, two):
    """Two-bedroom rent by ZIP code on the shared base map; tapping one picks it in the menu. Shapes: tools/progress/zipmap.py."""
    S = json.load(open(os.path.join(OUT, 'data', 'zips.json')))
    o = ''.join(f'<path d="{d}" fill="{next(c for t, c, _ in ZBIN if two(z) >= t)}" data-z="{z}" tabindex="0" role="button" aria-label="{z}: ${f(two(z))} for a two-bedroom"/>' for z, (d, *_) in S.items() if z in Z)
    n = ''.join(f'<text x="{x}" y="{y + 1.6}" fill="{"#fff" if two(z) >= 2200 else "#1a1d21"}">{z[-3:]}</text>' for z, (d, x, y, a) in S.items() if z in Z and a > 4.2)
    return (f'<div class="zm"><svg class="lmap zmap" viewBox="0 0 300 370" role="group" aria-label="Map of Chicago ZIP codes shaded by what HUD says a two-bedroom rents for"><image href="/shape/map/under.svg" width="300" height="370"/><g class="ws">{o}</g><g class="zn" aria-hidden="true">{n}</g></svg>'
            f'<p class="winfo">Tap a ZIP code. Labels are the last three digits.</p>{mapkey("Two-bedroom rent, fiscal 2027", key([(t, c, "") for _, c, t in ZBIN]), [("out", "#1a1d21", "The ZIP code you picked"), ("road", "#c9d1d8", "Expressway")])}</div>')
def rents():
    R = dict(RENT); lat, latv, yoy = '2026-09', 2311, 5.7; SL = None
    if RN and RN.get('rent'):                                   # daily: Zillow's monthly series and the Assessor's sales (tools/tracker/rents_daily.py)
        S = RN['rent']['series']; ks = sorted(S); lat, latv = ks[-1], S[ks[-1]]
        prev = S.get(f'{int(lat[:4]) - 1}{lat[4:]}'); yoy = round(100 * (latv / prev - 1), 1) if prev else None
        for y in range(2019, int(lat[:4]) + 1):
            if f'{y}-01' in S: R[y] = S[f'{y}-01']
    if RN and RN.get('sales'): SL = RN['sales']
    latm = f'{MON[int(lat[5:]) - 1]} {lat[:4]}'
    h1 = f'The typical asking rent is ${f(latv)}' + (f', {"up" if yoy >= 0 else "down"} {abs(yoy)}% in a year.' if yoy is not None else '.')
    LIVE['rents'] = (latv, latm, yoy, [R[y] for y in range(2019, 2027) if y in R])
    ys = [y for y in range(2019, 2027) if y in R]; real = {y: R[y] * CPI[2026] / CPI[y] for y in ys}
    up = round(100 * (R[2026] / R[2019] - 1)); upr = round(100 * (real[2026] / real[2019] - 1))
    money = lambda v: f'${f(v)}'
    rb = lambda v, aria: bars(v, [f'’{str(y)[2:]}' for y in ys], fmt=money, short=lambda v: f'${v / 1000:.1f}k', top=2500, h=230, hi=[0, len(ys) - 1], aria=aria)
    rh = ['January', 'Typical asking rent', 'In 2026 dollars']; rr = [[str(y), money(R[y]), money(round(real[y]))] for y in ys]
    b1 = beat(('Typical asking rent each January', f'Rent is up {up}% since 2019, or about {upr}% after inflation'), f'Most of the increase is prices rising everywhere. Switch the chart to 2026 dollars and rent today is about {abs(upr)}% {"higher" if upr >= 0 else "lower"} than in 2019.',
              toggle(('As advertised', rb([R[y] for y in ys], f'Typical asking rent each January, 2019 to 2026, as advertised: {money(R[2019])} in 2019 rising to {money(R[ys[-1]])} in {ys[-1]}.')),
                     ('In 2026 dollars', rb([round(real[y]) for y in ys], f'Typical asking rent each January in 2026 dollars: {money(round(real[2019]))} in 2019, dipping in 2021 and reaching {money(round(real[ys[-1]]))} in {ys[-1]}.'))) + '<p class="cap">Each bar is the asking rent that January.</p>')
    SR = SALE_ROWS(SL) if SL else None; big = max(SR, key=lambda q: int(re.sub('[^0-9]', '', q[3]) or 0)) if SR else None
    sr = SR or [['House', '$230,000', '$320,000', '<b>+39%</b>'], ['Condo', '$260,000', '$329,000', '<b>+27%</b>'], ['2- to 6-flat', '$275,000', '$450,000', '<b>+64%</b>']]
    sh = ['', '2019', '2025', 'Change']; n_ = {'House': 'Houses', 'Condo': 'Condos', '2- to 6-flat': 'Small apartment buildings'}
    pcx = lambda r: int(re.sub('[^0-9]', '', r[3]) or 0) * (-1 if '−' in r[3] else 1); sb = sorted(sr, key=lambda r: -pcx(r))
    c2 = beat(('Sale prices', f'{n_[sb[0][0]]} gained the most since 2019'), f'The middle price of a 2- to 6-flat went from {next(r for r in sr if r[0].startswith("2-"))[1]} in 2019 to {next(r for r in sr if r[0].startswith("2-"))[2]} in 2025. They are also the buildings Chicago keeps tearing down.',
              hbars([(n_[r[0]], pcx(r), r[3].replace('<b>', '').replace('</b>', '')) for r in sb], w=190, hi=[0]) + '<p class="fine">Change in the middle sale price, 2019 to 2025. <a href="/stories/two-flats/">What happened to Chicago’s two-flats ›</a></p>', data=('sale-prices', sh, sr))
    zc = ''; zi = []
    SF = SRC.get('safmr') or {}; FH = SRC.get('fhfa') or {}
    Z = sorted(z for z, v in SF.items() if v.get('2027') and v.get('2019') and v['2027'][2] and v['2019'][2])
    if Z:
        two = lambda z, y='2027': SF[z][y][2]
        rk = sorted(Z, key=lambda z: -two(z)); med = sorted(two(z) for z in Z)[len(Z) // 2]
        capz = [z for z in Z if two(z) == two(rk[0])]; below = [z for z in rk if two(z) < two(rk[0])]
        zd = {z: {'r': SF[z]['2027'], 'r19': SF[z]['2019'][2], 'p': (round(100 * (FH[z]['2025'] / FH[z]['2019'] - 1)) if z in FH and '2025' in FH[z] and '2019' in FH[z] else None)} for z in Z}
        zh = ['ZIP code', 'Studio', 'One bedroom', 'Two bedrooms', 'Three bedrooms', 'Four bedrooms', 'Two bedrooms, 2019', 'House price change, 2019–2025']
        zrw = [[z] + [f'${f(v)}' if v else '–' for v in zd[z]['r']] + [f'${f(zd[z]["r19"])}', '–' if zd[z]['p'] is None else f'{zd[z]["p"]:+d}%'.replace('-', '−')] for z in rk]
        zc = beat(('Rent by ZIP code', f'A two-bedroom runs from ${f(two(rk[-1]))} to ${f(two(rk[0]))}, depending on the ZIP code'), 'What HUD says a modest home rents for, with utilities. Pick yours, or tap the map.',
                  '<div class="zipr"><label for="zipSel">ZIP code</label><select id="zipSel">' + ''.join(f'<option value="{z}"{" selected" if z == "60647" else ""}>{z}</option>' for z in Z) + '</select></div>'
                  + '<div class="zmr"><div class="zr"><div id="zipOut" aria-live="polite"></div></div>' + zipmap(Z, two) + '</div>'
                  + f'<script type="application/json" id="zipData">{json.dumps(zd, separators=(",", ":"))}</script>', data=('rent-by-zip', zh, zrw))
        zi = [('Rent and price change in every ZIP code', 'rent-by-zip', zh, zrw, f'<p class="fine">{len(capz)} ZIP codes sit at HUD’s ceiling, ${f(two(rk[0]))}.</p>', tuple(range(1, 8)))]
    note = ('ZIP code rents are HUD’s Small Area Fair Market Rents for fiscal 2027 and 2019: for each ZIP code, the rent plus utilities that 40% of recently rented standard homes come in under. HUD builds them from Census surveys a few years old plus a trend, so they trail the market; no ZIP code can be set above 150% of the metro area’s figure or below the state’s minimum (HUD, fiscal 2027 Small Area Fair Market Rent methodology). ZIP code price changes are the Federal Housing Finance Agency’s yearly house price index, which follows repeat sales and refinancings of the same homes and is published only where there are enough of them. '
            'Asking rent is Zillow’s Observed Rent Index for the city: rents advertised for homes on the market, all sizes, smoothed. It runs above what sitting tenants pay. The 2026-dollar figures use the national Consumer Price Index (yearly averages; 2026 is the average of the months published so far, so the last step is an estimate). '
            'Sale prices are the median of what sold that year, not the same homes. They come from the Cook County Assessor’s sales in Chicago, leaving out sales under $10,000, resales within a year, unusual deeds and multi-parcel sales.')
    goal('No city program sets a target for rents or sale prices', 'Rents and prices are the result the other sections add up to.', none=True)
    a = f'The typical asking rent is <b>${f(latv)}</b> a month' + (f', {"up" if yoy >= 0 else "down"} {abs(yoy)}% in a year' if yoy is not None else '') + '. The typical renter, counting people who’ve stayed put, pays <b>$1,440</b>.'
    items = [('Asking rent, every January', '', rh, rr[::-1], '<p class="fine">Zillow publishes the <a href="https://www.zillow.com/research/data/" target="_blank" rel="noopener">full series</a>.</p>', (1, 2))] + zi + [('Sale prices', 'sale-prices', sh, sr, '', (1, 2, 3))]
    return page('rents', 'Rents and prices', h1, top('rents', 'Rents and prices', 'What does it cost to live in Chicago?', a, f'Rents through {latm} · sales through 2025 · ' + ('updated every morning' if RN else f'checked {SNAP}')) + zc + b1 + c2
                + nxt('Do new buildings lower rents?', 'One minute, one slider: what the research says happens to rent nearby when more homes go up.', [('Try the rent slider', '/learn/#rents'), ('Test it on the whole city', '/housing/')], 'learn/cards/rents.webp') + numbers(items)
                + bottom('rents', note, 'Zillow Observed Rent Index (city of Chicago); Census American Community Survey 2024; Cook County Assessor parcel sales; Bureau of Labor Statistics CPI-U; HUD Small Area Fair Market Rents, fiscal 2019 and 2027; Federal Housing Finance Agency house price index by ZIP code.'))

PMO = 'https://nita.illinois.gov/uploads/files/general/Transit-Funding/Improving-the-System/2026-06-Report-on-Project-Management-Oversight-1.pdf'
# name, budget, status, chip class, where it stands, due, source label, source date, url.  Budgets and percentages: NITA's June 2026 oversight report (budgets as of March 2026, status as of late May). Read again Dec. 29, 2026.
CTA_PROJ = [('Red Line Extension', '$5.75 billion', 'Under way', 'go', '5.5 miles and four new stations from 95th to 130th. Broke ground Apr. 24, 2026. By mid-December, 117 of 207 foundations and 55 of 180 columns were done', 'In service 2030', 'Streetsblog Chicago', 'Dec. 15, 2026', 'https://chi.streetsblog.org/2026/12/15/cta-explores-smoking-detection-technology-as-ridership-grows-and-red-line-extension-advances'),
            ('Red and Purple Modernization, phase one', '$2.2 billion', 'Nearly done', 'good', 'Two miles of rebuilt track, four rebuilt stations and the bypass at Belmont. Builders reported the main work finished July 1, 2026', 'Final sign-off by April 2027', 'Construction Dive', 'July 6, 2026', 'https://www.constructiondive.com/news/fluor-walsh-substantial-completion-chicago-red-line/824503/'),
            ('State/Lake station rebuild', '$445 million on its building permit', 'Under way', 'go', 'The Loop station closed Jan. 5, 2026 and has been torn down. The city’s transportation department is building a new, fully accessible one', 'Opens 2029', 'Chicago YIMBY', 'Apr. 14, 2026', 'https://chicagoyimby.com/2026/04/now-demolished-state-lake-cta-platform-gets-its-renovation-permit.html'),
            ('Blue Line Forest Park branch, phase one', '$126.7 million', 'Behind schedule', 'bad', 'Racine’s second entrance, at Loomis, reopened Oct. 5, 2026, and the station is accessible. Work was 80% complete in June, with power substations at Morgan and Hermitage still to finish', 'February 2027', 'CTA', 'Oct. 7, 2026', 'https://www.transitchicago.com/cta-goes-retro-with-newly-rebuilt-loomis-entrance-at-racine-blue-line-station-/'),
            ('New 7000-series rail cars', '$713.7 million', 'Under way', 'go', '252 cars delivered and accepted by June. The regional agency expects nearly 100 more in service during 2027', 'More through 2027', 'NITA', 'Nov. 2, 2026', 'https://nita.illinois.gov/about-rta/press-releases/northern-illinois-transit-authoritys-first-regional-budget-proposal-expands-service-creates-jobs-and-improves-safety-across-six-counties'),
            ('Elevators at more stations (All Stations Accessibility)', '$25.6 million to $88.7 million each', 'Mixed', '', 'Austin (Green Line) reopened fully accessible in Aug. 2026. California (Blue) has a contract for up to $39.9 million, with work to start in late 2027. Irving Park and Belmont (Blue) are in design', 'California starts late 2027', 'Chicago Construction News', 'Nov. 2, 2026', 'https://www.chicagoconstructionnews.com/cta-approves-40-million-contract-for-california-blue-line-station-upgrades/'),
            ('Tap-to-pay fare system upgrade (Ventra)', '$127.2 million', 'Under way', 'go', 'The behind-the-scenes move to new systems was 90% done in June', 'December 2027', 'NITA oversight report', 'June 2026', PMO)]
NITA_SUM = 'https://nita.illinois.gov/uploads/files/general/NITA-Act-Summary-June-2026-Update.pdf'
NITA_DATES = [('2026-06-01', 'June 1, 2026', 'The law takes effect. The regional board approves a quarter-point sales tax increase'), ('2026-09-01', 'Sept. 1, 2026', 'New boards are seated at the regional agency (NITA), CTA, Metra and Pace'),
              ('2026-12-10', 'Dec. 10, 2026', 'The first regional budget under the new law, due by Dec. 31, was approved'), ('2027-07-01', 'July 1, 2027', 'Transit ambassadors start work on the system'),
              ('2027-12-31', 'Dec. 31, 2027', 'Service standards for buses and trains adopted'), ('2028-06-01', 'Mid-2028', 'Fare capping and income-based fares in place'),
              ('2030-02-01', 'Feb. 1, 2030', 'One fare system across CTA, Metra and Pace')]
def ltrack(a, b, line):
    """The L line's drawn path between two stations (lon, lat), for marking a stretch of track."""
    P = [q for p in next(l for l in NET['lLines'] if l['id'] == line)['paths'] for q in [p]]; best = None
    for p in P:
        n = lambda s: min(range(len(p)), key=lambda i: (p[i][0] - s[0]) ** 2 * .555 + (p[i][1] - s[1]) ** 2); d = lambda i, s: (p[i][0] - s[0]) ** 2 + (p[i][1] - s[1]) ** 2
        i, j = n(a), n(b); e = d(i, a) + d(j, b)
        if best is None or e < best[0]: best = (e, p[min(i, j):max(i, j) + 1])
    return best[1]
def lmap():
    """The L in its own colors, with each big project marked where the work is. Numbers match the list beside it."""
    global NET; NET = json.load(open(os.path.join(ROOT, 'transit', 'data', 'net.json'))); PR = json.load(open(os.path.join(ROOT, 'transit', 'data', 'presets.json'))); PR = PR if isinstance(PR, list) else PR.get('presets') or list(PR.values())
    w = 300; lon0, lon1, lat0, lat1 = -87.945, -87.52, 41.64, 42.03; k = math.cos(math.radians(41.85)); sc = w / ((lon1 - lon0) * k); h = round((lat1 - lat0) * sc); P = lambda p: ((p[0] - lon0) * k * sc, (lat1 - p[1]) * sc)
    d = lambda L: 'M' + ' '.join('{:.1f},{:.1f}'.format(*P(q)) for q in L); st = {s['name']: s['ll'] for s in NET['lStations']}
    o = ''.join(f'<path d="{"".join(d(p) for p in l["paths"])}" stroke="{l["color"]}" stroke-width="2"/>' for l in NET['lLines'])
    size = lambda L: sum(math.dist(P(a), P(b)) for a, b in zip(L, L[1:])); runs = [(max(l['paths'], key=size), l['color']) for l in NET['lLines']]     # one train on each line, back and forth (off with reduced motion)
    trains = ''.join(f'<g class="tr_"><rect x="-3.6" y="-1.7" width="7.2" height="3.4" rx="1.2" fill="#fff" stroke="{c}" stroke-width="1.1"/><animateMotion dur="{max(14, size(L) / 7):.0f}s" begin="-{i * 5}s" repeatCount="indefinite" rotate="auto" calcMode="linear" keyPoints="0;1;1;0;0" keyTimes="0;.47;.5;.97;1" path="{d(L)}"/></g>' for i, (L, c) in enumerate(runs))
    o += ''.join('<circle cx="{:.1f}" cy="{:.1f}" r="1" fill="#fff" stroke="#1a1d21" stroke-width=".4"/>'.format(*P(s['ll'])) for s in NET['lStations'])
    rle = next(p for p in PR if p['id'] == 'rle')['shape']; hl = lambda L, c: f'<path d="{d(L)}" stroke="#1a1d21" stroke-width="6.4"/><path d="{d(L)}" stroke="#ffcf5c" stroke-width="4.6"/><path d="{d(L)}" stroke="{c}" stroke-width="2"/>'
    o += f'<path d="{d(rle)}" stroke="#1a1d21" stroke-width="6.4"/><path d="{d(rle)}" stroke="#ffcf5c" stroke-width="4.6"/><path d="{d(rle)}" stroke="#C60C30" stroke-width="2" stroke-dasharray="3 1.6" stroke-linecap="butt"/>'
    o += hl(ltrack(st['Belmont (Red/Brown/Purple)'], st['Bryn Mawr'], 'Red'), '#C60C30') + hl(ltrack(st['UIC-Halsted'], st['Illinois Medical District'], 'Blue'), '#00A1DE')
    o += trains
    def pin(p, n, dx, dy, r=5.4):
        x, y = P(p); X, Y = x + dx, y + dy
        return f'<path d="M{x:.1f},{y:.1f}L{X:.1f},{Y:.1f}" stroke="#1a1d21" stroke-width=".9"/><circle cx="{X:.1f}" cy="{Y:.1f}" r="{r}" fill="#1a1d21"/><text x="{X:.1f}" y="{Y + 2.4:.1f}" font-size="7" font-weight="700" text-anchor="middle" fill="#fff">{n}</text>'
    mid = lambda L: L[len(L) // 2]
    o += pin(mid(rle), 1, -16, 0) + pin(st['Lawrence'], 2, 20, -2) + pin(st['State/Lake'] if 'State/Lake' in st else [-87.6279, 41.8857], 3, 22, -6) + pin(st['Racine'], 4, -4, 17)
    for i, (s, dx, dy) in enumerate((('Austin (Green)', -8, -11), ('Irving Park (Blue)', -11, 7), ('Belmont (Blue)', -11, 7), ('California (Blue)', -11, 6))): o += pin(st[s], 6, dx, dy, 4.4)
    nm = ''.join('<text x="{:.1f}" y="{:.1f}">{}</text>'.format(*P((x, y)), n) for n, x, y in PLACES if n in ('O’Hare', 'Midway', 'Hyde Park', 'Englewood', 'Beverly', 'Pullman')) + '<text class="lk_" x="262" y="96">Lake</text><text class="lk_" x="262" y="105">Michigan</text>'
    city = ''.join('M' + ' '.join('{:.1f},{:.1f}'.format(*P((r[i] * SHAPES['q'], r[i + 1] * SHAPES['q']))) for i in range(0, len(r), 2)) + 'Z' for rs in SHAPES['wards'].values() for r in rs)
    return (f'<svg class="lmap" viewBox="0 0 {w} {h}" role="img" aria-label="Map of the L with CTA’s big projects marked: 1 the Red Line Extension from 95th to 130th, 2 the rebuilt track between Belmont and Bryn Mawr, 3 State/Lake, 4 the Blue Line between UIC-Halsted and Illinois Medical District, 6 stations getting elevators."><image href="/shape/map/under.svg" width="{w}" height="{h}"/><path d="{city}" fill="#fbfaf6" stroke="#fbfaf6" stroke-width=".5"/>'
            f'<g fill="none" stroke-linecap="round" stroke-linejoin="round">{o}</g><g class="nm" aria-hidden="true">{nm}</g></svg>')
def transit():
    h1 = 'CTA carried 70% of its 2019 rides in 2025, counted the same way. So far in 2026, rides are up 2.6%.'
    ytd_tile = ('▲ 2.6%', 'CTA rides, Jan.–Aug. 2026 vs. 2025: buses +1.9%, the L +3.7%'); live = ''; titems = []; pc = None; thru_live = 'CTA through Aug. 2026'
    try: TR = json.load(open(os.path.join(ROOT, 'tracker', 'transit.json')))
    except Exception: TR = None
    if TR and TR.get('series', {}).get('cta_bus'):
        # the federal monthly table: this year so far against the same months last year (both counted the same way)
        yr, mo = int(TR['through'][:4]), int(TR['through'][5:]); se = TR['series']
        span = f'Jan.–{MON[mo - 1]}' if mo > 1 else MON[0]
        ysum = lambda k, y: sum(v for m, v in se[k].items() if m[:4] == str(y) and int(m[5:]) <= mo)
        ch = lambda a, b: 100 * (a / b - 1) if b else 0
        arrow = lambda p: ('▲ ' if p >= 0 else '▼ ') + f'{abs(p):.1f}%'
        sign = lambda p: ('+' if p >= 0 else '−') + f'{abs(p):.1f}%'
        cta = [ysum('cta_bus', y) + ysum('cta_rail', y) for y in (yr - 1, yr)]
        rows = []
        for nm, ks in (('CTA buses', ['cta_bus']), ('The L', ['cta_rail']), ('CTA, all', ['cta_bus', 'cta_rail']), ('Metra', ['metra']), ('Pace buses', ['pace_bus'])):
            a, b = sum(ysum(k, yr - 1) for k in ks), sum(ysum(k, yr) for k in ks)
            rows.append([f'<b>{nm}</b>' if nm == 'CTA, all' else nm, f'{a / 1e6:.1f}M', f'{b / 1e6:.1f}M', f'<b>{sign(ch(b, a))}</b>'])
        pc = ch(cta[1], cta[0])
        h1 = f'CTA carried 70% of its 2019 rides in 2025, counted the same way. So far in {yr}, rides are {"up" if pc >= 0 else "down"} {abs(pc):.1f}%.'
        ytd_tile = (arrow(pc), f'CTA rides, {span} {yr} vs. {yr - 1}: buses {sign(ch(ysum("cta_bus", yr), ysum("cta_bus", yr - 1)))}, the L {sign(ch(ysum("cta_rail", yr), ysum("cta_rail", yr - 1)))}')
        mons = [f'{yr}-{m:02d}' for m in range(1, mo + 1)]
        chg = sorted(((nm_, ch(sum(ysum(k, yr) for k in ks), sum(ysum(k, yr - 1) for k in ks))) for nm_, ks in (('CTA buses', ['cta_bus']), ('The L', ['cta_rail']), ('Metra', ['metra']), ('Pace buses', ['pace_bus']))), key=lambda r: -r[1])
        RH = ['', f'{span} {yr - 1}', f'{span} {yr}', 'Change']; best = chg[0]
        allm = sorted(se['cta_bus'], reverse=True); mh = ['Month', 'CTA buses', 'The L', 'Metra', 'Pace buses']; mr = [[f'{MON[int(m[5:]) - 1]} {m[:4]}'] + [f(se[k].get(m, 0)) if se[k].get(m) else '–' for k in ('cta_bus', 'cta_rail', 'metra', 'pace_bus')] for m in allm]
        find = f'{"The L is" if best[0] == "The L" else best[0] + (" is" if best[0] == "Metra" else " are")} gaining riders fastest this year' if best[1] > 0 else 'Rides are down this year'
        live = (f'<h3>{find}</h3><p class="sub">{span} {yr}, next to the same months of {yr - 1}. CTA as a whole is {"up" if pc >= 0 else "down"} {abs(pc):.1f}%, to {cta[1] / 1e6:.0f} million rides.</p>'
                + hbars([(n, max(0, v), sign(v)) for n, v in chg], w=110, hi=[0]) + '<h3 style="margin-top:18px">CTA rides by month, millions</h3>'
                + bars([round((se['cta_bus'].get(m, 0) + se['cta_rail'].get(m, 0)) / 1e6, 1) for m in mons], [MON[int(m[5:]) - 1].rstrip('.')[:3] for m in mons], fmt=lambda v: f'{v:.1f}', short=lambda v: f'{v:.0f}', h=130,
                       aria=f'CTA rides each month of {yr} in millions, {MON[0]} through {MON[mo - 1]}.'))
        titems = [('This year against last year', 'transit-this-year', RH, rows, '', (1, 2, 3)), ('Every month since 2019', 'transit-rides-by-month', mh, mr, '<p class="fine">CTA changed how it counts in January 2025, so compare months only from then on.</p>', (1, 2, 3, 4))]
        LIVE['transit'] = (pc, yr)
        thru_live = f'federal monthly count through {MON[mo - 1]} {yr}, checked every morning'
    ys = list(range(2015, 2026))
    RV = [626, 605, 586, 571, 550, 231, 226, 285, 331, 367, 381]
    yb = bars(RV, [f'’{str(y)[2:]}' for y in ys], h=220, hi=[4, 10], aria='Rides on CTA, Metra and Pace in millions a year: 626 in 2015, 550 in 2019, 231 in 2020 and 381 in 2025.')
    c1 = beat(('Rides a year, millions', 'Transit carried 381 million rides in 2025, down from 550 million in 2019'), 'CTA, Metra and Pace together, in millions. Against 2019, CTA is back to 70%, Pace buses to 67% and Metra to 62%.',
              yb, emb='transit-rides', data=('transit-rides-by-year', ['Year', 'Rides on CTA, Metra and Pace, millions'], [[str(y), str(v)] for y, v in zip(ys, RV)]))
    if live: c1 = c1.replace(yb, toggle(('Every year', yb), (f'{yr} so far', live)))      # the embed keeps the yearly bars alone
    late = sum(p[3] == 'bad' for p in CTA_PROJ)
    c2 = beat(('CTA’s big projects', f'{ {1: "One", 2: "Two", 3: "Three"}.get(late, late)} of CTA’s {len(CTA_PROJ)} big projects {"is" if late == 1 else "are"} behind schedule' if late else 'CTA’s big projects are on schedule'), 'The numbers on the map match the list. Tap a project to see where it stands and what it costs. Rail cars and the fare system aren’t in one place, so they have no marker.', cls='wide', fig='<div class="mapr"><div class="mp">' + lmap() + ky([('num', '#1a1d21', 'A big project, numbered as in the list'), ('box edge', '#ffcf5c', 'Track being built or rebuilt'), ('ramp', '#c60c30 0 20%,#00a1de 0 40%,#009b3a 0 60%,#62361b 0 80%,#f9461c 0', 'L lines, in their own colors'), ('dash', '#c60c30', 'Not open yet'), ('ring', '#1a1d21', 'Station')], 'uk') + '</div><div class="plist">' + ''.join(prow(f'<i class="pnum">{i}</i>{n}', stt, c, due, f'{t}.', b, src, d, u) for i, (n, b, stt, c, t, due, src, d, u) in enumerate(CTA_PROJ, 1)) + '</div></div>')
    nd = [x for x in NITA_DATES if x[0] >= TODAY][:4]
    c3 = beat('What riders get next', 'The 2025 transit law set up one agency for CTA, Metra and Pace, and gave it dates to hit.', '<ol class="tl">' + ''.join(f'<li class="{"next" if i == 0 else "later"}"><b>{d}</b><span>{t}</span>{"<em>Next</em>" if i == 0 else ""}</li>' for i, (iso, d, t) in enumerate(nd)) + '</ol>')
    li = lambda past: ''.join(f'<li data-date="{iso}"><span class="when">{d}</span><span class="what">{t}</span><span class="st"></span></li>' for iso, d, t in NITA_DATES if (iso < TODAY) == past)
    titems += [('Rides every year since 2015', 'transit-rides-by-year', ['Year', 'Rides on CTA, Metra and Pace, millions'], [[str(y), str(v)] for y, v in list(zip(ys, RV))[::-1]], '', (1,)),
               ('What the agencies report', '', ['', ''], [['CTA service, 2025 vs. 2024', '+14%'], ['Riders on frequent bus routes', '+21%'], ['Riders on other routes', '+11%']], '', (1,)),
               ('The transit law’s dates so far', '', None, None, f'<ol class="dl">{li(True)}</ol><p class="fine">From the agency’s <a href="{NITA_SUM}" target="_blank" rel="noopener">summary of the law</a>. We don’t yet track whether each was met. <a href="/learn/#nita">What the law changed ›</a></p>', ())]
    goal('There is no official ridership target', 'What the 2025 transit law does set is a list of deadlines, plus a rule that fares and other income cover 25% of running costs from 2028 and 20% from 2029.', 'The agency’s summary', NITA_SUM, none=True)
    a = 'Slowly. CTA carried <b>70%</b> of its 2019 rides in 2025, counted the same way' + (f', and rides are {"up" if pc >= 0 else "down"} <b>{abs(pc):.1f}%</b> so far this year.' if pc is not None else '.')
    note = ('In 2025 CTA changed how it counts riders: new fareboxes and passenger counters, and rides the old system missed. That added 5.9% to its 2025 total (8.5% on buses, 2.4% on the L). '
            'On the new count 2025 was 338.0 million rides; on the old count, 319.2 million, which is the figure compared with 2019 here. The 2026 gain compares two years on the new count. '
            'Frequent routes come every 10 minutes or better and were chosen because they were already busy. Project budgets, percentages and due dates are from the regional agency’s June 2026 oversight report unless a project links elsewhere; it rates the Red Line Extension on schedule. Project budgets are as of March 2026 and status as of late May 2026, except where a row cites a later story.')
    return page('transit', 'Transit', h1, top('transit', 'Transit', 'Are riders coming back to transit?', a, f'Rides: {thru_live} · yearly totals through 2025 · projects checked Dec. 29, 2026') + c1 + c2 + c3
                + nxt('Where would you put the next line?', 'Draw a rail or bus line on the map and see who would ride it, what it would cost and how much faster trips get.', [('Draw a line', '/transit/'), ('Why new lines cost so much', '/learn/#modes')], 'learn/cards/modes.webp') + numbers(titems)
                + bottom('transit', note + ' This year’s month-by-month rides come from the Federal Transit Administration’s National Transit Database, which counts every boarding; CTA changed how it counts in January 2025, so those months are compared only with the same months a year earlier.', 'Federal Transit Administration, National Transit Database, Complete Monthly Ridership; CTA ridership restatement memo (Mar. 20, 2026); CTA annual ridership reports 2019 and 2025; CTA daily ridership (Chicago Data Portal); RTA regional ridership; NITA 2025 ridership release (Jan. 30, 2026); NITA Report on Project Management Oversight (June 2026); NITA Act summary (June 2026).'))

STR0 = {'deaths': {'years': dict(zip(map(str, range(2019, 2027)), [120, 153, 186, 160, 136, 130, 100, 82])), 'through': '2026-09-27', 'ytd': 82, 'ytd_prev': 71},
        'serious': {'years': dict(zip(map(str, range(2019, 2027)), [2376, 2241, 2377, 2287, 2225, 1931, 1710, 1497])), 'through': '2026-11-06', 'ytd': 1497, 'ytd_prev': 1485},
        'crash_deaths': {'through': '2026-11-06', 'ytd': 84, 'ytd_prev': 76},
        'potholes': {'through': '2026-11-06', 'ytd': 290090, 'ytd_prev': 221710}, 'pothole_wait': {'median_days': 6, 'share_over_7_weeks': 0.1},
        'speed': {'years': dict(zip(map(str, range(2019, 2026)), [862596, 800594, 3077604, 2731585, 2288983, 2239667, 2444752]))}, 'redlight': {'years': {'2025': 534385}}}
def street(n):   # 'WESTERN AVE' -> 'Western Ave'
    return re.sub(r'\b(\d+)(St|Nd|Rd|Th)\b', lambda m: m[1] + m[2].lower(), n.title()).replace('Dr Martin Luther King Jr', 'King').replace('Lake Shore Dr', 'Lake Shore Drive')
WAYS = [('walk', 'w', 'Walking'), ('bike', 'b', 'Biking'), ('moto', 'm', 'On a motorcycle'), ('car', 'c', 'In a car')]
def ways_card(SB, DB, through, dthru, alld=None):
    """Who gets seriously hurt: walking, biking, on a motorcycle, in a car, each year since 2019 (police reports). The sentences follow the numbers."""
    yr, full = through[:4], str(int(through[:4]) - 1); ys = [y for y in sorted(SB['car']['years']) if y >= '2019']; end = yr if through[5:] >= '12-15' else full      # a year counts as whole from mid-December
    v = lambda w, y: SB[w]['years'].get(y, 0); ch = {w: round(100 * (v(w, end) / v(w, '2019') - 1)) for w, _, _ in WAYS}; up = lambda c: f'up {c}%' if c > 0 else f'down {-c}%' if c < 0 else 'the same'
    best = max(ys, key=lambda y: v('bike', y))
    t = ('More people biking have been seriously hurt this year than in any year since at least 2019' if best == yr else f'More people biking were seriously hurt in {full} than in any year since at least 2019' if best == full
         else f'Serious injuries are {up(ch["car"])} in cars and {up(ch["bike"])} on bikes since 2019')
    say = (f'All together, serious injuries are {up(alld)} since 2019. ' if alld is not None else '') + 'These are counts, so more people riding would raise them too.'
    def mini(w, n):
        m = max(v(w, y) for y in ys); b = ''.join(f'<i class="{"hi" if y == end else ""}{" so" if y == yr else ""}" style="height:{max(3, 100 * v(w, y) / m):.0f}%" title="{y}: {f(v(w, y))}"></i>' for y in ys)
        return f'<div class="wy" role="img" aria-label="{n}: {f(v(w, "2019"))} seriously hurt in 2019 and {f(v(w, end))} in {end}"><h3>{n}</h3><p><b>{f(v(w, end))}</b><span>{up(ch[w])} since 2019</span></p><div class="wb">{b}</div><p class="wa"><span>2019</span><span>{ys[-1]}</span></p></div>'
    return beat(('Who gets seriously hurt', t), say, f'<div class="wys">{"".join(mini(w, n) for w, _, n in WAYS)}</div><p class="fine">People seriously hurt each year. {yr} runs through {day(through)}.</p>', emb='streets-ways',
                data=('streets-by-way', ['Year'] + [f'{n}, {k}' for _, _, n in WAYS for k in ('killed', 'seriously hurt')], [[y] + [f(x['years'].get(y, 0)) for w, _, _ in WAYS for x in (DB[w], SB[w])] for y in reversed(ys)]))
def streets():
    D = STR if STR and STR.get('deaths') else STR0
    de, se, cd, ph, pw = D['deaths'], D['serious'], D.get('crash_deaths', {}), D['potholes'], D.get('pothole_wait', {})
    dthru, sthru, pthru = de['through'], se['through'], ph['through']; yr = dthru[:4]; full = str(int(yr) - 1)
    dys = [y for y in sorted(de['years']) if y >= '2019']; sys_ = [y for y in sorted(se['years']) if y >= '2019']
    up = lambda a, b: 'up from' if a > b else ('down from' if a < b else 'the same as')
    h1 = f'{f(de["ytd"])} people have died in traffic this year through {day(dthru)}, {up(de["ytd"], de["ytd_prev"])} {f(de["ytd_prev"])} by that date in {int(yr) - 1}.'
    LIVE['streets'] = (de['ytd'], day(dthru), de['ytd_prev'], [de['years'][y] for y in dys], yr)
    fewest = full == min(dys[:-1], key=lambda y: de['years'][y])
    worse = de['ytd'] > de['ytd_prev']; sp = D['speed']['years']; sy = [y for y in sorted(sp) if '2019' <= y < sthru[:4]]; rl = D['redlight']['years']
    a = ((f'They were. {full} had the fewest traffic deaths since at least 2019. ' if fewest else '') + (f'This year is worse: <b>{f(de["ytd"])}</b> people had died by {day(dthru)}, up from <b>{f(de["ytd_prev"])}</b> by then last year.' if worse else f'This year, <b>{f(de["ytd"])}</b> people had died by {day(dthru)}, {up(de["ytd"], de["ytd_prev"])} <b>{f(de["ytd_prev"])}</b> by then last year.'))
    yh = ['Year', 'Traffic deaths', 'Seriously hurt', 'Speed camera violations', 'Red-light camera violations']; yall = sorted(set(dys) | set(sys_), reverse=True)
    yr_ = [[y + (' so far' if y == yr else ''), f(de['years'].get(y, 0)), f(se['years'].get(y, 0)), f(sp[y]) if y in sp else '–', f(rl[y]) if y in rl else '–'] for y in yall]
    c1 = beat(('Traffic deaths each year', (f'{full} had the fewest traffic deaths since at least 2019. {yr} is running ' + ('higher' if worse else 'lower')) if fewest else 'Traffic deaths each year'), 'In 2017 the city promised no traffic deaths or serious injuries by 2026. <a href="https://www.chicago.gov/content/dam/city/sites/complete-streets/pdfs/17_0612%20VZ%20Action%20Plan_FOR%20WEB.pdf" target="_blank" rel="noopener">The plan was called Vision Zero ›</a>', bars([de['years'][y] for y in dys], [f'’{y[2:]}' for y in dys], partial=True, plabel=f'to {day(dthru)}', h=220, hi=[len(dys) - 2, len(dys) - 1],
              aria=f'Traffic deaths each year: {de["years"]["2019"]} in 2019, {de["years"].get("2021", 0)} in 2021, {de["years"].get(full, 0)} in {full} and {de["ytd"]} through {day(dthru, True)}.'), emb='streets-deaths', data=('streets-by-year', yh, yr_))
    sd = round(100 * (se['years'][full] / se['years']['2019'] - 1))
    c2 = beat(('People seriously hurt in crashes each year', f'Serious injuries are {"down" if sd < 0 else "up"} {abs(sd)}% since 2019'), f'{f(se["ytd"])} people have been seriously hurt this year through {day(sthru)}, next to {f(se["ytd_prev"])} by then last year. These come from police reports.', bars([se['years'][y] for y in sys_], [f'’{y[2:]}' for y in sys_], partial=True, plabel=f'to {day(sthru)}', short=lambda v: f'{v / 1000:.1f}k', h=200, hi=[0, len(sys_) - 2],
              aria=f'People seriously hurt in crashes each year: {f(se["years"]["2019"])} in 2019, {f(se["years"].get(full, 0))} in {full} and {f(se["ytd"])} through {day(sthru, True)}.'), emb='streets-injuries')
    sh = pw.get('share_over_7_weeks', 0.1); one_in = round(1 / sh) if sh else 0
    sitems = [('Every year since 2019', 'streets-by-year', yh, yr_, '<p class="fine">Speed cameras began ticketing 6 to 10 mph over in 2021, which is why violations jump that year.</p>', (1, 2, 3, 4)),
              ('Potholes', '', ['', ''], [['Filled this year', f(ph['ytd'])], ['Filled by this date last year', f(ph['ytd_prev'])], ['Typical wait', f'{pw.get("median_days", 6):g} days'], ['Take over 7 weeks', f'1 in {one_in}']], '', (1,))]
    c4 = ''
    CR = _load('crashes')
    if CR and CR.get('rows'):
        X = CR['rows']; W = {w: [0, 0] for w in range(1, 51)}; at = clean.wards()
        for x, y, k, hu in X: w = W[at(x, y)]; w[0] += k; w[1] += hu
        tot = {w: a + b for w, (a, b) in W.items()}; K, HU = sum(r[2] for r in X), sum(r[3] for r in X)
        BIN = [(60, SEQ[4], '60 or more'), (45, SEQ[3], '45–59'), (30, SEQ[2], '30–44'), (15, SEQ[1], '15–29'), (0, SEQ[0], 'Under 15')]; rk = sorted(tot.items(), key=lambda r: -r[1]); S = CR['streets'][:12]
        ch = ['Street', 'Killed', 'Seriously hurt']; crw = [[street(n), f(k), f(hu)] for n, k, hu, _ in CR['streets']]; wh = ['Ward', 'Killed', 'Seriously hurt']; wr = [[f'<a href="/wards/#{w}">Ward {w}</a>', f(W[w][0]), f(W[w][1])] for w, _ in rk]
        look = '' if not CR.get('names') else ('<!--lk--><form class="stl"><label for="stQ">Look up your street</label><div><input id="stQ" list="stL" placeholder="Western Ave" autocomplete="off"><button class="sc-btn primary" type="submit">Look it up</button></div><datalist id="stL">'
                + ''.join(f'<option value="{esc(street(n))}" data-r="{esc(n)}"></option>' for n in CR['names']) + '</datalist><p id="stOut" aria-live="polite"></p></form><!--/lk-->')
        W2 = ''
        if CR.get('who') and len(CR['who']) == len(X):      # how the people hurt were getting around: each ward's count for each way, for the buttons over the map
            WC = {g: {} for _, g, _ in WAYS}; NC = {g: [0, 0] for _, g, _ in WAYS}
            for (x, y, _, _), t in zip(X, CR['who']):
                for g, a_, b_ in re.findall(r'([wbmco])(\d)(\d)', t):
                    if g in WC: r_ = WC[g].setdefault(at(x, y), [0, 0]); r_[0] += int(a_); r_[1] += int(b_); NC[g][0] += int(a_); NC[g][1] += int(b_)
            W2 = ('<!--lk--><div class="wf"><div class="chips" role="group" aria-label="How people were getting around"><button type="button" class="chip" data-g="" aria-pressed="true">Everyone</button>' + ''.join(f'<button type="button" class="chip" data-g="{g}" aria-pressed="false">{n}</button>' for _, g, n in WAYS)
                  + '</div><p id="wfOut" aria-live="polite"></p></div><script type="application/json" id="wfD">' + json.dumps(dict(w=WC, n=NC), separators=(',', ':')) + '</script><!--/lk-->')
        c4 = beat(('Where people are killed or seriously hurt', f'More people are killed or seriously hurt on {street(S[0][0])} than on any other street'), f'Each dot is one crash from {day(CR["since"], True)} to {day(CR["through"], True)}. {f(K)} people were killed and {f(HU)} seriously hurt. The longest streets cross the whole city, so they collect more crashes.',
                  look + mapfig(wardmap(lambda w: next(c for t, c, _ in BIN if tot[w] >= t), 'Map of Chicago’s 50 wards shaded by people killed or seriously hurt in crashes in the last 12 months, with a dot for each crash.',
                          {w: f'{f(a_)} killed, {f(b_)} seriously hurt in 12 months' for w, (a_, b_) in W.items()}, spots=(X, lambda r: r[2] > 0)), mapkey('People killed or seriously hurt, last 12 months', key([(t, c, '') for _, c, t in BIN] + [('A crash that seriously hurt someone', '#fff', ' border: 1px solid #1a1d21; border-radius: 50%; box-sizing: border-box;'), ('A crash that killed someone', '#1a1d21', ' border-radius: 50%;')]))), side=W2 + '<div class="blist"><h3>Streets with the most people killed or hurt</h3>' + hbars([(street(n), k + hu, f(k + hu)) for n, k, hu, _ in S[:8]], w=104, hi=[0]) + '</div>', emb='streets-crashes', data=('streets-by-ward', wh, wr))
        EMB['streets-crashes'] = tuple(re.sub(r'<!--lk-->.*?<!--/lk-->', '', x, flags=re.S) for x in EMB['streets-crashes'])
        sitems[1:1] = [('Crashes by ward, last 12 months', 'streets-by-ward', wh, wr, '', (1, 2)), ('Crashes by street, last 12 months', 'streets-by-street', ch, crw, '', (1, 2))]
    cw = ''
    if D.get('serious_by') and D.get('deaths_by'):
        cw = ways_card(D['serious_by'], D['deaths_by'], sthru, dthru, sd); db, sb = D['deaths_by'], D['serious_by']; wh_ = ['Year'] + [n for _, _, n in WAYS]; wys = [y for y in yall if y in sb['car']['years']]
        sitems[1:1] = [('People killed, by how they were getting around', '', wh_, [[y + (' so far' if y == yr else '')] + [f(db[w]['years'].get(y, 0)) for w, _, _ in WAYS] for y in wys], '', (1, 2, 3, 4)),
                       ('People seriously hurt, by how they were getting around', '', wh_, [[y + (' so far' if y == yr else '')] + [f(sb[w]['years'].get(y, 0)) for w, _, _ in WAYS] for y in wys], '', (1, 2, 3, 4))]
    note = ('Deaths are the city’s reviewed Vision Zero list, which is published about a month behind. Serious injuries come from police crash reports, which count a little differently '
            f'(they show {f(cd.get("ytd", 0))} deaths through {day(cd.get("through", sthru))}, against {f(cd.get("ytd_prev", 0))} a year earlier). '
            'The crash map uses the same police reports; the few without a location are left off, and a street’s total counts everyone killed or seriously hurt anywhere along it. Pothole figures cover finished repairs only; open requests are not in the data, and counts follow the winter as much as the crews. The repair time covers requests finished in the last 12 months.' + ('</p><p class="fine note">“In a car” includes trucks, vans and buses, and “On a motorcycle” includes mopeds. The few people on scooters or in wheelchairs count in the totals and under Everyone on the map.' if cw else ''))
    chk = day(TODAY, True) if D is STR else SNAP
    return page('streets', 'Streets', h1, top('streets', 'Streets', 'Are Chicago’s streets getting safer?', a, f'Deaths through {day(dthru, True)} · crashes through {day(sthru)} · potholes through {day(pthru)} · updated daily, checked {chk}') + c1 + cw + c4 + ('' if cw else c2)
                + nxt('Know a street that needs fixing?', 'Your alderperson has $1.5 million a year for streets and picks how to spend it. See what they picked and how to reach them.', [('Find your ward', '/wards/'), ('Weigh in on bus lanes', 'https://www.transitchicago.com/betterstreetsforbuses/')], 'progress/capital.webp') + numbers(sitems)
                + bottom('streets', note, 'City of Chicago Vision Zero traffic fatalities, traffic crashes, pothole repairs, and speed and red-light camera violations (Chicago Data Portal).'))

PCHECK = 'Dec. 24, 2026'                                                                                    # when the statuses in PROJ were last read
# where each project is, and where its number sits on the little map (nudged where several share a corner): lon, lat, number's dx, dy in map units
PAT = {'The 78': (-87.6322, 41.8647, 0, 0), '1901 Project': (-87.6742, 41.8807, 0, 0), 'Bronzeville Lakefront': (-87.613, 41.843, 0, 0), 'Cabrini-Green': (-87.641, 41.902, -1, -7), 'Foundry Park': (-87.66, 41.917, 0, 0),
       'North Union': (-87.6345, 41.8995, 7, -1.5), 'Halsted Pointe': (-87.6465, 41.8989, -8, -2), 'Halsted Landing': (-87.6461, 41.8965, -8, 5), 'NOMA': (-87.6455, 41.8911, 6, 5)}
def pmap(sid):
    k = math.cos(math.radians(41.85)); sc = 300 / ((87.945 - 87.52) * k); P = lambda x, y: ((x + 87.945) * k * sc, (42.03 - y) * sc)
    x0, y0 = P(-87.705, 41.937); x1, y1 = P(-87.585, 41.834); C = {'Under way': (NAVY, '#fff'), 'Partly built': (NAVY, '#fff'), 'Planning': (LIGHT, '#1a1d21'), 'Stalled': (AMBER, '#1a1d21')}; o = l = ''
    for i, p in enumerate(PROJ):
        n = p[0].split(' (')[0]; lon, lat, dx, dy = PAT[n]; x, y = P(lon, lat); c, t = C[p[3]]
        if dx or dy: l += f'<path d="M{x:.1f},{y:.1f}L{x + dx:.1f},{y + dy:.1f}"/><circle cx="{x:.1f}" cy="{y:.1f}" r=".8"/>'
        o += f'<a href="#{sid(p[0])}" aria-label="{esc(n)}, {p[3].lower()}"><circle cx="{x + dx:.1f}" cy="{y + dy:.1f}" r="3.1" fill="{c}"/><text x="{x + dx:.1f}" y="{y + dy + 1.2:.1f}" fill="{t}">{i + 1}</text></a>'
    row = ''.join(f'<li><a href="#{sid(p[0])}"><i style="background:{C[p[3]][0]};color:{C[p[3]][1]}">{i + 1}</i><b>{esc(p[0].split(" (")[0])}</b><span>{f(p[1])}<span class="hw"> homes</span></span></a></li>' for i, p in enumerate(PROJ))
    svg = (f'<svg class="pmap" viewBox="{x0:.1f} {y0:.1f} {x1 - x0:.1f} {y1 - y0:.1f}" role="group" aria-label="Map of central Chicago with a number at each of the nine projects"><image href="/shape/map/under.svg" width="300" height="370"/><image href="/shape/map/over.svg" width="300" height="370"/>'
           + ''.join('<text class="pl_{}" x="{:.1f}" y="{:.1f}">{}</text>'.format(c, *P(x, y), t) for t, x, y, c in (('Loop', -87.6235, 41.8795, ''), ('West Loop', -87.659, 41.8855, ''), ('Lincoln Park', -87.6405, 41.9275, ''), ('Pilsen', -87.659, 41.8565, ''), ('Lake', -87.601, 41.8985, ' lk_'), ('Michigan', -87.601, 41.8945, ' lk_')))
           + f'<g class="ld">{l}</g><g class="pn_">{o}</g></svg>')
    return f'<section class="card pad pmc"><div class="pmm">{svg}{ky([("dot", NAVY, "Under way"), ("dot", LIGHT, "Planning"), ("dot", AMBER, "Stalled"), ("dot", "#1a1d21", "Exact spot, where a number had to move")] + KLINES, "uk")}</div><ol class="pml">{row}</ol></section>'

PONE = """<script>(function(){      /* one project at a time: the map, the list and Back / Next all pick it; the address keeps the choice */
  const G = document.querySelector(".mgrid"), M = [...G.querySelectorAll(".mega")], N = G.querySelector(".mnav"), B = N.querySelector(".mbk"), F = N.querySelector(".mfw"), nm = m => m.querySelector("h2").lastChild.textContent, L = [...document.querySelectorAll(".pml a,.pn_ a")]; let at = 0;
  const show = (i, move) => { at = (i + M.length) % M.length; M.forEach((m, k) => m.classList.toggle("on", k === at)); L.forEach(a => a.getAttribute("href") === "#" + M[at].id ? a.setAttribute("aria-current", "true") : a.removeAttribute("aria-current"));
    B.innerHTML = "‹ <span>" + nm(M[(at + M.length - 1) % M.length]) + "</span>"; F.innerHTML = "<span>" + nm(M[(at + 1) % M.length]) + "</span> ›"; N.children[1].textContent = (at + 1) + " of " + M.length;
    if (move){ const y = G.getBoundingClientRect().top; if (move === 2 || y < 60 || y > innerHeight - 260) scrollTo({top: y + scrollY - 76, behavior: matchMedia("(prefers-reduced-motion:reduce)").matches ? "auto" : "smooth"}); } };
  const pick = i => { show(i, 1); history.replaceState(null, "", "#" + M[at].id); };
  G.classList.add("one"); N.hidden = false; if (innerWidth > 900) M.forEach(m => { const d = m.querySelector("details.all"); if (d) d.open = true; });
  L.forEach(a => a.addEventListener("click", e => { e.preventDefault(); const i = M.findIndex(m => "#" + m.id === a.getAttribute("href")); show(i, 2); history.replaceState(null, "", "#" + M[at].id); })); B.onclick = () => pick(at - 1); F.onclick = () => pick(at + 1);
  const hash = f => { const i = M.findIndex(m => "#" + m.id === location.hash); show(i < 0 ? 0 : i, i < 0 ? 0 : 2); }; addEventListener("hashchange", () => hash()); hash();
})();</script>"""
def projects():
    tot = sum(p[1] for p in PROJ); built = sum(p[2] for p in PROJ); n_ = {9: 'Nine', 10: 'Ten'}.get(len(PROJ), str(len(PROJ)))
    h1 = f'{n_} big projects plan {f(tot)} homes. {f(built)} are built, all at North Union.'
    cls = {'Under way': 'go', 'Stalled': 'bad', 'Partly built': 'go', 'Planning': ''}
    sid = lambda n: re.sub(r'[^a-z0-9]+', '-', n.split(' (')[0].lower()).strip('-')
    try: MD = json.load(open(os.path.join(ROOT, 'progress', 'models', 'models.json')))                        # tools/art/projects.py, packed by tools/art/projects_put.py
    except Exception: MD = {}
    def view(n):
        k = sid(n); m = MD.get(k); mi = 100 * m['mile'] / m['w'] if m else 0; mi, ml = (mi / 2, '⅛ mile') if mi > 48 else (mi, '¼ mile')
        return '' if not m else (f'<div class="mview" data-m="{k}" style="--ar:{m["w"]}/{m["h"]};--mile:{mi:.1f}%"><img src="/progress/models/{k}-plan.webp" width="{m["w"]}" height="{m["h"]}" loading="lazy" alt="{esc(n.split(" (")[0])}: the plan in color, the buildings around it today in gray">'
                                 f'<span class="mbar"><i></i>{ml}</span><button type="button" class="mnow" aria-pressed="false">See today</button></div>')
    c0 = key([('Planned homes', '#86aedd', ''), ('Finished homes', '#1f4d93', ''), ('Planned, no homes', '#b8c4d4', ''), ('Stadium or music hall', '#e08a78', ''), ('Standing today', '#fff', ' border: 1px solid #aeb8c1; box-sizing: border-box;')]).replace('class="key"', 'class="key mkey"')
    # the latest headlines that name each project, from the news feed (refreshed every few hours; this page rebuilds every morning)
    try: NW = json.load(open(os.path.join(ROOT, 'news', 'data', 'news.json')))['items']
    except Exception: NW = []
    KEYS = {'The 78': r'\bThe 78\b', 'Bronzeville Lakefront': r'Bronzeville Lakefront|Michael Reese', 'Cabrini-Green (Chicago Housing Authority)': r'Cabrini', 'NOMA': r'\bNOMA\b|509 N\.? Union'}
    def lately(n):
        rx = re.compile(KEYS.get(n, re.escape(n)), re.I if n != 'NOMA' else 0)
        hits = sorted([it for it in NW if rx.search(it.get('t', '')) or rx.search(re.sub(r'[^.]*\b(?:blocks? from|near|next to|close to)\b[^.]*', '', it.get('x', '')))], key=lambda it: it['d'], reverse=True)[:2]
        return '' if not hits else '<h3>In the news</h3><ul class="dot">' + ''.join(f'<li><a href="{esc(it["u"])}" target="_blank" rel="noopener" translate="no">{esc(it["t"])}</a> <span class="fine">{esc(it["s"])}, {day(it["d"][:10], True)}</span></li>' for it in hits) + '</ul>'
    c1 = '<section class="mgrid">' + ''.join(
        f'<div class="card mega" id="{sid(n)}">{view(n)}<div class="mtx"><div class="mhd"><h2><i class="pnum">{i + 1}</i>{esc(n.replace(" (Chicago Housing Authority)", ""))}</h2><span class="chip {cls[s]}">{s}</span></div><p class="mh"><b>{f(h)}</b> homes planned{f", <b>{f(b)}</b> built" if b else ""}</p>'
        f'{more("Where it stands", f"<p class=sub>{t}. <a href={chr(34)}{u}{chr(34)} target=_blank rel=noopener>{src}, {d}</a></p>" + lately(n))}</div></div>' for i, (n, h, b, s, t, src, d, u) in enumerate(PROJ)) + '</section>'
    note = ('A project makes this list with about 2,000 homes or more on one site. Smaller plans, like Riverline and Southbank in the South Loop, aren’t here, and neither is land where homes are allowed but nobody has a plan to build them, like the site around Bally’s casino. Also left out are the Chicago Housing Authority’s long rebuilds that fill scattered lots, like Roosevelt Square.</p>'
            '<p class="fine note">Home counts are what each published plan or its zoning allows; “built” counts finished homes only.</p>'
            '<p class="fine note">Every picture follows the project’s own published plan or city zoning file, checked again on Dec. 25, 2026 against each site’s zoning boundary, today’s streets, and published heights. Some parts are our estimates: tower heights at The 78, where buildings sit within each parcel at the 1901 Project, and building shapes at Bronzeville Lakefront. Cabrini-Green is read from the final plan’s aerial drawings, so spots there are approximate, and we moved buildings a few meters where a drawing put them in a street.</p>'
            '<p class="fine note">The gray buildings are Cook County’s 2022 survey, updated with OpenStreetMap, so some of the newest may be missing.')
    goal('Each project has its own plan', 'There is no citywide target for these sites. The home counts here are what each plan, approved or proposed, says it will build.', none=True)
    n_go = sum(1 for p in PROJ if p[3] in ('Under way', 'Partly built'))
    a = f'Some, slowly. {n_} projects plan <b>{f(tot)}</b> homes, and <b>{f(built)}</b> are finished. Work has started on {n_go} of them.'
    ph_ = ['Project', 'Homes planned', 'Homes built', 'Status', 'Status source', 'Date']; pr_ = [[esc(n.split(' (')[0]), f(h), f(b), s_, src_, d_] for n, h, b, s_, t, src_, d_, u in PROJ]
    return page('projects', 'Big projects', h1, top('projects', 'Big projects', 'Will Chicago’s big projects get built?', a, f'Statuses checked {PCHECK} · news updated every morning') + pmap(sid) + c1.replace('</section>', c0 + '<nav class="mnav" aria-label="Projects" hidden><button type="button" class="mbk"></button><span></span><button type="button" class="mfw"></button></nav></section>')
                + nxt('What if all of them got built?', 'Switch on the big projects in the housing simulator and see how much of the shortage they would close.', [('Open the housing simulator', '/housing/'), ('How megaprojects get paid for', '/learn/#megaprojects')], 'learn/cards/megaprojects.webp') + numbers([('Every project', 'big-projects', ph_, pr_, '', (1, 2))])
                + bottom('projects', note, 'Home counts: each project’s Plan Commission approval, zoning or published plan. Status: the dated story linked on each project. North Union homes built: Power Construction project pages. Surroundings: Cook County, City of Chicago zoning map, © OpenStreetMap contributors.')
                + PONE + '<script src="/progress/models.js" defer></script>')

# ---------------------------------------------------------------- capital spending (snapshot: the city's PDFs, read by hand)
# The five-year Capital Improvement Program, 2025–2029: program totals from the charts on pp. 6–22 (they add to $18.1B).
# Information technology isn't printed as a total; it is what's left of the pie ($175.5M), so it's labeled that way.
CIP_URL = 'https://www.chicago.gov/content/dam/city/depts/obm/supp_info/CIP/City%20of%20Chicago%202025-2029%20CIP.pdf'
CIP = [('O’Hare and Midway airports', 5980.4), ('Water system', 3673.3), ('Streets, bridges and transit', 3033.5), ('Sewers', 1893.0), ('Neighborhood streets, alleys and lights', 1447.3),
       ('Economic development', 816.5), ('City vehicles', 459.9), ('City buildings', 388.4), ('Information technology and other', 175.5), ('Lakefront and shoreline', 150.0), ('Public spaces (City Space)', 86.5)]
def kd(v): return f'${v / 1e6:.2f}M' if v >= 995e3 else f'${v / 1e3:.0f}K'
def capital():
    try: M = json.load(open(os.path.join(ROOT, 'wards', 'data', 'menu.json')))
    except Exception: M = None
    tot = sum(v for _, v in CIP)
    d = dict(CIP); air = d['O’Hare and Midway airports']; wat = d['Water system'] + d['Sewers']; stv = d['Streets, bridges and transit'] + d['Neighborhood streets, alleys and lights']; rest = tot - air - wat - stv
    big = lambda v: f'${v / 1000:.1f}B' if v >= 1000 else f'${v:.0f}M'
    ch_ = ['Program', '$ millions, 2025–2029']; cr_ = [[n, f'{v:,.1f}'] for n, v in CIP]
    c1 = beat(('The city’s five-year building plan, 2025–2029', f'Airports, water and sewers get {round(100 * (air + wat) / tot)}% of the city’s ${tot / 1000:.1f} billion building plan'), 'About 40% of the whole plan is borrowed and then repaid from airport fees and water and sewer bills, not city taxes. Streets, bridges, alleys and lights are the next biggest piece.',
              hbars([('O’Hare and Midway', air, big(air)), ('Water and sewers', wat, big(wat)), ('Streets, bridges and alleys', stv, big(stv)), ('Everything else', rest, big(rest))], w=190, hi=[0, 1]), data=('city-building-plan', ch_, cr_))
    items = [('The five-year plan by program', 'city-building-plan', ch_, cr_, '', (1,))]
    body = ''
    if M:
        R = M['rows']; com = sum(r[2] for r in R); bud = sum(r[1] for r in R); left = sum(r[5] for r in R)
        cats = [(c[1], sum(r[6 + i] for r in R)) for i, c in enumerate(M['cats'])]; cats.sort(key=lambda x: -x[1])
        c2 = beat(('Ward street money: what alderpeople picked', f'Alderpeople put {round(100 * cats[0][1] / sum(v for _, v in cats))}% of their street money into {cats[0][0][0].lower() + cats[0][0][1:]}'), 'Each of the 50 gets $1.5 million a year to spend on streets in the ward, and picks the projects. This is 2026 through Sept. 30.',
                  hbars([(n, v, f'${v / 1e6:.1f}M') for n, v in cats], w=190, hi=[0]))
        pct = {r[0]: r[2] / r[1] * 100 for r in R}
        BINS = [(99.5, SEQ[4], 'All of it'), (90, SEQ[3], '90–99%'), (70, SEQ[1], '70–89%'), (0, SEQ[0], 'Under 70%')]
        col = lambda w: next(c for t, c, _ in BINS if pct.get(w, 0) >= t)
        info = {r[0]: f'${r[2] / 1e6:.2f}M committed of $1.5M ({pct[r[0]]:.0f}%) · {r[12]} projects' for r in R}
        most = sorted(R, key=lambda r: -r[5])[:12]; side = sorted(R, key=lambda r: -r[7])[:12]
        wh = ['Ward', 'Budget 2026', 'Committed', 'Still to commit, with past years', 'Projects'] + [c[1] for c in M['cats']]; wr = [[f'<a href="/wards/#{r[0]}">Ward {r[0]}</a>', f'${f(r[1])}', f'${f(r[2])}', f'${f(r[5])}', str(r[12])] + [f'${f(r[6 + i])}' for i in range(len(M['cats']))] for r in R]
        c3 = beat(('Ward by ward', f'{sum(1 for r in R if r[2] >= r[1] - 1)} of 50 wards had committed all their money by Sept. 30'), 'What a ward doesn’t commit carries over to next year. Tap a ward to see where it stands.',
                  mapfig(wardmap(col, 'Map of Chicago’s 50 wards shaded by the share of their 2026 street money committed by Sept. 30.', info), mapkey('Share of this year’s street money committed', key([(t, c, '') for _, c, t in BINS]))), side='<div class="blist"><h3>Most left to commit</h3>' + hbars([(f'Ward {r[0]}', r[5], kd(r[5])) for r in most[:8]]) + '</div>', data=('ward-street-money', wh, wr))
        items.append(('Every ward’s street money', 'ward-street-money', wh, wr, '', tuple(range(1, 5 + len(M['cats'])))))
        body = c2 + c3
    h1 = f'Chicago plans ${tot / 1000:.1f} billion in building and repairs over five years. Each ward also gets $1.5 million a year for street projects its alderperson picks.'
    note = ('About 40% of the five-year plan is borrowing repaid from airport, water and sewer revenue; the rest comes from city bonds, TIF, federal, state and other money. Information technology isn’t printed as its own total; it is the rest. Money left to commit includes past years.</p><p class="fine note">Program totals are the five-year plan’s own charts. Ward street money is the city’s third-quarter report: we read each project’s type and estimated cost and grouped the types. Our totals match each ward’s committed total except Ward 16, where the listed projects add up to $7,730 more. '
            'The plan lists what the city intends to spend, not what it spent.')
    g = goal('The plan is the city’s own list of intended projects', 'There is no outside target for capital spending. The five-year plan says what the city intends to build and how it expects to pay; the ward money has to be committed by each alderperson, and what isn’t committed carries over.', 'The 2025–2029 plan (PDF)', CIP_URL, none=True)
    a = f'Mostly under the ground and at the airports. The city plans <b>${tot / 1000:.1f} billion</b> in building and repairs over five years. On top of that, each ward picks <b>$1.5 million</b> a year in street projects.'
    return page('capital', 'City money', h1, top('capital', 'City money', 'What is Chicago building with its money?', a, f'Five-year plan 2025–2029 · ward street money through Sept. 30, 2026 · checked Nov. 11, 2026') + c1 + body
                + nxt('This is the building budget. The yearly budget is another fight.', 'The city starts 2027 about $919 million short. Pick the taxes, cuts and other fixes yourself and see who pays.', [('Balance the budget', '/budget/'), ('See your ward’s projects', '/wards/')], 'budget.webp') + numbers(items)
                + bottom('capital', note, f'{src("City of Chicago, 2025–2029 Capital Improvement Program", CIP_URL)} · {src("City of Chicago, 2026 Q3 Aldermanic Menu Report", M["url"]) if M else ""}'))

# ---------------------------------------------------------------- In Springfield (daily: tracker/bills.json from the bill job on main)
# Every House and Senate bill of the current General Assembly that touches Chicago's housing, transit, budget, pensions or
# property taxes (topic rules in tools/bills/fetch.py on main). WATCH gives a few bills a plain name; each was checked
# against the bill's own synopsis. Shell bills ("makes a technical change") are left out by the fetcher.
WATCH = {
    'HB881': 'The stadium law: a public authority can own a stadium',
    'SB2111': 'The 2025 transit law: one agency, new money',
    'HB5626': 'The BUILD Act: small apartment buildings on house lots',
    'HB1814': 'Two- to four-flats on bigger lots',
    'SB4060': 'Houses on lots as small as 2,500 sq ft',
    'SB4064': 'Less required parking, and none for small homes',
    'SB4071': 'Coach houses wherever houses are allowed',
    'HB1813': 'Towns may not ban coach houses',
    'HB5223': 'Towns must adopt 5 of 14 housing strategies',
    'HB2754': 'Mayors get a vote on zoning changes',
    'HB2545': 'Appeals when a town turns down supportive housing',
    'HB957': 'Tenants get a first chance to buy their building',
    'HB3269': 'A fee on rents over $1,200 at bigger landlords',
    'SB3212': 'Shops allowed by right near transit',
}
TOPIC = {'housing': 'Housing and zoning', 'transit': 'Transit', 'budget': 'City budget and taxes', 'pensions': 'City pensions', 'property': 'Property taxes'}
VANDALIA = 'https://www.vandaliaradio.com/2026/10/19/163417/'
# the legislature's short titles are abbreviated capitals ("VEH CD-BICYCLES"); spell out the common pieces
ABBR = [(r'\bVEH CD\b', 'Vehicle Code'), (r'\bMUNI CD\b', 'Municipal Code'), (r'\bPEN CD\b', 'Pension Code'), (r'\bSCH CD\b', 'School Code'), (r'\bCIV PRO\b', 'Civil procedure'),
        (r'\bCRIM PRO\b', 'Criminal procedure'), (r'\bPROP TX\b', 'Property tax'), (r'\bLOC GOV\b', 'Local government'), (r'\bCHI\b', 'Chicago'), (r'\bMUNI\b', 'Municipal'),
        (r'\bCNTY\b', 'County'), (r'\bCOUNTIES CD\b', 'Counties Code'), (r'\bINC TX\b', 'Income tax'), (r'\bTRANS\b', 'Transportation'), (r'\bPROP\b', 'Property'), (r'\bDEV\b', 'Development')]
KEEP = {'IHDA', 'DCEO', 'EPA', 'DHS', 'DCFS', 'CTA', 'RTA', 'NITA', 'TIF', 'ADU', 'PHA', 'CMS', 'OSFM', 'SURS', 'TRS', 'IMRF', 'MWRD', 'II', 'IL', 'SW', 'DOT', 'IDOT', 'HUD', 'LLC'}
SMALL = {'and', 'or', 'of', 'the', 'to', 'in', 'on', 'for', 'by', 'at', 'a', 'an'}
def bill_title(t):
    for a, b in ABBR: t = re.sub(a, b, t)
    out = []
    for i, w in enumerate(re.split(r'(\s+|-|/|&)', t)):
        if not w.strip() or w in '-/&': out.append(' – ' if w == '-' else w); continue
        u = w.upper(); out.append(u if u in KEEP else w if not w.isupper() else (w.lower() if i and w.lower() in SMALL else w.capitalize()))
    return re.sub(r'\s+', ' ', ''.join(out)).strip()
def syn_clean(t): return re.sub(r'^(Reinserts|Replaces everything after the enacting clause with) the provisions of the (introduced|engrossed) bill with (the following )?changes\.\s*', '', t)
def act(a):
    m = re.search(r'Public Act[ .]*(\d+-\d+)', a)
    return f'Became Public Act {m.group(1)}' if m else a
def spr_card():
    try: L = json.load(open(os.path.join(ROOT, 'tracker', 'bills.json')))['bills']
    except Exception: L = []
    law = sum(1 for b in L if b['st'] == 6); moving = sum(1 for b in L if 3 <= b['st'] < 6 and b['lab'] != 'Vetoed')
    return (f(len(L)), 'bills in Springfield on Chicago’s housing, transit and money this session', minisplit([(law, NAVY), (moving, LIGHT), (max(0, len(L) - law - moving), '#dfe5ea')], 'Law · passed a chamber · still waiting'), f'{f(law)} became law; the session ends in January')
def springfield():
    try: B = json.load(open(os.path.join(ROOT, 'tracker', 'bills.json')))
    except Exception: B = None
    if not B or not B.get('bills'):
        h1 = 'Bills in Springfield that would change Chicago’s housing, transit and budget.'
        return page('springfield', 'In Springfield', h1, top('springfield', 'In Springfield', 'What did Springfield change for Chicago?', h1, 'The bill list is being gathered') + '<p class="sub">The first download of bill statuses hasn’t finished yet. Check back tomorrow.</p>' + bottom('springfield', '', ''))
    L = B['bills']; n = len(L)
    cnt = lambda st: sum(1 for b in L if b['st'] == st)
    law, sent, both, one, out, com = cnt(6), cnt(5) , cnt(4), cnt(3), cnt(2), cnt(1) + cnt(0)
    vet = sum(1 for b in L if b['lab'] == 'Vetoed'); sent -= vet
    made = B.get('made', '')
    h1 = f'{f(n)} bills this session would change how Chicago builds, rides or pays. {f(law)} became law.'
    STOPS = ('Committee', 'One chamber', 'Both', 'Law')
    def track(b):
        st, at = b['st'], {0: 0, 1: 0, 2: 1, 3: 2, 4: 4, 5: 5, 6: 6}[b['st']]; dead = b['lab'] == 'Vetoed'      # six half steps from committee to law
        now = {0: 0, 1: 0, 2: 0, 3: 1, 4: 2, 5: 2, 6: 3}[st]
        return (f'<div class="trk{" law" if st == 6 else " dead" if dead else ""}" role="img" aria-label="{esc(b["lab"])}"><span class="tl"><i style="width:{at / 6 * 100:.0f}%"></i></span>'
                + ''.join(f'<span class="ts{" on" if i <= now else ""}{" now" if i == now else ""}"><i></i>{t}</span>' for i, t in enumerate(STOPS)) + '</div>')
    def row(b):
        name = WATCH.get(b['id']) or bill_title(b['t'])
        tags = f'<span class="btag">{TOPIC[b["tp"][0]]}</span>' if b['tp'] else ''
        last = b['last']; when = day(last[0], True) if last[0] else ''
        hist = ''.join(f'<li><span>{day(d, True) if d else ""}</span> {esc(c)}: {esc(act(a))}</li>' for d, c, a in b['hist'])
        return (f'<li class="bill" data-tp="{" ".join(b["tp"])}" data-st="{b["st"]}"><details><summary><div class="bh"><span class="bid">{b["id"][:2]} {b["id"][2:]}</span>'
                f'{tags}</div><b class="bt">{esc(name)}</b>{track(b)}</summary>'
                f'<p class="sub" translate="no" lang="en">{esc(syn_clean(b["syn"]))}{"…" if len(b["syn"]) >= 900 else ""}</p><p class="fine" translate="no" lang="en">Sponsor: {b["bych"]} {esc(b["by"])} · last action {when}: {esc(act(last[2]))}{" · rewritten by an amendment" if b.get("rewritten") else ""}</p>' + (f'<ol class="bhist" translate="no" lang="en">{hist}</ol>' if hist else '') + f'<p class="fine"><a href="{b["url"]}" target="_blank" rel="noopener">Read it at the legislature’s site ›</a></p></details></li>')
    order = sorted(L, key=lambda b: (-(b['id'] in WATCH), -b['st'], -int((b['last'][0] or '0').replace('-', ''))))
    STAGES = (('0', 'Any stage'), ('3', 'Passed a chamber or more'), ('6', 'Became law'))
    cnt = {k: sum(1 for b in L if k in b["tp"]) for k in TOPIC}
    filt = ('<div class="bfilts"><div class="frow"><span class="flab">Topic</span><div class="bfilt" role="group" aria-label="Topic"><button type="button" aria-pressed="true" data-t="">All <span>' + str(len(L)) + '</span></button>'
            + ''.join(f'<button type="button" aria-pressed="false" data-t="{k}">{v} <span>{cnt[k]}</span></button>' for k, v in TOPIC.items())
            + '</div></div><div class="frow"><span class="flab">Stage</span><div class="bfilt seg" role="group" aria-label="Stage">'
            + ''.join(f'<button type="button" aria-pressed="{str(k == "0").lower()}" data-s="{k}">{v}</button>' for k, v in STAGES)
            + '</div></div><div class="bsels"><label><span>Topic</span><select data-f="t"><option value="">All (' + str(len(L)) + ')</option>'
            + ''.join(f'<option value="{k}">{v} ({cnt[k]})</option>' for k, v in TOPIC.items())
            + '</select></label><label><span>Stage</span><select data-f="s">' + ''.join(f'<option value="{k}">{v}</option>' for k, v in STAGES) + '</select></label></div></div>')
    c1 = card('Most bills are still in committee', f'A bill that hasn’t passed both chambers by January starts over. Tap one for what it does.',
              filt + f'<ol class="bills" id="bills">{"".join(row(b) for b in order)}</ol><p class="fine" id="bcount"></p><button type="button" class="sc-btn" id="bmore" hidden>Show more</button>')
    g = goal('Bills die when the session ends', 'This General Assembly’s term ends in January 2027. Bills that haven’t passed both chambers by then have to be filed again and start over. The governor said in October that his housing plan may wait until the new session.', 'Vandalia Radio, Oct. 19, 2026', VANDALIA, none=True)
    note = ('A bill is listed if what it amends (the Illinois Compiled Statutes sections) or its synopsis is about zoning and housing, the transit agencies, Chicago’s taxes and budget, the four city pension funds, or property taxes in Cook County. '
            'Some listed bills only touch a topic in passing; bills that change only a title or make technical changes are left out. Stages come from each bill’s list of actions.')
    js = ('<script>(function(){const L=[...document.querySelectorAll("#bills .bill")],F=document.querySelectorAll(".bfilt button");let t="",s=0;'
          'let lim=9;const M=document.getElementById("bmore");const go=()=>{let n=0;L.forEach(e=>{const ok=(!t||e.dataset.tp.split(" ").includes(t))&&+e.dataset.st>=s;e.hidden=!ok||n>=lim;if(ok)n++;});document.getElementById("bcount").textContent="Showing "+Math.min(n,lim)+" of "+n+" bills";M.hidden=n<=lim;};M.addEventListener("click",()=>{lim+=20;go();});'
          'const S=document.querySelectorAll(".bsels select");const sync=()=>{F.forEach(x=>x.setAttribute("aria-pressed",String("t" in x.dataset?x.dataset.t===t:+x.dataset.s===s)));S.forEach(x=>x.value=x.dataset.f==="t"?t:String(s));lim=9;go();};'
          'F.forEach(b=>b.addEventListener("click",()=>{if("t" in b.dataset)t=b.dataset.t;else s=+b.dataset.s;sync();}));S.forEach(x=>x.addEventListener("change",()=>{if(x.dataset.f==="t")t=x.value;else s=+x.value;sync();}));go();})();</script>')
    a = f'<b>{f(law)}</b> of the <b>{f(n)}</b> bills that touch how Chicago builds, rides or pays became law this session. The rest have until January.'
    bh = ['Bill', 'What it is', 'Topics', 'Stage', 'Last action', 'Link']; br = [[b['id'], esc(WATCH.get(b['id']) or bill_title(b['t'])), ', '.join(TOPIC[t] for t in b['tp']), esc(b['lab']), b['last'][0] or '', b['url']] for b in order]
    return page('springfield', 'In Springfield', h1, top('springfield', 'In Springfield', 'What did Springfield change for Chicago?', a, f'Bill statuses from the Illinois General Assembly, updated every morning · last updated {day(made, True) if made else ""}') + c1.replace('</section>', f'<p class="fine"><a href="{story.csv_file(ROOT, "springfield-bills", bh, br)}" download>Download the list</a></p></section>') + g
                + bottom('springfield', note, src('Illinois General Assembly bill status files', 'https://www.ilga.gov/ftp/legislation/104/BillStatus/')) + js)

# ---------------------------------------------------------------- decisions coming up
# Big votes with a date. Facts only: what's on the table, who decides, the dates, how to weigh in, sources. Each has a
# `checked` date: update the text and the date together when the story moves. A decision whose vote date has passed
# drops off the overview (DECISIONS, `vote`); its page keeps saying the vote date has passed until it's updated.
def src(t, u): return f'<a href="{u}" target="_blank" rel="noopener">{t}</a>'
CBS_BUDGET = 'https://www.cbsnews.com/chicago/news/chicago-city-council-mayor-budget-plan-2027-nonstarter/'
OV27 = 'https://www.chicago.gov/content/dam/city/depts/obm/2027_Budget/Budget_Recommendation/2027_Budget_Overview/2027_Budget_Overview%20(1).pdf'
FOX_BUDGET = 'https://www.fox32chicago.com/news/chicago-city-council-draws-budget-battle-lines-ahead-dec-30-deadline'
NITA_BUDGET = 'https://nita.illinois.gov/about-rta/press-releases/northern-illinois-transit-authoritys-first-regional-budget-proposal-expands-service-creates-jobs-and-improves-safety-across-six-counties'
NITA_COMMENT = 'https://nita.illinois.gov/transit-funding/2027-regional-transit-budget'
DECISIONS = [
  {'slug': 'city-budget-2027', 'vote': '2026-12-29', 'done': 'Passed Dec. 29', 'what': 'Council vote', 'mon': 'DEC', 'd': '29', 'checked': 'Dec. 29, 2026',
   'name': 'The 2027 city budget', 'card': 'Passed 27–23, without the Mayor’s tax on big employers',
   'h1': 'The 2027 budget passed 27–23 on Dec. 29, without the Mayor’s tax on big employers or a higher lease tax.',
   'who': 'The Mayor proposes the budget and the City Council passes it. It takes 26 of the 50 alderpeople’s votes.',
   'tiles': [('27–23', 'final vote'), ('$17.6B', 'to spend in 2027'), ('$60M+', 'could come up short')],
   'sides': [('The Mayor’s plan, as amended Dec. 24', ['Raises the tax on leased equipment and cloud software from 15% to 16.25%, about $75.7 million a year. He first asked for 20%', 'Raises fees on Uber and Lyft trips, about $98.1 million', 'Adds new taxes on vacant property, about $26.1 million', 'Adds $30.5 million for homelessness, $30.1 million for libraries, $14 million for summer jobs and $4 million for violence prevention', 'Drops the $25-a-month tax on big employers (Dec. 11)', 'Borrows $351 million for police settlements, down from $481 million (Dec. 11)']),
             ('What passed', ['No lease tax increase and no tax on big employers', 'Airport and McCormick Place trips on Uber and Lyft go from $5 to $7', 'Amusement tax goes from 9% to 10% for two years', 'Adds $15.5 million for homelessness and $4.1 million for violence prevention', 'Freezes 304 empty positions'])],
   'vhead': 'What the Mayor wanted, and what passed', 'cols': ('The Mayor’s last plan', 'What passed'),
   'top': 5,      # these show first; the rest wait behind a tap
   'rows': [('Tax on leased equipment and cloud software', 'Up to 16.25%', 'Stays at 15%'),
            ('Tax on big employers', 'Dropped Dec. 11', 'None'),
            ('Uber and Lyft', 'All trips, about $98.1 million', 'Airport and McCormick Place trips only, about $23.5 million'),
            ('Other taxes', 'A tax on package deliveries', 'More on tickets, short-term rentals, cigarettes and nicotine pouches'),
            ('Summer jobs', 'Adds $14 million', 'Leaves it out'),
            ('Property tax', 'No increase', 'No increase'),
            ('Empty lots', 'New taxes on vacant property, about $26.1 million', '$2,500 a lot, plus a tax on vacant buildings. About $27.5 million'),
            ('Alcohol and sports betting', 'Store-bought alcohol from 1.5% to 3%, sports betting from 10.25% to 20%', 'The same'),
            ('Bus and bike lane cameras', 'Citywide in 2028', 'Citywide in 2027, for about $28.6 million more'),
            ('Homelessness', 'Adds $30.5 million', 'Adds $15.5 million'),
            ('Violence prevention', 'Adds $4 million', 'Adds $4.1 million'),
            ('Libraries', 'Adds $30.1 million', 'Adds about $30 million, mostly from social media tax money the Mayor had set aside for mental health. Tech companies are suing over that tax'),
            ('City jobs', 'Cuts some empty positions, about $10 million', 'Those cuts, plus a freeze on 304 more empty positions and on raises for non-union staff, about $37.7 million'),
            ('Police settlements', 'Borrows $351 million, down from $481 million', 'Borrows about $350 million, by Illinois Policy’s count')],
   'dates': [('2026-10-31', 'October', 'The Mayor sends his 2027 budget to the City Council'), ('2026-11-10', 'Nov. 10', '28 alderpeople write that they won’t vote for the plan'), ('2026-12-07', 'Dec. 7', 'Fitch cuts the city’s credit rating two steps to BBB-, one above junk, citing the budget standoff'),
             ('2026-12-11', 'Dec. 11', 'The Mayor drops the employer tax'), ('2026-12-21', 'Dec. 21', 'The Council majority presents its own plan; the finance committee sets the Mayor’s aside, 22–12'), ('2026-12-22', 'Dec. 23', 'A push to vote on the majority’s plan right away gets 28 votes; it needed 34'), ('2026-12-24', 'Dec. 24', 'The Mayor sends alderpeople an amended plan with a smaller lease tax increase'), ('2026-12-26', 'Dec. 27', 'The finance committee sets the Mayor’s plan aside again, 23–13. A second push to vote on the majority’s plan gets 26 votes; it needed 34'), ('2026-12-28', 'Dec. 28', 'The Budget Committee adjourns without taking up either plan. The Council meets but doesn’t vote on a budget'), ('2026-12-29', 'Dec. 29', 'The Council votes 49–1 to take up a compromise right away, then passes it 27–23'), ('2027-01-01', 'Jan. 1', 'The new budget year starts. WTTW reports that the Mayor won’t veto the budget. He hasn’t said whether he’ll sign it')],
   'weigh': [('What the candidates say', '/mayor/#taxes', 'Where each person running for mayor stands on taxes and the budget'), ('Try closing the gap yourself', '/budget/', 'Every tax, cut and one-time option, with what it costs you'), ('Follow the news', '/news/', 'Headlines on the budget from Chicago outlets, updated every few hours')],
   'sources': [src('Chicago Sun-Times, Dec. 29, 2026', 'https://chicago.suntimes.com/city-hall/2026/12/29/chicago-city-council-budget-mayor-brandon-johnson'), src('NBC Chicago, Dec. 29, 2026', 'https://www.nbcchicago.com/news/local/hours-before-deadline-chicago-lawmakers-vote-to-pass-budget-and-avoid-shutdown/4033962/'), src('FOX 32, Dec. 29, 2026', 'https://www.fox32chicago.com/news/chicago-government-shutdown-midnight-budget-deadline'), src('Illinois Policy, Dec. 29, 2026', 'https://www.illinoispolicy.org/chicago-passes-record-17-6-billion-budget-that-risks-credit-downgrade/'), src('CBS Chicago, Dec. 29, 2026', 'https://www.cbsnews.com/chicago/news/chicago-city-council-less-than-24-hours-2027-budget/'), src('WTTW, Dec. 29, 2026', 'https://news.wttw.com/2026/12/29/budget-set-vote-would-use-funds-earmarked-mental-health-services-prevent-library-cuts'), src('WBEZ, Dec. 29, 2026', 'https://www.wbez.org/city-hall/2026/12/29/chicago-city-council-budget-mayor-brandon-johnson'), src('WTTW, Dec. 28, 2026', 'https://news.wttw.com/2026/12/28/chicago-city-council-adjourns-without-budget-deal-1-day-until-shutdown'), src('Chicago Sun-Times, Dec. 28, 2026', 'https://chicago.suntimes.com/city-hall/2026/12/28/city-council-budget-vote-mayor-johnson-government-shutdown'), src('WTTW, Dec. 27, 2026', 'https://news.wttw.com/2026/12/27/push-opposition-chicago-city-council-members-force-budget-vote-fails-again-2-days-until'), src('ABC7, Dec. 27, 2026', 'https://abc7chicago.com/post/chicago-budget-latest-council-holding-special-meeting-sunday-avoid-government-shutdown-brandon-johnson-offers-compromise/20199372/'), src('ABC7, Dec. 24, 2026', 'https://abc7chicago.com/post/mayor-brandon-johnson-shares-amended-budget-proposal-chicago-city-council-christmas-eve-deadline-looms/20194472/'), src('FOX 32, Dec. 23, 2026', 'https://www.fox32chicago.com/news/chicago-alternative-budget-vote-fails-sunday-meeting'), src('City Clerk meeting calendar', 'https://chicityclerkelms.chicago.gov/Meetings/'), src('WTTW, Dec. 23, 2026', 'https://news.wttw.com/2026/12/23/push-opposition-chicago-city-council-members-force-budget-vote-fails'), src('Chicago Sun-Times, Dec. 21, 2026', 'https://chicago.suntimes.com/city-hall/2026/12/21/city-council-2027-budget-proposal-mayor-brandon-johnson'), src('Block Club Chicago, Dec. 21, 2026', 'https://blockclubchicago.org/2026/12/21/alders-propose-rival-budget-as-last-resort-in-another-rebuke-of-mayor/'), src('WTTW, Dec. 16, 2026', 'https://news.wttw.com/2026/12/16/how-mayor-brandon-johnson-and-his-foes-lost-control-debate-over-chicago-s-2027-budget'), src('Fitch downgrade, Dec. 7, 2026', 'https://sg.finance.yahoo.com/news/fitch-cuts-chicago-credit-rating-223421219.html'), src('CBS Chicago, Nov. 11, 2026', CBS_BUDGET), src('City of Chicago, 2027 Budget Overview', OV27)],
   'note': 'We last checked the afternoon of Dec. 29. The vote was 27–23 on the taxes and the spending, and 26–24 on the ordinance that carries them out. The Mayor’s budget office says more than $60 million of it may not come in. The Mayor’s column is his Dec. 24 plan. His lease tax increase would have raised about $75.7 million a year; he first asked for 20%. What passed takes the amusement tax from 9% to 10% for two years, adds 2 points on short-term rentals, takes cigarettes from $1.18 to $2 a pack and adds $1.75 a can on nicotine pouches. Uber and Lyft trips to or from the airports and McCormick Place go from $5 to $7. Dollar figures are the ones each side or the outlets above gave.'},
  {'slug': 'transit-budget-2027', 'vote': '2026-12-10', 'done': 'Approved Dec. 10', 'what': 'Board vote', 'mon': 'DEC', 'd': '10', 'checked': 'Dec. 21, 2026',
   'name': 'The first regional transit budget', 'card': 'Approved: $5.04 billion, and no fare increase in 2027',
   'h1': 'The new regional transit agency approved its first budget on Dec. 10: $5.04 billion to run CTA, Metra and Pace in 2027, with no fare increase.',
   'who': 'The Northern Illinois Transit Authority (NITA), set up by the 2025 state transit law, writes one budget for CTA, Metra and Pace. Its board voted on it Dec. 10.',
   'tiles': [('$5.04B', 'to run CTA, Metra and Pace in 2027'), ('$1.3B', 'of that is new money from the 2025 transit law'), ('$9.73B', 'for repairs and new projects, 2027–2031'), ('No increase', 'in fares in 2027')],
   'sides': [('What riders get in 2027', ['280,000 more hours of CTA bus service, a 24-route Frequent Bus Network and six more all-night CTA routes', 'Sunday service on some Pace routes', 'More Rock Island trains on Metra', 'Free transfers between CTA and Pace; reduced fares and 75-cent student fares made permanent', 'Transit ambassadors (summer 2027) and a fare gate pilot']),
             ('Repairs and projects, 2027–2031', ['$3.29 billion for the Red Line Extension', 'More than 200 electric or hybrid buses for CTA and Pace (whether hybrids fit the agency’s own electric-bus rule is still being argued)', '$483 million for Metra rail cars', '$218 million for Pace buses', '$990 million of the five-year total is new money from the law'])],
   'dates': [('2026-11-02', 'Nov. 2', 'Proposed budget released'), ('2026-11-12', 'Nov. 12', 'Public hearing'), ('2026-12-04', 'Dec. 4', 'Written comments closed'), ('2026-12-10', 'Dec. 10', 'The board approved it'), ('2027-01-01', 'Jan. 1, 2027', 'The budget takes effect')],
   'weigh': [('See what new service does', '/transit/', 'Switch on proposals and see riders, cost and trip times'), ('Track transit', '/progress/transit/', 'Rides by month, big projects and the transit law’s deadlines'), ('What the 2025 law changed', '/learn/#nita', 'One minute on the new agency and its money')],
   'sources': [src('Streetsblog Chicago, Dec. 10, 2026', 'https://chi.streetsblog.org/2026/12/10/nita-approves-first-regional-transit-budget-promising-more-service-and-no-fare-hikes-in-2027'), src('WTTW, Dec. 10, 2026', 'https://news.wttw.com/2026/12/10/new-safety-chief-transit-budgets-ok-d-nita-board-directors'), src('Railway Age, Dec. 11, 2026', 'https://www.railwayage.com/passenger/nita-proposes-2027-regional-transit-operating-budget-5-year-capital-program/'), src('NITA press release, Nov. 2026', NITA_BUDGET), src('NITA: 2027 regional transit budget', NITA_COMMENT)],
   'note': 'Project amounts are from NITA’s November proposal, which the board approved.'},
  {'slug': 'bears-stadium', 'vote': '2027-01-19', 'stay': True, 'what': 'Chicago’s deadline', 'mon': 'JAN', 'd': '19', 'checked': 'Dec. 25, 2026',
   'lead': 7, 'big': 'Chicago has {n} to make its case to the Bears.', 'last': 'Chicago’s Bears stadium plan is due today.', 'cta': 'Compare the sites', 'go': '/bears/',
   'name': 'Where the Bears build', 'card': 'Chicago’s stadium plan is due',
   'h1': 'The Bears gave Chicago until Jan. 19 to hand in a stadium plan. Arlington Heights and Hammond, Indiana, are still in the running.',
   'who': 'The Bears pick the site. Under the new Illinois law, a town of 70,000 or more in Cook County can set up a stadium authority, once it has an agreement with a team. Indiana set up its own authority in February 2026.',
   'tiles': [('4 to 6', 'Chicago sites have been discussed, the Mayor said Dec. 17'), ('$197.2M', 'what the Bears paid for Arlington Park in 2023'), ('$1B+', 'in public money on offer in Indiana')],
   'sides': [('Chicago', ['Developers have pitched four sites: Michael Reese in Bronzeville, South Works, Rate Field in Armour Square, and next to Soldier Field', 'The team has turned down Michael Reese before, calling it too narrow, and has said it isn’t interested in South Works', 'The City Council would first have to set up a stadium authority']),
             ('Arlington Heights', ['The Bears own the 326-acre Arlington Park site', 'The town is taking applications for its stadium authority’s board', 'The authority would own the stadium, so it would pay no property taxes. The team would pay to build it']),
             ('Hammond, Indiana', ['The Northwest Indiana Stadium Authority held its first meeting Dec. 16', 'Food, hotel and admissions taxes and toll road fees would pay for it', 'The Bears have been checking two sites near Wolf Lake'])],
   'dates': [('2026-02-26', 'Feb. 26', 'Indiana’s governor signs the stadium authority law'), ('2026-11-12', 'Nov. 12', 'Developers pitch a stadium at the Michael Reese site'), ('2026-12-03', 'Dec. 3', 'Illinois lawmakers pass House Bill 881'), ('2026-12-15', 'Dec. 15', 'Illinois’ governor signs it, and the Bears send Chicago a letter asking for a “concrete” plan'),
             ('2027-01-19', 'Jan. 19', 'Chicago’s plan is due'), ('2027-03-20', 'Spring', 'The Bears want to bring a choice to the other NFL owners')],
   'weigh': [('Compare the sites', '/bears/', 'Trains, parking, hotels and neighbors, measured the same way at every site'), ('Email your alderperson', '/wards/', 'A Chicago stadium authority would go through the City Council'), ('Where candidates for mayor stand', '/mayor/#people', 'Open a name for what each has said, with links')],
   'sources': [src('Patch, Dec. 19, 2026', 'https://patch.com/illinois/chicago/johnson-says-4-6-chicago-sites-have-been-discussed-bears-stadium'), src('CBS Chicago, Dec. 16, 2026: the letter', 'https://www.cbsnews.com/chicago/news/bears-give-chicago-30-days-stadium-proposal/'), src('CBS Chicago, Dec. 16, 2026: where talks stand', 'https://www.cbsnews.com/chicago/news/with-chicago-bears-signaling-a-stadium-deal-deadline-is-near-where-do-talks-stand-with-potential-host-cities/'), src('Chicago Sun-Times, Dec. 1, 2026: every site', 'https://chicago.suntimes.com/bears-stadium/2026/12/01/chicago-bears-stadium-search-arlington-heights-hammond-indiana-potential-sites-lineup'), src('ESPN, Dec. 15, 2026', 'https://www.espn.com/nfl/story/_/id/50790548/illinois-governor-signs-act-aimed-keep-bears-illinois'), src('WTTW, Dec. 16, 2026', 'https://news.wttw.com/2026/12/16/after-stadium-bill-signed-arlington-heights-moves-forward-push-land-bears'), src('Illinois General Assembly, House Bill 881', 'https://www.ilga.gov/ftp/legislation/104/BillStatus/HTML/10400HB0881.html')],
   'note': 'No site had been chosen when this was checked. The Bears haven’t taken part in or endorsed any of the four Chicago pitches.'},
  {'slug': 'city-election-2027', 'ahead': 6, 'vote': '2027-02-23', 'what': 'Election Day', 'mon': 'FEB', 'd': '23', 'checked': 'Dec. 26, 2026',
   'lead': 90, 'first': True, 'big': 'Chicago picks a mayor in {n}.', 'last': 'Chicago votes for mayor today.', 'say': 'Fourteen people are running. See who they are, what they’d do and who’s paying for it.', 'cta': 'Meet the candidates', 'go': '/mayor/',
   'name': 'The city election', 'card': 'Mayor, all 50 City Council seats and three questions', 'also': ('Meet the 14 running for mayor', '/mayor/'),
   'h1': 'Chicago votes on Feb. 23 for mayor, city clerk, city treasurer, all 50 City Council seats and police district councils.',
   'who': 'Any registered Chicago voter. If no one gets more than half the votes for mayor or for a Council seat, the top two meet in a runoff on April 6.',
   'tiles': [('14', 'people running for mayor', '/mayor/'), ('35 of 50', 'wards where more than one person is running'), ('3', 'questions every voter gets'), ('April 6', 'runoff, if no one gets more than half')],
   'sides': [('Three questions for the whole city', ['Whether to build a monument to Chicago’s music and arts', 'Whether the City Council should have its own lawyers, separate from the Mayor’s', 'Whether the city should hold back money from sister agencies over debts their employees owe']),
             ('Questions in some wards and precincts', ['Bus rapid transit on Western Avenue (26th Ward)', 'Ranked-choice voting (30th and 40th wards)', 'How DuSable Lake Shore Drive gets rebuilt (43rd, 44th, 46th and 48th wards)', 'Public money for a Bears stadium (one precinct in the 7th Ward)', 'A lakefront high-rise and beach barriers in Edgewater (some 48th Ward precincts)'])],
   'dates': [('2026-10-26', 'Oct. 26', 'Last day for candidates to file'), ('2027-01-21', 'Jan. 21', 'Early voting opens downtown'), ('2027-01-26', 'Jan. 26', 'Last day for regular voter registration'), ('2027-02-08', 'Feb. 8', 'Early voting opens in all 50 wards'), ('2027-02-18', 'Feb. 18', 'Last day to apply for a mail ballot'), ('2027-02-23', 'Feb. 23', 'Election Day. Polls are open 6 a.m. to 7 p.m.'), ('2027-04-06', 'April 6', 'Runoff election')],
   'promo': ('The race for mayor', 'Fourteen people want the job. See who they are, what they’d do and who’s behind them.', [('Meet the candidates', '/mayor/#who'), ('Compare them', '/mayor/#compare')], 'debate.webp'),
   'weigh': [('Follow the campaign money', '/mayor/#flow', 'Who gave to whom, and who deals with City Hall'), ('Find where to vote', '/ballot/#where', 'The nearest early voting site, and the board’s lookup for your own polling place'), ('See your alderperson’s record', '/wards/', 'Votes, zoning changes and street money in your ward')],
   'sources': [src('Chicago Board of Elections: 2027 election calendar', 'https://cboeprod.blob.core.usgovcloudapi.net/prod/2026-08/2027%20Election%20Calendar-REV%2001-ADOPTED%2007-28-2026%20typo%20corrected.pdf'), src('Chicago Board of Elections: candidates and questions in ballot order, Dec. 22, 2026', 'https://cboeprod.blob.core.usgovcloudapi.net/prod/2026-12/Candidate%20List_20261222-1.pdf'), src('Chicago Board of Elections', 'https://chicagoelections.gov/')],
   'note': 'Dates, hours and ballot questions come from the Chicago Board of Elections. Challenges to some candidates were still being decided when this was checked, so names can come off the ballot. Questions are shortened here; the full wording is in the Board’s list. After the regular deadline you can still register and vote in person during grace-period registration.'},
  {'slug': 'state-housing-bill', 'vote': '2027-01-13', 'what': 'Session ends', 'mon': 'JAN', 'd': '13', 'checked': 'Dec. 25, 2026',
   'lead': 5, 'big': 'Springfield has {n} left on the state housing bill.', 'last': 'The state housing bill runs out of time today.', 'cta': 'See what’s in it',
   'name': 'The state housing bill', 'card': 'Small apartment buildings and coach houses statewide. It dies if it doesn’t pass',
   'h1': 'The governor’s plan would allow small apartment buildings and coach houses across Illinois. It hasn’t had a floor vote, and it has to start over if it doesn’t pass before the new legislature is sworn in on Jan. 13.',
   'who': 'The Illinois House and Senate, then the governor. A bill that hasn’t passed both chambers when the term ends has to be filed again.',
   'tiles': [('0', 'floor votes so far'), ('4 to 8', 'homes allowed on a residential lot, depending on its size'), ('Jan. 13', 'the new General Assembly is sworn in')],
   'sides': [('What it would do', ['Allow up to 4 to 8 homes on lots now limited to one house, by lot size', 'Allow coach houses wherever houses are allowed', 'Allow small apartment buildings with one staircase', 'End parking minimums for small homes']),
             ('The argument', ['For: Illinois is short of homes, and most towns’ rules allow only single-family houses on most lots', 'Against: many mayors and suburbs say zoning should stay a local decision'])],
   'dates': [('2026-02-18', 'Feb. 18', 'The governor proposes the BUILD plan'), ('2026-06-01', 'June 1', 'The spring session ends without a vote'), ('2026-12-03', 'Dec. 3', 'The fall session ends without a vote'), ('2027-01-13', 'Jan. 13', 'The term ends. Lawmakers could still take it up in a short January session')],
   'weigh': [('See what it would add in Chicago', '/housing/', 'Switch on the BUILD Act in the housing simulator'), ('Follow the bill', '/progress/springfield/', 'Every Chicago bill in Springfield, updated daily'), ('Find your state lawmakers', 'https://www.ilga.gov/', 'The Illinois General Assembly’s site')],
   'sources': [src('Illinois General Assembly, House Bill 5626', 'https://www.ilga.gov/ftp/legislation/104/BillStatus/HTML/10400HB5626.html'), src('Evanston RoundTable, June 1, 2026', 'https://evanstonroundtable.com/2026/06/01/state-legislators-reel-in-parking-minimum-ban-adjourn-without-passing-build-plan/'), src('Daily Herald, May 28, 2026', 'https://www.dailyherald.com/20260528/illinois-state-politics/will-lawmakers-pass-bill-that-could-lead-to-more-multifamily-housing/')],
   'note': 'No January session date for this bill had been announced when this was checked.'},
  {'slug': 'renter-rules', 'vote': None, 'what': 'Council vote', 'mon': 'DATE', 'd': 'TBD', 'checked': 'Dec. 25, 2026',
   'name': 'New rules for renting', 'card': 'Two plans, both waiting for a Council vote',
   'h1': 'Two plans would rewrite Chicago’s rental rules for the first time in 40 years. Both cleared committee in September, and neither has a vote date.',
   'who': 'The City Council. Either plan needs 26 of 50 votes.',
   'tiles': [('54%', 'of Chicago households rent'), ('12–9', 'the committee vote on the Mayor’s plan'), ('12–6', 'the committee vote on the other plan')],
   'sides': [('The Mayor’s plan (PRO)', ['Deposits: no more than one month’s rent', 'Application fees: $20 at most. No move-in fees', 'Landlords register every year and pay $20 to $60 a unit. Owners who live in a building of six units or fewer don’t pay', 'Legal help in eviction court for lower-income tenants, if the city funds it', 'Would start Jan. 1, 2027']),
             ('The other plan (FAIR)', ['Deposits: no more than a month and a half’s rent', 'Application fees: $50. Move-in fees allowed if they match the cost of a move-in', 'Landlords register every two years; no fee is listed', 'The Buildings Department runs it and has to propose ways to speed up new housing', 'Most of it would start July 1, 2027'])],
   'cols': ('The Mayor’s plan (PRO)', 'The other plan (FAIR)'),
   'rows': [('Security deposits', 'One month’s rent at most', 'A month and a half at most'), ('Application fees', '$20 at most', '$50'), ('Move-in fees', 'None', 'Allowed if they match the cost of a move-in'),
            ('Landlords register', 'Every year, for $20 to $60 a unit. Owners who live in a building of six units or fewer don’t pay', 'Every two years. No fee is listed'),
            ('Also', 'Legal help in eviction court for lower-income tenants, if the city funds it', 'The Buildings Department runs it and has to propose ways to speed up new housing'), ('Would start', 'Jan. 1, 2027', 'Mostly July 1, 2027')],
   'dates': [('2026-06-29', 'June 29', 'The Mayor introduces his plan'), ('2026-09-16', 'Sept. 16', 'His plan passes the Housing Committee, 12–9'), ('2026-09-17', 'Sept. 17', 'The other plan passes the Zoning Committee, 12–6'), ('2026-09-23', 'Sept. 23', 'The Council puts both off')],
   'weigh': [('Email your alderperson', '/wards/', 'Find your ward and how to reach its office'), ('What rents are doing', '/progress/rents/', 'Asking rents, by month and by ZIP code'), ('Help for renters', '/grants/?for=rent', 'Programs open to tenants now')],
   'sources': [src('City of Chicago: Protecting Renters Ordinance', 'https://www.chicago.gov/city/en/depts/mayor/press_room/press_releases/2026/may/protecting-renters-ordinance.html'), src('Axios Chicago, Sept. 23, 2026', 'https://www.axios.com/local/chicago/2026/09/23/chicago-rental-rules-pro-fair-ordinance-landlords-tenants'), src('HousingWire, Sept. 2026', 'https://www.housingwire.com/articles/chicago-pro-fair-rental-ordinances/'), src('CBS Chicago, June 29, 2026', 'https://www.cbsnews.com/chicago/news/chicago-mayor-brandon-johnson-introduces-protect-renters-ordinance/'), src('A side-by-side reading of both texts (SO2026-0026554 and SO2026-0027202)', 'https://keepchicagolandmoving.com/chicago-renter-protections-pro-vs-fair-2026/')],
   'note': 'Neither version the Council has now requires a “just cause” to end a lease; the Mayor’s first draft did. Either plan can still change.'},
  {'slug': 'divvy-contract', 'meet': 'Traffic Committee', 'vote': None, 'what': 'Council vote', 'mon': 'DATE', 'd': 'TBD', 'checked': 'Dec. 25, 2026',
   'name': 'Who runs Divvy', 'card': 'A five-year deal with Lyft, back in committee',
   'h1': 'A deal would keep Lyft running Divvy until January 2033 and add thousands of bikes and scooters. The Council sent it back to committee on Dec. 16.',
   'who': 'The Council’s traffic and transportation committees meet on it together, then the full City Council votes.',
   'tiles': [('31–17', 'the Council’s vote against deciding right away'), ('4,000', 'more bikes, scooters and docks'), ('2028', 'when the current contract runs out')],
   'sides': [('For the deal', ['More bikes and scooters across the city, with no unlock fee and half-price minutes on single rides in parts of the South and West sides', 'Scooters caught on a sidewalk would slow to 4 mph, in a pilot', 'Supporters say finding a new operator could interrupt service', 'The city expects more than 100 union jobs']),
             ('Against it', ['Lime, which rents scooters here too, says it would shut out competitors', 'Some alderpeople ask why the city should decide now, with the contract good until 2028'])],
   'dates': [('2026-12-03', 'Dec. 3', 'The traffic committee passes it, 9–4'), ('2026-12-16', 'Dec. 16', 'The Council sends it back for more hearings')],
   'weigh': [('Watch for the hearing', '/wards/', 'Every Council meeting, with comment deadlines'), ('Email your alderperson', '/wards/', 'Find your ward and how to reach its office'), ('How safe are the streets?', '/progress/streets/', 'Crashes, deaths and where they happen')],
   'sources': [src('Streetsblog Chicago, Dec. 16, 2026', 'https://chi.streetsblog.org/2026/12/16/the-divvy-lyft-contract-extension-caught-another-flat-as-city-council-voted-to-send-it-back-to-a-joint-committee'), src('CBS Chicago, Dec. 16, 2026', 'https://www.cbsnews.com/chicago/news/chicago-city-council-vote-extending-contract-lyft-divvy/'), src('Daily Herald, Dec. 16, 2026', 'https://www.dailyherald.com/2026/12/16/chicago-divvy-contract/'), src('Chicago Transportation Breakdown, Dec. 2026', 'https://chicagotransportationbreakdown.substack.com/p/ohare-braces-for-record-holiday-rush')],
   'note': ''},
  {'slug': 'edgewater-lakefront', 'meet': 'Zoning Committee', 'vote': None, 'what': 'Zoning vote', 'mon': 'DATE', 'd': 'TBD', 'checked': 'Dec. 25, 2026',
   'name': 'Apartments on the Edgewater lakefront', 'card': 'About 600 apartments by the lake',
   'h1': 'A synagogue and a developer want to build about 600 apartments on the lakefront in Edgewater. The Plan Commission said yes on Dec. 17. The Zoning Committee and the City Council still have to vote.',
   'who': 'The Zoning Committee, then the full City Council.',
   'tiles': [('603', 'apartments in the plan'), ('25', 'stories in the tallest building'), ('2 more', 'votes before it can be built')],
   'sides': [('The case for it', ['New homes in a neighborhood by the lake and the Red Line, some of them affordable', 'Emanuel Congregation says it can’t afford to replace its aging building without the sale', 'The area’s alderperson supports it']),
             ('The case against it', ['Friends of the Parks opposes it and says the lakefront should be protected', 'Some neighbors say it breaks the 1973 lakefront ordinance. The Plan Commission found it doesn’t'])],
   'dates': [('2026-01-21', 'January', 'The zoning request is filed'), ('2026-12-10', 'Dec. 10', 'Last community meeting'), ('2026-12-17', 'Dec. 17', 'The Plan Commission approves it'), ('2027-01-19', 'Jan. 19', 'The Zoning Committee’s next meeting. This project wasn’t confirmed for it when we checked')],
   'weigh': [('See the ward’s record', '/wards/#48', 'Zoning changes, permits and votes in the 48th Ward'), ('How often a yes turns into homes', '/stories/approved/', 'We checked every approval since 2021'), ('Watch for the hearing', '/wards/', 'Every Council meeting, with comment deadlines')],
   'sources': [src('The Real Deal, Dec. 19, 2026', 'https://therealdeal.com/chicago/2026/12/19/emanuel-congregation-lakefront-project-gets-city-nod/'), src('Chicago Sun-Times, Dec. 11, 2026', 'https://chicago.suntimes.com/real-estate/2026/12/11/battle-over-emanuel-congregations-new-lakefront-synagogue-continues-ahead-of-first-city-vote'), src('Block Club Chicago, Dec. 11, 2026', 'https://blockclubchicago.org/2026/12/11/edgewater-synagogue-lakefront-development-moves-forward-as-neighborhood-debate-continues/'), src('Chicago Tribune via Yahoo, Dec. 17, 2026', 'https://www.yahoo.com/news/articles/controversial-lakefront-development-edgewater-proposal-110000678.html')],
   'note': 'Outlets give between 575 and 603 apartments; 603 is the number in the plan sent to the Plan Commission.'},
]
def dopen(D): return not D.get('done') and (D['vote'] is None or D['vote'] >= TODAY or D.get('stay', False))   # stay: the date is one step, not the end
def dgo(D):   # the right-hand label: days to go, "Approved Dec. 10", or no date
    if D.get('done'): return f'<span class="go">{D["done"]}</span>'
    if D['vote'] and D['vote'] < TODAY and D.get('stay'): return '<span class="go">Waiting</span>'
    return f'<span class="go" data-until="{D["vote"]}"></span>' if D['vote'] else '<span class="go">No date set</span>'
def dcard(D): return (f'<a class="card dec" href="/progress/decisions/{D["slug"]}/"><span class="dt"><span>{D["mon"]}</span><b>{D["d"]}</b></span><span class="tx"><b>{D["name"]}</b><span>{D["card"]}</span></span>{dgo(D)}</a>')
def dpast(D, iso): return iso < TODAY or bool(D.get('done') and iso <= D['vote'])   # a finished vote is past from the day it happens
def tline(D, past=3, ahead=None):
    """The vote's dates as a line: the last few done, today, and what's next."""
    ahead = ahead or D.get('ahead', 4); N = [x for x in D['dates'] if not dpast(D, x[0])][:ahead]; k = min(past, 6 - len(N)); P = [x for x in D['dates'] if dpast(D, x[0])][-k:] if k > 0 else []
    if D.get('done'): P = D['dates'][-(past + ahead):] if not N else P + N; N = [] if not [x for x in D['dates'] if not dpast(D, x[0])] else N; P = [x for x in P if x not in N]
    li = lambda x, c, tag='': f'<li class="{c}"><b>{x[1]}</b><span>{x[2]}</span>{tag}</li>'
    return '<ol class="tl">' + ''.join(li(x, 'past') for x in P) + ''.join(li(x, 'next' if i == 0 else 'later', '<em>Next</em>' if i == 0 else '') for i, x in enumerate(N)) + '</ol>'
def dwide(D):
    return (f'<section class="card pad dw"><a class="dwh" href="/progress/decisions/{D["slug"]}/"><span class="dt"><span>{D["mon"]}</span><b>{D["d"]}</b></span><span class="tx"><b>{D["name"]} ›</b><span>{D["card"]}.</span></span>{dgo(D)}</a></section>')
DART = {'transit-budget-2027': 'progress/transit', 'bears-stadium': 'stadium', 'city-election-2027': 'mayor', 'state-housing-bill': 'progress/springfield', 'renter-rules': 'progress/rents', 'divvy-contract': 'progress/streets', 'edgewater-lakefront': 'progress/zoning'}   # each decision's picture (the rest show the Council chamber)
def versus(D):   # two plans, the same questions asked of both
    a, b = D['cols']; k = D.get('top') or len(D['rows']); tr = lambda L: ''.join(f'<tr><th scope="row">{t}</th><td>{x}</td><td>{y}</td></tr>' for t, x, y in L); hd = f'<thead><tr><td></td><th scope="col">{a}</th><th scope="col">{b}</th></tr></thead>'
    rest = more(f'See the other {len(D["rows"]) - k}', f'<table class="pvp">{hd}<tbody>{tr(D["rows"][k:])}</tbody></table>') if D['rows'][k:] else ''
    return (f'<section class="card pad"><h2>{D.get("vhead", "The two plans, side by side")}</h2><table class="pvp">{hd}<tbody>{tr(D["rows"][:k])}</tbody></table>{rest}</section>')
def decision(D):
    li = lambda past: ''.join(f'<li data-date="{iso}"><span class="when">{d}</span><span class="what">{t}</span><span class="st"></span></li>' for iso, d, t in D['dates'] if dpast(D, iso) == past)
    sides = ''.join(f'<section class="card pad"><h2>{t}</h2><ul class="dot">' + ''.join(f'<li>{x}</li>' for x in L) + '</ul></section>' for t, L in D['sides'])
    weigh = ''.join(f'<a class="card wy" href="{u}"' + (' target="_blank" rel="noopener"' if u.startswith('http') else '') + f'><b>{t} ›</b><span>{x}</span></a>' for t, u, x in D['weigh'])
    body = (f'<div class="top sc-pghead"><div><p class="sc-trail"><a href="/">Home</a> › <a href="/progress/">Progress</a> › <a href="/progress/decisions/">Decisions</a></p><h1>{D["name"]}</h1>'
            f'<p class="sc-lede">{D["h1"]}</p><p class="sc-updated">{D["what"]}: {D["done"] if D.get("done") else ('<span data-until="' + D["vote"] + '"></span>') if D["vote"] else "no date set"} · checked {D["checked"]}</p></div>{pic(DART.get(D["slug"], "progress/decisions"))}</div>'
            + tiles(D['tiles'], cols=len(D['tiles'])).replace('class="strip', 'class="dts strip', 1)
            + (story.nxt(*D['promo']) if D.get('promo') else '')
            + (versus(D) if D.get('rows') else f'<div class="strip c{len(D['sides'])}">{sides}</div>')
            + card('Where it stands', '', tline(D) + (more('Every date so far', f'<ol class="dl">{li(True)}</ol>') if len([1 for x in D['dates'] if dpast(D, x[0])]) > 3 else ''))
            + f'<section class="blk"><h2>{"Where to go next" if D.get("done") else "How to weigh in"}</h2><div class="strip c3">{weigh}</div></section>'
            + f'<details class="how"><summary>Who decides, and sources</summary><p class="fine note">{D["who"]} {D["note"]}</p><p class="fine src"><b>Sources:</b> {" · ".join(D["sources"])}</p></details>')
    return page('decisions/' + D['slug'], D['name'], D['h1'], body)
MEETS = {'City Council': ('The full City Council', 'Final votes'), 'Committee on Zoning, Landmarks and Building Standards': ('Zoning Committee', 'Zoning changes and landmarks'), 'Committee on Housing and Real Estate': ('Housing Committee', 'City land sales and housing rules'),
         'Committee on Finance': ('Finance Committee', 'Borrowing, tax breaks and settlements'), 'Committee on Budget and Government Operations': ('Budget Committee', 'City spending'), 'Committee on Pedestrian and Traffic Safety': ('Traffic Committee', 'Street safety, bikes and scooters'), 'Committee on Transportation and Public Way': ('Transportation Committee', 'Streets, sidewalks and transit')}
def meetings():
    """Council and committee meetings still ahead, in Chicago time: (iso date, 'Dec. 28', 'noon', name, about, comment deadline, link)."""
    import datetime as dt, zoneinfo
    out = []; ct = zoneinfo.ZoneInfo('America/Chicago')
    for m in json.load(open(os.path.join(ROOT, 'wards', 'data', 'meetings.json')))['meetings']:
        t = dt.datetime.fromisoformat(m['d']).astimezone(ct); iso = t.date().isoformat()
        if iso < TODAY or m['b'] not in MEETS or 'ancel' in (m.get('st') or ''): continue
        h = 'noon' if (t.hour, t.minute) == (12, 0) else f'{(t.hour - 1) % 12 + 1}' + (f':{t.minute:02d}' if t.minute else '') + (' a.m.' if t.hour < 12 else ' p.m.')
        out.append((t.isoformat(), iso, day(iso), h, *MEETS[m['b']], f'https://chicityclerkelms.chicago.gov/Meeting/?meetingId={m["id"]}'))
    return [x[1:] for x in sorted(out)]
def dmini(D, M=()):
    m = next((x for x in M if x[3] == D.get('meet')), None); D = {**D, 'card': D['card'] + (f'.<span class="nm_"><b>{m[3]}</b> meets {m[1]}, {m[2]}</span>' if m else '')}
    if D.get('also'): t, u = D['also']; return dmini({k: v for k, v in D.items() if k != 'also'}, M).replace('<a class="card dm"', '<div class="card dm2"><a class="dm"') + f'<a class="dmx" href="{u}">{t} ›</a></div>'
    return (f'<a class="card dm{"" if D["vote"] else " nd"}" href="/progress/decisions/{D["slug"]}/">' + (f'<span class="dt"><span>{D["mon"]}</span><b>{D["d"]}</b></span>' if D["vote"] else '') + f'<span class="tx"><b>{D["name"]}</b><span>{D["card"]}{"" if "nm_" in D["card"] else "."}</span></span>{dgo(D) if D["vote"] else ""}</a>')
def decisions_index():
    key = lambda D: D['vote'] or '9999'
    opn = sorted([D for D in DECISIONS if dopen(D)], key=key); dated = [D for D in opn if D['vote']]; wait = [D for D in opn if not D['vote']]; shut = sorted([D for D in DECISIONS if not dopen(D)], key=key, reverse=True)
    grid = lambda L: f'<div class="strip c{3 if len(L) % 3 == 0 or len(L) == 1 else 2}">' + ''.join(dmini(D, M) for D in L) + '</div>'
    M = meetings(); rows = ''.join(f'<li data-date="{iso}"><b>{d}</b><span>{h}</span><a href="{u}" target="_blank" rel="noopener">{n}</a><span>{a}</span></li>' for iso, d, h, n, a, u in M[:14])
    cards = (dwide(dated[0]) if dated else '') + (f'<section class="blk"><h2>After that</h2>{grid(dated[1:])}</section>' if dated[1:] else '') + (f'<section class="blk"><h2>Waiting for a vote date</h2>{grid(wait)}' + ('<p class="fine">Agendas come out a few days before a meeting, so an item may not be on the next one.</p>' if any(D.get('meet') for D in wait) else '') + '</section>' if wait else '')
    cards += (card('Coming up at City Hall', 'Anyone can watch, speak or send a comment.', more(f'Every housing, street and budget meeting ({min(14, len(M))})', f'<ul class="mtg">{rows}</ul>') + f'<p class="fine mtl"><a href="/wards/">Find your alderperson ›</a> <a href="/api/calendar.ics">Add every meeting to your calendar ›</a></p>') if rows else '')
    cards += (f'<section class="blk"><h2>Decided</h2>{grid(shut)}</section>' if shut else '')
    n = {1: 'One vote', 2: 'Two votes', 3: 'Three votes', 4: 'Four votes', 5: 'Five votes', 6: 'Six votes', 7: 'Seven votes', 8: 'Eight votes'}.get(len(opn), f'{len(opn)} votes')
    h1 = f'{n} that will change Chicago, and how to have a say before each one.'
    body = (f'<div class="top sc-pghead"><div><p class="sc-trail"><a href="/">Home</a> › <a href="/progress/">Progress</a> › Decisions</p><h1>What’s about to be decided?</h1><p class="sc-lede">{h1}</p></div>{art("decisions")}</div>'
            f'{cards}<p class="fine note"><a href="/progress/springfield/">Bills in Springfield ›</a></p>')
    return page('decisions', 'Decisions coming up', h1, body)
def home_dates():
    """The home page's copy of these dates (index.html, between <!--dates--> markers). shape/lead.js picks what to feature from the visitor's date: first=True beats every other vote while it is inside its own lead time."""
    q = lambda D: {k: v for k, v in dict(d=D['vote'], n=D['name'], c=D['card'], u=D.get('go') or f'/progress/decisions/{D["slug"]}/', p=f'/progress/decisions/{D["slug"]}/', lead=D.get('lead'), big=D.get('big'), last=D.get('last'), cta=D.get('cta'), first=D.get('first'), say=D.get('say')).items() if v}
    L = sorted([q(D) for D in DECISIONS if not D.get('done') and D['vote']], key=lambda x: x['d'])      # past dates stay in: lead.js skips them, and the daily job must not leave index.html changed
    p = os.path.join(ROOT, 'index.html'); h = open(p, encoding='utf-8').read(); a, b = '<!--dates-->', '<!--/dates-->'
    if a in h:
        t = h[:h.index(a) + len(a)] + '<script>window.SC_DATES=' + json.dumps(L, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/') + ';</script>' + h[h.index(b):]
        if t != h: open(p, 'w', encoding='utf-8').write(t)
    with open(os.path.join(ROOT, 'progress', 'data', 'dates.json'), 'w', encoding='utf-8') as fh: json.dump(L, fh, ensure_ascii=False, separators=(',', ':'))   # the budget tool's "what's next" card reads this

# ---------------------------------------------------------------- overview
def overview():
    built = sum(p[2] for p in PROJ); tot = sum(p[1] for p in PROJ)
    zf = [r for r in follow_rows() if r['s12'][0] is not None]; zl, z0 = zf[-1]['s12'][0], min(r['s12'][0] for r in zf)
    aT, aS, aU = LIVE['affordable']; rV, rM, rY, rS = LIVE['rents']; tP, tY = LIVE.get('transit', (2.6, 2026)); sD, sT, sP, sS, sY = LIVE['streets']; sc = spr_card()
    air = CIP[0][1] + CIP[1][1] + CIP[3][1]; ctot = sum(v for _, v in CIP)
    Q = [('homes', 'Not yet' if behind else 'On pace this year', f'{f(ytd["homes"])} permitted this year. It takes {f(goal_["close"])} a year.', spark([Y[y]['homes'] if y < 2026 else ytd['homes'] for y in YEARS], partial=True, rng=('2016', '2026 so far'))),
         ('zoning', 'More often than before' if zl > z0 + 5 else 'Not often', f'{zl}% of {zf[-1]["y"]}’s votes had a building permit within a year.', spark([r['s12'][0] for r in zf], rng=(f'Passed {zf[0]["y"]}', str(zf[-1]['y'])))),
         ('affordable', 'Mostly in a few places' if LIVE['aff5'] >= 35 else 'Spread across the city', f'Five of the 50 wards hold {LIVE["aff5"]}% of the {f(aT)} homes on the city’s list.', minisplit([(LIVE['aff5'], NAVY), (100 - LIVE['aff5'], LIGHT)], 'Five wards · the other 45')),
         ('rents', f'${f(rV)} a month', f'The typical asking rent, {rM}' + (f', {"up" if rY >= 0 else "down"} {abs(rY)}% in a year.' if rY is not None else '.'), spark(rS, rng=('2019', str(2018 + len(rS))))),
         ('transit', 'Slowly' if tP >= 0 else 'Not this year', f'CTA is at 70% of 2019, and {"up" if tP >= 0 else "down"} {abs(tP):.1f}% so far this year.', spark([626, 605, 586, 571, 550, 231, 226, 285, 331, 367, 381], rng=('2015', '2025'))),
         ('streets', 'Not this year' if sD > sP else 'So far, yes', f'{f(sD)} people had died in traffic by {sT}, {"up from" if sD > sP else "down from" if sD < sP else "the same as"} {f(sP)} by then last year.', spark(sS, partial=True, rng=('2019', f'{sY} so far'))),
         ('capital', 'Airports, water and sewers first', f'They get {round(100 * air / ctot)}% of the ${ctot / 1000:.1f} billion five-year plan.', minisplit([(air, NAVY), (ctot - air, LIGHT)], 'Airports, water, sewers · everything else')),
         ('projects', 'Some, slowly', f'{f(built)} of {f(tot)} planned homes are finished.', minisplit([(max(built, tot * .015), NAVY), (tot - built, LIGHT)], 'Built · planned')),
         ('springfield', f'{sc[3].split(" ")[0]} new laws', f'{sc[0]} bills touched housing, transit or city money this session.', sc[2])]
    home_doing({k: (n, d) for k, n, d, _ in Q})
    head = (f'<div class="top sc-pghead"><div><p class="sc-trail"><a href="/">Home</a> › Progress</p><h1>How is Chicago doing?</h1><p class="sc-lede">Nine questions, answered from public records every morning. Open one for the story behind it.</p>'
            f'<p class="sc-updated">Updated {UPDATED}</p></div><img class="sc-pgart" src="/shape/art/progress.webp" width="800" height="380" alt="" decoding="async"></div>')
    C = {k: f'<a class="card q" href="/progress/{k}/"><img src="/shape/art/progress/{k}.webp" width="800" height="380" alt="" loading="lazy"><span class="t">{QA[k]}</span><span class="n">{n}</span><span class="d">{d}</span>{g}</a>' for k, n, d, g in Q}
    cards = ''.join(f'<section class="qg"><h2>{h}</h2><div class="qs">{"".join(C[k] for k in ks)}</div></section>' for h, ks in (('Homes', ('homes', 'zoning', 'affordable', 'rents', 'projects')), ('Getting around', ('transit', 'streets')), ('City Hall and Springfield', ('capital', 'springfield'))))
    up = sorted([D for D in DECISIONS if dopen(D)], key=lambda D: D['vote'] or '9999')
    decs = ('<section class="blk"><h2>Decisions coming up <a class="more" href="/progress/decisions/">All ›</a></h2><div class="strip c2">' + ''.join(map(dcard, up[:2])) + '</div></section>') if up else ''
    return page('', 'Progress', 'How Chicago is doing on homes, rents, transit and streets, answered from public records every morning.', head + decs + week() + cards)

def home_doing(A):
    """Six of these answers on the home page. The daily job can't commit index.html, so the page reads progress/data/home.json for today's numbers; the copy inside index.html is refreshed when this runs by hand."""
    ks = ('homes', 'rents', 'projects', 'transit', 'streets', 'zoning')
    with open(os.path.join(ROOT, 'progress', 'data', 'home.json'), 'w', encoding='utf-8') as fh: json.dump({k: A[k] for k in ks}, fh, ensure_ascii=False, separators=(',', ':'))
    if os.environ.get('GITHUB_ACTIONS'): return
    p = os.path.join(ROOT, 'index.html'); h = open(p, encoding='utf-8').read(); a, b = '<!--doing-->', '<!--/doing-->'
    t = '<div class="mst six" id="doing">' + ''.join(f'<a href="/progress/{k}/" data-k="{k}"><img src="/shape/art/progress/{k}.webp" alt="" loading="lazy"><b>{QA[k]}</b><span class="an">{A[k][0]}</span><span>{A[k][1]}</span></a>' for k in ks) + '</div>'
    t = h[:h.index(a) + len(a)] + t + h[h.index(b):]
    if t != h: open(p, 'w', encoding='utf-8').write(t)

def week():
    # what changed in the last seven days, so a return visit shows movement first
    import datetime as dt
    end = dt.date.fromisoformat(T['through']); start = (end - dt.timedelta(days=6)).isoformat()
    today = dt.date.fromisoformat(TODAY); wk = (today - dt.timedelta(days=6)).isoformat()
    pr = [p for p in T.get('projects', []) if start <= p.get('date', '') <= T['through'] and not p.get('partial')]
    homes = sum(p.get('homes') or 0 for p in pr)
    zn = [z for z in T.get('zoning', {}).get('recent', []) if (z.get('final') or '') >= wk]
    try: bl = [b for b in json.load(open(os.path.join(ROOT, 'tracker', 'bills.json')))['bills'] if b.get('last') and b['last'][0] >= wk]
    except Exception: bl = []
    try: nw = [i for i in json.load(open(os.path.join(ROOT, 'news', 'data', 'news.json')))['items'] if i['d'][:10] >= wk]
    except Exception: nw = []
    bits = []
    if pr: bits.append(f'<a href="/progress/homes/"><b>{f(homes)}</b><span>homes permitted in {len(pr)} new {"building" if len(pr) == 1 else "buildings"} of 5+ homes</span></a>')
    if zn: bits.append(f'<a href="/progress/zoning/"><b>{len(zn)}</b><span>zoning {"change" if len(zn) == 1 else "changes"} passed</span></a>')
    if bl: bits.append(f'<a href="/progress/springfield/"><b>{len(bl)}</b><span>Chicago {"bill" if len(bl) == 1 else "bills"} moved in Springfield</span></a>')
    if nw: bits.append(f'<a href="/news/"><b>{len(nw)}</b><span>new {"story" if len(nw) == 1 else "stories"} in the news</span></a>')
    if len(bits) < 2: return ''
    return f'<section class="wk" aria-label="This week"><span class="wkh">New this week</span>{"".join(f"<span>{b}</span>" for b in bits)}</section>'

# ---------------------------------------------------------------- styles
CSS = '''/* Progress pages (written by tools/progress/build.py) */
*{box-sizing:border-box}
html{background:var(--sc-page)}
body.pg{margin:0;background:var(--sc-page);font-family:var(--sc-font);color:var(--sc-ink);font-variant-numeric:tabular-nums;-webkit-font-smoothing:antialiased}
.pg .sc-head{position:sticky;top:0}
.pg main{max-width:var(--sc-w-wide);margin:0 auto;padding:22px 20px 56px;display:flex;flex-direction:column;gap:22px}
.pg main a{color:var(--sc-navy)}
.pg .card{background:#fff;border:1px solid var(--sc-line);border-radius:18px;box-shadow:0 1px 2px rgba(20,30,50,.04)}
.pg a.card{text-decoration:none;color:var(--sc-ink);transition:transform .15s,border-color .15s,box-shadow .15s}
@media (hover:hover){ .pg a.card:hover{transform:translateY(-2px);border-color:var(--sc-navy);box-shadow:0 6px 18px rgba(43,93,160,.14)} }
.pg .pad{padding:22px 24px;display:flex;flex-direction:column;gap:14px;min-width:0}
.pg h1{margin:0;font-size:32px;line-height:1.2;letter-spacing:-.02em;font-weight:600;max-width:900px}
.pg h2{margin:0;font-size:18px;font-weight:600;letter-spacing:-.01em}
.pg h3{margin:0 0 10px;font-size:14.5px;font-weight:600}.pg h3 span{font-weight:400;color:var(--sc-mute)}
.pg .hd{display:flex;flex-direction:column;gap:4px}
/* preview: scoreboard, law chart, funnel */
.pg table.rc{width:100%;border-collapse:collapse;font-size:14.5px}.pg table.rc th,.pg table.rc td{padding:12px 10px;border-top:1px solid var(--sc-line);text-align:left;vertical-align:middle}
.pg table.rc thead th{border-top:0;font-size:12.5px;color:var(--sc-mute);font-weight:600}.pg table.rc tbody th{font-weight:600}.pg table.rc tbody th a{color:var(--sc-ink);text-decoration:none}.pg table.rc tbody th a:hover{color:var(--sc-navy);text-decoration:underline}
.pg table.rc td.n{text-align:right;white-space:nowrap;font-weight:600}.pg table.rc small{display:block;font-weight:400;color:var(--sc-mute);font-size:12px}.pg table.rc td.sp{width:150px}.pg table.rc .spark{margin:0}
@media (max-width:760px){ .pg table.rc thead{display:none}.pg table.rc tr{display:grid;grid-template-columns:1fr 1fr;gap:4px 12px;padding:12px 0;border-top:1px solid var(--sc-line)}.pg table.rc th,.pg table.rc td{border:0;padding:0}.pg table.rc tbody th{grid-column:1/-1}.pg table.rc td.n{text-align:left}.pg table.rc td.sp{grid-column:1/-1;width:auto} }
.pg .big{margin:0;font-size:22px;line-height:1.35;font-weight:600;letter-spacing:-.01em;max-width:860px}
.pg svg.lawsvg{width:100%;height:auto;display:block}.pg .lawwrap{overflow-x:auto}@media (max-width:640px){ .pg svg.lawsvg{min-width:620px} }
.pg ol.laws{list-style:none;margin:6px 0 0;padding:0;display:grid;grid-template-columns:repeat(auto-fill,minmax(260px,1fr));gap:6px 18px;font-size:13.5px}
.pg ol.laws li{display:flex;gap:8px;align-items:baseline}.pg .lk{flex:none;width:18px;height:18px;border-radius:50%;background:#b3001e;color:#fff;font-size:11px;font-weight:700;display:inline-grid;place-items:center}.pg .ld{margin-left:auto;color:var(--sc-mute);white-space:nowrap}
.pg .funnel{display:flex;flex-direction:column;gap:10px}.pg .fn{display:grid;grid-template-columns:48px minmax(0,1fr) auto;gap:12px;align-items:center;font-size:13.5px}
.pg .fb{position:relative;height:22px;border-radius:6px;overflow:hidden}.pg .fb i{position:absolute;left:0;top:0;bottom:0}.pg .fy{font-weight:600}.pg .fv{color:var(--sc-ink2);white-space:nowrap}
@media (max-width:640px){ .pg .fn{grid-template-columns:40px minmax(0,1fr)}.pg .fv{grid-column:2} }
/* embed button on a card, the embed dialog, and the embed pages (/embed/<id>/) */
.pg .hd .embb{order:2;align-self:flex-start;margin-top:4px;border:1px solid var(--sc-line);background:#fff;color:var(--sc-navy);font:600 12.5px var(--sc-font);border-radius:999px;padding:4px 11px;cursor:pointer}
@media (pointer:coarse){ .pg .hd .embb{min-height:34px;padding:6px 14px} }
@media (min-width:700px){ .pg .hd{position:relative;padding-right:84px} .pg .hd .embb{position:absolute;right:0;top:-2px;margin:0} }
.pg .hd .embb:hover{border-color:var(--sc-navy)}
dialog.embd label{display:block;font-size:13px;font-weight:600;margin:12px 0 6px}
dialog.embd textarea,dialog.embd input{width:100%;font:13px/1.4 ui-monospace,Menlo,monospace;border:1px solid var(--sc-line);border-radius:10px;padding:10px;resize:vertical;color:var(--sc-ink)}
dialog.embd .row{display:flex;gap:8px;flex-wrap:wrap;margin-top:14px}
body.emb{background:#fff}body.emb main{padding:0;gap:0;max-width:none}body.emb .card{border:0;box-shadow:none;border-radius:0}
body.emb .embf{margin:0;padding:10px 24px 14px;border-top:1px solid var(--sc-line);font-size:12px;line-height:17px;color:var(--sc-mute)}body.emb .embf a{color:var(--sc-navy);font-weight:600;text-decoration:none}
.pg .cap{margin:0;font-size:13px;color:var(--sc-mute)}
.pg .sub{margin:0;font-size:14.5px;line-height:21px;color:var(--sc-ink2)}.pg .sub b,.pg .call b{color:var(--sc-ink)}
.pg .fine{margin:0;font-size:12.5px;line-height:18px;color:var(--sc-mute)}
.pg .lede{margin:0;font-size:15.5px;line-height:23px;color:var(--sc-ink2);max-width:860px}
.pg .call{margin:0;font-size:14.5px;line-height:21px;color:var(--sc-ink2);background:#edf5f9;border-radius:12px;padding:12px 14px}
.pg .note{max-width:980px}.pg .src{max-width:980px}
.pg .top.sc-pghead{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,360px);gap:28px;align-items:center}.pg .top.sc-pghead .sc-pgart{max-height:200px;width:auto;max-width:100%;justify-self:end}
@media (max-width:760px){.pg .top.sc-pghead{grid-template-columns:minmax(0,1fr);gap:4px}.pg .top.sc-pghead .sc-pgart{max-height:130px;justify-self:start}}
.pg .eyebrow{margin:0;font-size:14px;font-weight:600;color:var(--sc-mute)}.pg .eyebrow a{color:var(--sc-navy);text-decoration:underline;text-underline-offset:2px;text-decoration-color:rgba(43,93,160,.45)}.pg .eyebrow a:hover{text-decoration-color:currentColor}
.pg .top{display:flex;flex-direction:column;gap:8px}
.pg .chip{display:inline-flex;align-items:center;gap:5px;border:1.5px solid var(--sc-line);color:var(--sc-ink2);border-radius:999px;padding:3px 11px;font-size:13px;font-weight:700;white-space:nowrap;align-self:flex-start}
.pg .chip.bad{border-color:#b3001e;color:#b3001e}.pg .chip.good{border-color:#1f7a45;color:#1f7a45}.pg .chip.go{border-color:var(--sc-navy);color:var(--sc-navy)}
.pg .meter{height:11px;background:#e3edf3;border-radius:6px;overflow:hidden}.pg .meter i{display:block;height:100%;background:var(--sc-navy);border-radius:6px}
.pg .key{display:flex;gap:6px 16px;flex-wrap:wrap;font-size:12.5px;color:var(--sc-ink2)}.pg .key i{display:inline-block;width:11px;height:11px;border-radius:3px;margin-right:6px;vertical-align:-1px}.pg .key b{color:var(--sc-ink)}
/* section pills */
.pg .pills{display:flex;gap:5px;align-items:center;flex-wrap:wrap}
.pg .pills a{padding:7px 11px;border-radius:18px;font-size:13px;font-weight:600;white-space:nowrap;text-decoration:none;color:var(--sc-ink);background:#fff;border:1px solid #d5d9de}
.pg .pills a.back{border:0;background:none;color:var(--sc-navy);padding:8px 6px}
.pg .pills a[aria-current]{color:#fff;background:var(--sc-navy);border-color:var(--sc-navy)}
/* stat tiles */
.pg .strip{display:grid;gap:12px}.pg .strip.c2{grid-template-columns:1fr 1fr}.pg .strip.c3{grid-template-columns:repeat(3,minmax(0,1fr))}.pg .strip.c4{grid-template-columns:repeat(4,minmax(0,1fr))}
.pg .strip.lead3{grid-template-columns:1.2fr 1fr 1fr}
.pg .tile{padding:16px 18px;display:flex;flex-direction:column;gap:6px;min-width:0}
.pg .tile > b{font-size:28px;font-weight:700;letter-spacing:-.025em;line-height:1.1}
.pg .tile span{font-size:14px;line-height:20px;color:var(--sc-ink2)}.pg .tile b.in{color:var(--sc-ink)}
.pg .dm2{display:flex;flex-direction:column}.pg main .dm2 > a.dm{text-decoration:none;color:inherit}.pg .dm2:hover{border-color:var(--sc-navy)}.pg .dm2 > .dm{flex:1}.pg .dm2 .dmx{display:block;border-top:1px solid var(--sc-line);padding:12px 18px;font-weight:600;font-size:15px;color:var(--sc-navy);text-decoration:none}.pg .dm2 .dmx:hover{text-decoration:underline;text-underline-offset:3px}
@media (max-width:760px){.pg .strip.dts{grid-template-columns:repeat(3,minmax(0,1fr)) !important;gap:8px}.pg .strip.dts.c4{grid-template-columns:repeat(2,minmax(0,1fr)) !important}.pg .dts .tile{padding:12px 13px;gap:3px}.pg .dts .tile > b{font-size:21px !important}.pg .dts .tile span{font-size:13.5px;line-height:1.35}}
.pg .tile.row{flex-direction:row;align-items:center;gap:14px}.pg .tile.row > b{flex:none}
.pg .tile.go{justify-content:space-between}.pg .tile.go b.t{display:block;font-size:15.5px;color:var(--sc-ink)}.pg .tile.go em{font-style:normal;font-weight:600;color:var(--sc-navy);white-space:nowrap}
/* bar charts */
.pg .chart{min-width:0;width:100%;max-width:calc(var(--n) * 150px);margin-inline:auto}   /* a chart with few bars sits centered instead of stretching */
.pg .plot{position:relative;height:calc(var(--ch) + 22px);border-bottom:1px solid #c9ced6;display:grid;grid-template-columns:repeat(var(--n),minmax(0,1fr));gap:12px;align-items:end}
.pg .bc{display:flex;flex-direction:column;justify-content:flex-end;height:100%;min-width:0;position:relative}
.pg .bc i{display:block}.pg .bc i.cap{background:repeating-linear-gradient(135deg,#8a9099 0 3px,#fff 3px 6px);border:1px solid #c9ced6;border-bottom:0;border-radius:3px 3px 0 0}
.pg .bv{align-self:center;margin-bottom:3px;font-size:12px;font-weight:600;white-space:nowrap;background:#fff;padding:0 3px;border-radius:3px;position:relative;z-index:1}
.pg .ref{position:absolute;left:0;right:0;border-top:1.5px dashed}
.pg .reft{position:absolute;right:0;font-size:12px;font-weight:600;background:rgba(255,255,255,.92);padding:0 0 0 6px}
.pg .xl{display:grid;grid-template-columns:repeat(var(--n),minmax(0,1fr));gap:12px;margin-top:6px}.pg .xl span{text-align:center;font-size:12.5px;line-height:15px;color:var(--sc-mute)}
.pg .vs{display:none}
.pg .narrow{max-width:560px}
.pg .pair{display:grid;grid-template-columns:1fr 1fr;gap:28px}
/* horizontal bars */
.pg .hb{display:flex;flex-direction:column;gap:8px}.pg .hb > div{display:grid;gap:10px;align-items:center;font-size:13.5px}
.pg .hb > div > span{min-width:0;overflow-wrap:anywhere}
@media (max-width:420px){ .pg .hb > div{gap:8px;font-size:13px} }
.pg .hb .tr{height:9px;background:#e3edf3;border-radius:5px}.pg .tile > b:first-child{color:var(--sc-ink)}.pg .hb .tr i{display:block;height:100%;background:var(--sc-navy);border-radius:5px}.pg .hb b{text-align:right;white-space:nowrap}
.pg .split{display:flex;gap:2px;height:16px;border-radius:5px;overflow:hidden}
.pg .fin{display:flex;flex-direction:column;gap:9px}.pg .fin > div{display:grid;grid-template-columns:44px minmax(0,1fr) 150px;gap:10px;align-items:center}
.pg .fin .y{font-size:13.5px;font-weight:600}.pg .fin .st{display:flex;height:16px;border-radius:4px;overflow:hidden;gap:1px}.pg .fin .v{font-size:13px;color:var(--sc-ink2);white-space:nowrap}.pg .fin .v b{color:var(--sc-ink)}
.pg .dv{display:flex;flex-direction:column;gap:9px}.pg .dv > div{display:grid;grid-template-columns:96px minmax(0,1fr) 56px;gap:10px;align-items:center;font-size:13.5px}
.pg .dv .ax{position:relative;height:12px;background:linear-gradient(90deg,transparent calc(50% - .5px),#aab1bb calc(50% - .5px),#aab1bb calc(50% + .5px),transparent calc(50% + .5px))}
.pg .dv .ax i{position:absolute;top:1px;bottom:1px;border-radius:3px}.pg .dv .ax i.up{left:50%;background:var(--sc-navy)}.pg .dv .ax i.dn{right:50%;background:#c98a8a}.pg .dv b{text-align:right}
/* ward maps with lists */
.pg .mapr{display:flex;gap:36px;flex-wrap:wrap;align-items:flex-start}
.pg .mp{display:flex;flex-direction:column;gap:10px;flex:none;width:320px;max-width:100%}.pg .wmap{width:100%;height:auto;display:block}
.pg .lists{display:grid;grid-template-columns:1fr 1fr;gap:20px 28px;flex:1 1 380px;min-width:0;align-content:start}.pg .lists .call{grid-column:1/-1}
/* tables */
.pg .tw{overflow-x:auto}
.pg table{width:100%;border-collapse:collapse;font-size:14px}
.pg th{padding:8px 6px;font-size:12.5px;font-weight:600;color:var(--sc-mute);text-align:left;border-bottom:1px solid var(--sc-line);vertical-align:bottom}
.pg td{padding:10px 6px;border-bottom:1px solid #f1f2f4;vertical-align:top}.pg td.n,.pg th.n{text-align:right;white-space:nowrap}
.pg table.plain thead{display:none}.pg .tbd{color:var(--sc-mute);font-size:12.5px}
.pg table.proj td:last-child{color:var(--sc-mute);white-space:nowrap;font-size:13px}.pg table.proj td:last-child a{color:inherit}
/* ward map: hover and tap */
.pg .wmap path{stroke:#fff;stroke-width:.7;stroke-linejoin:round;cursor:pointer;outline:none}
.pg .wmap path.on,.pg .wmap path:focus-visible{stroke:#1a1d21;stroke-width:1.8}
.pg .winfo{margin:0;font-size:13px;line-height:18px;color:var(--sc-ink2);min-height:36px}.pg .winfo b{color:var(--sc-ink)}
.pg .hb > div.me span,.pg .hb > div.me b{font-weight:700}.pg .hb > div.me .tr i{background:var(--sc-navy)}
.pg .zipr{display:flex;flex-wrap:wrap;gap:10px 14px;align-items:center;margin:0 0 14px}.pg .zipr select{font:inherit;font-size:15px;min-height:40px;padding:0 12px;border-radius:12px;border:1px solid var(--sc-line2);background:#fff;color:var(--sc-ink)}
.pg .zipr label{font-weight:600;font-size:15px}
.pg .hb > div[data-w]{cursor:pointer;border-radius:6px;padding:2px 4px;margin:-2px -4px}.pg .hb > div.on{background:#eef3fb}
.pg details.all{border-top:1px solid var(--sc-line);padding-top:12px}.pg details.prow{border-bottom:1px solid #f1f2f4}.pg details.prow summary{display:grid;grid-template-columns:auto minmax(0,1fr) auto 150px;gap:0 12px;align-items:center;padding:12px 0;cursor:pointer;font-size:15px}.pg details.prow .due{font-size:13.5px;color:var(--sc-mute);text-align:right}.pg details.prow p{padding:0 0 14px 20px}
@media (max-width:640px){ .pg details.prow summary{grid-template-columns:auto minmax(0,1fr) auto}.pg details.prow .due{grid-column:2/-1;text-align:left} }
.pg .mega{scroll-margin-top:calc(var(--sc-head) + 16px)}
.pg .mgrid{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,430px),1fr));gap:18px}.pg .mega{overflow:hidden;display:flex;flex-direction:column}
@media(min-width:960px){.pg .mega:last-child:nth-child(odd){grid-column:1/-1;display:grid;grid-template-columns:1fr 1fr;column-gap:18px}.pg .mega:last-child:nth-child(odd) .mtx{align-self:center}}
.pg .mgrid.one{grid-template-columns:minmax(0,1fr);gap:12px}.pg .mgrid.one > .mega:not(.on){display:none}.pg .mgrid .mkey{margin:0;order:2}.pg .mnav{order:1;display:grid;grid-template-columns:1fr auto 1fr;gap:10px;align-items:center;font-size:15px;color:var(--sc-ink2)}.pg .mnav[hidden]{display:none}
.pg .mnav button{appearance:none;border:1px solid var(--sc-line);background:#fff;border-radius:999px;min-height:44px;padding:0 18px;font:600 15px/1.2 var(--sc-font);color:var(--sc-navy);cursor:pointer;justify-self:start;max-width:100%}.pg .mnav .mfw{justify-self:end}.pg .mnav button:hover{border-color:var(--sc-navy)}
.pg :is(.pml,.pn_) a[aria-current] b{color:var(--sc-navy)}.pg .pml a[aria-current]{background:#e6eff9;border-radius:12px;box-shadow:0 0 0 6px #e6eff9}.pg .pml li:has(a[aria-current]),.pg .pml li:has(a[aria-current]) + li{border-top-color:transparent}.pg .pmap .pn_ a[aria-current] circle{stroke:#1a1d21;stroke-width:1.1;r:3.9px}
@media(min-width:960px){.pg .mgrid.one > .mega.on,.pg .mgrid.one > .mega.on:last-of-type{display:grid;grid-template-columns:minmax(0,1.55fr) minmax(0,1fr);column-gap:0}.pg .mgrid.one .mtx{padding:22px 26px}.pg .mgrid.one .mtx h2{font-size:24px}}
@media(max-width:760px){.pg .mnav button{padding:0 13px;font-size:14.5px}}
.pg .mky{display:grid;gap:9px;font-size:13.5px}.pg .mky > b{font-weight:600;line-height:1.3}.pg .mky .key{font-size:13.5px !important}.pg .mside .mky .sc-ky{display:grid;grid-template-columns:minmax(0,1fr);gap:6px;padding-top:9px;border-top:1px solid var(--sc-line)}@media (max-width:760px){.pg .mside .mky .sc-ky{display:flex}}.pg .sc-ky.uk{margin-top:12px}
.pg .mkey{margin:0 0 14px}.pg .tog .sub{margin:4px 0 12px}.pg .mview{position:relative;aspect-ratio:var(--ar);background:#d9dfe4;overflow:hidden}.pg .mview > img,.pg .mview > canvas{position:absolute;inset:0;width:100%;height:100%;display:block}.pg .mview.live > img{visibility:hidden}
.pg .mbar{position:absolute;left:14px;bottom:12px;width:var(--mile);min-width:max-content;font-size:12.5px;font-weight:600;color:#33414d;text-shadow:0 0 4px #fff,0 0 4px #fff,0 0 8px #fff}.pg .mbar i{display:block;width:100%;height:6px;border:2px solid #33414d;border-top:0;box-sizing:border-box;margin-bottom:3px;filter:drop-shadow(0 0 2px #fff)}
.pg .mnow{position:absolute;right:10px;bottom:10px;min-height:40px;padding:0 15px;border:0;border-radius:999px;background:rgba(255,255,255,.94);box-shadow:0 1px 6px rgba(20,40,70,.22);font:600 14px/1 inherit;font-family:inherit;color:var(--sc-ink);cursor:pointer;display:none}.pg .mview.live .mnow{display:block}.pg .mnow:hover{background:#fff}.pg .mnow:focus-visible{outline:3px solid var(--sc-navy);outline-offset:2px}
.pg .mhd{display:flex;align-items:center;justify-content:space-between;gap:12px;flex-wrap:wrap}.pg .mhd .chip{margin:0 !important}
.pg .mtx{padding:16px 20px 18px;display:flex;flex-direction:column;gap:8px}.pg .mtx h2{margin:0;font-size:20px}.pg .mtx .chip{margin-top:-2px}.pg .mh{margin:0;font-size:14.5px;color:var(--sc-ink2)}.pg .mh b{font-size:22px;letter-spacing:-.02em;color:var(--sc-ink)}
.pg details.how{border-top:1px solid var(--sc-line);padding-top:14px}.pg details.how summary{cursor:pointer;font-size:14px;font-weight:600;color:var(--sc-ink2)}.pg details.how p{margin-top:12px !important}.pg details.all .mbody{padding-top:10px}@media (max-width:699px){ .pg .hd .embb{display:none} }
.pg details.all summary{cursor:pointer;font-size:14px;font-weight:600;color:var(--sc-navy)}.pg details.all .tw{margin-top:10px;max-height:420px;overflow:auto}
/* the goal each section is measured against */
.pg .goalc{gap:8px}.pg .goalc .tag{align-self:flex-start;font-size:12px;font-weight:700;border-radius:999px;padding:3px 10px;background:var(--sc-navy);color:#fff}.pg .goalc .tag.none{background:#e3edf3;color:var(--sc-ink2)}.pg .goalc .sub{max-width:860px}
/* permitted - torn down = net */
.pg .eq .tile b i{font-style:normal;color:var(--sc-mute);font-weight:500;margin-right:4px}.pg .eq .tile.sum{border-color:var(--sc-navy)}
.pg .facts{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:12px}.pg .facts > div{background:#edf5f9;border-radius:12px;padding:12px 14px;display:flex;flex-direction:column;gap:4px}.pg .facts b{font-size:20px;letter-spacing:-.02em}.pg .facts span{font-size:13.5px;line-height:19px;color:var(--sc-ink2)}
/* deadlines */
.pg ol.dl{list-style:none;margin:0;padding:0;display:flex;flex-direction:column}.pg ol.dl li{display:grid;grid-template-columns:104px minmax(0,1fr) auto;gap:10px;align-items:baseline;padding:9px 0;border-bottom:1px solid #f1f2f4;font-size:14px}
.pg ol.dl .when{font-weight:600;white-space:nowrap}.pg ol.dl .what{color:var(--sc-ink2)}.pg ol.dl .st{font-size:12px;font-weight:700;white-space:nowrap;color:var(--sc-mute)}
.pg ol.dl li.past .when,.pg ol.dl li.past .what{color:var(--sc-mute)}.pg ol.dl li.next .st{justify-self:start;color:#fff;background:var(--sc-navy);border-radius:999px;padding:2px 9px}
/* previous / next */
.pg .pn{display:flex;justify-content:space-between;gap:12px}.pg .pn a{padding:12px 18px;min-width:220px}.pg .pn a span{display:block;font-size:12.5px;color:var(--sc-mute)}.pg .pn a b{font-size:15.5px}.pg .pn .nx{text-align:right;margin-left:auto}
/* overview */
.pg .otop{display:flex;align-items:flex-end;justify-content:space-between;gap:12px;flex-wrap:wrap;padding-top:10px}
.pg .otop h1{font-size:var(--sc-h1)}.pg .otop p{margin:8px 0 0;font-size:16px;line-height:1.45;color:var(--sc-ink2);max-width:620px}
.pg .upd{font-size:12.5px;color:var(--sc-mute);background:#fff;border:1px solid var(--sc-line);border-radius:999px;padding:5px 12px}
.pg .lead{padding:26px 28px;display:flex;gap:40px;flex-wrap:wrap}
.pg .lead .l{display:flex;flex-direction:column;gap:10px;flex:1 1 320px;min-width:0}.pg .lead .r{display:flex;flex-direction:column;gap:8px;flex:1.25 1 380px;min-width:0}
.pg .lab{font-size:14px;font-weight:600;color:var(--sc-ink2)}
.pg .lead .n{display:flex;align-items:center;gap:14px;flex-wrap:wrap}.pg .lead .n b{font-size:64px;font-weight:700;letter-spacing:-.03em;line-height:1}.pg .lead .n .chip{align-self:center}
.pg .lead .sub{max-width:430px}
.pg .lead .m{display:flex;flex-direction:column;gap:6px;margin-top:4px}.pg .lead .m p{display:flex;justify-content:space-between}.pg .lead .m b{color:var(--sc-ink)}
.pg .mini{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin-top:6px}.pg .mini div{background:#edf5f9;border-radius:12px;padding:10px 12px}.pg .mini b{font-size:17px;display:block}.pg .mini span{font-size:12.5px;color:var(--sc-mute)}
.pg .go{font-size:14px;font-weight:600;color:var(--sc-navy)}.pg .go.soon{color:var(--sc-hard) !important}
.pg .blk{display:flex;flex-direction:column;gap:10px}
.pg .dec{display:flex;gap:14px;align-items:center;padding:14px 16px}
.pg ol.bills{list-style:none;margin:0;padding:0;display:flex;flex-direction:column}
.pg li.bill{border-bottom:1px solid #e8eef2}.pg li.bill[hidden]{display:none}.pg li.bill > details > summary{position:relative;display:grid;gap:5px;padding:14px 26px 12px 0;cursor:pointer}html body .pg li.bill > details > summary::before,html body.pg li.bill > details > summary::before{display:none !important}
.pg li.bill > details > summary::after{content:"";position:absolute;right:4px;top:22px;width:9px;height:9px;box-sizing:border-box;border:solid var(--sc-navy);border-width:0 2.2px 2.2px 0;transform:rotate(45deg);transition:transform .22s}.pg li.bill > details[open] > summary::after{transform:rotate(225deg);top:27px}.pg li.bill > details > summary:hover .bt{color:var(--sc-navy)}.pg li.bill > details > :not(summary){margin-bottom:12px}@media (max-width:760px){.pg li.bill .trk{margin-right:-26px}}
.pg .bh{display:flex;flex-wrap:wrap;gap:6px 8px;align-items:center}.pg .bid{font-weight:700;font-size:14px;text-decoration:none;min-width:64px}
.pg .btag{font-size:12px;font-weight:600;color:var(--sc-ink2);background:#f1f3f6;border-radius:999px;padding:2px 9px}
.pg .bt{font-size:15.5px;font-weight:600;line-height:21px}

.pg ol.bhist{margin:8px 0 0;padding:0;list-style:none;font-size:13px;color:var(--sc-ink2);display:flex;flex-direction:column;gap:3px}.pg ol.bhist span{display:inline-block;min-width:96px;color:var(--sc-mute)}
.pg .bfilts{display:flex;flex-direction:column;gap:10px;border-top:1px solid var(--sc-line);border-bottom:1px solid var(--sc-line);padding:12px 0;margin:4px 0 8px}
.pg .frow{display:grid;grid-template-columns:52px minmax(0,1fr);gap:10px;align-items:start}.pg .flab{font-size:13px;font-weight:600;color:var(--sc-mute);padding-top:8px}
.pg .bfilt.seg{display:inline-flex;flex-wrap:wrap;gap:2px;background:var(--sc-seg,#eef1f4);border-radius:999px;padding:3px;justify-self:start}.pg .bfilt.seg button{border:0;background:transparent;min-height:32px}
.pg .bsels{display:none;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:8px}.pg .bsels label{display:flex;flex-direction:column;gap:4px;font-size:12.5px;font-weight:600;color:var(--sc-mute)}
.pg .bsels select{font:inherit;font-size:14px;font-weight:500;color:var(--sc-ink);min-height:42px;padding:0 10px;border-radius:10px;border:1px solid var(--sc-line2);background:#fff;min-width:0;width:100%}
@media (max-width:640px){.pg .frow{display:none}.pg .bsels{display:grid}}
.pg .bfilt{display:flex;flex-wrap:wrap;gap:6px;margin:0}.pg .bfilt button{font:inherit;font-size:13.5px;font-weight:600;border:1px solid var(--sc-line2);background:#fff;color:var(--sc-ink2);border-radius:999px;padding:6px 12px;cursor:pointer;min-height:36px}
.pg .bfilt button span{font-weight:400;color:var(--sc-mute)}.pg .bfilt button[aria-pressed="true"]{background:var(--sc-navy);border-color:var(--sc-navy);color:#fff}.pg .bfilt button[aria-pressed="true"] span{color:#d9e4f4}
.pg [id]{scroll-margin-top:84px}
.pg .h2big{font-size:24px;line-height:1.25;letter-spacing:-.01em;margin:10px 0 0}.pg .sub2{margin-top:6px;padding-top:18px;border-top:1px solid var(--sc-line)}
.pg .blk h2 .more{font-size:14px;font-weight:600;margin-left:10px;text-decoration:none}
.pg ul.dot{margin:0;padding:0 0 0 18px;display:flex;flex-direction:column;gap:8px;font-size:14.5px;line-height:21px;color:var(--sc-ink2)}
.pg ul.dot li::marker{color:var(--sc-navy)}
.pg a.wy{display:flex;flex-direction:column;gap:4px;padding:16px 18px}.pg a.wy b{font-size:15.5px;color:var(--sc-navy)}.pg a.wy span{font-size:13.5px;color:var(--sc-ink2);line-height:19px}
.pg .dec .dt{flex:none;width:54px;border:1px solid var(--sc-line);border-radius:12px;overflow:hidden;text-align:center}.pg .dec .dt span{display:block;background:#e4002b;color:#fff;font-size:11.5px;font-weight:700;padding:2px 0}.pg .dec .dt b{display:block;font-size:22px;line-height:32px}
.pg .dec .tx{flex:1;min-width:0}.pg .dec .tx b{display:block;font-size:15.5px}.pg .dec .tx span{font-size:13.5px;color:var(--sc-ink2)}.pg .dec .go{white-space:nowrap}
.pg .grid4{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:14px}
.pg .sec{display:flex;flex-direction:column;gap:8px;padding:18px 20px 16px;min-width:0}
.pg .sec .t{display:flex;justify-content:space-between;align-items:center;font-size:14px;font-weight:600;color:var(--sc-ink2)}.pg .sec .t span{color:#8a9099;font-size:17px}
.pg .sec .n{font-size:30px;font-weight:700;letter-spacing:-.025em;line-height:1.05}.pg .sec .n.sm{font-size:26px}
.pg .sec .d{font-size:13.5px;line-height:19px;color:var(--sc-ink2);min-height:38px}
.pg .sec .ch{font-size:13px;font-weight:600;border-top:1px solid #f1f2f4;padding-top:9px;margin-top:auto}
.pg .spark > div{display:flex;align-items:flex-end;gap:3px;height:34px}.pg .spark > div i{flex:1;border-radius:2px 2px 0 0}
.pg .spark > div.ms{align-items:center;gap:2px}.pg .spark > div.ms i{flex:none;height:10px;border-radius:0}.pg .spark > div.ms i:first-child{border-radius:5px 0 0 5px}.pg .spark > div.ms i:last-child{border-radius:0 5px 5px 0}
.pg .spark p{display:flex;justify-content:space-between;margin:3px 0 0;font-size:12px;color:var(--sc-mute)}
@media (max-width:1000px){ .pg .facts{grid-template-columns:1fr 1fr} .pg .grid4{grid-template-columns:repeat(2,minmax(0,1fr))} .pg .strip.c4{grid-template-columns:1fr 1fr} .pg .strip.lead3{grid-template-columns:1fr 1fr} .pg .strip.lead3 > :first-child{grid-column:1/-1} }
@media (max-width:760px){
  .pg main{padding:14px 12px 40px;gap:16px}
  .pg h1{font-size:23px}.pg .otop h1{font-size:28px}.pg .otop p{font-size:14.5px}
  .pg .pad{padding:16px 14px}
  .pg .pills{flex-wrap:nowrap;overflow-x:auto;margin:0 -12px;padding:0 12px;scrollbar-width:none}.pg .pills::-webkit-scrollbar{display:none}
  .pg .strip.c2,.pg .strip.c3,.pg .strip.lead3{grid-template-columns:1fr}.pg .strip.lead3 > :first-child{grid-column:auto}
  .pg .tile > b{font-size:24px}
  .pg .plot,.pg .xl{gap:5px}.pg .chart{--ch:160px !important}
  .pg .vl{display:none}.pg .vs{display:inline}.pg .bv{font-size:11.5px;padding:0;letter-spacing:-.03em}.pg .xl span{font-size:11.5px;letter-spacing:-.03em}.pg .reft{font-size:11.5px}
  .pg .pair{grid-template-columns:1fr;gap:18px}
  .pg .fin > div{grid-template-columns:38px minmax(0,1fr) 96px}
  .pg .mapr{gap:18px}.pg .mp{margin:0 auto}.pg .lists{grid-template-columns:1fr}
  .pg .lead{padding:18px 16px;gap:22px}.pg .lead .n b{font-size:48px}
  .pg .grid4{gap:10px}.pg .sec{padding:14px 13px 12px}.pg .sec .n{font-size:21px}.pg .sec .n.sm{font-size:19px}.pg .sec .d{min-height:0}
  .pg .pn a{min-width:0;flex:1}
  .pg .key{font-size:12px}
  /* tables of projects and votes become one card per row */
  .pg table.stack thead{display:none}.pg table.stack,.pg table.stack tbody{display:block}
  .pg table.stack tr{display:grid;grid-template-columns:1fr 1fr;gap:4px 14px;padding:12px 0;border-bottom:1px solid var(--sc-line)}
  .pg table.stack td{display:block;border:0;padding:0;text-align:left !important;white-space:normal !important;font-size:13.5px}
  .pg table.stack td:first-child{grid-column:1/-1;font-size:15px;font-weight:600}
  .pg table.stack td:not(:first-child)::before{content:attr(data-l);display:block;font-size:11.5px;color:var(--sc-mute)}
  .pg table.proj td:nth-child(4),.pg table.proj td:last-child{grid-column:1/-1} .pg ol.dl li{grid-template-columns:86px minmax(0,1fr)} .pg ol.dl .st{grid-column:2}.pg table.proj td:nth-child(2)::before{content:none}
}
@media (max-width:480px){.pg .chip{white-space:normal}}

/* "This week" strip at the top of the overview */
.pg .wk{display:flex;flex-wrap:wrap;align-items:center;gap:8px 10px;margin:4px 0 18px;padding:12px 14px;background:#fff;border:1px solid var(--sc-line);border-radius:14px}
.pg .wk .wkh{font-weight:700;font-size:13px;color:var(--sc-ink);margin-right:4px}
.pg .wk a{display:inline-flex;gap:5px;align-items:baseline;padding:6px 12px;border-radius:999px;background:var(--sc-seg,#eef1f4);color:var(--sc-ink);text-decoration:none;font-size:13.5px}
.pg .wk a:hover{background:#e3e9f2}
.pg .wk b{color:var(--sc-navy)}
'''

MOVED_ROOM = '<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Zoning · Progress · Shape Chicago</title><meta http-equiv="refresh" content="0; url=/progress/zoning/#room"><link rel="canonical" href="/progress/zoning/"></head><body><p><a href="/progress/zoning/#room">Room to grow is now part of Zoning.</a></p></body></html>\n'
MOVED = '<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Homes added · Progress · Shape Chicago</title><meta http-equiv="refresh" content="0; url=/progress/homes/#lost"><link rel="canonical" href="/progress/homes/"></head><body><p><a href="/progress/homes/#lost">Homes lost is now part of Homes added.</a></p></body></html>\n'
SITE = 'https://shapechicago.city'
def write_embeds(pages):
    """/embed/<id>/: one card alone, for news sites to put in an iframe; /press/: the list, with how to cite."""
    script = re.search(r'<script>\n/\* "In N days".*?</script>', pages['homes'], re.S).group(0)
    E = os.path.join(ROOT, 'embed'); os.makedirs(E, exist_ok=True)
    rows = ''
    for eid, (sec, title, html) in EMB.items():
        P = PINFO.get(sec, {}); name = P.get('name', sec.title())
        thru = re.sub('<[^>]+>', '', P.get('thru', '')); src = P.get('src', '')
        doc = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(re.sub('<[^>]+>', '', title))} · Shape Chicago</title>
<meta name="robots" content="noindex"><link rel="canonical" href="/progress/{sec}/#{eid}"><base target="_blank">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Instrument+Sans:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/shape/shape.css"><link rel="stylesheet" href="/progress/progress.css">
</head>
<body class="pg emb">
<main>
{html}
<p class="embf"><a href="/progress/{sec}/#{eid}">Shape Chicago · Progress › {name}</a> · {esc(thru)}<br>Sources: {re.sub('<[^>]+>', '', src)} Not affiliated with the City of Chicago.</p>
</main>
{script}
<script>/* tell the page holding this iframe how tall it is (optional resize script on /press/) */
(function(){{ const send = () => parent.postMessage({{scEmbed: "{eid}", h: document.documentElement.scrollHeight}}, "*"); addEventListener("load", send); new ResizeObserver(send).observe(document.body); }})();</script>
</body>
</html>
'''
        os.makedirs(os.path.join(E, eid), exist_ok=True); open(os.path.join(E, eid, 'index.html'), 'w').write(doc)
        code = esc(f'<iframe src="{SITE}/embed/{eid}/" title="{re.sub("<[^>]+>", "", title)} (Shape Chicago)" width="100%" height="520" style="border:0;max-width:820px" loading="lazy"></iframe>')
        rows += (f'<li>{thumb(html)}<b>{title}</b><span>Progress › {name}</span><span class="acts"><a class="sc-btn" href="/embed/{eid}/" target="_blank" rel="noopener">See it</a>'
                 f'<button type="button" class="sc-btn primary" data-code="{code}">Copy code</button></span></li>')
    return rows

def thumb(html):
    """A small still of a chart for /press/: the chart's own markup, without its title, folds and controls."""
    m = re.search(r'<svg class="wmap".*?</svg>', html, re.S)
    if m: return '<div class="pv map pg" inert aria-hidden="true">' + re.sub(r' (?:data-w|data-t|aria-label|tabindex|role)="[^"]*"', '', m.group(0)) + '</div>'
    h = re.sub(r'<div class="hd">.*?</div>|<details.*?</details>|<p class="(?:fine|sub)".*?</p>|<button.*?</button>', '', html, flags=re.S); h = re.sub(r'^\s*<section[^>]*>|</section>\s*$', '', h); h = re.sub(r' (?:aria-label|role|id)="[^"]*"', '', h)
    return f'<div class="pv" inert aria-hidden="true"><div class="in">{h}</div></div>'
def press(rows):
    hd = NAV_RE.sub(lambda m: nav_for('/press/'), HEADER, count=1)
    doc = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<link rel="icon" href="/shape/icon.svg" type="image/svg+xml"><link rel="icon" href="/favicon.ico" sizes="32x32"><link rel="apple-touch-icon" href="/shape/icon-180.png"><link rel="manifest" href="/site.webmanifest"><script src="/shape/guard.js"></script>
<title>For media · Shape Chicago</title>
<meta name="description" content="Charts on Chicago housing, zoning, transit and streets that you can embed in a story, free with credit, plus how we count.">
<meta property="og:title" content="For media · Shape Chicago"><meta property="og:image" content="{SITE}/shape/art/og-progress.jpg"><meta name="twitter:card" content="summary_large_image">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Instrument+Sans:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/shape/shape.css"><link rel="stylesheet" href="/progress/progress.css">
<style>
.pr #charts ul{{list-style:none;margin:16px 0 0;padding:0;display:grid;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));gap:26px 20px}}
.pr #charts li{{display:flex;flex-direction:column;min-width:0;margin:0}}.pr #charts li > b{{font-size:15.5px;font-weight:600;line-height:1.3;margin-top:12px}}.pr #charts li > span{{font-size:13px;color:var(--sc-mute);margin-top:2px}}
.pr .pv{{height:176px;border:1px solid var(--sc-line);border-radius:12px;overflow:hidden;background:#fff;position:relative;pointer-events:none}}.pr .pv > .in{{position:absolute;left:50%;top:50%;width:680px;transform:translate(-50%,-50%) scale(var(--s,.36));padding:0 14px;box-sizing:border-box}}
.pr .pv.map{{display:block}}.pr .pv.map svg{{width:100%;height:auto;margin-top:-34%;border-radius:0}}
.pr .acts{{display:flex;gap:8px;margin-top:10px !important}}
.pr code{{font:13px ui-monospace,Menlo,monospace;background:#e9f2f7;border-radius:6px;padding:2px 6px}}
.pr pre{{margin:0;font:12.5px/1.5 ui-monospace,Menlo,monospace;background:#e9f2f7;border-radius:10px;padding:12px;white-space:pre-wrap;word-break:break-all}}
</style>
</head>
<body class="pg">
{hd}
<main class="pr sc-main">
<div class="sc-pghead"><div><p class="sc-trail"><a href="/">Home</a> › For media</p><h1>For media</h1><p class="sc-lede">Live charts for your story, free with credit.</p></div><img class="sc-pgart" src="/shape/art/press.webp" width="900" height="420" alt="" decoding="async"></div>
<section class="card pad" id="credit"><div class="hd"><h2>Using our charts and numbers</h2></div>
<p class="sub">Free to use, quote and embed. Credit <b>Shape Chicago</b> and link to the page. Each chart names its data source and updates itself.</p>
<p class="sub">Spotted something wrong? <a href="#feedback" onclick="event.preventDefault(); window.scFeedback && window.scFeedback()">Send a correction</a>. We fix errors and say what changed.</p></section>
<section class="card pad" id="charts"><div class="hd"><h2>Charts you can embed</h2><p class="cap">Paste the code into your story. Charts across Progress have an Embed button too.</p></div><ul>{rows}</ul></section>
<section class="card pad" id="height"><details class="srcf"><summary>Let charts set their own height</summary><p class="cap">Add this once to the page, after the iframes, if your site allows scripts.</p>
<pre>&lt;script&gt;addEventListener("message", e =&gt; {{ if (!e.data || !e.data.scEmbed) return; document.querySelectorAll('iframe[src*="/embed/' + e.data.scEmbed + '/"]').forEach(f =&gt; f.style.height = e.data.h + "px"); }});&lt;/script&gt;</pre></details>
<details class="srcf"><summary>How the simulators work</summary>
<p class="sub">The housing, transit, budget and pensions simulators are estimates, not forecasts. Each lists its sources and every assumption it makes: open <b>Sources</b> in the header of any simulator. Plans that people share are on <a href="/plans/">Plans people made</a>, with a summary of the most common choices on <a href="/community/">What people picked</a>.</p></details></section>
</main>
<footer class="sc-foot" data-sc-foot>Not affiliated with the City of Chicago.</footer>
<script src="/shape/shape.js"></script><script src="/shape/draw.js" defer></script>
<script>
const fitPv = () => document.querySelectorAll(".pv > .in").forEach(d => {{ const b = d.parentNode; d.style.setProperty("--s", Math.min((b.clientWidth - 12) / 680, (b.clientHeight - 24) / d.offsetHeight).toFixed(3)); }}); fitPv(); addEventListener("load", fitPv); addEventListener("resize", fitPv);
document.querySelectorAll("[data-code]").forEach(b => b.addEventListener("click", () => navigator.clipboard.writeText(b.dataset.code.replace("{SITE}", location.origin)).then(() => {{ const o = b.textContent; b.textContent = "Copied"; setTimeout(() => b.textContent = o, 1400); }})));
</script>
</body>
</html>
'''
    os.makedirs(os.path.join(ROOT, 'press'), exist_ok=True); open(os.path.join(ROOT, 'press', 'index.html'), 'w').write(doc)

def main():
    home_dates()
    pages = {'decisions': decisions_index(), **{'decisions/' + D['slug']: decision(D) for D in DECISIONS}, 'homes': homes(), 'zoning': zoning(), 'room': MOVED_ROOM, 'lost': MOVED, 'affordable': affordable(), 'rents': rents(), 'transit': transit(), 'streets': streets(), 'projects': projects(), 'capital': capital(), 'springfield': springfield()}; pages[''] = overview()
    for slug, html in pages.items():
        d = os.path.join(OUT, slug); os.makedirs(d, exist_ok=True)
        open(os.path.join(d, 'index.html'), 'w').write(html)
    open(os.path.join(OUT, 'progress.css'), 'w').write(CSS + MAP_CSS + MORE_CSS + story.CSS)
    press(write_embeds(pages))
    print('progress:', len(pages), 'pages;', f(ytd['homes']), 'homes through', THRU, f'({pct}% of pace)')

if __name__ == '__main__':
    main()
    import subprocess; subprocess.run([sys.executable, os.path.join(ROOT, 'tools', 'checks', 'check.py')])   # writes tracker/checks.json, shown on /about/#checks
