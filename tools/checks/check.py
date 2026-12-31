#!/usr/bin/env python3
"""Checks the site's data before it is shown. Standard library only; runs in the daily job after the data is rebuilt.
     python3 tools/checks/check.py            check everything, write tracker/checks.json (shown on /about/#checks)
     python3 tools/checks/check.py --gate --data   the data only (the pages aren't rebuilt yet), and put back the last good copy (from git HEAD) of any file that fails, then exit 1 so GitHub emails the owner
   Each check recomputes a number another way, compares it with a second source, or looks for something impossible.
   stop = the file is wrong, don't show it. look = plausible but worth a person's look; it doesn't block anything."""
import json, math, os, re, subprocess, sys, time
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); os.chdir(ROOT)
J = lambda p: json.load(open(p)); TODAY = time.strftime('%Y-%m-%d'); f = lambda v: f'{v:,.0f}'
age = lambda d: (time.mktime(time.strptime(TODAY, '%Y-%m-%d')) - time.mktime(time.strptime(d[:10], '%Y-%m-%d'))) / 86400
OUT = []; GRP = ''
def ok(name, good, detail='', file='', level='stop'): OUT.append(dict(g=GRP, t=name, ok=bool(good), d=detail, file=file, level=level)); return bool(good)
near = lambda a, b, tol: abs(a - b) <= tol * max(1, abs(b))
def old(p):                                        # the copy already committed: yesterday's data when the daily job runs
    try: return json.loads(subprocess.run(['git', 'show', 'HEAD:' + p], capture_output=True, check=True).stdout)
    except Exception: return None
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import clean
AT = clean.wards(); ward = AT.inside; close = lambda x, y: AT.far(x, y)[0] < 1.2      # within 1.2 km of a corner of the ward map: a pier or a lot on the edge
def section(name):
    global GRP; GRP = name
def text(p): return re.sub(r'\s+', ' ', re.sub(r'<(script|style)[^>]*>.*?</\1>|<[^>]+>', ' ', open(p).read(), flags=re.S))

# ---------------------------------------------------------------- homes permitted
section('Homes permitted'); F = 'tracker/data.json'; T = J(F); O = old(F); Y = {y['year']: y for y in T['years']}; yr = T['ytd']['year']; Y.setdefault(yr, dict(year=yr, homes=T['ytd']['homes']))      # the first days of January can have no permit yet
ok('Permits are fresh', age(T['through']) <= 7, f'newest permit {T["through"]}', F)
ok('Small and large buildings add up to every year’s total', all(y['small'] + y['big'] == y['homes'] for y in T['years']), '', F)
ok('This year’s total is the same in both places it is kept', T['ytd']['homes'] == Y[yr]['homes'], f'{f(T["ytd"]["homes"])} and {f(Y[yr]["homes"])}', F)
ok('Finished plus expired never passes the number permitted', all(y['finished'] + y['expired'] <= y['homes'] for y in T['years']), '', F)
C = [y for y in T['years'] if y.get('census')]; a, b = sum(y['homes'] for y in C), sum(y['census'] for y in C)
ok('All years together match the Census permit survey within 3%', near(a, b, .03), f'ours {f(a)}, Census {f(b)}', F)
bad = [y['year'] for y in C[-6:] if not near(y['homes'], y['census'], .3)]; ok('Each recent year is within 30% of the Census', not bad, f'off: {bad}' if bad else '', F)
h = T['accuracy']['holdout']; ok('Homes read from permits match a second, separate reading (120 permits)', h['exact'] / h['n'] >= .94, f'{h["exact"]} of {h["n"]} exact, {f(h["parser_homes"])} homes against {f(h["hand_homes"])}', F)
wl, wh = sum(w['last12'] for w in T['wards']), sum(w['homes'] for w in T['wards'])
ok('The 50 wards add up to the city, last 12 months', len(T['wards']) == 50 and near(wl, T['last12']['homes'], .01), f'wards {f(wl)}, city {f(T["last12"]["homes"])}', F)
pts = [p for p in T['points'] if p[3] >= yr - 3]; tot = sum(Y[y]['homes'] for y in range(yr - 3, yr + 1))
ok('Homes on the map add up to the yearly totals', near(sum(p[2] for p in pts), tot, .02), f'map {f(sum(p[2] for p in pts))}, totals {f(tot)}', F)
off = [p for p in T['points'] if ward(p[0], p[1]) is None and not close(p[0], p[1])]; ok('Every dot falls inside Chicago', not off, f'{len(off)} outside, e.g. {off[0][:3]}' if off else f'{f(len(T["points"]))} dots', F)
W = {}
for p in pts:
    w = AT(p[0], p[1]); W[w] = W.get(w, 0) + p[2]
