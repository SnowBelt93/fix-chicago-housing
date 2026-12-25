"""Data for the story /stories/two-flats/: every two-, three- and four-flat in Chicago with a demolition permit since
2013, and what took its place.

Run by hand (or after the daily tracker job):  python3 tools/stories/twoflats.py [folder with main's checkout]
Needs main's tools/raw/tracker/permits_wreck.csv.gz and permits_nc.csv.gz, plus this branch's b/*.wasm, meta.json and
tools/raw (Cook County Assessor parcels, zoning map). No names are read or written.

How each building is counted
  1. A demolition permit is matched to a building in the city's 2013 footprints with the same rules as the site's
     teardown count (tools/tracker/teardowns.py): the footprint the permit's point falls in, else the nearest within
     12 m; garage-only permits skipped; matches to a clearly bigger building dropped; each building counted once.
  2. It is a flat if the city's footprint data lists 2, 3 or 4 homes in it and the permit doesn't call it commercial.
  3. What replaced it = permits for new housing at the same address (same street, within 4 house numbers on the same
     side) or within 12 m, from a year before the demolition permit to today. Homes come from the permit tracker's own
     reading of each permit (tools/tracker/units.py, permits.py).
  4. The lot today = the class the Cook County Assessor gives the nearest parcel (2026 roll): a second, independent
     check on step 3.
  5. "Could it be built again?" = homes today's zoning allows on that lot (lot / minimum lot area per home,
     tools/prep_zoning.py), against the homes that stood there. Lot = the Assessor's land area when known, else twice
     the old footprint, at least 3,125 sq ft."""
import collections, csv, datetime, gzip, json, math, os, re, struct, sys
import numpy as np, shapely
from shapely.geometry import shape
from shapely.strtree import STRtree
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
MAIN = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(ROOT), 'fch-main')
sys.path[:0] = [os.path.join(MAIN, 'tools', 'tracker'), os.path.join(ROOT, 'tools')]
import permits as P
from prep_zoning import mla
RAW = os.path.join(ROOT, 'tools', 'raw'); TR = os.path.join(MAIN, 'tools', 'raw', 'tracker')
DECK = 111319.49; KX = DECK * math.cos(math.radians(41.85)); NEAR = 12.0
meta = json.load(open(os.path.join(ROOT, 'meta.json')))
NAME = {a['num']: a['name'] for a in meta['areas']}

# ---- 2013 buildings
polys, U, ST, AR, FP = [], [], [], [], []
stock = collections.Counter(); stockH = collections.Counter()
for a in meta['areas']:
    num = a['num']; n13 = a.get('n13') or a['n']
    buf = open(os.path.join(ROOT, 'b', f'{num}.wasm'), 'rb').read()
    N, V = struct.unpack_from('<II', buf, 0); lon0, lat0 = struct.unpack_from('<dd', buf, 8)
    q = np.frombuffer(buf, '<i2', 2 * V, 24).reshape(-1, 2).astype(float) * 0.5
    o = 24 + 4 * V; nv = np.frombuffer(buf, np.uint8, N, o); po = o + 3 * N + ((3 * N) % 2)
    un = np.frombuffer(buf, '<u2', N, po); sto = np.frombuffer(buf, np.uint8, N, o + N); fp = np.frombuffer(buf, '<u2', N, po + 2 * N)
    st = np.concatenate([[0], np.cumsum(nv.astype(np.int64))]).astype(np.int64); kx = DECK * math.cos(math.radians(lat0))
    for i in range(n13):
        if 2 <= un[i] <= 4: stock[num] += 1; stockH[num] += int(un[i])
        p_ = q[st[i]:st[i + 1]]
        if len(p_) < 3: continue
        polys.append(shapely.Polygon(np.column_stack([(lon0 + p_[:, 0] / kx) * KX, (lat0 + p_[:, 1] / DECK) * DECK])))
        U.append(int(un[i])); ST.append(int(sto[i])); AR.append(num); FP.append(int(fp[i]) * 2)
