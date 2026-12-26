#!/usr/bin/env python3
"""Metra proposals that join lines (Dec. 26, 2026): the downtown tunnel, through trains at Union Station, and electric trains with level
boarding on every line. Adds them to transit/data/presets.json (run after presets.py and network.py; run again whenever either changes).

A joined service is a list of patterns the page adds to the midday network: stops (index into network.json; -1, -2... = new stations), minutes from
the first stop, and how often it comes compared with one route (h: 1 = one route's trains, 2 = two routes share the stretch, 4 = four).
  - Minutes on today's tracks are today's schedule. In the tunnel, trains average what L trains do today, 16.98 mph with stops (assumption).
  - Tunnel: the route, stations and four half-hourly routes are the group's (buildthetunnelchicago.org/vision). It doesn't say which branches pair up or
    where trains turn back; the four routes in SERVICES are ours (assumption).
  - Union Station: Metra's draft network plan names Aurora to O'Hare. Trains stop there 4 minutes (assumption).
  - Train-miles a weekday: 72 trains a route (every 30 minutes, 18 hours, both ways), less today's trains where the through trains take over from them.
"""
import gzip, json, math, os
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); D = os.path.join(ROOT, 'transit', 'data')
rd = lambda n: json.load(open(os.path.join(D, n)))
W, N = rd('network.json'), rd('net.json'); KX, KY, O = N['kx'], N['ky'], N['origin']
xy = lambda ll: ((ll[0] - O[1]) * KX, (ll[1] - O[0]) * KY); ll_ = lambda p: [round(O[1] + p[0] / KX, 5), round(O[0] + p[1] / KY, 5)]
MST = [(*xy(s['ll']), s['name'].split(' (')[0]) for s in N['metraStations']]
def name(i): x, y = W['stops'][i]; return min(MST, key=lambda q: math.hypot(q[0] - x, q[1] - y))[2]
MI, L_MPM, METRA_MPM = 1609.34, 16.98 * 1609.34 / 60, 29.28 * 1609.34 / 60

def pat(line, first, last):   # today's all-stop pattern between two stations: [(stop, minutes)], the one with the most stops
    best = None
    for q in W['pats']:
        if q['r'] != 'metra:' + line: continue
        nm = [name(s) for s in q['s']]
        if first in nm and last in nm and nm.index(first) < nm.index(last):
            a, b = nm.index(first), nm.index(last); c = [(q['s'][k], q['m'][k] - q['m'][a]) for k in range(a, b + 1)]
            if min(q['hw']) < 999 and (best is None or len(c) > len(best)): best = c
    assert best, (line, first, last); return best
def join(a, gap, b): t = a[-1][1] + gap; return a + [(s, t + m) for s, m in b]
def rev(p): t = p[-1][1]; return [(s, t - m) for s, m in p[::-1]]
def pt(s, new): return xy(new[-1 - s][1]) if s < 0 else W['stops'][s]
def miles(p, new): return sum(math.dist(pt(a[0], new), pt(b[0], new)) for a, b in zip(p, p[1:])) / MI
def cut(p, a, b, keep=None):   # the stretch of a pattern between two stops, only the stops in keep
    i, j = [k for k, (s, _) in enumerate(p) if s in (a, b)]; q = [(s, m) for s, m in p[i:j + 1] if keep is None or s in keep]; return [(s, m - q[0][1]) for s, m in q]
def out(p, h): return {'s': [s for s, _ in p], 'm': [round(m, 1) for _, m in p], 'h': h}
raw = json.load(gzip.open(os.path.join(ROOT, 'tools', 'raw', 'transit', 'metra_patterns.json.gz'), 'rt'))
def today_mi(line, stop_at=None):   # train-miles a weekday on a line today (as far as one station, if given)
    pos = {}
    import csv
    for r in csv.DictReader(gzip.open(os.path.join(ROOT, 'tools', 'raw', 'transit', 'metra_stops.csv.gz'), 'rt')): pos[r['stop_id']] = xy((float(r['lon']), float(r['lat'])))
    t = 0
    for p in raw[line]:
        s = [x for x in p['stops'] if x in pos]
        if stop_at and stop_at in s: i = s.index(stop_at); u = s[:i + 1] if 'UNION' in s[0].upper() or 'CUS' in s[0].upper() else s[i:]; s = u
        t += p['trips'] * sum(math.dist(pos[a], pos[b]) for a, b in zip(s, s[1:])) / MI
    return t

# ---------- the tunnel ----------
NEW = [['Roosevelt', [-87.62700, 41.86735]], ['Taylor/Clinton', [-87.64085, 41.86960]], ['Union Station/Clinton', [-87.64105, 41.87640]], ['Randolph/Clinton', [-87.64125, 41.88455]], ['Chicago/Halsted', [-87.64775, 41.89655]]]
def tunnel_times():   # minutes between the new stations at the L's average speed, along Roosevelt and Clinton
    P = [xy(q) for _, q in NEW]; c = xy([-87.64080, 41.86735]); d = [math.dist(P[0], c) + math.dist(c, P[1])] + [math.dist(P[k], P[k + 1]) for k in range(1, 4)]; t = [0]
    for x in d: t.append(t[-1] + x / L_MPM)
    return [(-1 - k, t[k]) for k in range(5)]
