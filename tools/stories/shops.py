"""Shops under new apartments: did a business ever open? (analysis; run by hand)
  python3 tools/stories/shops.py ../fch-main
Buildings: new-construction permits 2014-2023 for finished buildings whose description names both homes and a shop,
commercial or restaurant space. One row per building (permits within 45 m and 5 years of each other are one project).
Opened: a city business license that starts after the permit, at the address or on the building's spot. Offices, some
services and nonprofits need no city license, so "no license found" is not the same as "empty"."""
import csv, glob, gzip, re, math, json, collections, datetime as dt, sys, os, statistics as st
from shapely import wkt
from shapely.geometry import shape, Point, LineString
from shapely.strtree import STRtree
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
RAW = os.path.join(sys.argv[1] if len(sys.argv) > 1 else '../fch-main', 'tools', 'raw')
KX, KY = 111319.49 * math.cos(math.radians(41.85)), 111319.49
rd = lambda f: csv.DictReader(gzip.open(os.path.join(RAW, f), 'rt'))
day = lambda s: dt.date.fromisoformat(s[:10])
SHOP = re.compile(r'RETAIL|COMMERCIAL|STOREFRONT|STORE FRONT|RESTAURANT|\bSHOPS?\b|MERCANTILE|MIXED.?USE')
HOME = re.compile(r'DWELL|D\.? ?U\b|D\.U|\bUNITS?\b|APART|RESIDEN|CONDO|EFFICIENC')
NOPE = re.compile(r'RAIL SHOP|MAINTENANCE FACILITY|TRAINING SITUATIONS|PROPOSED USE: RESIDENTIAL$|LIVE/WORK SPACE$|NO COMMERCIAL|NO RETAIL|STRIP CENTER|SHOPPING CENTER|HOTEL|SELF.STORAGE|TENT|GARAGE ONLY|DAY ?CARE|SCHOOL|DORMITOR|COMMERCIAL HOOD|COMMERCIAL DRIVE')
STRONG = re.compile(r'RETAIL|COMMERCIAL|STOREFRONT|STORE FRONT|RESTAURANT|\bSHOPS?\b|MERCANTILE')
SUF = r'\b(ST|AVE|AV|BLVD|PL|DR|RD|CT|PKWY|TER|LN|HWY|SQ|PLZ|WAY|STREET|AVENUE)\b.*'
nm = lambda s: re.sub(SUF, '', s.upper()).strip()
P = []
for r in rd('tracker/permits_nc.csv.gz'):
    if not '2014' <= r['issue_date'][:4] <= '2023' or not r['latitude']: continue
    t = r['work_description'].upper()
    if not SHOP.search(t) or not HOME.search(t) or NOPE.search(t): continue
    P.append(dict(d=day(r['issue_date']), n=int(r['street_number']), dir=r['street_direction'][:1], s=nm(r['street_name']), st=r['street_name'], t=t,
                  x=float(r['longitude']) * KX, y=float(r['latitude']) * KY, ms=r['permit_milestone'], ca=r['community_area'], strong=bool(STRONG.search(t))))
P.sort(key=lambda p: p['d']); B = []
for p in P:
    b = next((b for b in B if math.hypot(b['x'] - p['x'], b['y'] - p['y']) < 45 and (p['d'] - b['d']).days < 1826), None)
    if b: b['more'].append(p)
    else: p['more'] = [p]; B.append(p)
