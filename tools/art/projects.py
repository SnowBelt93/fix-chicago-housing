"""The big projects on Progress, each in its real surroundings: the city around it in plain gray clay, the plan in color.
   python3.11 tools/art/projects.py <name|all> <outdir> [width samples]
   python3.11 tools/art/projects.py <name|all> <outdir> parts        only what the page needs to raise the buildings: each planned building by itself, what stands in front of them, and the cleared site
Two pictures from one camera, <name>-today.png and <name>-plan.png, plus <name>.json: every planned building's outline in picture pixels, so the page can
raise them one after another, each from its own picture, back to front (Dec. 25, 2026: cutting them out of the finished picture put back roofs over front towers) (tools/mega/around.py has the surroundings, meta.json megaSites the plans, traced by tools/mega/build.py)."""
import sys, os, math, json
H = os.path.dirname(os.path.abspath(__file__)); R = os.path.dirname(os.path.dirname(H)); sys.path[:0] = [H, os.path.join(R, 'tools', 'mega')]
import bpy, bmesh, kit, around as A
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view as w2c
from shapely.geometry import Polygon, Point, box, MultiPoint
from shapely.ops import unary_union, triangulate
from shapely import constrained_delaunay_triangles as cdt
U = 3.4                                         # metres a story
#        name in the data            compass turn, look-down angle, extra metres around the site, planned development numbers
P = {'the-78': ('The 78', -112, 38, 70, [1434]), 'foundry-park': ('Foundry Park', -118, 40, 80, [1439]), '1901-project': ('1901 Project', -112, 40, 60, [522]),
     'bronzeville-lakefront': ('Bronzeville Lakefront', -142, 38, 60, [1509]), 'north-union': ('North Union', -118, 38, 130, [1503]), 'cabrini-green': ('Cabrini-Green (CHA)', -112, 44, 48, []),
     'halsted-pointe': ('Halsted Pointe', -70, 38, 120, [1522]), 'halsted-landing': ('Halsted Landing', -62, 38, 130, [1399]), 'noma': ('NOMA', -118, 38, 130, [1552, 1553])}
M = json.load(open(os.path.join(R, 'meta.json')))['megaSites']
RISING = {'halsted-pointe': (1, .2)}            # a tower already coming out of the ground: which phase, how far up (a guess from October's photos)
def paint(name, col, lines=0, rough=.85, dark=.86):
    """Clay color; lines = metres between the light floor lines on walls."""
    m = bpy.data.materials.new(name); m.use_nodes = True; T = m.node_tree; b = T.nodes['Principled BSDF']; b.inputs['Roughness'].default_value = rough; c = kit.hexrgb(col); b.inputs['Base Color'].default_value = c
    if 'Specular IOR Level' in b.inputs: b.inputs['Specular IOR Level'].default_value = .2
    if lines:
        g = T.nodes.new('ShaderNodeNewGeometry'); s = T.nodes.new('ShaderNodeSeparateXYZ'); T.links.new(g.outputs['Position'], s.inputs[0]); mo = T.nodes.new('ShaderNodeMath'); mo.operation = 'MODULO'; T.links.new(s.outputs['Z'], mo.inputs[0]); mo.inputs[1].default_value = lines
        gt = T.nodes.new('ShaderNodeMath'); gt.operation = 'GREATER_THAN'; T.links.new(mo.outputs[0], gt.inputs[0]); gt.inputs[1].default_value = lines * .34
        n = T.nodes.new('ShaderNodeSeparateXYZ'); T.links.new(g.outputs['True Normal'], n.inputs[0]); up = T.nodes.new('ShaderNodeMath'); up.operation = 'LESS_THAN'; T.links.new(n.outputs['Z'], up.inputs[0]); up.inputs[1].default_value = .5
        an = T.nodes.new('ShaderNodeMath'); an.operation = 'MULTIPLY'; T.links.new(gt.outputs[0], an.inputs[0]); T.links.new(up.outputs[0], an.inputs[1])
        mx = T.nodes.new('ShaderNodeMix'); mx.data_type = 'RGBA'; T.links.new(an.outputs[0], mx.inputs['Factor']); ca = [i for i in mx.inputs if i.type == 'RGBA']; ca[0].default_value = c; ca[1].default_value = (c[0] * dark, c[1] * dark, c[2] * dark, 1); T.links.new([o for o in mx.outputs if o.type == 'RGBA'][0], b.inputs['Base Color'])
    return m
