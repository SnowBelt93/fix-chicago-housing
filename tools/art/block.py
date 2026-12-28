"""One real block, 2013 and today, for the two-flats story: the city's building outlines in clay, from one camera.
   python3.11 tools/art/block.py <leavitt|wilcox|all> <outdir> [width samples]      writes <name>-then.png, <name>-now.png and <name>.json (what happened to the flats in view)
2013 = every building in b/<area>.wasm that stood in the city's 2013 file. Today = those still standing plus the ones added by Cook County's 2022 survey.
The flats that came down are brick colored; what replaced each one has its color on the story's map (red one house, blue as many homes or more, amber an empty lot)."""
import sys, os, math, json
H = os.path.dirname(os.path.abspath(__file__)); R = os.path.dirname(os.path.dirname(H)); sys.path[:0] = [H, os.path.join(R, 'tools', 'mega')]
import numpy as np, bpy, kit, around as A
from projects import paint, solids, trees, scatter
from mathutils import Vector
from shapely.geometry import Polygon, Point, box
from shapely.ops import unary_union
D = 111319.49; FL = 3.3
#            lon, lat, compass turn, look-down angle, metres across
P = {'leavitt': (-87.68245, 41.94595, -118, 37, 180), 'wilcox': (-87.73245, 41.87895, -118, 37, 180)}
AREAS = json.load(open(os.path.join(R, 'meta.json')))['areas']; LOTS = json.load(open(os.path.join(R, 'stories', 'two-flats', 'lots.json')))
def buildings(lon, lat, r):
    """(polygon in metres from lon, lat, stories, stood in 2013?, standing today?) within r metres."""
    ex = np.frombuffer(open(os.path.join(R, 'b', 'extra.wasm'), 'rb').read(), np.uint8); off = 0; out = []; kx = D * math.cos(math.radians(lat))
    for a in AREAS:
        buf = open(os.path.join(R, 'b', f"{a['num']}.wasm"), 'rb').read(); n, v = (int(q) for q in np.frombuffer(buf, "<u4", 2)); lo, la = np.frombuffer(buf, '<f8', 2, 8); e = ex[off:off + n]; off += n
        if abs(lo - lon) > .09 or abs(la - lat) > .09: continue
        V = np.frombuffer(buf, '<i2', 2 * v, 24).reshape(-1, 2) * .5; p = 24 + 4 * v; nv = np.frombuffer(buf, np.uint8, n, p); st = np.frombuffer(buf, np.uint8, n, p + n); s = np.concatenate([[0], np.cumsum(nv.astype(np.int64))]).astype(np.int64); k0 = D * math.cos(math.radians(la))
        X = V[:, 0] / k0 + lo; Y = V[:, 1] / D + la; n13 = a.get('n13') or a['n']
        for i in np.where((np.abs(X[s[:-1]] - lon) * kx < r) & (np.abs(Y[s[:-1]] - lat) * D < r))[0]:
            g = Polygon(list(zip((X[s[i]:s[i + 1]] - lon) * kx, (Y[s[i]:s[i + 1]] - lat) * D))).buffer(0)
            g = g.buffer(-.18, join_style=2)
            if g.area > 12: out.append((g, int(st[i]) or 1, bool(i < n13), not (e[i] & 64)))
    return out
