"""What the zoomed-in ward map on /wards/ shows besides the ward: main streets (meta.json), L lines and stations (transit/data/net.json, CTA),
parks (the zoning map's parks and open space districts), rivers and expressways (transit/data/geo.json, OpenStreetMap) and the lake.
Run by hand if any of them changes:   python3 tools/wards/around.py      (needs shapely)"""
import json, os, re, gzip
from shapely.geometry import shape, LineString, MultiLineString, Polygon, box
from shapely.ops import unary_union, linemerge
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'); J = lambda p: json.load(open(os.path.join(R, p)))
m, n, g = J('meta.json'), J('transit/data/net.json'), J('transit/data/geo.json'); CITY = box(-87.96, 41.62, -87.5, 42.04)
fix = lambda n: re.sub(r'^(\d+)([A-Z][a-z])$', lambda k: k[1] + k[2].lower(), n)          # "103Rd" -> "103rd"
q = lambda p: [round(p[0], 4), round(p[1], 4)]
flat = lambda L: [v for p in L for v in q(p)]
(la0, lo0), KX, KY = n['origin'], n['kx'], n['ky']
def lines(k, want, tol):
    L = unary_union([LineString([(lo0 + a[i] / KX, la0 + a[i + 1] / KY) for i in range(0, len(a), 2)]) for nm, a in g[k] if want(nm) and len(a) > 3]).intersection(CITY)
    L = linemerge(L) if L.geom_type == 'MultiLineString' else L
    return [flat(x.coords) for x in getattr(L.simplify(tol), 'geoms', [L]) if x.length > .0008]
polys = lambda G: [p for p in getattr(G, 'geoms', [G]) if p.geom_type == 'Polygon']
z = json.load(gzip.open(os.path.join(R, 'tools/raw/zoning.geojson.gz')))
P = unary_union([shape(f['geometry']).buffer(0) for f in z['features'] if (f['properties'].get('zone_class') or '').startswith('POS')]).buffer(.0002).buffer(-.0002).simplify(.00018)
parks = [flat(p.exterior.coords) for p in polys(P) if p.area > 1.6e-6]
ll = lambda p: p if p[0] < 0 else [p[1], p[0]]
L = []
for l in n['lLines']:
    s = unary_union([LineString([ll(c[:2]) for c in p]) for p in l['paths'] if len(p) > 1]).simplify(.00015); s = linemerge(s) if s.geom_type == 'MultiLineString' else s
    L.append([l['color'], [flat(x.coords) for x in getattr(s, 'geoms', [s])]])
out = {'streets': [[fix(c['name']), [[q(p) for p in path] for path in c['paths']]] for c in m['corridors']],
       'stations': [[*q(ll(s['ll'])), re.sub(r' \(.*', '', s['name'])] for s in n['lStations']], 'lines': L, 'parks': parks,
       'river': lines('water', lambda n: 'Chicago River' in n or 'Calumet River' in n or 'Sanitary' in n or 'North Shore Channel' in n, .0002),
       'roads': lines('motorway', lambda n: any(t in n for t in ('I 90', 'I 94', 'I 55', 'I 57', 'I 290', 'I 190')) and 'I 294' not in n, .0002), 'lake': [flat(r) for r in m['lake']]}
o = os.path.join(R, 'wards', 'data', 'around.json'); json.dump(out, open(o, 'w'), separators=(',', ':')); print({k: len(v) for k, v in out.items()}, os.path.getsize(o))
