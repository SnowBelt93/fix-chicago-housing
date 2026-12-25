#!/usr/bin/env python3
"""What stands around each big project today, in metres from the project's own origin, for the models on Progress > Big projects.

Buildings: Cook County's 2022 footprints and measured heights, brought up to date with OpenStreetMap where our downtown copy reaches
(newer buildings added, ones OpenStreetMap no longer has dropped). Streets, river and rails: OpenStreetMap. Lake: OpenStreetMap. Parks: the zoning map
(and OpenStreetMap downtown). Used by tools/art/projects.py. Usage: import and call window(lon, lat, half, turn)."""
import gzip, json, math, os, struct
import numpy as np
from shapely.geometry import Polygon, LineString, MultiPolygon, Point, box, shape
from shapely.ops import unary_union, polygonize, linemerge
from shapely.strtree import STRtree
from shapely import affinity
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); D = 111319.49; FT = .3048
_ = {}
def once(f):
    def g():
        if f.__name__ not in _: _[f.__name__] = f()
        return _[f.__name__]
    return g
@once
def cook():
    raw = gzip.open(os.path.join(ROOT, 'tools/raw/cook_bldg_2022.bin.gz'), 'rb').read(); n = struct.unpack_from('<I', raw, 4)[0]; o = 8; out = []
    for _k in range(n):
        h, a, m, x, y = struct.unpack_from('<ffHii', raw, o); o += 18
        if -87692000 < x < -87590000 and 41825000 < y < 41935000: out.append((h, a, x, y, o, m))
        o += 4 * (m - 1)
    return raw, out
@once
def osm(): return json.load(gzip.open(os.path.join(ROOT, 'tools/art/real/osm_downtown.json.gz')))
@once
def streets(): return json.load(gzip.open(os.path.join(ROOT, 'tools/raw/street/osm_streets.json.gz')))
@once
def zoning(): return [(f['properties'], shape(f['geometry'])) for f in json.load(gzip.open(os.path.join(ROOT, 'tools/raw/zoning.geojson.gz')))['features'] if f.get('geometry')]
def pd(num): return unary_union([g for p, g in zoning() if p.get('pd_num') == str(num)])   # degrees
def num(s):
    try: return float(str(s).replace('m', '').split()[0])
    except Exception: return None
def ring(x, xy):
    L = lambda g: LineString([xy(*p) for p in g])
    if 'g' in x: return Polygon([xy(*p) for p in x['g']]).buffer(0) if len(x['g']) > 3 and x['g'][0] == x['g'][-1] else None
    if 'm' not in x or not any(r != 'inner' for r, _g in x['m']): return None
    a = unary_union(list(polygonize(linemerge([L(g) for r, g in x['m'] if r != 'inner' and len(g) > 1])))); i = [L(g) for r, g in x['m'] if r == 'inner' and len(g) > 1]
    return a.difference(unary_union(list(polygonize(linemerge(i) if len(i) > 1 else i)))) if i else a