def solids(items, mat, name):
    """Upright solids over shapely polygons in one mesh: [(polygon, bottom, top)]."""
    V = []; F = []
    for g, z0, z1 in items:
        for q in A.polys(g):
            q = q.simplify(.3)
            if q.is_empty or q.geom_type != 'Polygon': continue
            for k, ri in enumerate([q.exterior] + list(q.interiors)):
                L = list(ri.coords)[:-1]; L = L if (ri.is_ccw == (k == 0)) else L[::-1]; n = len(V)
                for x, y in L: V += [(x, y, z0), (x, y, z1)]
                if z1 > z0:
                    for i in range(len(L)): j = (i + 1) % len(L); F.append((n + 2 * i, n + 2 * j, n + 2 * j + 1, n + 2 * i + 1))
            for t in A.polys(cdt(q)):
                c = list(t.exterior.coords)[:3]; c = c if t.exterior.is_ccw else c[::-1]; n = len(V); V += [(x, y, z1) for x, y in c]; F.append((n, n + 1, n + 2))
    if not F: return None
    me = bpy.data.meshes.new(name); me.from_pydata(V, [], F); me.update(); me.materials.append(mat); o = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(o); return o
def trees(pts, mat, r=4.2):
    bm = bmesh.new(); seed = 7
    for x, y in pts:
        seed = seed * 16807 % 2147483647; k = .75 + .5 * seed / 2147483647; g = bmesh.ops.create_icosphere(bm, subdivisions=2, radius=r * k)
        for v in g['verts']: v.co += Vector((x, y, r * k * 1.25))
    me = bpy.data.meshes.new('trees'); bm.to_mesh(me); bm.free(); me.materials.append(mat)
    for p in me.polygons: p.use_smooth = True
    o = bpy.data.objects.new('trees', me); bpy.context.scene.collection.objects.link(o); return o
def scatter(g, step, keep=lambda x, y: True, n=900):
    x0, y0, x1, y1 = g.bounds; out = []; s = 11; y = y0
    while y < y1:
        x = x0
        while x < x1:
            s = s * 16807 % 2147483647; a = x + step * s / 2147483647; s = s * 16807 % 2147483647; b = y + step * s / 2147483647
            if g.contains(Point(a, b)) and keep(a, b): out.append((a, b))
            x += step
        y += step
    return out[:n]
