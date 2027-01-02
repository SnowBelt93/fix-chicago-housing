"""The River star, Shape Chicago's logo (owner, Jan. 1, 2027): the flag's six-point star split by the Chicago River.
One arm of the river comes in from the lake (right), one goes northwest and one southwest, which leaves the North Side on top,
the West Side on the left and the South Side below, two points each.
   python3 tools/art/riverstar.py            prints the paths and writes shape/logo/*.svg and shape/icon.svg
Needs shapely. The star keeps the flag star's own proportions (14 inches across its points, 6 inside)."""
import math, os
from shapely.geometry import Polygon, LineString
from shapely.ops import unary_union
K, RED, BLUE, INK = 6 / 14, '#e4002b', '#41b6e6', '#1a1d21'
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')
def star(R=50, k=K):
    return Polygon([(50 + R * (1 if i % 2 == 0 else k) * math.cos(math.radians(90 + 30 * i)), 50 + R * (1 if i % 2 == 0 else k) * math.sin(math.radians(90 + 30 * i))) for i in range(12)])
def bend(P, n=24):
    P = [P[0], *P, P[-1]]; o = []
    for a, b, c, e in zip(P, P[1:], P[2:], P[3:]):
        for i in range(n):
            t = i / n; o.append(tuple(.5 * ((2 * b[j]) + (-a[j] + c[j]) * t + (2 * a[j] - 5 * b[j] + 4 * c[j] - e[j]) * t * t + (-a[j] + 3 * b[j] - 3 * c[j] + e[j]) * t ** 3) for j in (0, 1)))
    return LineString(o + [P[-1]])
def river(w):
    c = (48, 50); g = unary_union([LineString([(104, 50), (60, 50), c]).buffer(w / 2, cap_style='flat'), bend([c, (44.5, 56), (39.5, 64), (31.5, 78), (22, 96)]).buffer(w / 2), bend([c, (45.5, 43), (40.5, 34), (31, 20), (21, 4)]).buffer(w / 2)])
    return g.buffer(2.2).buffer(-2.2)
def pieces(w=9):
    """north, west, south"""
    P = [q for q in star().difference(river(w)).geoms if q.area > 20]
    w_ = min(P, key=lambda q: q.centroid.x); r = [q for q in P if q is not w_]; return max(r, key=lambda q: q.centroid.y), w_, min(r, key=lambda q: q.centroid.y)
def path(q, size=24, tol=.12):
    k = size / 100; f = lambda v: f'{v:.2f}'.rstrip('0').rstrip('.')
    return 'M' + 'L'.join(f'{f(x * k)} {f((100 - y) * k)}' for x, y in q.simplify(tol).exterior.coords[:-1]) + 'Z'
def mark(w=9, size=24): return ''.join(path(q, size) for q in pieces(w))
def svg(fill=RED, w=8, size=100, bg='', extra=''): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {size} {size}">{bg}<path fill="{fill}" d="{mark(w, size)}"/>{extra}</svg>'
BRAND = f'<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="{RED}" d="{mark(9)}"/></svg>'
if __name__ == '__main__':
    os.makedirs(ROOT + '/shape/logo', exist_ok=True)
    W = lambda n, s: open(f'{ROOT}/shape/{n}', 'w').write(s)
    W('logo/star.svg', svg()); W('logo/star-white.svg', svg('#ffffff')); W('logo/star-ink.svg', svg(INK)); W('icon.svg', svg(w=11))
    print(len(BRAND), BRAND)
