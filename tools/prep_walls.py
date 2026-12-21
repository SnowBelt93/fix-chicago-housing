#!/usr/bin/env python3
"""What each small residential building is really made of, for the street view → b/walls.wasm.
Cook County Assessor building characteristics (tools/raw/cook_facade_chi.csv.gz: outside wall, roof, type of house, enclosed
porch, garage), matched to the footprints the way prep_year.py does it: the parcel point's footprint, else the nearest one
within 12 m. Buildings with 7+ homes, shops and offices aren't in this file: 0 = unknown.
Format (little-endian): uint32 areas, then per area: uint32 area number, uint32 N, uint8 a[N], uint8 b[N], padded to 4 bytes.
  a: bits 0-2 wall (1 masonry, 2 frame, 3 frame and masonry, 4 stucco), bits 3-5 type (1 one story, 2 one and a half,
     3 two, 4 three or more, 5 split level), bits 6-7 roof (1 shingle or other sloped roof, 2 tar and gravel, i.e. flat)
  b: bits 0-1 enclosed porch (1 frame, 2 masonry)"""
import csv, gzip, json, math, os, struct, sys
import numpy as np
from shapely.geometry import Point, Polygon
from shapely.strtree import STRtree
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'tools'))
from check_illegal import read_area
RAW = os.path.join(ROOT, 'tools', 'raw')
W = {'Masonry': 1, 'Frame': 2, 'Frame + Masonry': 3, 'Stucco': 4}
T = {'1 Story': 1, '1.5 Story': 2, '2 Story': 3, '3 Story +': 4, 'Split Level': 5}
F = {}
for r in csv.DictReader(gzip.open(os.path.join(RAW, 'cook_facade_chi.csv.gz'), 'rt')):
    p = r['pin'].zfill(14); w = W.get(r['char_ext_wall'], 0)
    if not w or p in F and float(r['card'] or 1) > F[p][2]: continue
    roof = r['char_roof_cnst'] or ''; po = r['char_porch'] or ''
    a = w | T.get(r['char_type_resd'], 0) << 3 | (2 if 'Tar' in roof else 1 if roof else 0) << 6
    F[p] = (a, 1 if po.startswith('Frame') else 2 if po.startswith('Masonry') else 0, float(r['card'] or 1))
print('parcels', len(F), flush=True)
P = []
for r in csv.DictReader(gzip.open(os.path.join(RAW, 'cook_parcels_chi.csv.gz'), 'rt')):
    f = F.get(r['pin'].zfill(14))
    if f:
        try: P.append((float(r['lon']), float(r['lat']), f[0], f[1]))
        except ValueError: pass
pts = np.array([[a, b] for a, b, *_ in P])
meta = json.load(open(os.path.join(ROOT, 'meta.json'))); out = [struct.pack('<I', len(meta['areas']))]; known = homes = 0
for a in meta['areas']:
    A = read_area(a['num']); kx = 111319.49 * math.cos(math.radians(A['lat0'])); ky = 111319.49
    geoms = [Polygon(p) if len(p) >= 3 else Point(p[0]) for p in A['polys']]; tree = STRtree(geoms)
    cent = np.array([[g.centroid.x, g.centroid.y] for g in geoms]); lo, hi = cent.min(0) - .002, cent.max(0) + .002
    sel = np.where((pts[:, 0] > lo[0]) & (pts[:, 0] < hi[0]) & (pts[:, 1] > lo[1]) & (pts[:, 1] < hi[1]))[0]
    a1 = np.zeros(A['N'], np.uint8); b1 = np.zeros(A['N'], np.uint8); best = {}
    q = [Point(P[j][0], P[j][1]) for j in sel]
    hits = {}
    if q:
        for i, k in zip(*tree.query(q, predicate='within')): hits.setdefault(int(i), int(k))
        for i in range(len(q)):
            k = hits.get(i)
            if k is None:
                k = int(tree.nearest(q[i]))
                if math.hypot((cent[k][0] - q[i].x) * kx, (cent[k][1] - q[i].y) * ky) >= 12: continue
            if not a1[k]: a1[k] = P[sel[i]][2]; b1[k] = P[sel[i]][3]
    known += int((a1 > 0).sum()); out.append(struct.pack('<II', a['num'], A['N'])); b = a1.tobytes() + b1.tobytes(); out.append(b + b'\0' * ((4 - len(b) % 4) % 4))
open(os.path.join(ROOT, 'b', 'walls.wasm'), 'wb').write(b''.join(out)); print('buildings with a real wall material', known)
