"""What happened after the City Council said yes? Every zoning change since 2021 whose application gives a number of homes, matched to
building permits.   python3 tools/stories/approved.py ../fch-main   -> stories/approved/data.json + approved.csv

1. The list: main's tools/raw/tracker/zoning_homes.json (record, date passed, homes, says "new building", says it keeps the old one), written
   by the daily tracker job from the applications. Addresses come from the City Clerk's title for the same record.
2. A permit counts if it is for new homes inside the area the change rezoned (zoning map, by ordinance number) or on the same street within 8
   house numbers on the same side, on or after the vote (tools/tracker/build.py on main; the Progress page uses the same match).
   Corner lots often get their permit on the other street, so a permit for new homes within 70 meters of the site also counts when it is for
   nearly the same number of homes (within 25%, 8 or more homes), or within 20 meters for at least 60% of them.
3. If there is none, a renovation permit at the same place, on or after the vote, that says it adds, converts to or legalizes homes or builds an
   addition counts as "work on the old building". Any other renovation permit there is "unclear" (a new porch doesn't tell us).
4. The story uses changes passed from 2021 through two years before the last permit date, so every one has had at least two years."""
import sys, os, json, csv, gzip, re, math, collections, datetime as dt
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); MAIN = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, '..', 'fch-main'))
T = os.path.join(MAIN, 'tools', 'tracker'); sys.path.insert(0, T); cwd = os.getcwd(); os.chdir(T); import build as B
ZH = {r[0]: r for r in json.load(open(os.path.join(B.RAW, 'zoning_homes.json')))}
P = B.load_permits(); J = B.projects(P, 'first'); through = max(p['date'] for p in P)
for j in J: j['stage'] = B.stage_of(j)
Z = [z for z in B.load_zoning() if z['rec'] in ZH and z['final'] == ZH[z['rec']][1]]
for z in Z: z['homes'] = ZH[z['rec']][2]
Z = B.link_sites(B.link_zoning(Z, J), J); S = B.zoning_sites(); os.chdir(cwd)
A = json.load(open(os.path.join(ROOT, 'meta.json')))['outlines']['features']
def area(x, y):
    for f in A:
        g = f['geometry']
        for poly in (g['coordinates'] if g['type'] == 'MultiPolygon' else [g['coordinates']]):
            if B.inside(x, y, poly[0]): return f['properties']['name']
W = json.load(open(os.path.join(ROOT, 'wards.json'))); WR = {z['r']: z for w in json.load(open(os.path.join(ROOT, 'wards', 'data', 'wards.json')))['wards'] for z in w['z']}
# address -> point, from every permit we hold plus the renovation permits
AD = collections.defaultdict(list); reno = []
def key(n, d, s): return (d, B.norm_street(s)), n
for j in J:
    m = re.match(r'(\d+)\s+([NSEW])\s+(.+)', j['addr'])
    if m and j.get('lon'): k, n = key(int(m[1]), m[2], m[3]); AD[k].append((n, j['lon'], j['lat']))
for r in csv.DictReader(gzip.open(os.path.join(MAIN, 'tools', 'raw', 'record', 'permits_reno_units.csv.gz'), 'rt')):
    if not r['street_number'].isdigit() or not r['longitude']: continue
    k, n = key(int(r['street_number']), r['street_direction'], r['street_name']); x, y = float(r['longitude']), float(r['latitude'])
    AD[k].append((n, x, y)); reno.append((k, n, dt.date.fromisoformat(r['issue_date'][:10]), x, y, r['work_description'].upper()))
# street number -> parcel point, from the lot tool's address index
LT = {}; PT = {}
for f in os.listdir(os.path.join(ROOT, 'lot', 'data', 'a')):
    for k, L in json.load(open(os.path.join(ROOT, 'lot', 'data', 'a', f))).items():
        dr, _, st = k.partition(' '); LT.setdefault((dr, B.norm_street(st)), []).extend(L)
def spot(n, ix, iy, k):
    if (ix, iy) not in PT:
        try: PT[(ix, iy)] = json.load(open(os.path.join(ROOT, 'lot', 'data', 't', f'{ix}_{iy}.json')))['p']
        except FileNotFoundError: PT[(ix, iy)] = []
    q = PT[(ix, iy)]; return (ix / 100 - 88 + q[k][1] / 1e6, iy / 100 + 41 + q[k][2] / 1e6) if k < len(q) else None