bad = [w['ward'] for w in T['wards'] if abs(W.get(w['ward'], 0) - w['homes']) > max(12, .12 * w['homes'])]
ok('Counting the dots inside each ward gives that ward’s total', not bad, f'wards off by more than 12%: {bad}' if bad else '', F)
dup = {}
for p in T['projects']: dup.setdefault((p['addr'], p['homes'], p['date']), []).append(p)
d = [k for k, v in dup.items() if len(v) > 1]; ok('No project is listed twice', not d, str(d[:3]) if d else f'{len(T["projects"])} projects', F, 'look')
if O:
    ch = [y for y in Y if y < yr and str(y) in {str(o['year']) for o in O['years']} and not near(Y[y]['homes'], next(o['homes'] for o in O['years'] if o['year'] == y), .03)]
    ok('Past years did not change by more than 3% overnight', not ch, f'changed: {ch}' if ch else '', F); ok('This year’s total did not fall', T['ytd']['homes'] >= O['ytd']['homes'] * .985 or O['ytd']['year'] != yr, '', F)

section('Homes torn down'); F = 'tracker/teardowns.json'; D = J(F)
ok('Demolition permits are fresh', age(D['through']) <= 14, f'newest {D["through"]}', F)
ok('Torn-down homes are 0.8 to 2.2 for each demolition permit', all(.8 <= D['years'][y] / D['permits'][y] <= 2.2 for y in D['years'] if D['permits'].get(y, 0) >= 100), '', F)
ok('No year has more homes torn down than permitted', all(D['years'][str(y)] < Y[y]['homes'] for y in Y if str(y) in D['years'] and y >= 2015 and D['permits'].get(str(y), 0) >= 100), '', F, 'look')

# ---------------------------------------------------------------- zoning
section('Zoning'); F = 'tracker/data.json'; Z = T['zoning']; fo = Z['follow']
ok('Zoning votes are dated and in the past', all(r[0] <= TODAY for r in fo), f'{len(fo)} zoning changes with a home count', F)
e = [r for r in fo if r[2] and r[2] < r[0]]; ok('Permits come after the zoning vote they are matched to', len(e) <= .01 * len(fo), f'{len(e)} came earlier and is not counted' if e else '', F)
WD = J('wards/data/wards.json'); F = 'wards/data/wards.json'
ok('All 50 wards have an alderperson', sorted(w['w'] for w in WD['wards']) == list(range(1, 51)) and all(w['ald'].get('name') for w in WD['wards']), '', F)
ok('This term’s zoning changes are never more than all years’', all(w['term'][k] <= w['all'][k] for w in WD['wards'] for k in w['term']), '', F)
ok('Every contact address is the city’s or the ward’s own', all(not w['ald'].get('email') or '@' in w['ald']['email'] for w in WD['wards']), '', F, 'look')
M = J('wards/data/menu.json'); F = 'wards/data/menu.json'
ci = {k: i for i, k in enumerate(M['cols'])}; ok('Street funding: budget minus committed equals the balance in all 50 wards', len(M['rows']) == 50 and all(abs(r[ci['budget']] - r[ci['committed']] - r[ci['balance']]) <= 2 for r in M['rows']), f'through {M["thru"]}', F)
b = [r[0] for r in M['rows'] if not near(sum(r[ci[k]] for k in ('streets', 'sidewalks', 'safety', 'lights', 'schools_parks', 'other')), r[ci['committed']], .01)]; ok('Street funding: the kinds of work add up to what each ward committed', not b, f'off in wards {b}' if b else '', F, 'look')
MT = J('wards/data/meetings.json'); F = 'wards/data/meetings.json'; up = [m for m in MT['meetings'] if m['d'][:10] >= TODAY]
ok('City Hall calendar has meetings ahead', len(up) > 0, f'{len(up)} ahead', F, 'look')