TUN = tunnel_times(); CLY = 3.5   # minutes from Chicago/Halsted to Clybourn, about 1.7 miles at Metra's average speed
def south(first, branch):   # a Metra Electric branch to Roosevelt: the train leaves today's tracks near 18th and reaches Roosevelt when today's trains reach Museum Campus/11th St.
    p = pat('ME', first, 'Museum Campus/11th St.') if branch is None else [q for q in [pat_via('ME', first, branch)]][0]
    keep = [(s, m) for s, m in p if name(s) not in ('18th St.', 'Museum Campus/11th St.')]; return keep, p[-1][1] - keep[-1][1]
def pat_via(line, first, via):
    for q in W['pats']:
        nm = [name(s) for s in q['s']]
        if q['r'] == 'metra:' + line and first in nm and via in nm and 'Museum Campus/11th St.' in nm and nm.index(first) < nm.index(via) < nm.index('Museum Campus/11th St.') and min(q['hw']) < 999:
            a, b = nm.index(first), nm.index('Museum Campus/11th St.'); return [(q['s'][k], q['m'][k] - q['m'][a]) for k in range(a, b + 1)]
    raise SystemExit((line, first, via))
SERVICES = [('South Chicago', None, 'UP-N', 'Waukegan'), ('University Park', 'Homewood', 'UP-N', 'Winnetka'), ('Blue Island', 'Racine', 'UP-NW', 'Crystal Lake'), ('Harvey', 'Riverdale', 'UP-NW', 'Arlington Heights')]
def tunnel():
    P, me, up = [], 0, 0; full = []
    for a, via, line, end in SERVICES:
        s, gap = south(a, via); n = pat(line, 'Clybourn', end); p = join(join(s, gap, TUN), CLY, n); full.append(p); up += miles(n, NEW); me += miles(join(s, gap, TUN), NEW)
    ids = [[s for s, _ in p] for p in full]; same = lambda *k: [s for s in ids[k[0]] if all(s in ids[j] for j in k[1:])]
    pairs = [(0, 1), (2, 3), (0, 2), (1, 3)]; both = []
    for p in full: both.append((p, 1))
    for i, j in pairs: c = same(i, j); both.append((cut(full[i], c[0], c[-1], set(c)), 2))
    c = same(0, 1, 2, 3); both.append((cut(full[0], c[0], c[-1], set(c)), 4))
    for p, h in both: P += [out(p, h), out(rev(p), h)]
    print('all four share', [name(s) if s >= 0 else NEW[-1 - s][0] for s in c]); print('minutes in the tunnel', round(TUN[-1][1], 1), 'full trips', [round(p[-1][1]) for p in full])
    me_line = next(l for l in N['metraLines'] if l['id'] == 'ME'); up_line = next(l for l in N['metraLines'] if l['id'] == 'UP-N')
    near = lambda paths, lat, lon0, lon1: min((q for path in paths for a, b in zip(path, path[1:]) for q in [[a[0] + (b[0] - a[0]) * t / 20, a[1] + (b[1] - a[1]) * t / 20] for t in range(21)] if lon0 < q[0] < lon1), key=lambda q: abs(q[1] - lat))
    j0, j1 = near(me_line['paths'], 41.8590, -87.63, -87.60), near(up_line['paths'], 41.9020, -87.67, -87.64)
    shape = [j0, [-87.6212, 41.8635], [-87.6216, 41.8661], [-87.6226, 41.8672], [-87.6245, 41.86735], NEW[0][1], [-87.6385, 41.86735], [-87.6404, 41.8676], [-87.64085, 41.8683], NEW[1][1], NEW[2][1], NEW[3][1], [-87.6414, 41.8893], [-87.6424, 41.8915], [-87.6449, 41.8939], NEW[4][1], [-87.6510, 41.8990], j1]
    L = sum(math.dist(xy(a), xy(b)) for a, b in zip(shape, shape[1:])) / MI
    return {'id': 'tunnel', 'group': 'metra', 'name': 'Downtown tunnel', 'mode': 'tunnel', 'head': 30, 'pts': [q for _, q in NEW], 'names': [n for n, _ in NEW], 'shape': [[round(a, 5), round(b, 5)] for a, b in shape], 'buildMi': round(L, 2),
        'thru': {'sig': f"{len(W['stops'])}/{len(W['pats'])}", 'pats': P, 'lines': ['ME', 'UP-N', 'UP-NW'], 'parts': [[round(up, 1), round(today_mi('UP-N') + today_mi('UP-NW'))], [round(me, 1), 0]]},
        'status': 'Proposed by the group Star:Line Chicago, not by Metra',
        'by': 'The group’s estimate', 'official': {'cost': 5.5e9, 'costYear': 2024, 'costNote': '2024 dollars, Star:Line Chicago: $4.5 billion for the tunnel and stations, $1 billion for trains', 'riders': None, 'ridersNote': ''},
        'approx': 'A tunnel under Roosevelt Road and Clinton Street joins the Metra Electric to the Union Pacific North and Northwest lines, with stations at Roosevelt, Taylor, Union Station, Randolph and Chicago/Halsted. The group plans four routes, each every 30 minutes, so a train about every 7½ minutes downtown. It doesn’t say where each route ends, so we picked: South Chicago to Waukegan, University Park to Winnetka, Blue Island to Crystal Lake, and Harvey to Arlington Heights. The Union Pacific lines have no overhead wires, so trains need batteries at first; wires would cost extra.',
        'sources': [['Star:Line Chicago, the CrossTowner plan', 'https://buildthetunnelchicago.org/vision']]}

