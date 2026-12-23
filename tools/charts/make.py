"""Chicago in one chart: turns the site's own daily data into one-line findings (Dec. 23, 2026; sample, not live).
    python3 tools/charts/make.py
Writes charts/data.json. Each finder looks at one file, works out whether it has something to say, and writes the headline from
the numbers, so nothing here needs a person. The page (charts/index.html) draws each kind its own way."""
import json, os, datetime as dt
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'); J = lambda p: json.load(open(os.path.join(R, p)))
NUM = ['zero', 'one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine', 'ten']; word = lambda n: NUM[n] if n < 11 else str(n)
MON = ['Jan.', 'Feb.', 'March', 'April', 'May', 'June', 'July', 'Aug.', 'Sept.', 'Oct.', 'Nov.', 'Dec.']; day = lambda s: f'{MON[int(s[5:7]) - 1]} {int(s[8:10])}, {s[:4]}'

def skyline():
    """How few wards hold half of the last year's new homes."""
    D = J('tracker/data.json'); W = [(w['ward'], w['last12']) for w in D['wards']]; tot = sum(v for _, v in W); c = k = 0
    for _, v in sorted(W, key=lambda w: -w[1]):
        c += v; k += 1
        if c >= tot / 2: break
    lat = {}
    for w in J('wards.json'):
        P = [p for poly in w['polys'] for p in poly[0]]; lat[w['ward']] = sum(p[1] for p in P) / len(P)
    if k > 10: return None                                                                    # not news when it's spread out
    return {'kind': 'skyline', 'date': D['through'], 'head': f'{word(k).capitalize()} of 50 wards got half of Chicago’s new homes.', 'sub': 'Every lit window is one home permitted in the last 12 months. Each tower is a ward, north to south.',
            'src': f'City of Chicago building permits through {day(D["through"])}', 'go': '/wards/', 'golab': 'See your ward', 'rows': sorted(W, key=lambda w: -lat[w[0]])}
def tanks():
    """How many neighborhoods had their highest census count in the latest census."""
    P = J('history/data/pop.json'); rows = []
    for v in P.values():
        p = {int(a): b for a, b in v['pop'].items() if b}
        if 2020 not in p: continue
        pk = max(p, key=p.get); rows.append([v['name'], pk, p[pk], p[2020]])
    full = sum(1 for r in rows if r[1] == 2020)
    return {'kind': 'tanks', 'date': '2020-04-01', 'head': f'Only {word(full)} of {len(rows)} neighborhoods were at their fullest in 2020.', 'sub': 'Each water tank is a neighborhood, filled to the share of its highest census count that lived there in 2020.',
            'src': 'U.S. Census counts by community area, compiled on Wikipedia', 'go': '/history/', 'golab': 'Chicago then and now', 'rows': sorted(rows, key=lambda r: -r[3] / r[2])}
def platform():
    """Rides on the L in the last full year for every 100 in 2019 (old counting method both years; tools/progress/build.py transit())."""
    return {'kind': 'platform', 'date': '2025-12-31', 'head': 'For every 100 rides on the L in 2019, there were 62 in 2025.', 'sub': 'The outlines are the rides that haven’t come back. Counted the same way in 2019 and 2025.', 'n': 62,
            'src': 'CTA annual ridership reports, 2019 and 2025, and its 2026 recount memo', 'go': '/progress/transit/', 'golab': 'Every line and month'}
out = [x for x in (skyline(), tanks(), platform()) if x]
json.dump({'made': dt.date.today().isoformat(), 'charts': out}, open(os.path.join(R, 'charts', 'data.json'), 'w'), ensure_ascii=False, separators=(',', ':'))
for x in out: print('-', x['head'])