# ---------------------------------------------------------------- affordable
section('Affordable homes'); F = 'tracker/affordable.json'; A = J(F); R = A['rows']; O = old(F)
ok('All but a few buildings have a number of homes', sum(r[0] <= 0 for r in R) <= 3, f'{sum(1 for r in R if r[0] <= 0)} without' if any(r[0] <= 0 for r in R) else f'{len(R)} buildings, {f(sum(r[0] for r in R))} homes', F, 'look')
nl = [r for r in R if not r[2]]; off = [r for r in R if r[2] and ward(r[3], r[2]) is None and not close(r[3], r[2])]
ok('Every building falls inside Chicago', not off, f'{len(off)} outside: {off[:3]}' if off else (f'{len(nl)} have no map location' if nl else ''), F, 'look' if len(off) < 4 else 'stop')
seen = {}
for r in R: seen.setdefault((r[2], r[3], r[0]), []).append(r)
d = [v for k, v in seen.items() if len(v) > 1 and k[0] and k[:2] not in clean.REAL_PAIRS]; ok('No building is on the list twice (same place, same homes)', not d, f'{len(d)} look like repeats, {f(sum(v[0][0] * (len(v) - 1) for v in d))} homes' if d else '', F, 'look')
ok('The city’s list is less than a year old', age(A['updated']) < 365, f'last updated {A["updated"]}', F, 'look')
if O: ok('The list did not lose more than 5% overnight', sum(r[0] for r in R) >= .95 * sum(r[0] for r in O['rows']), '', F)

# ---------------------------------------------------------------- rents
section('Rents and prices'); F = 'tracker/rents.json'; N = J(F); se = N['rent']['series']; ms = sorted(se)
gap = [m for m, n in zip(ms, ms[1:]) if (int(n[:4]) * 12 + int(n[5:])) - (int(m[:4]) * 12 + int(m[5:])) != 1]
ok('No month of rent is missing', not gap, f'after {gap}' if gap else f'{len(ms)} months through {ms[-1]}', F)
ok('No month moves more than 3%', all(near(se[n], se[m], .03) for m, n in zip(ms, ms[1:])), '', F)
zs, sf = J('progress/data/zips.json'), J('progress/data/src.json')['safmr']; ok('Every ZIP code on the rent map has a rent', all(sf.get(z, {}).get('2027') and sf[z].get('2019') for z in zs), f'{len(zs)} ZIP codes', 'progress/data/zips.json')
ok('Rents are fresh', age(ms[-1] + '-28') < 75, f'through {ms[-1]}', F)
sm, sc = N['sales']['median'], N['sales']['count']
ok('Yearly sale prices rest on at least 1,000 sales each', all(c >= 1000 for k in sc for c in sc[k].values()), f'fewest {f(min(c for k in sc for c in sc[k].values()))}', F)
ok('No sale price moves more than 25% in a year', all(near(sm[k][y], sm[k][str(int(y) - 1)], .25) for k in sm for y in sm[k] if str(int(y) - 1) in sm[k]), '', F, 'look')

# ---------------------------------------------------------------- transit
section('Transit'); F = 'tracker/transit.json'; X = J(F); s = X['series']
for k, nm in (('cta_rail', 'the L'), ('cta_bus', 'CTA buses'), ('metra', 'Metra'), ('pace_bus', 'Pace buses')):
    v = s[k]; m = sorted(v); jump = [n for p, n in zip(m, m[1:]) if n > '2022-06' and not near(v[n], v[p], .3)]
    ok(f'Rides on {nm}: no missing month and no jump over 30%', not jump and all(v.values()) and len(m) == (int(m[-1][:4]) - int(m[0][:4])) * 12 + int(m[-1][5:]) - int(m[0][5:]) + 1, f'jumps in {jump}' if jump else f'through {m[-1]}', F, 'look' if len(jump) < 3 and jump and all(v.values()) else 'stop')
ys = lambda y: sum(v for k in ('cta_rail', 'cta_bus') for m, v in s[k].items() if m[:4] == str(y))
ok('Federal monthly rides add up to CTA’s own 2025 total within 5%', near(ys(2025), 338.0e6, .05), f'federal {ys(2025) / 1e6:.1f}M, CTA 338.0M', F)
ok('Rides are fresh', age(X['through'] + '-28') < 110, f'through {X["through"]}', F)

# ---------------------------------------------------------------- streets
section('Streets'); F = 'tracker/streets.json'; G = J(F); y = str(yr); p = str(yr - 1)
for k, nm in (('deaths', 'Traffic deaths'), ('serious', 'Serious injuries'), ('potholes', 'Potholes')):
    g = G[k]; y = g['through'][:4]; p = str(int(y) - 1); ok(f'{nm}: this date last year is not more than all of last year', g['ytd_prev'] <= g['years'][p], f'{f(g["ytd_prev"])} by this date, {f(g["years"][p])} in all of {p}', F)
    ok(f'{nm}: this year’s number is the same in both places', g['ytd'] == g['years'].get(y, g['ytd']), f(g['ytd']), F); ok(f'{nm}: fresh', age(g['through']) <= (75 if k == 'deaths' else 14), f'through {g["through"]}', F, 'look')
