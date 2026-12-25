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