B = [b for b in B if any(q['strong'] for q in b['more']) and any(q['ms'] in ('COMPLETE', 'CERTIFICATE OF OCCUPANCY ISSUED') or 'TEMPORARY OR PARTIAL OCCUPANCY' in q['ms'] for q in b['more'])]
# Second check, by hand (Dec. 25, 2026): every building with no license today was compared with Cook County's 2022 building outlines, the businesses OpenStreetMap
# shows inside each outline, and leasing pages for the largest ones.
DROP = {('410', 'WABASH'): 'never built; the land was for sale in Oct. 2025', ('1135', 'WINONA'): 'only the foundation permit is finished', ('41', '87TH'): 'shops only, no homes', ('5160', 'PULASKI'): 'shops only, no homes', ('2823', 'BELMONT'): 'an office, not a shop'}
SEEN = {('750', 'HUDSON'), ('3912', 'DAMEN'), ('6355', 'WAYNE'), ('930', 'ALTGELD'), ('2918', 'LAKEWOOD'), ('811', 'AGATITE'), ('1531', 'HOWARD'), ('2706', 'LINCOLN'), ('1827', 'MILWAUKEE'), ('3151', '103RD'), ('60', 'BENTON'), ('1218', 'BELMONT'),
        ('4713', 'WESTERN'), ('5753', 'BROADWAY'), ('2623', 'FULLERTON'), ('15', 'ELIZABETH'), ('6', 'CARPENTER'), ('2407', 'EASTWOOD'), ('1419', 'WABASH'), ('2559', 'SOUTHPORT'), ('1767', 'MILWAUKEE'), ('3118', 'GREENVIEW')}   # a business is on the map there
# the only license could belong to the building next door or across the street: left out of the count entirely
UNSURE = {('1018', 'LARRABEE'), ('4211', 'ELSTON'), ('4720', 'SHERIDAN'), ('1606', 'ASHLAND'), ('2031', 'BELMONT'), ('1550', 'CLARK'), ('2024', 'IRVING PARK'), ('943', 'DAMEN'), ('3120', 'BROADWAY')}
B = [b for b in B if (str(b['n']), b['s']) not in DROP and (str(b['n']), b['s']) not in UNSURE]
def homes(t):
    u = [int(x) for x in re.findall(r'(\d{1,3})[ -]*(?:\([^)]*\) *)?(?:NEW |RESIDENTIAL |APARTMENT |RENTAL )*(?:D\.? ?U|DWELL|RESIDEN|UNIT|APART)', t)]
    return max(u) if u else 0
# licenses: storefront kinds only
SKIP = re.compile(r'Special Event|Peddler|Home Occupation|Home Repair|Chauffeur|Shared Housing|Bed-And|Itinerant|Residential Real|Garage|Valet|Mobile|Vending|Sign|Not.For.Profit Club|Raffle|Pop-Up|Broker|Expediter|Caterer.s Registration|Weights|Booting|Scavenger|Commercial Passenger', re.I)
UPSTAIRS = re.compile(r'^(?!.*\b(?:1ST|GROUND|STORE|LL)\b).* (?:APT |#)?(?:[2-9]\d\d|[1-9]\d{3})[A-Z]?$|^(?!.*\b(?:1ST|GROUND)\b).* (?:[2-9]|[1-9]\d)(?:ND|RD|TH)(?: FL(?:OOR)?)?$')   # an apartment or office upstairs isn't the shop
AL, G, kinds = collections.defaultdict(list), collections.defaultdict(list), collections.Counter()
SL = {}
for f in ('record/biz_licenses_2014_18.csv.gz', 'record/biz_licenses.csv.gz'):
    for r in rd(f):
        if SKIP.search(r['license_description']) or re.search('Home Occupation|Home Based|Vending|Residential Property|Vacation Rental|Acquisition and Improvement|Property Management|Real Estate Manag', r['business_activity'] or '') or UPSTAIRS.search(r['address']) or not r['license_start_date'] or not r['expiration_date']: continue
        k = (r['address'], r['license_description'], r['business_activity']); a, z = r['license_start_date'][:10], r['expiration_date'][:10]
        if r['license_status'] in ('AAC', 'REV') and r['license_status_change_date']: z = min(z, r['license_status_change_date'][:10])
        q = SL.get(k)
        if q: q[0] = min(q[0], a); q[1] = max(q[1], z); q[2] = q[2] or r['latitude']; q[3] = q[3] or r['longitude']
        else: SL[k] = [a, z, r['latitude'], r['longitude']]
