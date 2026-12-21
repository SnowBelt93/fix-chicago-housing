#!/usr/bin/env python3
"""Where the L runs on a structure above the street, for the housing tool's street-level walk -> b/el.json.
Tracks are OpenStreetMap subway ways (main's tools/raw/transit/osm_rail.json.gz: pass its path). OpenStreetMap's download
here has no bridge or tunnel tags, so the elevated stretches are picked by hand below (subways, expressway medians, ground-level
and embankment sections are left out). Parallel tracks closer than 6 m become one structure. Output: [[[lon, lat], ...], ...]."""
import gzip, json, math, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
W = json.loads(gzip.open(sys.argv[1]).read())['ways'].values()
def elevated(lon, lat):
    if lat > 41.9175 and lat < 42.0205 and lon > -87.6925 and lon < -87.62: return True       # Red, Purple, Brown north of the State Street subway; Brown east of Rockwell
    if 41.8755 < lat <= 41.9175 and -87.6555 < lon < -87.6255: return True                    # Brown and Purple to the Loop, the Loop itself, Lake Street
    if 41.9073 < lat < 41.9245 and -87.6985 < lon < -87.676: return True                      # Blue: Damen to California
    if 41.8835 < lat < 41.8885 and -87.757 < lon <= -87.6255: return True                     # Green and Pink over Lake Street
    if 41.8525 < lat < 41.8855 and -87.6725 < lon < -87.6665: return True                     # Pink along Paulina
    if 41.8505 < lat < 41.8545 and -87.7295 < lon <= -87.6665: return True                    # Pink to Pulaski
    if 41.7765 < lat <= 41.8755 and -87.6335 < lon < -87.6045: return True                    # Green and Orange south of the Loop, Green to 63rd
    if 41.7765 < lat < 41.7825 and -87.6665 < lon <= -87.6045: return True                    # Green to Ashland/63rd and Cottage Grove
    return False
def skip(name, lon, lat):
    n = name or ''
    if 'Red' in n and lat < 41.9175: return True        # the State Street subway and the Dan Ryan median
    if 'State Street Subway' in n or 'Dearborn' in n or 'Subway' in n and 'Milwaukee' in n: return True
    if 'Dan Ryan' in n or 'Congress' in n or 'Forest Park' in n or 'Skokie' in n: return True
    return False
O = (41.85, -87.65); KX = 111319.49 * math.cos(math.radians(O[0])); KY = 111319.49
names = {}; seen = {}; out = []
near = lambda x, y, d: any(math.hypot(x - a, y - b) < 6 and abs(ux * d[0] + uy * d[1]) > .8 for i in range(-1, 2) for j in range(-1, 2) for a, b, ux, uy in seen.get((int(x // 6) + i, int(y // 6) + j), ()))
ways = sorted((w for w in W if w[0] == 'subway'), key=lambda w: -len(w[3]))
for kind, usage, name, pts in ways:
    names[(usage, name)] = names.get((usage, name), 0) + 1
    if usage in ('yard', 'siding', 'spur', 'crossover'): continue
    P = [((lon - O[1]) * KX, (lat - O[0]) * KY, lon, lat) for lon, lat in pts]; run = []; add = []
    for a, b in zip(P, P[1:]):
        L = math.hypot(b[0] - a[0], b[1] - a[1]) or 1e-6; d = ((b[0] - a[0]) / L, (b[1] - a[1]) / L); n = max(1, math.ceil(L / 8))
        for k in range(n):
            t = k / n; x, y, lon, lat = (a[i] + (b[i] - a[i]) * t for i in range(4))
            if elevated(lon, lat) and not skip(name, lon, lat) and not near(x, y, d): run.append((lon, lat)); add.append((x, y, *d))
            else:
                if len(run) > 3: out.append(run)
                run = []
    if len(run) > 3: out.append(run)
    for x, y, ux, uy in add: seen.setdefault((int(x // 6), int(y // 6)), []).append((x, y, ux, uy))
def thin(r):   # drop points that sit on a straight line (within 0.3 m)
    P = [((a - O[1]) * KX, (b - O[0]) * KY) for a, b in r]; keep = [0]
    def rec(i, j):
        (x0, y0), (x1, y1) = P[i], P[j]; L = math.hypot(x1 - x0, y1 - y0) or 1e-6; m, k = 0, None
        for q in range(i + 1, j):
            d = abs((P[q][0] - x0) * (y1 - y0) - (P[q][1] - y0) * (x1 - x0)) / L
            if d > m: m, k = d, q
        if m > .3: rec(i, k); keep.append(k); rec(k, j)
    rec(0, len(P) - 1); keep.append(len(P) - 1); return [[round(r[i][0], 6), round(r[i][1], 6)] for i in sorted(set(keep))]
out = [thin(r) for r in out]
json.dump(out, open(os.path.join(ROOT, 'b', 'el.json'), 'w'), separators=(',', ':'))
km = sum(math.hypot((b[0] - a[0]) * KX, (b[1] - a[1]) * KY) for r in out for a, b in zip(r, r[1:])) / 1000
print(len(out), 'pieces', round(km, 1), 'km'); print(sorted(names.items(), key=lambda r: -r[1])[:25])