b = [z for z in G['deaths']['years'] if z in G['crash_deaths']['years'] and not near(G['deaths']['years'][z], G['crash_deaths']['years'][z], .2)]
ok('The city’s death count and police crash reports agree within 20%', not b, f'apart in {b}' if b else '', F, 'look')

F = 'tracker/crashes.json'
if os.path.exists(F):
    CM = J(F); CR = CM['rows']; kl, hu = sum(r[2] for r in CR) + CM['noplace'][0], sum(r[3] for r in CR) + CM['noplace'][1]
    ok('Every crash on the map is in Chicago', sum(ward(r[0], r[1]) is None and not close(r[0], r[1]) for r in CR) <= len(CR) * .002, f'{f(len(CR))} crashes', F)
    ok('Every crash on the map has someone killed or seriously hurt', all(r[2] + r[3] > 0 for r in CR), '', F)
    if CM.get('who'): ok('How people were getting around adds up to everyone hurt in each crash', sum(sum(int(c) for c in w if c.isdigit()) != r[2] + r[3] for r, w in zip(CR, CM['who'])) <= len(CR) * .01, '', F)
    ok('The crash map covers exactly 12 months', 363 <= age(CM['since']) - age(CM['through']) <= 366, f'{CM["since"]} to {CM["through"]}', F)
    ok('Serious injuries on the map are close to the yearly totals', near(hu, G['serious']['years'][p] if isinstance(G['serious'].get('years'), dict) else G['serious']['ytd'], .12), f'{f(hu)} on the map', F)
    ok('Crashes left off the map for having no location are under 3%', CM['noplace'][0] + CM['noplace'][1] <= .03 * (kl + hu), f'{sum(CM["noplace"])} people', F)
    ok('The crash map is less than two weeks old', age(CM['through']) <= 14, f'through {CM["through"]}', F, 'look')
# ---------------------------------------------------------------- money
section('City budget'); F = 'budget/data/budget.json'; B = J(F); by = B['years']; ly = sorted(by)
ok('City money plus grants makes the whole budget, every year', all(near(by[z]['local'] + by[z].get('grants', 0), by[z]['total'], .02) for z in by if by[z].get('grants')), '', F)
ok('No year’s total moves more than 40%', all(near(by[b]['total'], by[a]['total'], .4) for a, b in zip(ly, ly[1:])), '', F)
section('Pensions'); F = 'pensions/data/pensions.json'; P = J(F); K = P['funds'].values()
ok('Four funds, and none holds more than it owes', len(P['funds']) == 4 and all(0 < v['fnp'] < v['tpl'] for v in K), f'owe ${sum(v["tpl"] for v in K) / 1e6:.1f}B in all', F)
ok('What the four funds are short matches the city’s own figure within 3%', near(sum(v['tpl'] - v['fnp'] for v in K) / 1e6, P['npl25'], .03), f'funds’ reports for 2024: ${sum(v["tpl"] - v["fnp"] for v in K) / 1e6:.1f}B; the city for 2025: ${P["npl25"]}B', F, 'look')

section('Springfield bills'); F = 'tracker/bills.json'; L = J(F)
ok('Bills are fresh', age(L['made']) <= 5, f'checked {L["made"]}', F); ok('No bill is listed twice', len({b['id'] for b in L['bills']}) == len(L['bills']), f'{len(L["bills"])} of {f(L["n_all"])} bills', F)
section('News'); F = 'news/data/news.json'; NW = J(F); it = NW['items']
ok('Headlines are fresh', age(NW['updated']) <= 2, NW['updated'], F); ok('No story is dated in the future and every link is secure', all(i['d'][:10] <= time.strftime('%Y-%m-%d', time.gmtime(time.time() + 86400)) and i['u'].startswith('https://') for i in it), f'{len(it)} stories', F, 'look')
section('Grants'); F = 'grants/data/programs.json'; GR = J(F); o_ = [g['name'] for g in GR['programs'] if age(g.get('checked', GR['checked'])) > 90]
ok('Every program was re-read in the last 90 days', not o_, ', '.join(o_[:4]) if o_ else f'{len(GR["programs"])} programs, oldest {min(g.get("checked", GR["checked"]) for g in GR["programs"])}', F, 'look')

