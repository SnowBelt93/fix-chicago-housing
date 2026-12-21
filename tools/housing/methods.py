"""Writes housing/math/index.html: "How the housing numbers work".

Every model number on the page comes from tools/housing/methods_model.json, which tools/housing/methods_run.cjs
makes by loading the real housing simulator in a headless browser and running each scenario through its own code
(tools/housing/methods_scen.js). Constants, policy text and sources are read straight from housing/index.html,
so the page can't drift from the simulator. After changing the model:

    CHECKS=1 node tools/housing/methods_run.cjs   # the extra checks (methods_checks.js)
    node tools/housing/methods_run.cjs      # needs the local test server and deck.gl from npm, see that file
    python3 tools/housing/methods.py
"""
import json, os, re, subprocess, html, datetime

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
SRC = open(f'{ROOT}/housing/index.html').read()
M = json.load(open(f'{HERE}/methods_model.json'))
GH = 'https://github.com/SnowBelt93/fix-chicago-housing/blob/shape-v1/'
CHECKED = M.get('date', datetime.date.today().isoformat())

# ---- read the simulator's own constants and policy cards ----
def js(expr):
    """Evaluate a literal JS block cut out of housing/index.html."""
    return json.loads(subprocess.check_output(['node', '-e', 'process.stdout.write(JSON.stringify(' + expr + '))']))

def block(start, end='\n];'):
    a = SRC.index(start); b = SRC.index(end, a) + len(end)
    return SRC[a + len(start) - 1:b - 1]

POL = {p['key']: p for p in js(block('const POLICIES = ['))}
TIERS = js(block('const TIERS = ['))
MEGA = js(re.sub(r'//[^\n]*', '', block('const MEGA = [')))
def const(name):
    m = re.search(r'\b' + name + r'\s*=\s*([-0-9.e]+)', SRC)
    return float(m.group(1))
OBS = js(block('const REBUILD_OBS = [', '];'))

# ---- formatting ----
def n(x): r = round(x); return ('−' if r < 0 else '') + f'{abs(r):,}'
def sgn(x): r = round(x); return ('+' if r > 0 else '−' if r < 0 else '') + f'{abs(r):,}'
def pct(x, d=0): return f'{x * 100:.{d}f}%'
def esc(t): return html.escape(t, quote=False)
def a(label, url): return f'<a href="{html.escape(url)}" target="_blank" rel="noopener">{esc(label)}</a>'
def srcs(key):
    s = POL.get(key, {}).get('src') or []
    return '; '.join(a(l, u) for l, u in s)
def ass(): return '<span class="tag as">Our assumption</span>'
def mea(): return '<span class="tag me">Measured</span>'
def law(): return '<span class="tag lw">Code or law</span>'

CK = json.load(open(f'{HERE}/methods_checks.json'))   # methods_checks.js: other random draws, narrower rules, building sizes
DH = [x[0] for x in CK['draws']]; DR = [x[1] for x in CK['draws']]
assert CK['base']['hr'] == M['hr']['total'] and CK['base']['ref'] == M['ref']['total'], 'rerun methods_run.cjs with CHECKS=1'
TR = json.load(open(f'{ROOT}/tracker/data.json'))
TY = {y['year']: y['homes'] for y in TR['years'] if 2019 <= y['year'] <= 2025}
TB = {y: sum(1 for p in TR['points'] if p[3] == y and p[2] >= 10) for y in range(2019, 2026)}
B = M['blank']; REF = M['ref']; HR = M['hr']
META = M['meta']
LIFT = const('UPZONE_LIFT'); PACE = const('CITY_PACE'); GROW = const('GAP_GROWTH')
STOCK = const('STOCK')
SHARE = 1282248 / 3924020
GOAL = M['meta']['needed']; NOW = M['meta']['target']; GROWC = M['meta']['growth']

def rate_at(d):
    P = OBS
    if d <= P[0][0]: return P[0][1]
    for k in range(1, len(P)):
        if d <= P[k][0]: return P[k-1][1] + (P[k][1] - P[k-1][1]) * (d - P[k-1][0]) / (P[k][0] - P[k-1][0])
    return P[-1][1]