def lots(addrs):
    out = []
    for lo, hi, dr, st in addrs:
        L = [r for r in LT.get((dr, st), []) if lo - 2 <= r[0] <= hi + 2 and r[0] % 2 == lo % 2] or sorted((r for r in LT.get((dr, st), []) if abs(r[0] - lo) <= 24), key=lambda r: abs(r[0] - lo) + (r[0] - lo) % 2)[:1]
        out += [q for q in (spot(*r) for r in L[:12]) if q]
    return out
AR = re.compile(r"(\d+)(?:\s*(?:-|to|&|and)\s*(\d+))?\s+([NSEW])\.?\s+((?:\d+(?:st|nd|rd|th)|[A-Za-z.']+)(?:\s+[A-Za-z.']+){0,3}?\s+(?:Ave|St|Blvd|Rd|Pl|Dr|Pkwy|Ct|Ter|Hwy|Sq|Way|Ln)\b)", re.I)
def parse(title): return [(int(a), int(b or a), c.upper(), B.norm_street(d.upper().replace('.', ''))) for a, b, c, d in AR.findall(title)]
# read by hand: the permit exists but its description or address keeps the match from finding it
BY_HAND = {'SO2024-0011148': ('2026-01-15', 66),   # 606 W Wrightwood is the corner of 2600 N Clark; the permit text gives no home count
           'SO2021-2645': ('2026-03-18', 78),      # 955 N Larrabee, "78 unit multi-family residential building"
           'SO2022-1118': ('2023-02-23', 59)}      # 6249 S Sangamon, the 914 W 63rd St site