# ---------- through trains at Union Station ----------
def union():
    a, b = pat('BNSF', 'Aurora', 'Chicago Union Station'), pat('NCS', 'Chicago Union Station', "O'Hare Transfer") if any(q['r'] == 'metra:NCS' and min(q['hw']) < 999 for q in W['pats']) else None
    p = join(a, 4 + (b[1][1] - b[0][1]), b[1:] and [(s, m - b[1][1]) for s, m in b[1:]]); r = rev(p); st = [s for s, _ in p]
    paths = {l['id']: l['paths'] for l in N['metraLines']}; bn, nc = max(paths['BNSF'], key=len), max(paths['NCS'], key=len)
    end = W['stops'][st[-1]]; k = min(range(len(nc)), key=lambda i: math.dist(xy(nc[i]), end)); i0 = min((0, len(nc) - 1), key=lambda i: abs(nc[i][1] - 41.8788)); nc = nc[:k + 1] if i0 == 0 else nc[k:][::-1]
    if abs(bn[0][1] - 41.8788) + abs(bn[0][0] + 87.639) < abs(bn[-1][1] - 41.8788) + abs(bn[-1][0] + 87.639): bn = bn[::-1]
    print('Aurora to O’Hare', round(p[-1][1]), 'min', len(st), 'stations')
    return {'id': 'through', 'group': 'metra', 'name': 'Through trains at Union Station', 'mode': 'thru', 'head': 30, 'pts': [ll_(W['stops'][s]) for s in st], 'shape': bn + nc, 'buildMi': 0,
        'thru': {'sig': f"{len(W['stops'])}/{len(W['pats'])}", 'pats': [out(p, 1), out(r, 1)], 'lines': ['BNSF', 'NCS'], 'parts': [[round(miles(a, []), 1), round(today_mi('BNSF'))], [round(miles([p[len(a) - 1]] + p[len(a):], []), 1), round(NCS_OHARE)]]},
        'status': 'In Metra’s draft network plan, October 2026', 'by': 'Metra’s estimate',
        'official': {'cost': 610e6, 'costYear': 2026, 'costNote': 'Metra’s draft network plan, for the work at Union Station', 'riders': None, 'ridersNote': ''},
        'approx': 'Aurora trains would keep going through Union Station to O’Hare instead of ending downtown. Metra’s draft plan starts with one through track and also looks at bringing Rock Island trains in, which needs new track and isn’t counted here. The track work Metra needs to run trains this often is a separate cost.',
        'sources': [['Sun-Times: Metra’s draft network plan, Oct. 2026', 'https://chicago.suntimes.com/transportation/2026/10/16/metra-shares-dream-plan-to-offer-trains-every-15-30-minutes'], ['Metra’s draft Systemwide Network Plan', 'https://assets.metra.com/s3fs-public/2026-10/SNP-DRAFT-Final-Report-October-2026.pdf']]}
NCS_OHARE = next(l['trips'] for l in N['metraLines'] if l['id'] == 'NCS') * 17.5   # today's North Central trains between Union Station and O'Hare Transfer

EVERY = {'id': 'every', 'group': 'metra', 'name': 'Faster trains on every line', 'metra': 'ALL', 'head': 0, 'electric': True, 'level': True, 'status': 'Electric trains and level boarding everywhere; no agency has priced it', 'approx': '', 'official': None,
         'sources': []}
def add(P):
    P = [p for p in P if p['id'] not in ('tunnel', 'through', 'every')]; i = next(k for k, p in enumerate(P) if p['group'] == 'metra'); return P[:i] + [tunnel(), union(), EVERY] + P[i:]
if __name__ == '__main__':
    f = os.path.join(D, 'presets.json'); P = add(json.load(open(f))); json.dump(P, open(f, 'w'), separators=(',', ':')); print(len(P), 'proposals', os.path.getsize(f) // 1024, 'KB')
    for p in P[:]:
        if 'thru' in p: print(p['id'], p['buildMi'], 'mi', p['thru']['parts'], len(p['thru']['pats']), 'patterns')