# ---- worked example: a typical lot near the L, average demand, rezoned to mid-rise ----
LOT = 3125; EXIST = 2; LEGAL = LOT // 1000; K_MID = TIERS[3]['k']; SITE = 2 * LOT
GROSS = int(K_MID * SITE // 3125); CREDIT = GROSS - 2 * max(EXIST, LEGAL)
R0 = rate_at(1.0); R1 = R0 * LIFT

# ---- sections ----
S = []
def sec(id_, title, body): S.append((id_, title, body))

sec('short', 'The short version', f'''
<ul>
<li><b>The map is the real city.</b> {n(META['buildings'] - META['gone'])} buildings from the city's footprints, updated with Cook County's 2022 aerial survey, each with its homes, stories and footprint.</li>
<li><b>Rezoning changes what a lot may hold.</b> Each level uses the minimum lot area per home in Chicago's zoning code (§17-2-0303), on a standard 25×125 ft lot.</li>
<li><b>Only some lots get rebuilt.</b> The odds start from how often Chicago actually tore down and rebuilt small homes in 2013–2025, which is much higher in hot neighborhoods than soft ones. Rezoning raises those odds by half. That last step is our assumption.</li>
<li><b>Only extra homes count.</b> A plan gets credit only for homes above what today's zoning already allows on the lot. Rebuilds that are already legal are part of the ~{n(PACE)} homes a year Chicago builds anyway.</li>
<li><b>Policies use what happened elsewhere.</b> Each one is a short formula with its inputs listed below, and every input is either sourced or labeled as our assumption.</li>
</ul>
<p>The simulator runs these rules over every building, one lot at a time, and adds up the result. Nothing on this page is typed in by hand: the numbers come from running the simulator's own code, and the code is <a href="#code">public</a>.</p>''')

sec('goal', 'What the headline number means', f'''
<p>The big number in the simulator is <b>new homes by 2041</b>: homes your plan adds in the 15 years from 2026 to 2041, <b>on top of</b> what Chicago would build anyway. It is not zoning capacity (how many homes the rules would allow if every lot were rebuilt). It's an estimate of how many would get built if rezoned lots are rebuilt the way similar Chicago lots were in 2013–2025, plus a boost for the new zoning. For the biggest plans it's a high-end estimate (<a href="#realistic">why</a>).</p>
<div class="eq"><span><b>{n(NOW)}</b>homes Chicago is short today</span><i>+</i><span><b>{n(GROWC * 15)}</b>{n(GROWC)} a year as the gap keeps growing, for 15 years</span><i>=</i><span><b>{n(GOAL)}</b>the 2041 goal (normal mode)</span></div>
<table class="pol">
<thead><tr><th>Piece</th><th>Number</th><th>How we get it</th><th>Source</th><th>Kind</th></tr></thead>
<tbody>
<tr><td>Region's shortage today</td><td>165,687</td><td>Homes the Chicago metro underproduced, 2022 data</td><td>{a('Up for Growth, 2024', 'https://upforgrowth.org/wp-content/uploads/2024/10/2024_Housing-Underproduction-in-the-U.S.-Report_Final-c-1.pdf')}</td><td>{mea()}</td></tr>
<tr><td>Chicago's share</td><td>{pct(SHARE, 1)}</td><td>The city's 1,282,248 homes ÷ the metro's 3,924,020. No study estimates the city's own shortage, so we split the metro figure by where the homes are (that split is our assumption).</td><td>{a('Census ACS 2024', 'https://censusreporter.org/profiles/31000US16980-chicago-naperville-elgin-il-in/')}</td><td>{mea()} {ass()}</td></tr>
<tr><td>Chicago's shortage today</td><td>{n(NOW)}</td><td>165,687 × {pct(SHARE, 1)}</td><td></td><td></td></tr>
<tr><td>Growth a year</td><td>{n(GROWC)}</td><td>The region's gap grew {n(GROW)} from 2023 to 2024; × {pct(SHARE, 1)}. Held flat for 15 years (our assumption).</td><td>{a('Zillow via Mann Report', 'https://www.mannpublications.com/mannreport/2026/07/15/americas-housing-deficit-held-steady-at-4-7-million-units-for-the-first-time-in-years/')}</td><td>{mea()} {ass()}</td></tr>
<tr><td>Built anyway</td><td>{n(PACE)} a year</td><td>Homes Chicago permitted in 2025. This is the baseline, so it doesn't count toward the goal. Our own permit tracker, which reads the city's permits one by one, comes within 1% of it.</td><td>{a('Census Building Permits Survey', 'https://www.census.gov/construction/bps/')}</td><td>{mea()}</td></tr>
</tbody></table>
<p><b>Hard mode</b> asks the city to close the whole region's shortage (165,687 + 15 × {n(GROW)} = 297,087), as if the suburbs kept building at today's pace. Two other regional estimates are offered: Zillow's 115,282 homes for families doubled up, and Housing Action Illinois and NLIHC's 224,445 affordable homes missing for extremely low-income renters ({a('The Real Deal', 'https://therealdeal.com/chicago/2026/03/09/chicago-lacks-more-than-220k-affordable-homes')}). <b>Every ward</b> mode uses the normal goal but also asks each of the 50 wards to allow its share, set by half its share of the city's homes and half its share of land within ½ mile of the L or Metra ({ass()}).</p>
<p>The headline total is three parts added together:</p>
<div class="eq small"><span><b>Homes from rezoning</b>lots rebuilt under your zoning, above what's already legal</span><i>+</i><span><b>Homes from policies</b>coach houses, office conversions, city lots and the others below</span><i>−</i><span><b>Homes lost</b>if you turn on a policy that cuts supply</span></div>''')

sec('data', 'The data underneath', f'''
<table class="pol">
<thead><tr><th>What</th><th>Count</th><th>Source</th></tr></thead>
<tbody>
<tr><td>Buildings: footprint, stories, homes, year built</td><td>{n(META['buildings'])} in the files, {n(META['gone'])} of them since torn down or with an empty lot today</td><td>{a('City of Chicago building footprints', 'https://github.com/Chicago/osd-building-footprints')} (released Feb. 2013), garages and sheds removed</td></tr>
<tr><td>Changes since 2013</td><td>Torn-down buildings removed, new ones added with measured heights, missing stories filled in</td><td>{a("Cook County 2022 building footprints", 'https://gis.cookcountyil.gov/traditional/rest/services/buildingFootprint_2022/MapServer')} (aerial survey with LiDAR heights)</td></tr>
<tr><td>Today's zoning on each lot</td><td>Every district on the city's map</td><td>{a("City of Chicago zoning map", 'https://data.cityofchicago.org/api/geospatial/dj47-wfun?method=export&format=GeoJSON')}</td></tr>
<tr><td>Empty land</td><td>{n(META['vacantParcels'])} private vacant parcels with no building, plus lots whose building is gone</td><td>{a("Cook County Assessor parcels, 2025", 'https://datacatalog.cookcountyil.gov/Property-Taxation/Assessor-Parcel-Universe/nj4t-kc8j')} (class 100)</td></tr>
<tr><td>Rebuild history</td><td>New-construction and demolition permits, 2013–2025</td><td>{a("City of Chicago building permits", 'https://data.cityofchicago.org/Buildings/Building-Permits/ydr8-5enu')}</td></tr>
<tr><td>Neighborhoods</td><td>{META['areas']} community areas, each with a demand factor from {META['demandMin']:.2f}× to {META['demandMax']:.2f}×</td><td>Demand = the area's share of buildings built since 1990 vs. the city average, from the same building data</td></tr>
<tr><td>Stations and corridors</td><td>124 L stations, 74 Metra stations in the city, 38 commercial corridors</td><td>CTA station list, Cook County GIS, city street centerlines ({a('city data', 'https://github.com/Chicago/osd-street-center-line')})</td></tr>
</tbody></table>
<p>Lot sizes: the footprint files don't include lots, so the simulator takes a lot as twice the building's footprint, between 2,000 and 40,000 sq ft {ass()}. A check against Cook County Assessor lot sizes for about four in five multi-home buildings found the estimate's median ratio to the real lot was 0.90 ({a('Assessor data', 'https://datacatalog.cookcountyil.gov/Property-Taxation/Assessor-Single-and-Multi-Family-Improvement-Chara/x54s-btds')}). Homes inside buildings built after 2013 aren't counted, because the county's 2022 data has no unit counts, and those buildings are never rebuilt in the simulation.</p>''')

sec('lot', 'One lot, step by step', f'''
<p>Here is everything the simulator does to one lot. Take a typical Chicago lot: 25×125 ft ({n(LOT)} sq ft) with a two-flat on it, zoned RT-4 today, within ½ mile of an L station, in a neighborhood of about average demand (1.0×). The player zones land near the L for mid-rise.</p>
<ol class="steps">
<li><b>What today's zoning already allows.</b> RT-4 requires 1,000 sq ft of lot per home: {n(LOT)} ÷ 1,000 = <b>{LEGAL} homes</b>. The lot has {EXIST}. Whichever is higher, {max(EXIST, LEGAL)}, is the starting line: homes up to it are already legal and don't count for the plan.</li>
<li><b>What the new level allows.</b> Mid-rise is modeled on RM-6: {K_MID} homes on a standard {n(LOT)} sq ft lot.</li>
<li><b>Is the lot eligible?</b> Yes: it holds homes, it was built before 2000, it's shorter than 6 stories, it's under 40,000 sq ft, and the new building would add at least one home beyond what's legal today. (The full list is under <a href="#rules">which lots can be rebuilt</a>.)</li>
<li><b>Does it get rebuilt by 2041?</b> In Chicago, lots like this at average demand were torn down and rebuilt at <b>{pct(R0, 2)}</b> per 15 years in 2013–2025 (city permits). Rezoning raises that by half ({ass()}): {pct(R0, 2)} × {LIFT:g} = <b>{pct(R1, 1)}</b>. Every lot gets a fixed random number from 0 to 1; if it's below {R1:.3f}, the lot is rebuilt. The draw never changes, so the map and the count always match.</li>
<li><b>Gather a big enough site.</b> A mid-rise needs about 5,000 sq ft ({ass()}), so the project buys the lot next door on the same block face, another two-flat on a {n(LOT)} sq ft lot. The site is now {n(SITE)} sq ft. The lot it joins keeps the same overall chance of being rebuilt.</li>
<li><b>How many homes the new building holds.</b> {K_MID} × {n(SITE)} ÷ {n(LOT)} = <b>{GROSS} homes</b>.</li>
<li><b>Credit for the plan.</b> {GROSS} minus what both lots already allow ({max(EXIST, LEGAL)} + {max(EXIST, LEGAL)}) = <b>{CREDIT} new homes</b>. The 4 homes torn down are counted separately, under "homes torn down."</li>
<li><b>Affordable homes.</b> The building has 10+ homes, so the affordable requirement applies: 20% of {GROSS} = 4 affordable homes, and the odds in step 4 are multiplied by the requirement's factor (1.0 at today's 20%).</li>
<li><b>When it opens.</b> Projects ramp up: about 6% of a plan's homes arrive in the first two years, 68% in years 3–10 and 26% after ({ass()}).</li>
</ol>
<p>On average, a lot like this adds {pct(R1, 1)} × {CREDIT} ÷ 2 lots ≈ <b>{R1 * CREDIT / 2:.2f} homes</b>. The simulator does this for every eligible lot near every station, and the citywide total for mid-rise near the L is <b>{n(M['tod'][2]['zone'])} homes</b> from {n(M['tod'][2]['projects'])} new buildings.</p>''')

lev = ''.join(f'<tr><td>{esc(t["name"])}</td><td>{t["h"]}</td><td>{t["k"]}</td><td>{esc(t.get("zone", ""))}</td></tr>' for t in TIERS[1:])
sec('levels', 'Zoning levels', f'''
<table class="pol">
<thead><tr><th>Level</th><th>Stories</th><th>Homes on a 25×125 lot</th><th>Based on</th></tr></thead>
<tbody>{lev}</tbody></table>
<p>Homes per lot follow the minimum lot area per home in the {a('Chicago Zoning Ordinance §17-2-0303', 'https://codelibrary.amlegal.com/codes/chicago/latest/chicagozoning_il/0-0-0-48908')} {law()}. A bigger or smaller lot holds proportionally more or fewer: homes = level × lot ÷ 3,125, rounded down. The 6-flat level is capped at 6 on a standard lot even though RM-5 would allow 7, and the tower and supertall homes-per-lot figures use about 900 sq ft of floor area per home {ass()}. Tower and supertall homes together are capped at 97,500 over 15 years, about 6,500 a year: the 2021 forecast for downtown, which would be its best year since at least 1999 ({a('Integra Realty via Connect CRE', 'https://www.connectcre.com/stories/downtown-chicago-apartment-market-enjoys-stunning-rebound/')}).</p>
<p>Where the tools apply: <b>near the L</b> and <b>near Metra</b> mean within ½ mile of a station (about a 10-minute walk); the tower level applies only within ¼ mile of the 26 busiest L stations (4,000+ weekday entries in 2025, {a('CTA', 'https://data.cityofchicago.org/Transportation/CTA-Ridership-L-Station-Entries-Daily-Totals/5neh-572f')}), and supertall only at those stations inside the downtown core. <b>Corridors</b> are lots within 150 ft of 38 commercial streets. <b>Neighborhood types</b>: the downtown core is the Loop and the Near North, Near West and Near South Sides; single-family areas are those where at least 70% of residential buildings hold one home; the rest are mixed.</p>''')

sec('rules', 'Which lots can be rebuilt', f'''
<p>A lot in a rezoned area can be rebuilt only if all of these are true:</p>
<ul>
<li>It holds homes, or it's a small shop lot (one or two stories, 900–12,000 sq ft footprint, with a street address and no landmark name) on a commercial corridor or within ¼ mile of the L. This keeps parks, museums, schools and field houses out.</li>
<li>It was built before 2000, and it hasn't already been replaced.</li>
<li>It's shorter than the new level allows.</li>
<li>The building's footprint is under 20,000 sq ft (a lot under about 40,000 sq ft).</li>
<li>The new building would hold at least one home more than today's zoning already allows there.</li>
</ul>
<p>Empty land counts too: private vacant parcels and lots whose building is gone can be built on when they're rezoned, with no homes to replace. An empty lot is 1.5× as likely to get built as one with a building {ass()}, since it earns nothing and there's nothing to tear down. Each vacant parcel is taken as one standard 3,125 sq ft lot {ass()}, because the parcel data has points, not sizes.</p>''')

rows = ''.join(f'<tr><td>{d:.2f}×</td><td>{pct(r, 2)}</td><td>{pct(min(0.6, r * LIFT), 2)}</td></tr>' for d, r in OBS)
sec('odds', 'How likely a lot is to be rebuilt', f'''
<p>This is the number that drives everything else, so it comes from Chicago's own record. We matched every residential new-construction permit from 2013–2025 to the small homes (1–4 units, built before 2000) standing in 2013, on lots where today's zoning already allowed more homes ({a('city building permits', 'https://data.cityofchicago.org/Buildings/Building-Permits/ydr8-5enu')}; method in {a('calibrate_rebuild.py', GH + 'tools/calibrate_rebuild.py')}). The matching finds 87% of known teardown-rebuilds (a demolition permit plus new construction at the same address), so the rates are scaled up to cover the rest, then stretched to 15 years.</p>
<table>
<thead><tr><th>Neighborhood demand</th><th>Rebuilt in 15 years, measured</th><th>With rezoning (× {LIFT:g})</th></tr></thead>
<tbody>{rows}</tbody></table>
<p>Between those points the rate is interpolated; outside them it stays flat. The chance for any one project is capped at 60%.</p>
<p><b>Why × {LIFT:g}?</b> This is our assumption, and it's the single biggest one in the model. Two findings support a boost: in Chicago, within the same demand band, lots whose zoning allowed more homes were rebuilt 1.5–2.2× as often as lots that didn't (except in the hottest areas, where teardowns are common either way); and in Auckland, permits in upzoned areas went from about 3,000 a year in 2016 to about 14,500 in 2021, an estimated 21,800 more homes than the trend ({a('Greenaway-McGrevy & Phillips, 2023', 'https://cowles.yale.edu/sites/default/files/2024-02/p1863.pdf')}). We used the low end. See <a href="#assumptions">what happens if it's wrong</a>.</p>
<p>Two other findings from the same permit data: rebuilds ran faster in 2013–19 than in 2020–25, and the rate rises with demand but not with how many extra homes a lot allows. One limit: the zoning map is today's, so lots rezoned for a specific project during 2013–2025 count as "already allowed."</p>
<p>Policies that make projects easier raise this chance (next sections). Policies that make them harder lower it.</p>
<p><b>Three limits of this measure.</b></p>
<ul>
<li><b>It counts every rebuild, not only the ones that added homes.</b> About four in ten replaced the old building with the same number of homes or fewer, or their permit gave no count. We use the full rate because a rezoned lot gives that owner a reason to build more {ass()}. Counting only rebuilds that added homes would cut totals by about {abs(round((CK['net']['hr'] / CK['base']['hr'] - 1) * 100))}%.</li>
<li><b>It was measured on buildings with 1–4 homes,</b> and the simulator uses the same odds for older buildings with 5 or more homes and for small shops {ass()}. Leaving out the 5+ home buildings would cut high-rise near the L by {abs(round((CK['only4']['hr'] / CK['base']['hr'] - 1) * 100))}% and the reference plan by {abs(round((CK['only4']['ref'] / CK['base']['ref'] - 1) * 100))}%.</li>
<li><b>The odds don't depend on what gets built.</b> A lot zoned for a high-rise is as likely to start as one zoned for a three-flat, even though a high-rise is much harder to finance {ass()}. That matters most for the taller levels; see <a href="#realistic">how the totals compare with what Chicago builds</a>.</li>
</ul>''')

sec('sites', 'Bigger buildings need bigger sites', f'''
<p>A mid-rise or high-rise doesn't fit on one 25-ft lot, so the simulator assembles land {ass()}:</p>
<table>
<thead><tr><th>Level</th><th>Site it needs</th><th>Narrowest side</th></tr></thead>
<tbody>
<tr><td>Mid-rise</td><td>5,000 sq ft (about 2 lots)</td><td>9 m (about 30 ft)</td></tr>
<tr><td>High-rise</td><td>7,500 sq ft (about 3 lots)</td><td>12 m (about 40 ft)</td></tr>
<tr><td>Tower</td><td>15,000 sq ft (about 6 lots)</td><td>20 m (about 65 ft)</td></tr>
<tr><td>Supertall</td><td>20,000 sq ft</td><td>25 m (about 80 ft)</td></tr>
</tbody></table>
<p>The project buys neighbors on the same block face that touch the site (no skipping across a side street or a gap), up to 10 lots. A neighbor can join only if it could be rebuilt too and is zoned for at least a 6-flat; empty lots join most easily. If the site falls short, or is too narrow, it builds the tallest level its land allows. Each lot's overall chance of being rebuilt stays the same: a project that takes two lots starts half as often. Without land assembly, high-rise near the L would add about {round((M['sens']['noassembly']['hr']['total'] / HR['total'] - 1) * 100)}% more homes, because lots whose neighbors can't be bought could still build tall on their own.</p>
<p>Drawn buildings are sized so floor area = homes × 1,026 sq ft (the per-home figure from Chicago's 2026 office conversions, including halls and walls). A check found drawn floor area matches counted homes within 1–2% at every level.</p>''')

def ztab(rows):
    h = '<table class="num"><thead><tr><th>Level</th><th>New homes by 2041</th><th>New buildings</th><th>Homes torn down</th><th>Lots rezoned</th></tr></thead><tbody>'
    for name, r in rows:
        h += f'<tr><td>{esc(name)}</td><td><b>{n(r["zone"])}</b></td><td>{n(r["projects"])}</td><td>{n(r["replaced"])}</td><td>{r["touchedPct"]:.1f}%</td></tr>'
    return h + '</tbody></table>'
TN = [t['name'] for t in TIERS]
L_NAMES = ['3-flat', '6-flat', 'Mid-rise', 'High-rise', 'Tower at the busiest stations, high-rise elsewhere', 'Supertall downtown, tower at other busy stations, high-rise elsewhere']
sec('zoning', 'What each zoning tool adds', f'''
<p>Each table turns on one tool by itself, with every policy at its default (affordable requirement at today's 20%). "Lots rezoned" is the share of the city's buildings whose zoning goes up. Most rezoned lots never get rebuilt in 15 years, which is why the homes added are a small fraction of what the new zoning would allow.</p>
<h3>Near the L (½ mile)</h3>{ztab(list(zip(L_NAMES, M['tod'])))}
<h3>Near Metra (½ mile)</h3>{ztab(list(zip(TN[1:5], M['metra'])))}
<h3>Commercial corridors</h3>{ztab(list(zip(TN[1:5], M['corr'])))}
<h3>By neighborhood type</h3>
<p class="sub">Downtown core ({META['types'][0]} areas)</p>{ztab(list(zip(TN[1:7], M['type']['0'])))}
<p class="sub">Mixed neighborhoods ({META['types'][1]} areas)</p>{ztab(list(zip(TN[1:5], M['type']['1'])))}
<p class="sub">Single-family areas ({META['types'][2]} areas)</p>{ztab(list(zip(TN[1:5], M['type']['2'])))}
<p>Downtown adds less than its zoning suggests because downtown districts (DX, DC) already allow towers, so little of a rebuild there counts as new. Single-family areas add little because demand there is soft and few lots get rebuilt. Tools overlap: a lot near both the L and a corridor gets the higher of the two levels, so totals from two tools are less than the sum.</p>''')

# ---- policies ----
def homes(k): return M['only'][k]['total']
office = M['only']['office']
STR_L, ENT = const('STR_LISTINGS'), const('ENTIRE_SHARE')
ADU_LOTS = META['aduLots']
pol_rows = [
  ('adu', 'Coach houses and basement units everywhere', f'Eligible lots × 0.75% × (2 − 34/50) = {n(ADU_LOTS)} × 0.0075 × 1.32',
   f'{n(ADU_LOTS)} eligible lots: 1–4 homes, up to 3 stories, footprint up to 4,000 sq ft (building data). 0.75% of eligible lots over 15 years is the pilot pace {ass()}. Dropping the extra rules doubles it (the 2), less the pace the 34 wards that already allow them would see anyway (34/50) {ass()}.', homes('adu')),
  ('str', 'Limit short-term rentals', f'{n(STR_L)} listings × {pct(ENT, 1)} entire homes × 10% (precinct bans) or 50% (primary-residence rule)',
   f'Listings and entire-home share {mea()}; share returned to long-term renters {ass()}', f'{n(M["only"]["str1"]["total"])} or {n(M["only"]["str2"]["total"])}'),
  ('lots', 'Build on city-owned vacant lots', '7,100 lots × 2 homes × 50% built', f'Lot count {mea()}; a two-flat on half of them {ass()}', homes('lots')),
  ('vland', 'Close the gap on vacant lots', f'{n(META["vacantPriv"])} private vacant parcels (minus any the zoning already used) × 2 homes × 15%; rezoned projects in soft markets (demand under 0.9×) 50% more likely',
   f'Parcel count {mea()}; $150,000 per home subsidy is the Missing Middle cap {mea()}; uptake and boost {ass()}', homes('vland')),
  ('office', 'Office-to-home conversions', '141.9M sq ft × 27% with conversion potential × 10%, 25% or 50% converted by 2041 ÷ 1,026 sq ft a home',
   f'Office stock, potential share and sq ft per home {mea()}; share converted {ass()} (today\'s ~4M sq ft pipeline is about 10%)', ' / '.join(n(o['total']) for o in office)),
  ('vac', 'Empty-homes tax', '60,223 "other vacant" homes × 10% returned', f'Vacant count (ACS 2024 B25004) {mea()}; 10% returned {ass()}', homes('vac')),
  ('social', 'Triple the social housing fund', '$270M added × 6,000 homes per $100M over 20 years, counted for 15 years', f'Montgomery County\'s target pace {mea()}; applying it to Chicago {ass()}', homes('social')),
  ('mega', 'Get the megaprojects built', f'{n(sum(m["homes"] for m in MEGA))} planned homes not yet built × 50%', f'Planned homes per project {mea()}; half built by 2041 {ass()}', homes('mega')),
]
EXTRA_SRC = {'office': [['Cushman & Wakefield, Q2 2026', 'https://content.cushmanwakefield.com/api/public/content/afebd680503f4418a7c6cb0b53fb9c03'], ['CommercialCafe via WBEZ', 'https://www.wbez.org/real-estate-development/2025/04/25/office-residential-conversions-apartments-housing-downtown'], ['Sun-Times, 2026', 'https://chicago.suntimes.com/other-views/2026/08/03/building-housing-affordable-requirements-ordinance-regulations-development-lylena-estabine']]}
def psrc(k):
    if k in EXTRA_SRC: return '; '.join(a(l, u) for l, u in EXTRA_SRC[k])
    if k == 'mega': return 'Sources for each project are listed below the table'
    return srcs(k)
pr = ''.join(f'<tr><td><b>{esc(t)}</b><span class="src">{psrc(k)}</span></td><td>{f}</td><td>{i}</td><td class="r"><b>{h if isinstance(h, str) else n(h)}</b></td></tr>' for k, t, f, i, h in pol_rows)
mega_rows = ''.join(f'<tr><td>{esc(m["n"])}</td><td>{n(m["homes"])}</td><td>{esc(m["st"])}</td></tr>' for m in MEGA)

rule_rows = [
  ('build', 'BUILD Act: 2- and 3-flats', 'Every lot with 1–4 homes gets at least 3-flat zoning'),
  ('mpls', 'Do what Minneapolis did', 'Every lot with 1–4 homes gets 3-flat zoning, corridor lots get mid-rise, and the no-parking-minimum boost applies citywide'),
  ('camb', '4-story apartments on every residential lot (Cambridge)', 'Every lot with 1–4 homes gets at least 6-flat zoning'),
  ('comm', 'Housing by right on commercial land (Texas SB 840)', 'Corridor lots get at least 6-flat zoning'),
]
rr = ''.join(f'<tr><td><b>{esc(t)}</b><span class="src">{srcs(k)}</span></td><td>{f}</td><td class="r"><b>{n(M["rules"][k]["total"])}</b></td></tr>' for k, t, f in rule_rows)

boost_rows = [
  ('stair', 'Single-stair buildings', '× 1.25 on 6-flat and mid-rise projects with sites under 7,500 sq ft'),
  ('pre', 'Rein in aldermanic prerogative', '× 1.15 on every project'),
  ('permits', 'Faster permits (Cut the Tape)', '× 1.10 on every project, and homes arrive about 7 months sooner'),
  ('park', 'No parking minimums anywhere', '× 1.10 on projects not near transit (mandates near transit already ended in 2025)'),
  ('small', 'Small-lot homes (Houston)', '× 1.20 on 3-flat and 6-flat projects on lots of 5,000+ sq ft'),
]
br = ''.join(f'<tr><td><b>{esc(t)}</b><span class="src">{srcs(k)}</span></td><td>{f} {ass()}</td><td class="r"><b>{sgn(M["boost"][k]["total"] - REF["total"])}</b></td></tr>' for k, t, f in boost_rows)
ARO_L = ['10%', '20% (today)', '30%', 'None']
aro = ''.join(f'<tr><td>{l}</td><td>× {f:g}</td><td class="r">{n(M["aro"][i]["total"])}</td><td class="r">{n(M["aro"][i]["affReq"])}</td><td class="r">{n(M["aroHR"][i]["total"])}</td><td class="r">{n(M["aroHR"][i]["affReq"])}</td></tr>'
              for i, (l, f) in enumerate(zip(ARO_L, js(block('ARO_FACTOR = [', '];')))))

sec('policies', 'What each policy adds', f'''
<h3>Policies that add homes without changing the map</h3>
<p>These are simple formulas, counted citywide and phased in on the same ramp as zoning.</p>
<table class="pol"><thead><tr><th>Policy</th><th>Formula</th><th>Inputs</th><th>Homes by 2041</th></tr></thead><tbody>{pr}</tbody></table>
<details class="more"><summary>The six megaprojects</summary>
<table class="pol"><thead><tr><th>Project</th><th>Planned homes not yet built</th><th>Status</th></tr></thead><tbody>{mega_rows}</tbody></table>
<p class="srcline">Sources: {srcs('mega')}</p>
<p>The map draws each project's buildings from its own published site plan, phase by phase. Lots inside a megaproject's site leave the zoning model while the policy is on, so they aren't counted twice.</p></details>

<h3>Policies that change the zoning rules</h3>
<p>These raise the zoning on lots that meet the rule, then go through the same lot-by-lot steps as any rezoning. Homes shown are for the policy on its own, starting from today's map.</p>
<table class="pol"><thead><tr><th>Policy</th><th>What it changes</th><th>Homes by 2041</th></tr></thead><tbody>{rr}</tbody></table>

<h3>Policies that make projects more likely</h3>
<p>These multiply the chance a rezoned lot gets rebuilt (step 4 of the <a href="#lot">example</a>), so they add nothing until some land is rezoned. The homes shown are added to a reference plan: <b>mid-rise near the L, 6-flats on corridors and the BUILD Act</b>, which adds {n(REF['total'])} homes on its own.</p>
<table class="pol"><thead><tr><th>Policy</th><th>Effect on the odds</th><th>Added to the reference plan</th></tr></thead><tbody>{br}</tbody></table>
<p>The boosts are our assumptions, anchored on research cited on each card: for example, slow-approval metros see 20–25% fewer permits ({a('Mayer & Somerville', 'https://realestate.wharton.upenn.edu/wp-content/uploads/2017/03/331.pdf')}), and Buffalo's mixed-use projects built 53% fewer parking spaces once mandates ended ({a('Hess & Rehler, 2021', 'https://doi.org/10.1080/01944363.2020.1864225')}).</p>

<h3>The affordable requirement (ARO)</h3>
<p>Chicago requires 10–20% affordable homes in projects of 10+ units that need a zoning change, city land or city money ({a('City of Chicago', 'https://www.chicago.gov/city/en/sites/affordable-requirements-ordinance/home/for-developers.html')}) {law()}. The simulator applies the dial to new buildings of 10+ homes: it multiplies their odds by a factor and sets aside that share of their homes as affordable.</p>
<table class="num"><thead><tr><th>Requirement</th><th>Odds</th><th>Reference plan: homes</th><th>affordable</th><th>High-rise near the L: homes</th><th>affordable</th></tr></thead><tbody>{aro}</tbody></table>
<p>The factors are a middle estimate {ass()}. {a("Terner Center's Los Angeles model", 'https://ternercenter.berkeley.edu/wp-content/uploads/2024/04/Inclusionary-Zoning-Paper-April-2024-Final.pdf')} finds about 38% more homes with no requirement (398,800 vs. 289,000 over 10 years), but for deeper affordability (30% of median income) than Chicago's 60%. Studies of what actually happened mostly find little or no drop in total building ({a('Bento et al., 2009', 'https://scholarworks.boisestate.edu/econ_facpubs/5')}; {a('Schuetz, Meltzer & Been', 'https://www.minneapolisfed.org/-/media/files/community/2019-housing-event-series/200903_schuetz_meltzer_been_paper.pdf')}; {a('Regus, Slovin & Mukhija, 2010', 'https://planning.org/knowledgebase/resource/9162767/')}; {a('Hamilton, 2021', 'https://www.mercatus.org/research/working-papers/inclusionary-zoning-and-housing-market-outcomes')}), one found 5–8% fewer homes ({a('Means & Stringham', 'https://www.sjsu.edu/economics/docs/econ-ws/BMR.Mandates.2012.01.pdf')}), and Portland's permits fell sharply after its 2017 rule ({a('Up for Growth, 2019', 'https://upforgrowth.org/news_insights/the-cautionary-tale-of-portlands-inclusionary-housing-policy/')}; not a controlled study). The simulator doesn't model in-lieu fee revenue.</p>''')

cut_rows = [('down', 'Downzone the neighborhoods', '25%', '—'), ('pmin', 'Bring back parking minimums', '10%', '× 0.85'), ('mora', 'Moratoriums and extra review', '15%', '× 0.80, and 25% later'),
            ('rentc', 'Rent control, including new buildings', '30%', '× 0.60 on buildings of 3+ homes'), ('xfer', 'Mansion tax on big property sales', '5%', '× 0.82 on buildings of 20+ homes')]
cr = ''.join(f'<tr><td><b>{esc(t)}</b><span class="src">{srcs(k)}</span></td><td>{b}</td><td>{f}</td><td class="r"><b>{n(M["cut"][k]["alone"]["total"])}</b></td><td class="r">{sgn(M["cut"][k]["ref"]["total"] - REF["total"])}</td></tr>' for k, t, b, f in cut_rows)
sec('cuts', 'Policies that cut supply', f'''
<p>These are in the simulator to show what not to do. Each cuts a share of the ~{n(PACE)} homes a year Chicago builds anyway, and some also lower the odds for rezoned projects. All the shares are our assumptions, anchored on the research on each card. When several are on, the cuts combine by multiplying (two 10% cuts make 19%, not 20%).</p>
<table class="pol"><thead><tr><th>Policy</th><th>Cut to homes built anyway</th><th>Odds for rezoned projects</th><th>On its own</th><th>On the reference plan</th></tr></thead><tbody>{cr}</tbody></table>
<p>So a plan's total can go below zero. All five together: {n(M['cut']['all']['total'])} homes.</p>''')

rent = M['rent']
rent_rows = ''.join(f'<tr><td>{n(h)}</td><td>{pct(h / STOCK, 1)}</td><td>${n(lo)}</td><td>${n(hi)}</td></tr>' for h, lo, hi in rent['at'])
sec('other', 'Rent, affordable homes, jobs and taxes', f'''
<h3>Rent</h3>
<p>Rent with no change grows 3.4% a year ({a('CoStar via Matthews', 'https://www.matthews.com/market_insights/chicago-il-multifamily-market-report-q4-2025')}) from the $1,440 median gross rent ({a('Census ACS 2020–24', 'https://www.census.gov/quickfacts/fact/table/chicagocityillinois/PST120223')}), to ${n(rent['base'])} in 2041. With a plan:</p>
<div class="eq small"><span><b>rent with plan</b></span><i>=</i><span><b>rent with no change × (1 + new homes ÷ {n(STOCK)})<sup>−e</sup></b></span></div>
<p>{n(STOCK)} is Chicago's housing stock ({a('Census ACS 2024', 'https://data.census.gov/table/ACSDT1Y2024.B25002?g=160XX00US1714000')}). Estimates of e differ tenfold, so the simulator shows a range. The cautious end, e = 0.19, is the headline ({a('Mense, 2025', 'https://eprints.lse.ac.uk/127192/')}), though it measures a rise in the year's new homes, not in all homes, so it likely understates the effect. The strong end, e = 2, comes from stock-based estimates that put the demand elasticity around −0.4 to −0.5 ({a('Lauster & von Bergmann, 2024', 'https://doodles.mountainmath.ca/posts/2024-04-11-what-if-recent-apartment-buildings-in-vancouver-were-20-taller/')}).</p>
<table class="num"><thead><tr><th>New homes by 2041</th><th>Share of today's homes</th><th>Median rent in 2041, cautious</th><th>strong</th></tr></thead><tbody>
<tr><td>None</td><td>—</td><td>${n(rent['base'])}</td><td>${n(rent['base'])}</td></tr>{rent_rows}</tbody></table>
<h3>Affordable homes</h3>
<p>Counted from three places: the affordable requirement on new buildings of 10+ homes (its share of each building), 30% of social-housing homes (Montgomery County's minimum), and 20% of megaproject homes (the share Foundry Park, the 1901 Project and Bronzeville Lakefront commit to). Other policies' homes aren't counted as affordable, though some would be.</p>
<h3>Jobs and local taxes</h3>
<p>Per 100 new apartments: 161 local jobs and $2.2M in local revenue the first year, then 44 jobs and $503,000 a year ({a('NAHB, 2015 dollars', 'https://www.nahb.org/-/media/NAHB/news-and-economics/docs/housing-economics/economic-impact/economic-impact-local-area-2015.pdf')}). That counts revenue to every local government, not just the city, and leaves out the cost of serving new residents.</p>
<h3>Transit riders</h3>
<p>One commuter per new home within ½ mile of the L or Metra, 37.9% of them by train or bus ({a("Chicago's ETOD study, 2020", 'https://www.chicago.gov/content/dam/city/sites/etod/Pdfs/ETOD-Appendix-C-9-13-20.pdf')}), two rides a workday for 250 days, at $1.15 of fare collected per ride (CTA's 2026 budget: about $364M over 317M rides).</p>''')

sec('checks', 'How we check it', f'''
<ul>
<li><b>Rebuild rates</b> come from matching 2013–2025 permits to real buildings; the match finds 87% of known teardown-rebuilds, and the rates are corrected for the rest.</li>
<li><b>The "built anyway" pace</b> ({n(PACE)} a year) is within 1% of our own <a href="/progress/homes/">permit tracker</a>, which reads every city new-construction permit since 2006. Its 2010–2025 total is 99% of the Census Building Permits Survey, and when 120 permits it had never been tuned on were read one by one, it had 115 exactly right.</li>
<li><b>"Illegal to build today"</b> flags were checked against Cook County Assessor lot sizes and apartment counts. Of the flags we could check against a real lot, 21% turned out legal and were cleared, and 13% of unflagged buildings turned out illegal and were added.</li>
<li><b>Drawn buildings</b> match the homes counted: floor area is within 1–2% of homes × 1,026 sq ft at every level.</li>
<li><b>Our own re-checks.</b> We went back through the sources, constants and code in October, November and December 2026, using AI tools for much of the reading and recalculating. Fixes are in the code's history. No outside expert or agency has reviewed the model yet, and we'd welcome one.</li>
<li><b>The numbers on this page</b> are produced by loading the simulator itself and running each scenario through its code, not by a separate spreadsheet.</li>
</ul>''')

# ---- sensitivity ----
SENS = [('lift1', 'Rezoning doesn\'t raise the odds at all (× 1 instead of × 1.5)'), ('lift2', 'Rezoning doubles the odds (× 2)'),
        ('nolift_low', 'Chicago\'s measured rebuild rates are 25% lower'), ('flatdemand', 'Every neighborhood gets the average-demand rebuild rate (no hot or soft markets)'),
        ('lot15', 'Lots are 1.5× the footprint instead of 2×'), ('nolegal', 'Credit every rebuilt home, even ones already allowed today'),
        ('net', 'Only rebuilds that added homes count toward the measured rate'), ('only4', 'Buildings with 5 or more homes are never rebuilt'),
        ('ease1', 'Empty lots are no more likely to be built than occupied ones'), ('noassembly', 'No land assembly: every lot builds on its own')]
def ch(x, base): v = round((x / base - 1) * 100); return f'{n(x)} <span class="d">({"+" if v > 0 else "−" if v < 0 else ""}{abs(v)}%)</span>'
for k_ in ('net', 'only4'): M['sens'][k_] = {'hr': {'total': CK[k_]['hr']}, 'ref': {'total': CK[k_]['ref']}}
sr = ''.join(f'<tr><td>{esc(t)}</td><td class="r">{ch(M["sens"][k]["hr"]["total"], HR["total"])}</td><td class="r">{ch(M["sens"][k]["ref"]["total"], REF["total"])}</td></tr>' for k, t in SENS)
sec('assumptions', 'Our assumptions, and what happens if they\'re wrong', f'''
<p>These are the judgment calls. Each is labeled wherever it's used in the simulator. The table shows how the totals move if the biggest ones are off, for two plans: high-rise near the L ({n(HR['total'])} homes) and the reference plan from above ({n(REF['total'])}).</p>
<table class="num"><thead><tr><th>If instead…</th><th>High-rise near the L</th><th>Reference plan</th></tr></thead><tbody>{sr}</tbody></table>
<p><b>Luck of the draw.</b> Which lots rebuild comes from one fixed set of random numbers. We reran both plans with {len(CK['draws'])} other sets: high-rise near the L came out between {n(min(DH))} and {n(max(DH))} (the simulator's {n(HR['total'])} is at the high end, about {round((HR['total'] / (sum(DH) / len(DH)) - 1) * 100)}% above their average), and the reference plan between {n(min(DR))} and {n(max(DR))}. Read any total as good to within a few percent at best, before the bigger uncertainties above.</p>
<p>The full list:</p>
<ul class="tight">
<li>Rezoning raises a lot's measured rebuild odds by half (× {LIFT:g}).</li>
<li>Lot size is twice the building's footprint, between 2,000 and 40,000 sq ft.</li>
<li>Chicago's share of the region's shortage is its share of the region's homes ({pct(SHARE, 1)}), and the shortage keeps growing at 2023–2024's pace.</li>
<li>The 6-flat level is capped at 6 homes on a standard lot; tower and supertall use about 900 sq ft of floor area per home; tower and supertall homes together are capped at 97,500 by 2041.</li>
<li>Land assembly: the site sizes and widths in the table above, up to 10 lots on one block face.</li>
<li>An empty lot is 1.5× as likely to be built; each vacant parcel is one standard lot.</li>
<li>Build timing ramps up: about 6% in years 1–2, 68% in years 3–10, 26% after.</li>
<li>Every policy multiplier, share and uptake rate marked {ass()} above.</li>
<li>Rent: a range from e = 0.19 to e = 2, with the headline at the cautious end.</li>
<li>Trends are held flat for 15 years: the "built anyway" pace, rent growth (3.4%) and wage growth (3.2%).</li>
</ul>''')

sec('realistic', 'How the totals compare with what Chicago builds', f'''
<p>Two plans, spread evenly over 15 years, next to the city's own permits. Plan homes come on top of the ~3,916 a year built anyway.</p>
<table class="num"><thead><tr><th></th><th>Homes a year</th><th>New buildings with 10+ homes a year</th></tr></thead><tbody>
<tr><td>Chicago permits, 2019–2025 (our tracker)</td><td>{n(min(TY.values()))} to {n(max(TY.values()))}</td><td>{min(TB.values())} to {max(TB.values())}</td></tr>
<tr><td>High-rise near the L</td><td>+{n(HR['total'] / 15)}</td><td>+{round(CK['sizes']['hr']['big10'] / 15)}</td></tr>
<tr><td>Reference plan</td><td>+{n(REF['total'] / 15)}</td><td>+{round(CK['sizes']['ref']['big10'] / 15)}</td></tr>
</tbody></table>
<p>So these plans assume Chicago would start roughly {round(CK['sizes']['hr']['big10'] / 15 / (sum(TB.values()) / len(TB)))} to {round(CK['sizes']['ref']['big10'] / 15 / (sum(TB.values()) / len(TB)))} times as many bigger buildings as it does now, on top of today's. The builders, lenders and tenants for that aren't guaranteed, and the simulator doesn't test for them. Treat the mid-rise and taller totals as high-end estimates, not forecasts.</p>''')

sec('notmodeled', 'What it leaves out', '''
<ul>
<li><b>Construction costs and interest rates.</b> Zoning makes a building legal; it doesn't make it pencil. The rebuild odds come from 2013–2025, so they reflect that period's costs and rates, not a future with cheaper or dearer money.</li>
<li><b>Where demand goes.</b> Each neighborhood's demand is fixed. In reality, building a lot in one area could pull demand from another, and new transit could raise demand nearby.</li>
<li><b>Limits on absorption.</b> Apart from the downtown tower cap, the simulator doesn't limit how fast the market could fill new homes.</li>
<li><b>Landmarks.</b> Parks, museums and named non-residential landmarks are left alone, but homes in landmark buildings and landmark districts can be rebuilt in the simulation. In reality the city's landmarks commission would review them.</li>
<li><b>Height, floor-area, setback and parking rules</b> beyond what's described above; the zoning levels use homes per lot only.</li>
<li><b>Schools, transit and water capacity, traffic,</b> and displacement beyond the homes directly torn down.</li>
<li><b>Homes in buildings built after 2013,</b> and the details of planned developments (PDs), which are counted as allowing no homes by right.</li>
<li><b>Money:</b> the cost of subsidies (except a rough figure for vacant-lot gap financing), in-lieu fees, and what new residents cost to serve.</li>
</ul>''')

sec('code', 'Run it yourself', f'''
<p>The simulator's code and data are public. Everything on this page can be traced to these files:</p>
<ul>
<li>{a('housing/index.html', GH + 'housing/index.html')}: the whole model. Constants are at the top of the script; <code>compute()</code> does the lot-by-lot steps, <code>policyHomes()</code> the policy formulas and <code>totals()</code> the sum.</li>
<li>{a('tools/calibrate_rebuild.py', GH + 'tools/calibrate_rebuild.py')}: measures the rebuild rates from city permits.</li>
<li>{a('tools/prep_legal.py', GH + 'tools/prep_legal.py')}: how many homes today's zoning allows on each lot.</li>
<li>{a('tools/prep.py', GH + 'tools/prep.py')}, {a('tools/prep_extra.py', GH + 'tools/prep_extra.py')}, {a('tools/prep_fresh.py', GH + 'tools/prep_fresh.py')}: build the building data from the city and county files.</li>
<li>{a('tools/housing/', GH + 'tools/housing/')}: the scripts that run the scenarios on this page and write it.</li>
</ul>
<p>Found a mistake? Use the Feedback button or email <a href="mailto:hello@shapechicago.city">hello@shapechicago.city</a>.</p>''')

# ---- page ----
about = open(f'{ROOT}/about/index.html').read()
head_links = re.search(r'<link rel="icon".*?\n', about).group(0)
header = re.search(r'<header class="sc-head">.*?</header>', about, re.S).group(0)
import sys; sys.path.insert(0, f'{ROOT}/tools/site'); from nav import nav_for, NAV_RE
header = NAV_RE.sub(lambda m: nav_for('/housing/math/'), header, count=1)
toc = ''.join(f'<li><a href="#{i}">{esc(t)}</a></li>' for i, t, _ in S)
body = ''.join(f'<section class="sc-card" id="{i}"><h2>{esc(t)}</h2>{b}</section>\n' for i, t, b in S)
def labels(m):
    t = m.group(0); hs = [re.sub(r'<[^>]+>', '', h) for h in re.findall(r'<th>(.*?)</th>', t)]
    def row(r):
        i = [0]
        def td(c):
            k = i[0]; i[0] += 1
            return c.group(0) if k == 0 or k >= len(hs) or not hs[k] else c.group(0).replace('<td', f'<td data-l="{html.escape(hs[k])}"', 1)
        return re.sub(r'<td[^>]*>', td, r.group(0))
    return re.sub(r'<tr>.*?</tr>', row, t, flags=re.S)
body = re.sub(r'<table class="pol">.*?</table>', labels, body, flags=re.S)
body = re.sub(r'(<table(?! class="pol")[^>]*>.*?</table>)', r'<div class="tablewrap">\1</div>', body, flags=re.S)
upd = datetime.date.fromisoformat(CHECKED)
MON = ['Jan.', 'Feb.', 'March', 'April', 'May', 'June', 'July', 'Aug.', 'Sept.', 'Oct.', 'Nov.', 'Dec.'][upd.month - 1]

CSS = '''
*{box-sizing:border-box}
html,body{margin:0;background:var(--sc-page,#f3f5f7)}
body{font-family:var(--sc-font);color:var(--sc-ink);-webkit-font-smoothing:antialiased}
a{color:var(--sc-navy)}
:focus-visible{outline:2px solid var(--sc-navy);outline-offset:2px}
.sc-head{position:relative;padding-left:max(20px,env(safe-area-inset-left));padding-right:max(20px,env(safe-area-inset-right))}
main.mth{max-width:920px;margin:0 auto;padding:40px max(24px,env(safe-area-inset-left)) 64px}
.mth h1{font-size:40px;line-height:1.08;letter-spacing:-.03em;font-weight:600;margin:0 0 10px}
.mth .acts{display:flex;gap:10px;flex-wrap:wrap;margin:16px 0 0}
.mth h2{font-size:24px;letter-spacing:-.02em;font-weight:600;margin:0 0 12px}
.mth h3{font-size:17px;font-weight:600;margin:22px 0 8px}
.mth p,.mth li{font-size:16px;line-height:1.6;color:var(--sc-ink2)}
.mth p{margin:0 0 12px} .mth ul,.mth ol{margin:0 0 14px;padding-left:22px} .mth li{margin-bottom:6px}
.mth ul.tight li{margin-bottom:3px}
.mth b{color:var(--sc-ink);font-weight:600}
.mth p.sub{font-size:14px;color:var(--sc-mute);margin:14px 0 4px;font-weight:600}
.steps li{margin-bottom:10px}
.mth table{width:100%;border-collapse:collapse;margin:6px 0 16px;font-size:14.5px;line-height:1.45}
.mth th{text-align:left;font-weight:600;color:var(--sc-mute);font-size:13px;padding:8px 10px;border-bottom:1px solid var(--sc-line2,#d5dbe2);vertical-align:bottom}
.mth td{padding:9px 10px;border-bottom:1px solid var(--sc-line);vertical-align:top;color:var(--sc-ink2)}
.mth td.r,.mth table.num td:not(:first-child),.mth table.num th:not(:first-child){text-align:right;font-variant-numeric:tabular-nums;white-space:nowrap}
.mth td .src{display:block;font-size:12.5px;color:var(--sc-mute);margin-top:3px}
.mth td .src a{color:var(--sc-mute)}
.mth .d{color:var(--sc-mute);font-weight:400}
.tag{display:inline-block;font-size:11.5px;font-weight:600;line-height:1;padding:4px 7px;border-radius:999px;white-space:nowrap;vertical-align:1px}
.tag.as{background:#fff2d6;color:#7a4b00}
.tag.me{background:#e5f2e8;color:#1e5e32}
.tag.lw{background:#e6eef9;color:#20477d}
.eq{display:flex;align-items:stretch;gap:10px;flex-wrap:wrap;margin:6px 0 18px}
.eq span{flex:1 1 150px;background:var(--sc-page,#f3f5f7);border-radius:12px;padding:12px 14px;font-size:13.5px;line-height:1.4;color:var(--sc-mute)}
.eq span b{display:block;font-size:24px;letter-spacing:-.02em;color:var(--sc-ink);margin-bottom:2px}
.eq.small span b{font-size:16px}
.eq i{align-self:center;font-style:normal;font-size:22px;color:var(--sc-mute)}
details.more{margin:4px 0 14px} details.more summary{cursor:pointer;font-weight:600;color:var(--sc-navy);font-size:15px}
.mth code{font-size:14px;background:var(--sc-page,#f3f5f7);padding:1px 5px;border-radius:5px}
.tablewrap{overflow-x:auto;margin:0 -2px}
.srcline{font-size:13px !important;color:var(--sc-mute) !important}.srcline a{color:var(--sc-mute)}
@media screen and (max-width:720px){
  main.mth{padding:28px 12px 48px} .mth h1{font-size:32px}
  .mth table{font-size:13.5px} .mth th,.mth td{padding:7px 6px}
  .mth table.pol thead{display:none} .mth table.pol tr{display:block;border-bottom:1px solid var(--sc-line);padding:8px 0}
  .mth table.pol td{display:block;border:0;padding:3px 4px;text-align:left !important;white-space:normal !important}
  .mth table.pol td:first-child{font-size:15px;color:var(--sc-ink)} .mth table.pol td:empty{display:none}
  .mth table.pol td[data-l]::before{content:attr(data-l) ": ";font-weight:600;color:var(--sc-mute);font-size:12.5px}
  .eq i{display:none}
}
@media print{
  .sc-head,.sc-foot,.acts,.toc,[data-sc-foot],.sc-skip{display:none !important}
  html,body{background:#fff} main.mth{padding:0;max-width:none}
  .mth section{border:0;padding:0;margin:0 0 18px;break-inside:auto}
  .mth h2{break-after:avoid;border-top:1px solid #ccd;padding-top:12px}
  .mth table{font-size:11.5px} .mth p,.mth li{font-size:12.5px} tr{break-inside:avoid}
  details.more{display:block} details.more>*{display:block}
  a{color:inherit} .mth td .src a{color:#555}
  .printurl{display:block !important}
}
.printurl{display:none;font-size:12px;color:#555;margin:0 0 14px}
'''

page = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
{head_links}<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>How the housing numbers work · Shape Chicago</title>
<meta name="description" content="Every calculation in the Shape Chicago housing simulator, step by step, with sources and the assumptions labeled.">
<meta property="og:image" content="https://shapechicago.city/shape/art/og-housing.jpg">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#ffffff">
<link rel="canonical" href="https://shapechicago.city/housing/math/">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Instrument+Sans:wght@400;500;600;700&display=swap">
<link rel="stylesheet" href="/shape/shape.css">
<script src="/shape/shape.js" defer></script>
<style>{CSS}</style>
</head>
<body>
{header}
<main class="sc-main sc-rail mth">
<div class="sc-pghead"><div><p class="sc-trail"><a href="/">Home</a> › <a href="/housing/">Housing simulator</a> › How the numbers work</p><h1>How the housing numbers work</h1>
<p class="sc-lede">Every calculation in the housing simulator, in order, with where each number comes from. Inputs taken from data are marked {mea()}, rules from the zoning code {law()}, and judgment calls {ass()}.</p>
<p class="sc-updated">Numbers produced from the simulator's code on {MON} {upd.day}, {upd.year}.</p>
<p class="printurl">shapechicago.city/housing/math/ · Not affiliated with the City of Chicago.</p>
<div class="acts"><a class="sc-btn primary" href="/housing/">Open the housing simulator</a><a class="sc-btn" href="/housing/math/how-the-housing-numbers-work.pdf" download>Download as PDF</a></div></div><img class="sc-pgart" src="/shape/art/housing.webp" alt="" decoding="async"></div>
<nav class="toc" aria-label="On this page"></nav>
<div class="sc-body">
{body}</div>
</main>
<footer class="sc-foot" data-sc-foot>Not affiliated with the City of Chicago.</footer>
</body>
</html>
'''
os.makedirs(f'{ROOT}/housing/math', exist_ok=True)
open(f'{ROOT}/housing/math/index.html', 'w').write(page)
print('wrote housing/math/index.html', len(page))
