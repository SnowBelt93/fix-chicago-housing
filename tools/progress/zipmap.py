"""Chicago's ZIP code areas for the rent map on Progress → Rents: Census ZIP areas (2020) cut to the city, as SVG paths in the ward map's projection.
   By hand, once: python3 tools/progress/zipmap.py <zcta.geojson.gz from main's tools/raw/lot/>      (needs shapely) → progress/data/zips.json"""
import gzip, json, math, os, sys
from shapely.geometry import shape, Polygon
from shapely.ops import unary_union
from shapely.validation import make_valid
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); W = 300; LON0, LON1, LAT1 = -87.945, -87.52, 42.03; K = math.cos(math.radians(41.85)); SC = W / ((LON1 - LON0) * K)
city = unary_union([make_valid(Polygon(p[0], p[1:])).buffer(.0006) for w in json.load(open(os.path.join(ROOT, 'wards.json'))) for p in w['polys']]).buffer(-.0004); out = {}
P = lambda r: 'M' + ' '.join(f'{(x - LON0) * K * SC:.1f},{(LAT1 - y) * SC:.1f}' for x, y in r.coords[:-1]) + 'Z'
for f in json.load(gzip.open(sys.argv[1], 'rt'))['features']:
    g = make_valid(shape(f['geometry'])); c = g.intersection(city)
    if c.area < .12 * g.area and c.area < 2e-4: continue                       # a suburb's ZIP that only touches the city
    c = c.simplify(.0003); parts = [p for p in getattr(c, 'geoms', [c]) if p.geom_type == 'Polygon' and p.area > 1e-6]; b = max(parts, key=lambda p: p.area).representative_point()
    out[f['properties']['id']] = [''.join(P(p.exterior) for p in parts), round((b.x - LON0) * K * SC, 1), round((LAT1 - b.y) * SC, 1), round(c.area * 1e4, 2)]
json.dump(out, open(os.path.join(ROOT, 'progress', 'data', 'zips.json'), 'w'), separators=(',', ':')); print(len(out), os.path.getsize(os.path.join(ROOT, 'progress', 'data', 'zips.json')))