def make(slug, out, W=1200, samples=48, parts=False):
    name, az, el, pad, pds = P[slug]; S = M[name]; HH = round(W * .66); kit.reset()
    B = [(Polygon([(b[0][i], b[0][i + 1]) for i in range(0, len(b[0]), 2)]).buffer(0), max(1, b[1]) * U, b[2], b[3] if len(b) > 3 else 1) for b in S['bld']]
    B = [(g.buffer(-.5, join_style=2) if any(o is not b and o[1] < b[1] and o[0].intersection(g).area > .7 * g.area for o in B) else g, h, u, ph) for b in B for g, h, u, ph in [b]]   # a tower steps in a hair from its base
    # the site itself: the zoning map's planned development, or the ground right around each building
    kx = A.D * math.cos(math.radians(S['lat'])); site = unary_union([Polygon([((x - S['lon']) * kx, (y - S['lat']) * A.D) for x, y in q.exterior.coords]).buffer(0) for n in pds for g in [A.pd(n)] for q in (g.geoms if hasattr(g, 'geoms') else [g]) if q.geom_type == 'Polygon'] or [Polygon()])
    foot = unary_union([b[0] for b in B])
    if site.is_empty or site.intersection(foot).area < .5 * foot.area: site = foot.buffer(16, join_style=2)
    a, e = math.radians(az), math.radians(el); right = Vector((-math.sin(a), math.cos(a), 0)); fwd = Vector((-math.cos(a), -math.sin(a), 0)); upv = Vector((-math.sin(e) * math.cos(a), -math.sin(e) * math.sin(a), math.cos(e)))
    pts = [Vector((x, y, z)) for g, h, _u, _p in B for q in A.polys(g) for x, y in q.exterior.coords for z in (0, h)]; X = [p.dot(right) for p in pts]; Y = [p.dot(upv) for p in pts]
    ww = max(max(X) - min(X) + 2 * pad, (max(Y) - min(Y) + 1.3 * pad) * W / HH); hh = ww * HH / W; cx, cy = (max(X) + min(X)) / 2, (max(Y) + min(Y)) / 2 - .06 * hh * (1 if slug != 'noma' else 0)
    # the ground the picture shows: a rectangle across the view, longer behind so far towers still poke in
    c2 = lambda s, t: right * s + fwd * t; near, far = (cy - hh / 2) / math.sin(e), (cy + hh / 2) / math.sin(e)
    F = Polygon([(v.x, v.y) for v in (c2(cx - ww / 2 - 30, near - 170), c2(cx + ww / 2 + 30, near - 170), c2(cx + ww / 2 + 30, far + 30), c2(cx - ww / 2 - 30, far + 30))])
    G = A.window(S['lon'], S['lat'], F); water = unary_union([G['river'], G['lake']]).buffer(0); print(slug, 'frame', round(ww), 'm wide;', len(G['b']), 'buildings around')
    site = site.intersection(F).difference(water.buffer(1)); land = F.difference(water)
    C = dict(ground=paint('ground', '#d9dfe4'), st=paint('st', '#f4f6f8'), fast=paint('fast', '#c3cbd2'), water=paint('water', '#93c3da', rough=.35), green=paint('green', '#c6d6ba'), rail=paint('rail', '#a3abb3'), tree=paint('tree', '#bccdb4'),
             gray=paint('gray', '#eceef0', 6.8, dark=.9), site=paint('site', '#e3dcc6'), dirt=paint('dirt', '#dfd8c8'), ptree=paint('ptree', '#86ad77'), home=paint('home', '#7dabe0', 6.8, dark=.78), other=paint('other', '#b8c4d4', 6.8, dark=.86), anchor=paint('anchor', '#e08a78', 6.8, dark=.88), built=paint('built', '#1f4d93', 6.8, dark=.78), field=paint('field', '#8fbf7c'), crane=paint('crane', '#d58a1f'), lawn=paint('lawn', '#c4d8b0'))
    solids([(land, -5, 0)], C['ground'], 'land'); solids([(water, -5, -3)], C['water'], 'water')
    st = G['st'].difference(water).difference(site.buffer(-6)); solids([(st, 0, .25)], C['st'], 'st'); solids([(G['st'].intersection(water.buffer(4)), -.6, .3)], C['st'], 'br'); solids([(G['fast'], .3, 1.6)], C['fast'], 'fast')
    solids([(G['rail'].difference(site.buffer(-6)), .2, .5)], C['rail'], 'rail'); solids([(G['green'].difference(water).difference(G['st']).difference(site), 0, .35)], C['green'], 'green')
    if True:                                                                    # the casino and its hotel tower stand where the printing plant was in 2022
        o = json.load(open(os.path.join(R, 'tools', 'mega', 'casino.json'))); ox, oy = (o['lon'] - S['lon']) * kx, (o['lat'] - S['lat']) * A.D; new_ = [(Polygon([(b[0][i] + ox, b[0][i + 1] + oy) for i in range(0, len(b[0]), 2)]), b[1] * U) for b in o['bld'] if b[3] == 0]
        g0 = A.pd(1426); gone = unary_union([Polygon([((x - S['lon']) * kx, (y - S['lat']) * A.D) for x, y in q.exterior.coords]).buffer(0) for q in A.polys_deg(g0)]); G['b'] = [q for q in G['b'] if q[0].intersection(gone).area < .5 * q[0].area] + [q for q in new_ if F.contains(q[0].centroid)]
    blocks = unary_union([g for g, _h in G['b']]).buffer(5); trees([p for p in scatter(G['green'].difference(water).difference(G['st'].buffer(3)).difference(site), 17) if not blocks.contains(Point(p))], C['tree'])
    clear = foot.buffer(3); old = []; stay = []
    for g, h in G['b']:
        cut = g.intersection(clear).area
        if slug in ('halsted-pointe', 'foundry-park', 'the-78') and site.contains(g.representative_point()) and g.area > 1500: continue         # cleared since the 2022 survey: the bus garage, Lincoln Yards, the rail yard sheds
        (old if cut > .12 * g.area or cut > 250 else stay).append((g, 0, h))
    solids(stay, C['gray'], 'around'); O = solids(old, C['gray'], 'old')
    base = solids([(site, 0, .3)], C['dirt'], 'dirt'); lawn = solids([(site, 0, .34)], C['lawn'], 'lawn')
    cam = kit.rig(ww, target=tuple(right * cx + upv * cy), elev=el, azim=az, dist=4000, sun=(44, az + 62), sun_e=3.0, world='#eef3f8', world_e=.8); cam.data.clip_end = 12000; cam.data.sensor_fit = 'HORIZONTAL'
    KEY = {0: 'home', 1: 'other', 2: 'anchor', 3: 'built'}; new = []; now = []
    B.sort(key=lambda b: (b[3], -b[0].centroid.x * fwd.x - b[0].centroid.y * fwd.y))
    for i, (g, h, u, ph) in enumerate(B):
        o = solids([(g, 0, h)], C[KEY.get(u, 'home')], f'p{i}'); t = u == 3 or (u == 2 and slug == 'the-78'); (now if t else new).append(o)
        if u == 2 and slug == 'the-78':                                                            # the soccer field inside the stands
            q = g.minimum_rotated_rectangle; from shapely import affinity; f = solids([(affinity.scale(q, .56, .56), h, h + .3)], C['field'], 'field'); now.append(f)
    half = []
    if RISING.get(slug):                                                                            # today's picture: the podium and first floors, with the crane
        ph = RISING[slug][0]; g, h, u, _p = min((b for b in B if b[3] == ph), key=lambda b: b[1]); h2 = max(b[1] for b in B if b[3] == ph) ; t = [b for b in B if b[3] == ph and b[1] == h2][0]; half += [solids([(g, 0, h)], C['home'], 'half'), solids([(t[0], 0, max(h + 7, h2 * RISING[slug][1]))], C['home'], 'half2')]
        c = t[0].centroid; z = h2 * RISING[slug][1] + 48; cr = [box(c.x - 1.6, c.y - 1.6, c.x + 1.6, c.y + 1.6)]; half += [solids([(cr[0], 0, z)], C['crane'], 'mast'), solids([(box(c.x - 16, c.y - 1.3, c.x + 46, c.y + 1.3), z - 6, z - 3)], C['crane'], 'jib'), solids([(box(c.x - 17, c.y - 2.4, c.x - 10, c.y + 2.4), z - 9, z - 5)], C['crane'], 'weight')]
    keep = foot.buffer(8); tr = trees(scatter(site.buffer(-5), 24, lambda x, y: not keep.contains(Point(x, y)), 260), C['ptree'], 3.8)
    kit.bpy.context.scene.render.film_transparent = False
    def show(L, v):
        for o in L:
            if o: o.hide_render = not v
    if parts: return pieces(slug, out, W, HH, cam, fwd, right, [(b, o) for b, o in zip([b for b in B if not (b[2] == 3 or (b[2] == 2 and slug == 'the-78'))], [o for o in new])], [q for q in now if q], [q for q in [O] + half if q], [lawn, tr], show)
    show(new + [lawn, tr], False); kit.render(os.path.join(out, slug + '-today.png'), W, HH, samples=samples, transparent=False)
    show(new + [lawn, tr], True); show([O, base] + half, False); kit.render(os.path.join(out, slug + '-plan.png'), W, HH, samples=samples, transparent=False)
    sc = bpy.context.scene; px = lambda x, y, z: (lambda v: [round(v.x * W, 1), round((1 - v.y) * HH, 1)])(w2c(sc, cam, Vector((x, y, z))))
    J = []
    for g, h, u, ph in B:
        if u == 3 or (u == 2 and slug == 'the-78'): continue
        q = max(A.polys(g), key=lambda q: q.area).simplify(.5); L = list(q.exterior.coords)[:-1]; p0 = px(*L[0], 0); p1 = px(*L[0], h); J.append([[v for c in L for v in px(*c, 0)], round(p0[1] - p1[1], 1), u, ph])
    json.dump(dict(w=W, h=HH, mile=round(402.3 / ww * W, 1), b=J), open(os.path.join(out, slug + '.json'), 'w'), separators=(',', ':'))
