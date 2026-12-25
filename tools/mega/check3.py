"""An independent look at the nine models, from the finished meta.json rather than the tracing files:
  python3 tools/mega/check3.py
For each project: buildings outside its own planned development on the city's zoning map, buildings standing on a street or track (OpenStreetMap centerlines
in street/data/t; planned new streets aren't there), buildings of different phases that overlap, floor area against the homes it plans, and the tallest building
against the tallest the plan allows."""
import gzip, json, math, os, glob
from shapely.geometry import Polygon, LineString, shape
from shapely.ops import unary_union
from shapely.strtree import STRtree
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); D = 111319.49
M = json.load(open(ROOT + '/meta.json'))['megaSites']
P = {'The 78': (['1434'], 10000, 950), 'Foundry Park': (['1439'], 3737, 520), '1901 Project': (['522'], 9463, 660), 'Bronzeville Lakefront': (['1509'], 6800, 450), 'North Union': (['1503', '447'], 2656, 700),
     'Cabrini-Green (CHA)': ([], 4080, 270), 'Halsted Pointe': (['1522'], 2650, 590), 'Halsted Landing': (['1399'], 2451, 650), 'NOMA': (['1552', '1553'], 2269, 620)}
Z = {}
for f in json.load(gzip.open(ROOT + '/tools/raw/zoning.geojson.gz'))['features']:
    n = str(f['properties'].get('pd_num') or '').lstrip('0')
    if n and f['geometry']: Z.setdefault(n, []).append(shape(f['geometry']).buffer(0))
ST = []
for fn in glob.glob(ROOT + '/street/data/t/*.json'):
    ix, iy = map(int, os.path.basename(fn)[:-5].split('_')); T = json.load(open(fn))
    for w in T['w']:
        c = w[13]; pts = [(ix / 100 - 88 + c[i] / 1e6, iy / 100 + 41 + c[i + 1] / 1e6) for i in range(0, len(c), 2)]
        if len(pts) > 1: ST.append((w[1], w[2], LineString(pts)))
T_ = STRtree([q[2] for q in ST])
for name, S in M.items():
    pds, homes, cap = P[name]; kx = D * math.cos(math.radians(S['lat'])); m = lambda g: g  # work in metres around the site
    loc = lambda ln: LineString([((x - S['lon']) * kx, (y - S['lat']) * D) for x, y in ln.coords])
    from shapely.affinity import affine_transform
    B = []
    for r, st, use, ph, *hole in S["bld"]:
        ring = lambda q: [(q[i], q[i + 1]) for i in range(0, len(q), 2)]
        g = Polygon(ring(r), [ring(h) for h in hole if isinstance(h, list) and h and not isinstance(h[0], list)]); B.append((g.buffer(0), st, use, ph))
    Zs = [g for n in pds for g in Z.get(n, [])]; allb = unary_union([b[0] for b in B]); fl = sum(b[0].area * b[1] for b in B if b[2] in (0, 3))
    # a tower standing on its own podium covers it from the ground up in the data; count that floor area once
    over = sum(a[0].intersection(b[0]).area * min(a[1], b[1]) for i, a in enumerate(B) for b in B[i + 1:] if a[2] in (0, 3) and b[2] in (0, 3) and a[0].intersects(b[0]))
    out = [];
    if Zs:
        z = affine_transform(unary_union(Zs), [kx, 0, 0, D, -S['lon'] * kx, -S['lat'] * D]); out = [(round(b[0].difference(z).area), b[1], [round(v) for v in b[0].centroid.coords[0]]) for b in B if b[0].difference(z.buffer(2)).area > .1 * b[0].area]
    x0, y0, x1, y1 = allb.bounds; from shapely.geometry import box
    near = [ST[i] for i in T_.query(box(S['lon'] + x0 / kx, S['lat'] + y0 / D, S['lon'] + x1 / kx, S['lat'] + y1 / D))]
    hit = [(n or '(unnamed)', c, round(L.intersection(allb.buffer(-2)).length)) for n, c, l in near for L in [loc(l)] if L.intersection(allb.buffer(-2)).length > 4]
    ov = [(round(a[0].intersection(b[0]).area), a[1], b[1], a[3], b[3]) for i, a in enumerate(B) for b in B[i + 1:] if a[3] != b[3] and a[0].intersection(b[0]).area > 25]
    top = max(b[1] for b in B) * 3.4 / .3048
    print(f"{name}: {len(B)} pieces, homes floor area {(fl - over) / .092903 / 1e6:.2f}M sq ft = {(fl - over) / .092903 / homes:,.0f} sq ft a home ({homes:,}); tallest ~{top:,.0f} ft of {cap}")
    print('   outside its zoning area:', out or 'none'); print('   on a street:', hit or 'none'); print('   phases overlapping:', ov or 'none')