def polys_deg(g): return [q for q in (g.geoms if hasattr(g, 'geoms') else [g]) if q.geom_type == 'Polygon']   # the same, in degrees
def polys(g): return [q for q in (g.geoms if hasattr(g, 'geoms') else [g]) if q.geom_type == 'Polygon' and q.area > .5]
WIDE = {'motorway': 24, 'trunk': 22, 'primary': 19, 'secondary': 16, 'tertiary': 13, 'residential': 10, 'unclassified': 10, 'motorway_link': 8, 'trunk_link': 8, 'primary_link': 8, 'secondary_link': 7, 'tertiary_link': 7}
def window(lon, lat, F):
    """Everything inside F (a shapely polygon in metres around lon, lat)."""
    kx = D * math.cos(math.radians(lat)); xy = lambda x, y: ((x - lon) * kx, (y - lat) * D); back = lambda x, y: (x / kx + lon, y / D + lat)
    bx = F.bounds; w, s = back(bx[0] - 60, bx[1] - 60); e, n = back(bx[2] + 60, bx[3] + 60); inb = lambda p: w < p[0] < e and s < p[1] < n
    raw, C = cook(); B = []
    for h, a, x, y, o, m in C:
        if w * 1e6 < x < e * 1e6 and s * 1e6 < y < n * 1e6:
            d = np.frombuffer(raw, dtype='<i2', count=2 * (m - 1), offset=o).reshape(-1, 2).astype(int); g = Polygon([xy(p[0] / 1e6, p[1] / 1e6) for p in np.vstack([[0, 0], d]) + [x, y]]).buffer(0)
            if g.area > 30: B.append([g, max(3.2, h * FT)])
    O = osm(); near = lambda x: any(inb(p) for p in (x.get('g') or [q for _r, g in x.get('m', []) for q in g])); has = w > -87.6663 and s > 41.8393 and n < 41.9256   # our downtown OpenStreetMap copy covers this window
    if has:
        N = [(x['t'], g) for x in O['build'] if near(x) for g in [ring(x, xy)] if g is not None and not g.is_empty and g.area > 40]; T = STRtree([g for _t, g in N]); K = []
        for g, h in B:
            hit = sum(N[i][1].intersection(g).area for i in T.query(g)); K.append([g, h]) if hit > .2 * g.area or g.area < 120 else None
        T2 = STRtree([g for g, _h in K]) if K else None
        for t, g in N:
            if sum(K[i][0].intersection(g).area for i in T2.query(g)) < .3 * g.area:
                h = num(t.get('height') or '') or (num(t['building:levels']) * 3.4 + 2 if num(t.get('building:levels') or '') else None)
                if t.get('building') not in ('roof', 'bridge', 'construction') : K.append([g, h or 9])
        B = K
    clip = lambda g: g.intersection(F)
    river = unary_union([g for x in O['water'] if x['t'].get('natural') == 'water' and near(x) for g in [ring(x, xy)] if g is not None] or [Polygon()])
    coast = [LineString([xy(*p) for p in x['g']]) for x in O['water'] if x['t'].get('natural') == 'coastline' and 'g' in x and near(x)]; lake = Polygon()
    if coast:
        P = list(polygonize(unary_union([unary_union(coast).intersection(F.buffer(1)), F.exterior]))); land = max(P, key=lambda p: -p.representative_point().x)   # the piece farthest west is land
        lake = unary_union([p for p in P if p.representative_point().x > 0 and not p.equals(land) and p.area > 3000])
    S = {}
    for x in streets_rows(w, s, e, n):
        g = LineString([xy(*p) for p in x[1]]).buffer(WIDE.get(x[0], 9) / 2, cap_style=1); S.setdefault('fast' if x[0].startswith(('motorway', 'trunk')) else 'st', []).append(g)
    rail = [LineString([xy(*p) for p in x['g']]) for x in O['roads'] if x['t'].get('railway') in ('rail', 'subway', 'light_rail') and not x['t'].get('tunnel') and 'g' in x and near(x)]
    green = [g for x in O['green'] if x['t'].get('leisure') in ('park', 'garden') and near(x) for g in [ring(x, xy)] if g is not None] if has else []
    green += [Polygon([xy(*p) for p in q.exterior.coords]).buffer(0) for p, g in zoning() if str(p.get('zone_class', '')).startswith('POS') and inb(g.representative_point().coords[0]) for q in polys(g)]
    return dict(b=[(g, h) for g, h in B if F.contains(g.representative_point())], river=clip(river), lake=clip(lake), st=clip(unary_union(S.get('st', [Polygon()]))), fast=clip(unary_union(S.get('fast', [Polygon()]))),
                rail=clip(unary_union([r.buffer(1.6) for r in rail])) if rail else Polygon(), green=clip(unary_union(green)) if green else Polygon(), xy=xy, back=back)
def streets_rows(w, s, e, n):
    S = streets() + [x for x in osm()['roads'] if x['t'].get('highway', '').startswith(('motorway', 'trunk', 'construction')) and 'g' in x and not x['t'].get('tunnel')]; E = S if isinstance(S, list) else S.get('elements') or S.get('w') or list(S.values())[0]; out = []
    for x in E:
        t = x.get('t') or x.get('tags') or {}; g = x.get('g') or x.get('geometry') or []
        if g and isinstance(g[0], dict): g = [(p['lon'], p['lat']) for p in g]
        if t.get('highway') == 'construction': t = {'highway': t.get('construction') or 'primary'}   # a street being rebuilt is still a street
        if t.get('highway') in WIDE and any(w < p[0] < e and s < p[1] < n for p in g): out.append((t['highway'], g))
    return out