def before(a, b, right, fwd):
    """Which footprint is nearer the camera where the two overlap across the view: -1 a is behind, 1 a is in front, 0 they never cover each other."""
    from shapely.geometry import LineString
    r = lambda g: [Vector((x, y, 0)).dot(right) for q in A.polys(g) for x, y in q.exterior.coords]; ra, rb = r(a), r(b); lo, hi = max(min(ra), min(rb)), min(max(ra), max(rb)); v = 0
    if hi - lo < .5: return 0
    for k in range(9):
        s = lo + (hi - lo) * (k + .5) / 9; L = LineString([tuple((right * s + fwd * t)[:2]) for t in (-6000, 6000)]); i, j = L.intersection(a), L.intersection(b)
        if i.is_empty or j.is_empty: continue
        d = lambda g: Vector((g.centroid.x, g.centroid.y, 0)).dot(fwd); v += 1 if d(i) < d(j) else -1
    return (v > 0) - (v < 0)
def pieces(slug, out, W, HH, cam, fwd, right, items, built, gone, late, show):
    sc = bpy.context.scene; sc.render.resolution_x, sc.render.resolution_y, sc.render.resolution_percentage = W, HH, 100; bpy.context.view_layer.update(); allo = [o for o in sc.objects if o.type == 'MESH']; px = lambda x, y, z: (lambda v: (v.x * W, (1 - v.y) * HH))(w2c(sc, cam, Vector((x, y, z)))); n = len(items); d = os.path.join(out, slug); os.makedirs(d, exist_ok=True)
    # a tower on a base starts at the base's roof
    base = [max((j for j in range(n) if j != i and items[j][0][1] < items[i][0][1] and items[j][0][0].intersection(items[i][0][0]).area > .7 * items[i][0][0].area), key=lambda j: items[j][0][1], default=None) for i in range(n)]
    order, left = [], set(range(n)); behind = {i: set() for i in range(n)}                          # behind[i] = everything that has to be drawn before i
    for i in range(n):
        for j in range(i):
            if base[i] == j or base[j] == i: k = 1 if base[i] == j else -1
            else:
                a, b = (base[i] if base[i] is not None else i), (base[j] if base[j] is not None else j); k = before(items[i][0][0], items[j][0][0], right, fwd) if a == b else before(items[a][0][0], items[b][0][0], right, fwd)
            if k > 0: behind[i].add(j)
            elif k < 0: behind[j].add(i)
    while left:
        free = [i for i in left if not behind[i] & left] or [max(left, key=lambda i: Vector((*items[i][0][0].centroid.coords[0], 0)).dot(fwd))]; i = max(free, key=lambda i: Vector((*items[i][0][0].centroid.coords[0], 0)).dot(fwd)); order.append(i); left.discard(i)
    show(allo, False); J = []
    for k, i in enumerate(order):
        (g, h, u, ph), o = items[i]; z0 = items[base[i]][0][1] if base[i] is not None else 0
        if z0: bpy.data.objects.remove(o); o = solids([(g, z0, h)], [m for m in bpy.data.materials if m.name.split('.')[0] == {0: 'home', 1: 'other', 2: 'anchor'}[u]][-1], f'q{i}'); items[i] = (items[i][0], o)
        P = [px(x, y, z) for q in A.polys(g) for x, y in q.exterior.coords for z in (z0, h)]; x0, x1 = max(0, math.floor(min(p[0] for p in P)) - 2), min(W, math.ceil(max(p[0] for p in P)) + 2); y0, y1 = max(0, math.floor(min(p[1] for p in P)) - 2), min(HH, math.ceil(max(p[1] for p in P)) + 2)
        if x1 - x0 < 3 or y1 - y0 < 3: continue
        r = sc.render; r.use_border = True; r.use_crop_to_border = True; r.border_min_x, r.border_max_x, r.border_min_y, r.border_max_y = x0 / W, x1 / W, 1 - y1 / HH, 1 - y0 / HH
        show([o], True); kit.render(os.path.join(d, f'{k}.png'), W, HH, samples=24, transparent=True); show([o], False)
        q = max(A.polys(g), key=lambda q: q.area).simplify(.3); L = [px(x, y, z0) for x, y in list(q.exterior.coords)[:-1]]; J.append(dict(f=k, x=x0, y=y0, g=[round(v, 1) for c in L for v in c], h=round(L[0][1] - px(*q.exterior.coords[0], h)[1], 1), ph=ph, on=order.index(base[i]) if base[i] is not None else -1))
    sc.render.use_border = False; sc.render.use_crop_to_border = False
    rest = [o for o in sc.objects if o.type == 'MESH' and o not in [q for _b, q in items] and o not in gone and o not in late and not o.name.startswith('dirt')]; plan = [q for _b, q in items]
    # what stands in front: the planned buildings in white with the city in black, less the same with the city hidden
    def flat(v): m = bpy.data.materials.new('flat'); m.use_nodes = True; T = m.node_tree; e = T.nodes.new('ShaderNodeEmission'); e.inputs[0].default_value = (v, v, v, 1); T.links.new(e.outputs[0], T.nodes['Material Output'].inputs[0]); return m
    wh, bk = flat(1), flat(0); keepm = {o: o.data.materials[0] for o in rest + plan}; bg = sc.world.node_tree.nodes['Background']; e0 = bg.inputs[1].default_value; bg.inputs[1].default_value = 0
    for o in plan: o.data.materials[0] = wh
    for o in rest: o.data.materials[0] = bk
    for name, vis in (('solo', False), ('seen', True)): show(plan, True); show(rest, vis); show([o for o in rest if o.name in ('land', 'water')], True); kit.render(os.path.join(d, name + '.png'), W, HH, samples=12, transparent=False)
    for o, m in keepm.items(): o.data.materials[0] = m
    bg.inputs[1].default_value = e0
    if gone and not os.path.exists(os.path.join(d, 'cleared.png')):                                                                                           # the site with today's buildings on it cleared
        show(allo if 0 else [o for o in sc.objects if o.type == 'MESH'], True); show(plan + late + gone, False); kit.render(os.path.join(d, 'cleared.png'), W, HH, samples=40, transparent=False)
    json.dump(J, open(os.path.join(d, 'parts.json'), 'w'), separators=(',', ':')); print('PARTS', slug, len(J), 'cleared' if gone else '', flush=True)
if __name__ == '__main__':
    os.makedirs(sys.argv[2], exist_ok=True)
    for s in (P if sys.argv[1] == 'all' else sys.argv[1].split(',')): make(s, os.path.abspath(sys.argv[2]), parts=True) if sys.argv[3:4] == ['parts'] else make(s, os.path.abspath(sys.argv[2]), *(int(v) for v in sys.argv[3:5]))
