"""Pixel → lon/lat: a least-squares affine fit to street-crossing control points, or (persp) a homography for the ground in an aerial view."""
import numpy as np, math
def _err(P, L):
    lat0 = L[:, 1].mean(); return [round(math.hypot(e[0] * 111319.49 * math.cos(math.radians(lat0)), e[1] * 111319.49), 1) for e in P - L]
def fit(ctrl):   # ctrl: [((px, py), (lon, lat)), ...]
    A = np.array([[px, py, 1] for (px, py), _ in ctrl]); L = np.array([ll for _, ll in ctrl])
    M, res, *_ = np.linalg.lstsq(A, L, rcond=None)
    print('control misfit (m):', _err(A @ M, L))
    return lambda pts: [[round(v, 7) for v in (np.array([x, y, 1]) @ M)] for x, y in pts]
def similar(ctrl):   # one scale and one turn (y down): for plans with only a few good crossings
    L = np.array([ll for _, ll in ctrl]); lo0, la0 = L.mean(0); kx = 111319.49 * math.cos(math.radians(la0)); A = []; b = []
    for (x, y), (lo, la) in ctrl: A += [[x, y, 1, 0], [-y, x, 0, 1]]; b += [(lo - lo0) * kx, (la - la0) * 111319.49]
    p, q, tx, ty = np.linalg.lstsq(np.array(A, float), np.array(b), rcond=None)[0]
    g = lambda x, y: (lo0 + (p * x + q * y + tx) / kx, la0 + (-p * y + q * x + ty) / 111319.49)
    print('scale (m/px):', round(math.hypot(p, q), 4), 'turn:', round(math.degrees(math.atan2(q, p)), 2), 'misfit (m):', _err(np.array([g(*c[0]) for c in ctrl]), L))
    return lambda pts: [[round(v, 7) for v in g(x, y)] for x, y in pts]
def persp(ctrl, guess=None):   # the ground plane of an aerial picture; a longitude of None is solved for (one shared value)
    from scipy.optimize import least_squares
    K = [(p, (guess if ll[0] is None else ll[0], ll[1])) for p, ll in ctrl if guess or ll[0] is not None]; L = np.array([ll for _, ll in K]); lo0, la0 = L.mean(0); kx = 111319.49 * math.cos(math.radians(la0)); A = []
    for (x, y), (lo, la) in K:
        x, y = x / 1000, y / 1000; u, v = (lo - lo0) * kx / 100, (la - la0) * 1113.1949; A += [[x, y, 1, 0, 0, 0, -u * x, -u * y, -u], [0, 0, 0, x, y, 1, -v * x, -v * y, -v]]
    h = np.linalg.svd(np.array(A))[2][-1]; h = h / h[8]
    def at(h, x, y): u, v, w = np.append(h[:8], 1).reshape(3, 3) @ [x / 1000, y / 1000, 1]; return u / w * 100, v / w * 100      # metres
    def res(q):
        r = []
        for (x, y), (lo, la) in ctrl: u, v = at(q, x, y); r += [u - (q[8] * 100 if lo is None else (lo - lo0) * kx), v - (la - la0) * 111319.49]
        return r
    q = least_squares(res, np.append(h[:8], (guess - lo0) * kx / 100 if guess else 0.), x_scale='jac', loss='soft_l1', f_scale=4).x; g = lambda x, y: (lambda u, v: (lo0 + u / kx, la0 + v / 111319.49))(*at(q, x, y)); r = res(q)
    print('ground misfit (m):', [round(math.hypot(r[i], r[i + 1]), 1) for i in range(0, len(r), 2)])
    return lambda pts: [[round(v, 7) for v in g(x, y)] for x, y in pts]
def rect(x0, y0, x1, y1): return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
def area(p):   # square metres of a lon/lat ring
    kx = 111319.49 * math.cos(math.radians(p[0][1])); q = [((x - p[0][0]) * kx, (y - p[0][1]) * 111319.49) for x, y in p]
    return abs(sum(q[i][0] * q[i - 1][1] - q[i - 1][0] * q[i][1] for i in range(len(q)))) / 2
FT = .3048 / 3.4                       # feet → our 3.4 m stories: heights published in feet are kept, whatever the plan's floor count
HOME = 1026 * .092903                  # m2 of floor per home, as everywhere on the site

def settle(groups, reach=26, nudge=16):
    """Plans read off aerial pictures land a few metres out. Slide each group (everything read from one picture) together, then any building that still stands in a
    street on its own, by the least that clears the streets that exist today (OpenStreetMap centerlines, 66 ft local and 80 ft main rights-of-way)."""
    import json, glob, os
    from shapely.geometry import LineString, Polygon, box
    from shapely.ops import unary_union
    from shapely.affinity import translate
    root = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); D = 111319.49
    allp = [q for g in groups for b in g for q in b['p']]; lo0, la0 = allp[0]; kx = D * math.cos(math.radians(la0)); M = lambda x, y: ((x - lo0) * kx, (y - la0) * D)
    bb = box(min(q[0] for q in allp) - .003, min(q[1] for q in allp) - .003, max(q[0] for q in allp) + .003, max(q[1] for q in allp) + .003); R = []
    for fn in glob.glob(root + '/street/data/t/*.json'):
        ix, iy = map(int, os.path.basename(fn)[:-5].split('_'))
        if not box(ix / 100 - 88, iy / 100 + 41, ix / 100 - 87.99, iy / 100 + 41.01).buffer(.01).intersects(bb): continue
        for w in json.load(open(fn))['w']:
            c = w[13]; L = [M(ix / 100 - 88 + c[i] / 1e6, iy / 100 + 41 + c[i + 1] / 1e6) for i in range(0, len(c), 2)]
            if len(L) > 1 and w[1] and w[2] <= 4: R.append(LineString(L).buffer(12.2 if w[2] <= 2 else 10.06, cap_style=2))
    road = unary_union(R); out = []
    for g in groups:
        P = [Polygon([M(*q) for q in b['p']]).buffer(0) for b in g]; U = unary_union(P); near = road.intersection(U.buffer(reach + 5)); best = None
        for r in range(0, reach + 1, 2):
            for a in range(0, 360, 15) if r else (0,):
                dx, dy = r * math.cos(math.radians(a)), r * math.sin(math.radians(a)); c = translate(U, dx, dy).intersection(near).area + r * .004 * U.area
                if best is None or c < best[0]: best = (c, dx, dy, r)
        P = [translate(q, best[1], best[2]) for q in P]; moved = []
        for i, q in enumerate(P):
            ov = q.intersection(near).area; dx = dy = 0
            if ov > .02 * q.area:
                rest = unary_union([z for j, z in enumerate(P) if j != i]); base = q.intersection(rest).area; b = None
                for r in range(0, nudge + 1):
                    for a in range(0, 360, 15) if r else (0,):
                        x, y = r * math.cos(math.radians(a)), r * math.sin(math.radians(a)); z = translate(q, x, y); c = z.intersection(near).area + 3 * max(0, z.intersection(rest).area - base) + r * .01 * q.area
                        if b is None or c < b[0]: b = (c, x, y)
                dx, dy = b[1], b[2]; P[i] = translate(q, dx, dy); moved.append(round(math.hypot(dx, dy)))
            g[i]['p'] = [[round(x + (best[1] + dx) / kx, 7), round(y + (best[2] + dy) / D, 7)] for x, y in g[i]['p']]
        out.append((round(best[1]), round(best[2]), moved, round(sum(q.intersection(near).area for q in P))))
    print('settled off the streets: group shift x, y (m), single moves, m2 still in a street:', out)