NOTHING = {'SO2021-314', 'SO2024-0008812'}      # read by hand: the renovation permits beside these two sites are for other buildings
ADDS = re.compile(r"\bADD(?:ING|S)?\b[^.]{0,40}(?:UNIT|D\.?\s?U\b|DWELLING|APARTMENT)|(?<!DE)\bCONVER[ST]|LEGALI[ZS]|CHANGE OF OCC|\bCREAT\w*\b[^.]{0,60}(?:UNIT|D\.?\s?U\b|DWELLING|APARTMENT|RESIDENTIAL)|(?:NEW|ADDITIONAL)\s+(?:\(?\w+\)?\s+){0,3}(?:DWELLING|D\.?\s?U\b|UNITS?\b|APARTMENT)|STOR(?:Y|IES)[^.]{0,25}ADDITION|ADDITION OF|FROM\s+\(?\w+\)?[^.]{0,30}\bTO\s+\(?\w+\)?\s*(?:UNIT|D\.?\s?U|DWELLING|FLAT)|TOTAL (?:OF )?\(?\d+")
RI = collections.defaultdict(list)
for q in reno: RI[q[0]].append(q)
out = []
for z in sorted(Z, key=lambda z: z['final']):
    z['addrs'] = parse(z['title'].split(' at ', 1)[-1]) or z['addrs']; d = dt.date.fromisoformat(z['final']); rings = S.get(B.recnorm(z['rec'])) or []; at = None
    if rings: b = max(rings, key=lambda b: (b[2] - b[0]) * (b[3] - b[1])); xs = [p[0] for p in b[4]]; ys = [p[1] for p in b[4]]; at = (sum(xs) / len(xs), sum(ys) / len(ys))
    pts = lots(z['addrs']) + [tuple(p[:2]) for b in rings for p in b[4]]
    if not at and pts: at = (sorted(p[0] for p in pts)[len(pts) // 2], sorted(p[1] for p in pts)[len(pts) // 2])
    if not at and z['projects']: j = next((j for j in z['projects'] if j.get('lon')), None); at = (j['lon'], j['lat']) if j else None
    if at and not pts: pts = [at]
    dist = lambda x, y: min(math.hypot((x - p[0]) * 83000, (y - p[1]) * 111300) for p in pts) if pts else 1e9
    if not z['projects'] and at:
        for j in J:
            if not (j['homes'] and j.get('lon')) or j['date'] < dt.date.fromisoformat(z['intro']) or abs(j['lon'] - at[0]) > .003 or abs(j['lat'] - at[1]) > .003: continue
            m = dist(j['lon'], j['lat']); q = j['homes'] / z['homes']
            if m <= 70 and z['homes'] >= 8 and .75 <= q <= 1.25 or m <= 20 and .6 <= q <= 1.7: z['projects'].append(j); z['corner'] = 1
    rw = [q[5] for lo, hi, dr, st in z['addrs'] for q in RI.get((dr, st), []) if q[2] >= d and lo - 8 <= q[1] <= hi + 8 and q[1] % 2 == lo % 2]
    if at: rw += [q[5] for q in reno if q[2] >= d and abs(q[3] - at[0]) < .002 and abs(q[4] - at[1]) < .002 and dist(q[3], q[4]) <= 25]
    if rings: rw += [q[5] for q in reno if q[2] >= d and any(b[0] <= q[3] <= b[2] and b[1] <= q[4] <= b[3] and B.inside(q[3], q[4], b[4]) for b in rings)]
    rn = 0 if not rw else 2 if any(ADDS.search(t) for t in rw) else 1
    pr = z['projects']; first = min((j['date'] for j in pr), default=None); w = WR.get(z['rec'])
    title = re.sub(r'\s*-\s*App(?:lication)? No\.?.*$', '', re.sub(r'^Zoning Reclassification Map No\. [0-9A-Z-]+ at ', '', z['title']))[:90]
    h_ = BY_HAND.get(z['rec']); first = first or (h_ and h_[0])
    out.append(dict(rec=z['rec'], d=z['final'], a=title, h=z['homes'], new=ZH[z['rec']][3], keep=ZH[z['rec']][4], ward=w and w['w'], at=at and [round(at[0], 5), round(at[1], 5)], area=at and area(*at),
                    first=first and str(first), ph=h_[1] if h_ and not pr else min(z['homes'], sum(j['homes'] for j in pr)), fin=min(z['homes'], sum(j['homes'] for j in pr if j['stage'] == 'finished')), reno=0 if first or z['rec'] in NOTHING else rn, corner=z.get('corner', 0), f=w and w['f'], t=w and w['t'], mid=z['mid']))
O = os.path.join(ROOT, 'stories', 'approved'); os.makedirs(O, exist_ok=True)
# a site approved twice counts once, by its latest vote
last = {}
for r in out: last[re.sub(r'[^A-Z0-9]', '', r['a'].split(' - ')[0].upper())] = r
rows = sorted(last.values(), key=lambda r: r['d']); cut = str(through.replace(year=through.year - 2))
OUT = lambda r: 0 if r['first'] else 1 if r['reno'] == 2 else 2 if r['reno'] == 1 else 3   # new building, old building reworked, unclear, nothing
clean = lambda a: re.sub(r'^Zoning Reclassification Map No\.\s*[0-9A-Z-]+\s+at\s+', '', a).split(' - App')[0].strip().rstrip('.')
R = [r for r in rows if r['d'] <= cut]; K = collections.Counter(OUT(r) for r in R); H = collections.Counter()
for r in R: H[OUT(r)] += r['h']
by = lambda f, L: {k: [sum(1 for r in R if f(r) == k and OUT(r) == o) for o in range(4)] for k in L}
bands = lambda r: 0 if r['h'] <= 3 else 1 if r['h'] <= 9 else 2 if r['h'] <= 24 else 3 if r['h'] <= 99 else 4
ar = collections.Counter(r['area'] for r in R if r['area'])
D = dict(through=str(through), cut=cut, n=len(R), homes=sum(r['h'] for r in R), out=[K[i] for i in range(4)], outh=[H[i] for i in range(4)], ph=sum(r['ph'] for r in R), fin=sum(r['fin'] for r in R),
         year=by(lambda r: r['d'][:4], ['2021', '2022', '2023', '2024']), size=by(bands, range(5)), sizeh=[sum(r['h'] for r in R if bands(r) == b) for b in range(5)], area=by(lambda r: r['area'], [a for a, _ in ar.most_common()]),
         rows=[[clean(r['a']), r['d'], r['h'], OUT(r), r['at'][0] if r['at'] else None, r['at'][1] if r['at'] else None, r['area'], r['first'], r['ph'], r['fin'], r['ward']] for r in R])
json.dump(D, open(os.path.join(O, 'data.json'), 'w'), separators=(',', ':'))
with open(os.path.join(O, 'approved.csv'), 'w', newline='') as fh:
    w = csv.writer(fh); w.writerow(['address', 'passed', 'homes planned', 'what we found', 'neighborhood', 'ward', 'first new-building permit', 'homes permitted', 'homes finished', 'record'])
    N = ['new building permit', 'permit to add homes in the old building', 'unclear', 'nothing found']
    for r in R: w.writerow([clean(r['a']), r['d'], r['h'], N[OUT(r)], r['area'] or '', r['ward'] or '', r['first'] or '', r['ph'], r['fin'], r['rec']])
print({k: v for k, v in D.items() if k not in ('rows', 'area')}); print(list(D['area'].items())[:20])