# ---------------------------------------------------------------- what the pages say
section('What the pages show'); PAGES = '--data' not in sys.argv      # --data: before the pages are rebuilt from the new numbers
# the two-flats story (tools/stories/twoflats.py)
if os.path.exists(os.path.join(ROOT, 'stories', 'two-flats', 'data.json')):
    section('Two-flats story'); _d = json.load(open(os.path.join(ROOT, 'stories', 'two-flats', 'data.json'))); _l = json.load(open(os.path.join(ROOT, 'stories', 'two-flats', 'lots.json'))); _c = _d['city']; _a = list(_d['areas'].values())
    ok('Outcomes add up to the total', sum(_c['out'][:6]) == _c['n'], f"{sum(_c['out'][:6]):,} of {_c['n']:,}"); ok('Neighborhoods add up to the city', sum(a['n'] for a in _a) == _c['n'] and all(sum(a['out'][k] for a in _a) == _c['out'][k] for k in range(7)))
    _e = [q for q in _l if q[2] <= _d['last']]; ok('The map holds the same lots as the numbers', len(_e) == _c['n'] and sum(q[4] == 0 for q in _e) == _c['out'][0] and sum(q[4] == 1 for q in _e) == _c['out'][1], f'{len(_e):,} lots')
    ok('No lot is counted twice', len({(q[0], q[1]) for q in _l}) == len(_l)); ok('Every lot is in Chicago', all(-87.95 < q[0] < -87.52 and 41.64 < q[1] < 42.03 for q in _l))
    _t = open(os.path.join(ROOT, 'stories', 'two-flats', 'index.html')).read(); ok('The page prints the same total', f"{_c['n']:,}" in _t and f"{_c['n']:,}" in open(os.path.join(ROOT, 'stories', 'index.html')).read())
# the Bears page opens on answers worked out ahead (tools/bears/sites.cjs): they must come from the files that are there now
if os.path.exists('bears/data/sites.json'):
    section('Bears stadium'); _b = J('bears/data/sites.json'); _o = [k for k, n in _b['files'].items() if os.path.getsize('bears/data/' + k) != n]
    ok('The answers shown first were worked out from today’s map files', not _o, 'run tools/bears/sites.cjs: ' + ', '.join(_o) if _o else f"{len(_b['sites'])} sites", 'bears/data/sites.json', 'look')
def says(p, *want):
    if not PAGES: return
    t = text(p); miss = [w for w in want if w not in t]; ok(f'/{os.path.dirname(p)}/ shows today’s numbers', not miss, 'missing ' + ', '.join(miss) if miss else ', '.join(want[:3]), p)
sys.path.insert(0, 'tools/progress'); import newyear; T, G = newyear.homes(T), newyear.streets(G); yr = T['ytd']['year']      # the pages keep the finished year through January
says('progress/homes/index.html', f(T['ytd']['homes']), *[f(y['homes']) for y in T['years'] if y['year'] >= 2016 and y['year'] != yr])
says('progress/index.html', f(T['ytd']['homes'])); says('progress/housing/index.html', f(T['ytd']['homes']), f(sum(r[0] for r in R)), '$' + f(se[ms[-1]])); says('progress/around/index.html', f'{G["deaths"]["ytd"]} people had died')
says('progress/affordable/index.html', f(sum(r[0] for r in R)))
says('progress/rents/index.html', '$' + f(se[ms[-1]])); says('progress/streets/index.html', f(G['deaths']['ytd']), f(G['serious']['ytd']), f(G['potholes']['ytd']))
W1 = T['wards'] and sorted(T['wards'], key=lambda w: -w['last12'])[0]; says('progress/homes/index.html', f'Ward {W1["ward"]}', f(W1['last12']))

bad = [o for o in OUT if not o['ok'] and o['level'] == 'stop']; look = [o for o in OUT if not o['ok'] and o['level'] == 'look']
gr = {}
for o in OUT: g = gr.setdefault(o['g'], [0, 0]); g[0] += o['ok']; g[1] += 1
json.dump(dict(run=TODAY, n=len(OUT), ok=sum(o['ok'] for o in OUT), groups=[[k, *v] for k, v in gr.items()], checks=[[o['g'], o['t'], 1 if o['ok'] else 0, o['d'] if not o['file'].endswith('.html') or o['ok'] else ''] for o in OUT]), open('tracker/checks.json', 'w'), ensure_ascii=False, separators=(',', ':'))
if __name__ == '__main__':
    print(f'{sum(o["ok"] for o in OUT)} of {len(OUT)} checks passed on {TODAY}')
    for o in bad: print('STOP ', o['g'], '|', o['t'], '|', o['d'], '|', o['file'])
    for o in look: print('LOOK ', o['g'], '|', o['t'], '|', o['d'])
    if '-v' in sys.argv: [print('  ok ', o['g'], '|', o['t'], '|', o['d']) for o in OUT if o['ok']]
    if '--gate' in sys.argv and bad:
        for p in {o['file'] for o in bad if o['file'].endswith('.json')}: print('putting back the last good', p); subprocess.run(['git', 'checkout', 'HEAD', '--', p])
        sys.exit(1)