tree = STRtree(polys)

# ---- demolition permits, same rules as tools/tracker/teardowns.py
src = open(os.path.join(MAIN, 'tools', 'tracker', 'teardowns.py')).read()
rx = {}
exec('import re\n' + '\n'.join(l for l in src.split('\n') if re.match(r'^(MINOR|MAIN|ONLY|STORY|RES|MULTI|PLURAL|NONRES) = re\.compile', l)), rx)
rows = sorted(csv.DictReader(gzip.open(os.path.join(TR, 'permits_wreck.csv.gz'), 'rt')), key=lambda r: r['issue_date'])
through = max(r['issue_date'][:10] for r in rows)
used, T = set(), []
for r in rows:
    d = (r.get('work_description') or '').upper()
    if (rx['MINOR'].search(d) and not rx['MAIN'].search(d)) or rx['ONLY'].search(d): continue
    res = bool(rx['RES'].search(d)); nonres = bool(rx['NONRES'].search(d)) and not res
    try: pt = shapely.Point(float(r['longitude']) * KX, float(r['latitude']) * DECK)
    except (ValueError, TypeError): continue
    idx = tree.query(pt, predicate='within'); j = None
    if len(idx): j = int(idx[0])
    else:
        k = tree.nearest(pt)
        if k is not None and shapely.distance(polys[k], pt) <= NEAR: j = int(k)
    m = rx['STORY'].search(d)
    if j is not None and m and (ST[j] > int(m.group(1)) + (0.5 if m.group(2) else 0) + 1.5 or U[j] > 16 * max(1, int(m.group(1)))): j = None
    if j is None or j in used: continue
    used.add(j)
    if nonres or 'COACH' in d or not 2 <= U[j] <= 4: continue
    c = polys[j].centroid
    T.append(dict(d=r['issue_date'][:10], no=int(r['street_number']) if r['street_number'].isdigit() else None,
                  st=' '.join(x.strip().upper() for x in (r['street_direction'], r['street_name']) if x.strip()),
                  x=c.x, y=c.y, was=U[j], area=AR[j], em='EMERGENCY' in d, fp=FP[j], j=j))
print(len(T), 'flats torn down, through', through)