for (ad, de, ac), (a, z, la, lo) in SL.items():
    m = re.match(r'(\d+)(?:-(\d+))? ([NSEW]) ([A-Z0-9 .]+)', ad.upper()); q = (a, z, ad, de, ac)
    if m:
        lo_, hi = int(m[1]), m[2]; hi = int(m[1][:len(m[1]) - len(hi)] + hi) if hi else lo_
        AL[m[3], nm(m[4])].append((lo_, max(lo_, hi), q))
    if la: x, y = float(lo) * KX, float(la) * KY; G[int(x // 100), int(y // 100)].append((x, y, q))
NOW = '2026-11-15'
def around(x, y, R):
    k = int(R // 100) + 1
    for i in range(-k, k + 1):
        for j in range(-k, k + 1):
            for q in G.get((int(x // 100) + i, int(y // 100) + j), ()):
                D = math.hypot(q[0] - x, q[1] - y)
                if D <= R: yield D, q
# things to compare against
I = json.load(gzip.open(os.path.join(RAW, 'record/src/idot_aadt.json.gz')))['rows']
I = [r for r in I if not re.search(r'CONNECTR|EXPWY|EXPY|RAMP|TOLL|SKYWAY|LAKE ?SHORE', (r[0] or '').upper())]   # cars on an expressway don't pass the shop
I = [(r[0], r[1], r[2], LineString([(a * KX, b * KY) for a, b in r[3]])) for r in I if r[2] and len(r[3]) > 1]; IT = STRtree([r[3] for r in I])
PS = [wkt.loads(r['the_geom']) for r in rd('record/pedstreets.csv.gz')]; PT = STRtree(PS)
bus = []
for r in rd('record/bus_stop_boardings_2012.csv.gz'):
    m = re.findall(r'-?\d+\.\d+', r['location'] or '')
    if len(m) >= 2: la, lo = sorted(map(float, m[:2]), reverse=True); bus.append((lo * KX, la * KY, float(r['boardings']) + float(r['alightings'])))
Lr = {}
for r in rd('record/l_monthly.csv.gz'):
    if '2025-09' <= r['month_beginning'][:7] <= '2026-08': Lr.setdefault(r['station_id'], []).append(float(r['avg_weekday_rides']))
net = json.load(open(os.path.join(ROOT, 'transit/data/net.json')))
L = [(s['ll'][0] * KX, s['ll'][1] * KY, st.mean(Lr[s['id']])) for s in net['lStations'] if s['id'] in Lr]
import struct, array
b_ = open(os.path.join(ROOT, 'transit/data/blocks.bin'), 'rb').read(); n = struct.unpack('<I', b_[:4])[0]; o = 4; cols = []
for t in 'hhHH': a = array.array(t); a.frombytes(b_[o:o + 2 * n]); cols.append(a); o += 2 * n
x0, y0 = -87.6278 * KX, 41.8819 * KY; ux, uy = 111320 * math.cos(math.radians(41.85)), 110574
blk = [(-87.6278 * KX + cols[0][i] * 5 / ux * KX, 41.8819 * KY + cols[1][i] * 5 / uy * KY, cols[2][i], cols[3][i]) for i in range(n)]
M = json.load(open(os.path.join(ROOT, 'meta.json'))); names = {a['num']: a['name'] for a in M['areas']}
Z = json.load(gzip.open(os.path.join(ROOT, 'tools/raw/zoning.geojson.gz')))['features']; zg = [shape(f['geometry']) for f in Z]; ZT = STRtree(zg)
# a street line between two points means they are on different blocks
SL_ = []
for f in glob.glob(os.path.join(ROOT, 'street', 'data', 't', '*.json')):
    ix, iy = (int(v) for v in os.path.basename(f)[:-5].split('_')); a0, b0 = ix / 100 - 88, iy / 100 + 41
    for w in json.load(open(f))['w']:
        q = w[13]; SL_.append(LineString([((a0 + q[i] / 1e6) * KX, (b0 + q[i + 1] / 1e6) * KY) for i in range(0, len(q), 2)]))
STT = STRtree(SL_)
same_block = lambda x, y, X, Y: not any(SL_[i].crosses(LineString([(x, y), (X, Y)])) for i in STT.query(LineString([(x, y), (X, Y)])))
# every license by street number, to tell a new building's shop from a neighbor's: the neighbor was open during construction
HIST = collections.defaultdict(list)
def base(ad): m = re.match(r'(\d+)[- \d]*? ([NSEW]) ([A-Z0-9 .]+)', ad.upper()); return (int(m[1]), m[2], nm(m[3])) if m else None
for (ad, de, ac), (a, z, la, lo) in SL.items():
    k = base(ad)
    if k: HIST[k].append((a, z))
def neighbor(ad, d):
    lo_, hi = (d + dt.timedelta(60)).isoformat(), (d + dt.timedelta(270)).isoformat()
    return any(a <= hi and z >= lo_ for a, z in HIST.get(base(ad), ()))
rows = []
for b in B:
    t = ' / '.join(q['t'] for q in b['more']); u = homes(t); x, y = b['x'], b['y']; d0 = b['d'].isoformat(); R = 18 if u < 20 else 28 if u < 100 else 38
    c = {}
    for q in b['more']:
        for lo_, hi, l in AL.get((q['dir'], q['s']), ()):
            if lo_ - 4 <= q['n'] <= hi + 4 and (hi - lo_) <= 60: c[l] = 'address'
    for D, q in around(x, y, 60):
        k = base(q[2][2])
        if not k or q[2] in c or q[2][0] < d0 or neighbor(q[2][2], b['d']): continue
        own = (k[1], k[2]) == (b['dir'], b['s'])
        X, Y = q[0], q[1]
        if own and (abs(k[0] - b['n']) > (12 if u < 20 else 24) or (k[0] - b['n']) % 2): continue
        if D <= R or ((own or D <= 60) and same_block(x, y, X, Y) and (own or u >= 5 or D <= 30)): c[q[2]] = 'spot' if D <= R else 'corner'
    c = {l: w for l, w in c.items() if l[0] >= d0}
    pt = Point(x, y); tr = [(I[i][3].distance(pt), I[i]) for i in IT.query(pt.buffer(60))]; main = max((q for q in tr if q[0] <= 45), key=lambda q: q[1][2], default=None)
    ll = Point(x / KX, y / KY)
    rows.append(dict(addr=f"{b['n']} {b['dir']} {b['st']}", d=d0, homes=u, ca=names.get(int(float(b['ca'] or 0)), '?'), x=x, y=y, t=t, lic=sorted(c), how=sorted(set(c.values())), seen=(str(b['n']), b['s']) in SEEN, ever=bool(c) or (str(b['n']), b['s']) in SEEN, now=any(l[1] >= NOW for l in c) or (str(b['n']), b['s']) in SEEN,
        first=min((l[0] for l in c), default=None), cars=main[1][2] if main else 0, road=main[1][0] if main else None,
        ped=any(PS[i].distance(ll) * KY < 25 for i in PT.query(ll.buffer(.001))), zone=next((Z[i]['properties']['zone_class'] for i in ZT.query(ll) if zg[i].contains(ll)), '?'),
        near=len({(round(q[0] / 4), round(q[1] / 4)) for D, q in around(x, y, 200) if D > max(25, R) and q[2][1] >= NOW}),
        bus=sum(q[2] for q in bus if math.hypot(q[0] - x, q[1] - y) <= 200), l=sum(q[2] for q in L if math.hypot(q[0] - x, q[1] - y) <= 400),
        ppl=sum(q[2] for q in blk if math.hypot(q[0] - x, q[1] - y) <= 400), jobs=sum(q[3] for q in blk if math.hypot(q[0] - x, q[1] - y) <= 400)))
import pickle; pickle.dump(rows, open('/tmp/shops.pkl', 'wb'))
print(len(P), 'permits', len(rows), 'finished buildings; ever a license', sum(r['ever'] for r in rows), 'license now', sum(r['now'] for r in rows))
