"""ballot/areas.json: the 22 police districts, and the precincts that have their own ballot question, as rings a browser can test a point against. python3 tools/elections/areas.py ../fch-main"""
import gzip, json, sys, os
from shapely.geometry import shape, Point
from shapely.ops import unary_union
sys.path.insert(0, os.path.dirname(__file__)); from questions import Q
M = sys.argv[1] if len(sys.argv) > 1 else '../fch-main'; g = lambda n: json.load(gzip.open(f'{M}/tools/raw/elections/{n}.geojson.gz'))
def rings(s, t):
    s = s.simplify(t, preserve_topology=True); P = [s] if s.geom_type == 'Polygon' else list(s.geoms)
    return [[[[round(x, 5), round(y, 5)] for x, y in r.coords] for r in [p.exterior, *p.interiors]] for p in P if p.area > 1e-8]
pol, pre = g('police'), g('precincts'); by = {}
for f in pol['features']: by.setdefault(int(f['p']['dist_num']), []).append(shape(f['g']).buffer(0))
by.pop(31, None); assert len(by) == 22, sorted(by)      # 31 is land inside other towns, not a Chicago district
want = {(w, p) for q in Q for w, ps in q['where'].items() if ps for p in ps}; got = {}
for f in pre['features']:
    k = (int(float(f['p']['ward'])), int(float(f['p']['precinct'])))
    if k in want: got[k] = shape(f['g']).buffer(0)
assert set(got) == want, want - set(got); print('precincts from', pre['src'])
W = {w['ward']: unary_union([shape({'type': 'Polygon', 'coordinates': p}).buffer(0) for p in w['polys']]) for w in json.load(open('wards.json'))}
for (w, p), s in got.items():
    if s.intersection(W[w]).area / s.area < .97: print('CHECK: precinct', p, 'is not wholly in ward', w, round(s.intersection(W[w]).area / s.area, 2))
o = {'police': {str(k): rings(unary_union(v), .00012) for k, v in sorted(by.items())}, 'pre': {f'{w}-{p}': rings(s, .00003) for (w, p), s in sorted(got.items())}}
json.dump(o, open('ballot/areas.json', 'w'), separators=(',', ':')); print(os.path.getsize('ballot/areas.json') // 1024, 'KB')