# ---- what was permitted in their place
new = [p for p in P.projects(P.load_permits(os.path.join(TR, 'permits_nc.csv.gz'))) if p['homes'] and not p['expired']]
by, cell = collections.defaultdict(list), collections.defaultdict(list)
for i, p in enumerate(new):
    w = p['addr'].split()
    if len(w) > 2 and w[0].isdigit(): by[' '.join(w[1:])].append((int(w[0]), i))
    if p['lat']:
        p['x'], p['y'] = p['lon'] * KX, p['lat'] * DECK; cell[(int(p['x'] // 25), int(p['y'] // 25))].append(i)
claimed = {}
for t in T:
    dd = datetime.date.fromisoformat(t['d']); lo = dd - datetime.timedelta(days=365)
    c = {}
    for n, i in by.get(t['st'], []):
        if t['no'] is not None and abs(n - t['no']) <= 4 and (n - t['no']) % 2 == 0 and new[i]['date'] >= lo: c[i] = abs(n - t['no'])
    cx, cy = int(t['x'] // 25), int(t['y'] // 25)
    for a in (-1, 0, 1):
        for b in (-1, 0, 1):
            for i in cell.get((cx + a, cy + b), []):
                dist = math.hypot(new[i]['x'] - t['x'], new[i]['y'] - t['y'])
                if dist <= NEAR and new[i]['date'] >= lo: c[i] = min(c.get(i, 9), dist / 3)
    if c:
        best = min(c.values()); pick = [i for i in c if c[i] <= max(best, 0.01)]   # the closest match; ties are several buildings at one address
        t['new'] = sorted(pick); t['now'] = sum(new[i]['homes'] for i in pick)
    else: t['new'] = []; t['now'] = 0
    for i in t['new']: claimed.setdefault(i, []).append(t)

# ---- the Assessor's class for the lot today, and its land area
pts, cls, pins = [], [], []
for r in csv.DictReader(gzip.open(os.path.join(RAW, 'cook_parcels_chi.csv.gz'), 'rt')):
    try: pts.append((float(r['lon']) * KX, float(r['lat']) * DECK))
    except ValueError: continue
    cls.append(r['class']); pins.append(r['pin'])
PT = np.array(pts); ptree = STRtree(shapely.points(PT))
land, yrb, apt = collections.Counter(), collections.Counter(), {}
from check_illegal import apts
for r in csv.DictReader(gzip.open(os.path.join(RAW, 'cook_chars_chi.csv.gz'), 'rt')):
    for D, f in ((land, 'char_land_sf'), (yrb, 'char_yrblt')):
        try: D[r['pin']] = max(D[r['pin']], int(float(r[f])))
        except ValueError: pass
    apt[r['pin']] = apts(r['char_apts']) or 0
pinix = {p: i for i, p in enumerate(pins)}
SUF = re.compile(r'\s+(AVE|AV|ST|BLVD|BL|RD|PL|DR|CT|TER|PKWY|PKY|LN|WAY|SQ|HWY)$')
def street(s): return SUF.sub('', re.sub(r'\s+(UNIT|APT|#|STE|FL).*$', '', s.strip().upper()))
paddr = collections.defaultdict(list)
for r in csv.DictReader(gzip.open(os.path.join(RAW, 'cook_addr_chi.csv.gz'), 'rt')):
    m = re.match(r'(\d+)(?:-\d+)?\s+(.+)', r['prop_address_full'])
    if m and r['pin'] in pinix: paddr[(int(m.group(1)), street(m.group(2)))].append(pinix[r['pin']])

# ---- is something still standing there in Cook County's 2022 footprints?
raw = gzip.open(os.path.join(RAW, 'cook_bldg_2022.bin.gz'), 'rb').read(); n22 = struct.unpack_from('<I', raw, 4)[0]; o = 8
gone = [polys[t['j']] for t in T]; gt = STRtree(gone); cover = np.zeros(len(T))
want = {(int(g.centroid.x // 200), int(g.centroid.y // 200)) for g in gone}
for k in range(n22):
    h, ar, npts, lon0, lat0 = struct.unpack_from('<ffHii', raw, o); o += 18
    x0, y0 = lon0 / 1e6 * KX, lat0 / 1e6 * DECK
    if (int(x0 // 200), int(y0 // 200)) in want or any((int((x0 + a) // 200), int((y0 + b) // 200)) in want for a in (-30, 30) for b in (-30, 30)):
        d_ = np.frombuffer(raw, dtype='<i2', count=2 * (npts - 1), offset=o).reshape(-1, 2).astype(np.int64)
        P_ = (np.vstack([[0, 0], d_]) + [lon0, lat0]) / 1e6 * [KX, DECK]
        if len(P_) >= 3:
            g = shapely.make_valid(shapely.Polygon(P_))
            for i in gt.query(g): cover[i] += gone[i].intersection(g).area
    o += 4 * (npts - 1)
for i, t in enumerate(T): t['cover22'] = round(float(cover[i] / gone[i].area), 2)

gj = json.load(gzip.open(os.path.join(RAW, 'zoning.geojson.gz'))); G, Z = [], []
for f in gj['features']:
    if not f.get('geometry'): continue
    g = shape(f['geometry'])
    if g.is_empty: continue
    p = {k.lower(): v for k, v in f['properties'].items()}; G.append(g); Z.append(p.get('zone_class') or p.get('zoning'))
ztree = STRtree(G)
for t in T:
    c = [k for k in paddr.get((t['no'], street(t['st'])), []) if math.hypot(PT[k][0] - t['x'], PT[k][1] - t['y']) < 60]   # the parcel with the permit's own address
    t['how'] = 'address' if c else 'nearest'
    if not c: c = [int(k) for k in ptree.query_nearest(shapely.Point(t['x'], t['y']), max_distance=25)]
    k = c[0] if c else None
    t['cls'] = cls[k] if k is not None else ''; t['yb'] = yrb.get(pins[k], 0) if k is not None else 0; t['apt'] = apt.get(pins[k], 0) if k is not None else 0; t['npin'] = len(c)
    lot = land.get(pins[k], 0) if k is not None else 0
    t['lot'] = lot if 1200 <= lot <= 20000 else max(2 * t['fp'], 3125); t['lotknown'] = 1200 <= lot <= 20000
    z = ztree.query(shapely.Point(t['x'] / KX, t['y'] / DECK), predicate='within')
    t['z'] = Z[int(z[0])] if len(z) else None
    m_ = mla(t['z']) if t['z'] else None
    t['ok'] = None if m_ is None else 0 if not m_ else max(1, int(t['lot'] // m_))

# ---- one outcome per lot. Permits first, then the Assessor's 2026 roll and the 2022 footprints.
HOUSE = {'202', '203', '204', '205', '206', '207', '208', '209', '210', '234', '278', '295'}
OUT = ['empty', 'one', 'fewer', 'same', 'more', 'other', 'standing']
def outcome(t):
    y, c = int(t['d'][:4]), t['cls']
    def vs(h): return 'one' if h == 1 else 'fewer' if h < t['was'] else 'same' if h == t['was'] else 'more'
    if t['now']: return vs(t['now'])
    res = c in HOUSE or c in ('211', '212')
    if res and t['yb'] >= y - 1: return vs(1 if c in HOUSE else max(2, t['apt']))      # rebuilt, by the Assessor's year built
    if c in ('100', '190', '200', '241', ''): return 'empty'                           # vacant land
    if t['cover22'] <= .5 and (res or c.startswith('EX')): return 'empty'              # tax-exempt or not yet reclassed, and nothing there in 2022
    if res: return 'standing'                                                          # an old building is still on the roll: the wreck may not have happened
    return 'other'
# several lots, one new project: compare the project's homes with everything that stood on its lots
G2 = collections.defaultdict(list)
for t in T:
    if t['new']: G2[tuple(t['new'])].append(t)
for L in G2.values():
    if len(L) > 1:
        w, h = sum(t['was'] for t in L), L[0]['now']
        for t in L: t['many'] = 'one' if h == 1 else 'fewer' if h < w else 'same' if h == w else 'more'
for t in T: t['out'] = t.get('many') or outcome(t)
def homes_after(t):
    if t['now']: return t['now']
    return {'one': 1, 'empty': 0}.get(t['out'], t['was'] if t['out'] == 'same' else max(2, t['apt']) if t['out'] in ('fewer', 'more') else None)

LAST = 2022                                                                            # lots cleared by then have had at least four years
def tally(L):
    C = collections.Counter(t['out'] for t in L); known = [t for t in L if t['out'] != 'standing']
    z = [t for t in known if t['ok'] is not None]
    return dict(n=len(known), out=[C[k] for k in OUT], em=sum(t['em'] for t in known), z=len(z), zno=sum(t['ok'] < t['was'] for t in z),
                znox=sum(max(t['ok'], 2 if t['z'] == 'RS-3' and t['lot'] >= 3000 else 0) < t['was'] for t in z))
# conversions of flats to one house without a teardown, from renovation permits since 2019 (one per address)
DC, SF = re.compile(r'DE-?\s?CONVER'), re.compile(r'(?:TO|INTO|AS)\s+(?:A\s+|AN\s+|ONE\s+|\(?1\)?\s+|NEW\s+)*(?:SINGLE|S\.?F\.?R|SFR|SF\b|1 ?(?:D\.?U|UNIT|DWELL)|ONE[- ](?:D|UNIT|FAM))|SINGLE[- ]FAMILY')
conv = {}
for r in csv.DictReader(gzip.open(os.path.join(MAIN, 'tools', 'raw', 'record', 'permits_reno_units.csv.gz'), 'rt')):
    d = (r['work_description'] or '').upper()
    if DC.search(d) and SF.search(d) and r['permit_status'] not in ('CANCELLED', 'REVOKED'): conv.setdefault((r['street_number'], r['street_name']), (r['issue_date'][:4], int(r['community_area'] or 0)))
early = [t for t in T if int(t['d'][:4]) <= LAST]; before = sum(t['was'] for t in early if t['out'] not in ('standing', 'other'))
after = sum(homes_after(t) or 0 for t in early if t['out'] not in ('standing', 'other') and not t['new'])
after += sum(max(x['now'] for x in L) for L in G2.values() if int(L[0]['d'][:4]) <= LAST)
A = {}
for a in meta['areas']:
    L = [t for t in T if t['area'] == a['num']]; E_ = [t for t in L if int(t['d'][:4]) <= LAST]
    A[a['num']] = dict(name=a['name'], stock=stock[a['num']], all=sum(t['out'] != 'standing' or int(t['d'][:4]) > LAST for t in L), conv=sum(v[1] == a['num'] for v in conv.values()), **tally(E_))
SHOW = {'empty': 0, 'one': 1, 'same': 2, 'more': 2, 'fewer': 3, 'other': 3, 'standing': 4}   # the page's four outcomes; 4 = no sign the building came down
def ring(j):
    P_ = shapely.simplify(polys[j], .4).exterior.coords[:-1]; cx, cy = polys[j].centroid.coords[0]
    return [int(round(v * 10)) for x, y in P_ for v in (x - cx, y - cy)]                # decimeters from the building's center
pts = [[round(t['x'] / KX, 6), round(t['y'] / DECK, 6), int(t['d'][:4]), t['was'], SHOW[t['out']], t['area'], None if t['out'] in ('other', 'standing') else homes_after(t), f"{t['no']} {t['st'].title()}", ring(t['j'])] for t in T if t['out'] != 'standing']
out = dict(through=through, last=LAST, city=dict(tally(early), stock=sum(stock.values()), stockH=sum(stockH.values()), all=sum(t['out'] != 'standing' or int(t['d'][:4]) > LAST for t in T), before=before, after=after, conv=len(conv)),
           years={y: sum(int(t['d'][:4]) == y for t in T) for y in range(2013, int(through[:4]) + 1)}, areas=A)
if __name__ == '__main__':
    json.dump(out, open(os.path.join(ROOT, 'stories', 'two-flats', 'data.json'), 'w'), separators=(',', ':'), ensure_ascii=False)
    json.dump(pts, open(os.path.join(ROOT, 'stories', 'two-flats', 'lots.json'), 'w'), separators=(',', ':'))
    LAB = ['Empty lot', 'One house', 'As many homes or more', 'Something else']
    with open(os.path.join(ROOT, 'stories', 'two-flats', 'two-flats.csv'), 'w', newline='') as fh:
        w = csv.writer(fh); w.writerow(['address', 'community_area', 'lat', 'lon', 'year_torn_down', 'homes_before', 'what_is_there', 'homes_after'])
        for q in pts: w.writerow([q[7], NAME[q[5]], q[1], q[0], q[2], q[3], LAB[q[4]], '' if q[6] is None else q[6]])
    import pickle; pickle.dump(dict(T=T, pts=pts), open('/tmp/tf.pkl', 'wb'))
    print(json.dumps(out['city'])); print({A[n]['name']: (A[n]['n'], A[n]['out'], A[n]['conv'], round(A[n]['all'] / max(1, A[n]['stock']) * 100, 1)) for n in sorted(A, key=lambda n: -A[n]['n'])[:16]})