def make(name, out, W=1600, samples=64):
    lon, lat, az, el, ww = P[name]; k0 = D * math.cos(math.radians(lat)); N = [q for q in LOTS if q[2] <= 2022 and math.hypot((q[0] - lon) * k0, (q[1] - lat) * D) < 105]; lon, lat = sum(q[0] for q in N) / len(N), sum(q[1] for q in N) / len(N)      # aim at the middle of the flats that came down
    HH = round(W * .56); kit.reset(); kx = D * math.cos(math.radians(lat)); a, e = math.radians(az), math.radians(el); hh = ww * HH / W
    right = Vector((-math.sin(a), math.cos(a), 0)); fwd = Vector((-math.cos(a), -math.sin(a), 0)); c2 = lambda s, t: right * s + fwd * t; near, far = -hh / 2 / math.sin(e), hh / 2 / math.sin(e)
    F = Polygon([(v.x, v.y) for v in (c2(-ww / 2 - 20, near - 60), c2(ww / 2 + 20, near - 60), c2(ww / 2 + 20, far + 20), c2(-ww / 2 - 20, far + 20))]); G = A.window(lon, lat, F)
    C = {k: paint(k, *v) for k, v in dict(ground=('#cfdcc4',), st=('#c6ced6',), walk=('#eef1f3',), fast=('#c3cbd2',), rail=('#a3abb3',), green=('#c2d6b4',), tree=('#7fa870',), gray=('#eceef0', 3.3, .85, .93), brick=('#b8694c', 3.3, .85, .84), house=('#c8354a', 3.3, .8, .84), more=('#2b5da0', 3.3, .8, .82), pad=('#e8a13a',), other=('#8a97a6', 3.3, .85, .86)).items()}
    solids([(F, -4, 0)], C['ground'], 'land'); solids([(G['st'].buffer(3.4).difference(G['st'].buffer(-1)), 0, .16)], C['walk'], 'walk'); solids([(G['st'].buffer(-1), 0, .2)], C['st'], 'st'); solids([(G['fast'], .3, 1.2)], C['fast'], 'fast'); solids([(G['rail'], .2, .45)], C['rail'], 'rail'); solids([(G['green'].difference(G['st']), 0, .3)], C['green'], 'green')
    B = [b for b in buildings(lon, lat, 260) if b[0].intersects(F)]; Q = []
    for q in LOTS:
        if q[2] > 2022: continue
        x, y = (q[0] - lon) * kx, (q[1] - lat) * D
        if abs(x) > 260 or abs(y) > 260: continue
        o = q[8]; g = Polygon([(x + o[i] / 10, y + o[i + 1] / 10) for i in range(0, len(o), 2)]).buffer(0)
        if g.intersects(F): Q.append((g, q[4], q[3], q[7]))
    hit = lambda g: next((q for q in Q if q[0].intersection(g).area > .3 * min(g.area, q[0].area)), None); same, then, now = [], [], []; done = set()
    for g, s, old, up in B:
        z = s * FL + .8; q = hit(g)
        if q and old: then.append(('brick', g, 0, z)); continue
        if old and up: same.append((g, 0, z)); continue
        if old: then.append(('gray', g, 0, z)); continue
        k = {1: 'house', 2: 'more', 3: 'other'}.get(q[1], 'gray') if q else 'gray'; now.append((k, g, 0, z)); done.add(id(q)) if q else None
    now.append(('pad', unary_union([q[0].buffer(1, join_style=2) for q in Q if q[1] == 0] or [Polygon()]), 0, .5))
    for q in Q:
        if q[1] == 0: pass
        elif id(q) not in done: now.append(({1: 'house', 2: 'more'}.get(q[1], 'other'), q[0], 0, 3 * FL))          # built since the 2022 survey: the old outline, three floors
    solids(same, C['gray'], 'same'); both = unary_union([b[0] for b in B] + [q[0] for q in Q]).buffer(2.6); yard = F.difference(G['st'].buffer(1.5)).difference(G['fast']).difference(both)
    trees([p for p in scatter(yard, 11, n=420)], C['tree'], 2.6)
    sets = [[solids([x[1:] for x in L if x[0] == k], C[k], n + k) for k in {x[0] for x in L}] for n, L in (('t', then), ('n', now))]
    cam = kit.rig(ww, target=(0, 0, 0), elev=el, azim=az, dist=3000, sun=(44, az + 62), sun_e=3.0, world='#eef3f8', world_e=.8); cam.data.clip_end = 9000; cam.data.sensor_fit = 'HORIZONTAL'; bpy.context.scene.render.film_transparent = False
    for i, tag in enumerate(('then', 'now')):
        for j in (0, 1):
            for o in sets[j]:
                if o: o.hide_render = j != i
        kit.render(os.path.join(out, f'{name}-{tag}.png'), W, HH, samples=samples, transparent=False)
    V = [q for q in Q if abs(Vector((q[0].centroid.x, q[0].centroid.y, 0)).dot(right)) < ww * .49 and near < Vector((q[0].centroid.x, q[0].centroid.y, 0)).dot(fwd) < far]
    J = dict(flats=len(V), empty=sum(q[1] == 0 for q in V), house=sum(q[1] == 1 for q in V), more=sum(q[1] == 2 for q in V), other=sum(q[1] == 3 for q in V), addr=sorted(q[3] for q in V)); json.dump(J, open(os.path.join(out, name + '.json'), 'w')); print(name, J)
if __name__ == '__main__':
    out = sys.argv[2]; os.makedirs(out, exist_ok=True); W, S = (int(sys.argv[3]), int(sys.argv[4])) if len(sys.argv) > 4 else (1600, 64)
    for k in (P if sys.argv[1] == 'all' else sys.argv[1].split(',')): make(k, out, W, S)
