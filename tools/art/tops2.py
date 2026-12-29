"""Twelve page pictures, one subject each (owner, Dec. 28, 2026: "Give each page its own picture"). They used to be twelve rows of buildings on a street.
   python3.11 tools/art/tops2.py <name|all> <outdir>        quick look, small and rough
   python3.11 tools/art/alive.py <news,press,...> <outdir>  the real pictures with their moving parts, then node tools/art/alive_put.mjs
Bases are 47 x 25 with people 2.3 times life size, like the ballot box (alive.py mayor)."""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bpy, kit, clay
from clay import mat, box, cyl, sphere, prism, gable, slab, paved, lawn, tree, shrub, person, crowd, star, PS
W_ = lambda: mat("#f7f8f8", rough=.55); PAPER = lambda: mat("#fdfdfb", rough=.7); INKY = lambda: mat("#26313d", rough=.45); GLASS = lambda: mat("#4f7fb3", rough=.2, spec=.7)
def base(col="curb"): slab(47, 25); paved(0, 0, 46.4, 24.4, col=col)
def lying(o, ax=0): o.rotation_euler = ((math.pi / 2, 0, 0), (0, math.pi / 2, 0))[ax]; return o           # a cylinder on its side: along y, or along x
def tilt(objs, c, rx=0, ry=0, rz=0):
    """Turn a group about a point."""
    from mathutils import Matrix, Euler, Vector
    M = Matrix.Translation(Vector(c)) @ Euler((rx, ry, rz)).to_matrix().to_4x4() @ Matrix.Translation(-Vector(c)); bpy.context.view_layer.update()
    for o in objs: o.matrix_world = M @ o.matrix_world
    return objs
def tube(P, r, m, closed=False, sides=20):
    """A smooth pipe through a list of points."""
    from mathutils import Vector
    P = [Vector(p) for p in P]; n = len(P); V = []; F = []; up = Vector((0, 1, 0)) if abs((P[1] - P[0]).normalized().y) < .9 else Vector((0, 0, 1))
    for i, p in enumerate(P):
        t = ((P[(i + 1) % n] - P[i - 1]) if closed or 0 < i < n - 1 else (P[1] - P[0] if i == 0 else P[-1] - P[-2])).normalized(); a = t.cross(up).normalized(); b = t.cross(a)
        V += [tuple(p + (a * math.cos(2 * math.pi * k / sides) + b * math.sin(2 * math.pi * k / sides)) * r) for k in range(sides)]
    for i in range(n if closed else n - 1): F += [(i * sides + k, i * sides + (k + 1) % sides, ((i + 1) % n) * sides + (k + 1) % sides, ((i + 1) % n) * sides + k) for k in range(sides)]
    if not closed: F += [tuple(range(sides))[::-1], tuple((n - 1) * sides + k for k in range(sides))]
    me = bpy.data.meshes.new("tube"); me.from_pydata(V, [], F); me.update(); return clay._obj(me, "tube", m, 0, smooth=True)
def grab(fn):
    a = set(bpy.data.objects); fn(); return [o for o in bpy.data.objects if o not in a]
def sheet(x, y, z, w, d, lines=5, h=.12, col=None):
    box(x, y, z, w, d, h, col or PAPER(), bevel=.03); g = mat("#aeb8c2", rough=.8)
    for k in range(lines): box(x - w * .04 * (k == lines - 1) * 5, y + d * .36 - k * d * .72 / max(1, lines - 1), z + h, w * (.78 if k < lines - 1 else .42), d * .05, .03, g, bevel=0)

def news():
    """A newsstand."""
    base(); a, b = mat("#2b5da0", rough=.6), W_(); x, y = 3, 3.2
    box(x, y + 2.6, .13, 19, 5.6, 11.4, mat("#1d4580", rough=.6), bevel=.15); box(x, y - 1.6, .13, 19, 4.6, 4.2, a, bevel=.15); box(x, y - 1.7, 4.3, 19.8, 5.2, .4, b, bevel=.1)
    for k in range(10): box(x - 9.45 + k * 2.1, y - 2.6, 10.6, 2.1, 7.6, .45, (mat("star", rough=.6), b)[k % 2], bevel=.05); box(x - 9.45 + k * 2.1, y - 6.3, 9.4, 2.1, .3, 1.5, (mat("star", rough=.6), b)[k % 2], bevel=.05)
    box(x, y + 1, 11.0, 20.4, 9.4, .6, W_(), bevel=.15); star(x, y - 3.6, 13.6, r=1.9, thick=.4)
    for i, (dx, n) in enumerate(((-7.4, 5), (-3.9, 8), (-.4, 4), (3.1, 7), (6.8, 5))):
        for k in range(n): sheet(x + dx, y - 1.9, 4.7 + k * .3, 2.8, 3.4, lines=0 if k < n - 1 else 5, h=.26)
    for i in range(6): box(x - 7.6 + i * 3.05, y - .35, 5.9, 2.4, .2, 3.0, mat(("#e8b04a", "#41b6e6", "#f7f8f8", "#e07a3f", "#2e9d57", "#f7f8f8")[i], rough=.6), bevel=.04)
    for i, c in enumerate(("star", "gold", "navy")):                                                                                          # news boxes on the corner
        X = -19 + i * 4.1; box(X, 4.6, .9, 3.2, 3.0, 5.4, mat(c, rough=.45), bevel=.22); box(X, 3.02, 3.4, 2.3, .12, 2.0, PAPER(), bevel=.05); box(X, 4.6, .13, .7, .7, .9, "steel", bevel=.03)
    for X, Y in ((18.6, -.2), (18.0, -3.8)):
        for k in range(4): sheet(X, Y, .14 + k * .62, 4.2, 3.0, lines=0 if k < 3 else 4, h=.55)
    person(3.4, 3.4, "gold", h=1.0, z=.9); person(-4.6, -5.6, "#7a5ea8", z=.13); box(-4.0, -7.2, 3.2, 2.6, .16, 2.0, PAPER(), bevel=.03, rot=.12)

def press():
    """A TV camera, lights and a reporter in front of a chart."""
    base(); k = INKY(); box(9.5, 6.2, .13, 23, .7, 13.4, W_(), bevel=.15)
    for i, h in enumerate((3.1, 4.4, 3.8, 5.9, 7.2, 9.6)): box(1.6 + i * 3.1, 5.72, 1.4, 2.1, .4, h, mat("#2b5da0" if i == 5 else "#a9c3e6", rough=.6), bevel=.06)
    person(12.6, .6, "star", h=1.12, z=.13); cyl(11.4, -.9, 4.4, .16, 1.0, k, verts=12, bevel=.02); sphere(11.4, -.9, 5.7, .42, k, sub=2)
    x, y = -10.5, -1.6                                                                                                                          # the camera looks at the reporter
    for a in (.6, 2.7, 4.8): o = grab(lambda: cyl(x + 1.5 * math.cos(a), y + 1.5 * math.sin(a), .13, .2, 6.9, k, verts=10, bevel=0)); tilt(o, (x + 1.5 * math.cos(a), y + 1.5 * math.sin(a), 6.9), rx=.24 * math.sin(a), ry=-.24 * math.cos(a))
    box(x, y, 6.9, 7.2, 3.6, 4.2, k, bevel=.35); lying(cyl(x + 5.0, y, 7.0, 1.55, 3.6, k, verts=32, bevel=.12), 1); lying(cyl(x + 6.8, y, 7.0, 1.72, .5, mat("#4f7fb3", rough=.15, spec=.8), verts=32, bevel=.05), 1)
    for o in bpy.data.objects:
        if o.name.startswith("cyl") and abs(o.rotation_euler[1] - math.pi / 2) < .01: o.location.z = 9.0
    box(x - .6, y, 11.1, 4.4, 1.1, 1.0, k, bevel=.2); box(x - 4.4, y, 8.2, 1.8, 2.6, 1.8, mat("star", rough=.5), bevel=.2); person(x - 6.8, y - .8, "#5f7d8c", z=.13)
    for X, Y, r in ((-19.2, 6.0, .5), (20.6, -5.2, -.6)):                                                                                       # two soft lights on stands
        cyl(X, Y, .13, .18, 10, "steel", verts=10, bevel=0); cyl(X, Y, .13, 1.3, .25, "steel", verts=20, bevel=.05); box(X, Y, 9.6, 5.4, 1.2, 4.0, k, bevel=.2, rot=r); box(X + .6 * math.sin(r), Y - .62 * math.cos(r), 10.0, 4.7, .2, 3.2, mat("#fff4d6", rough=.4, emit=.9), bevel=.05, rot=r)

def learn():
    """A lesson: a building on the board, people in their seats."""
    base(); b = mat("#1f4a3d", rough=.85); w = mat("#e9f1ec", rough=.9); box(0, 8.4, 2.0, 32, .7, 13.0, mat("#a9764f", rough=.7), bevel=.2); box(0, 8.0, 2.7, 30.4, .3, 11.6, b, bevel=.05); box(0, 7.4, 1.9, 30, 1.2, .5, mat("#a9764f", rough=.7), bevel=.1)
    for s in (-1, 1): box(s * 14.4, 8.6, .13, .8, .8, 2.4, "steel", bevel=.05)
    L = lambda x, z, ww, h: box(x, 7.8, z, ww, .14, h, w, bevel=.02)
    for x, ww, hh in ((-9.6, 5.6, 5.4), (0, 7.4, 9.2)):                                                                                          # chalk: a small house and a taller building, one line round each
        L(x - ww / 2, 3.4, .26, hh); L(x + ww / 2, 3.4, .26, hh); L(x, 3.4 + hh, ww + .26, .26); L(x, 3.3, ww + 2.4, .26)
        for r in range(int(hh // 2.6)):
            for c in (-1, 1): L(x + c * ww * .22, 4.6 + r * 2.5, 1.3, 1.3)
    for k, h in enumerate((2.0, 3.4, 5.2, 7.6)): L(8.0 + k * 1.9, 3.4, 1.3, h)
    person(-18.6, 2.6, "star", h=1.12, z=.13); r = random.Random(5)
    for y, X in ((-1.8, (-12, -6, 0, 6, 12)), (-7.6, (-15, -9, -3, 3, 9, 15))):
        for x in X: box(x, y, .13, 3.0, 2.6, 1.9, mat("#41b6e6", rough=.6), bevel=.2); box(x, y - 1.3, 1.6, 3.0, .4, 2.8, mat("#41b6e6", rough=.6), bevel=.15); person(x, y + .1, h=.92, z=.8) if r.random() < .86 else None

def about():
    """A drafting table: a pencil drawing on a map of the city's blocks."""
    slab(47, 25); box(0, 0, 0, 46.4, 24.4, .16, mat("#c9a27a", rough=.7), bevel=.1); box(-1.6, 0, .16, 40, 21, .1, PAPER(), bevel=.03); g = mat("#dfe8ee", rough=.8)
    box(15.2, 0, .27, 6.0, 20.6, .05, mat("#9ccbe4", rough=.5), bevel=.02)
    for x in range(-19, 13, 5): box(x, 0, .27, .5, 20.4, .04, g, bevel=0)
    for y in (-8, -3, 2, 7): box(-4, y, .275, 32.6, .5, .04, g, bevel=0)
    r = random.Random(9)
    for x in range(-19, 9, 5):
        for y in (-8, -3, 2):
            for dx, dy in ((1.6, 1.4), (3.5, 1.4), (1.6, 3.4), (3.5, 3.4)):
                if r.random() < .85 and not (-17 < x + dx < 3 and -3.4 < y + dy < 1.6) and not (y + dy < 0 and x + dx < 0): h = 1.0 + r.random() ** 2 * 3.4 + max(0, 5 - abs(x + dx - 6)) * .55; box(x + dx, y + dy, .28, 1.5, 1.5, h, mat(r.choice(["#eceef0", "#dfe5ea", "#a9c3e6", "#eceef0", "#7dabe0"]), rough=.7), bevel=.08)
    box(-8.2, -1.6, .3, 15.6, .8, .12, mat("star", rough=.6), bevel=.03); [cyl(X, -1.6, .3, .85, .3, W_(), verts=24, bevel=.04) for X in (-15.8, -10.6, -5.4)]
    PEN[:] = [pencil]
    for k in range(1): box(2, -11.2, .16, 34, 1.5, .5, mat("#f0d9a8", rough=.5), bevel=.06)
    for k in range(33): box(-14 + k, -10.75, .67, .08, .55 if k % 4 else .95, .02, INKY(), bevel=0)
    star(15.2, 5.6, 2.2, r=1.7, thick=.45)
PEN = []
def pencil():
    Y = mat("#f2b632", rough=.5); cyl(0, 0, 0, .05, 1.2, INKY(), verts=12, bevel=0, r2=.42); cyl(0, 0, 1.2, .42, 2.0, mat("#ecd2ab", rough=.7), verts=12, bevel=0, r2=1.12); cyl(0, 0, 3.2, 1.12, 13.4, Y, verts=6, bevel=.05); cyl(0, 0, 16.6, 1.16, 1.0, "steel", verts=24, bevel=.04); cyl(0, 0, 17.6, 1.1, 1.5, mat("#e58c8c", rough=.8), verts=24, bevel=.2)
def ballot():
    """A ballot being filled in. The lines on it are blank: no names, no party, no pick."""
    slab(47, 25); box(0, 0, 0, 46.4, 24.4, .16, mat("#8fbde0", rough=.75), bevel=.1); box(.5, -.1, .16, 35.6, 22.4, .1, mat("#e3eaf0", rough=.7), bevel=.03); box(0, .3, .26, 35.6, 22.4, .16, PAPER(), bevel=.03)
    n, g, k = mat("#1d4580", rough=.6), mat("#c3ccd5", rough=.8), INKY(); box(0, 8.9, .42, 33, 3.6, .1, n, bevel=.03); tilt(grab(lambda: star(13.8, 8.9, .5, r=1.45, thick=.3)), (13.8, 8.9, .62), rx=-math.pi / 2); box(-3.2, 9.4, .52, 15.6, .8, .05, W_(), bevel=0); box(-5.6, 8.0, .52, 10.8, .55, .05, mat("#9ccbe4", rough=.6), bevel=0)
    for X in (-15.2, 1.6):
        box(X + 6.2, 5.5, .42, 12.6, .75, .05, k, bevel=0)
        for y in OV: OVAL(X + .7, y, 1.15, g); OVAL(X + .7, y, .86, PAPER(), z=.45); box(X + 6.4, y + .5, .42, 8.8, .62, .04, k, bevel=0); box(X + 5.2, y - .6, .42, 6.4, .42, .04, g, bevel=0)
    box(0, -9.7, .42, 33, .35, .05, g, bevel=0); PEN[:] = [pencil]
    for x, y, c in ((-20.8, 4.6, "gold"), (21.0, -2.4, "#7a5ea8"), (20.6, 6.2, "star")): person(x, y, c, z=.16)
OV = (2.6, -1.9, -6.4)
def OVAL(x, y, s, m, z=.42): o = cyl(x, y, z, s, .06, m, verts=40, bevel=.01); o.scale.x = 1.35; return o
def mark(x, y): OVAL(x, y, .95, mat("navy", rough=.5), z=.5)
def put_pencil(x, y):
    o = grab(PEN[0]); tilt(o, (0, 0, 0), rx=.42, ry=.62); bpy.context.view_layer.update()
    from mathutils import Matrix
    for q in o: q.matrix_world = Matrix.Translation((x, y, .42)) @ q.matrix_world
    return o

def house(x, y, w=15, d=11, h=8.4, brick="#b8694c", roof="#5c6670"):
    box(x, y, .1, w, d, h, mat(brick, rough=.85), bevel=.08); gable(x, y, h + .1, w, d, 6.0, mat(roof, rough=.8), over=.7); f = y - d / 2 - .05; t = W_()
    for dx in (-4.4, 4.4): box(x + dx, f, 3.0, 3.4, .25, 3.8, t, bevel=.05); box(x + dx, f - .12, 3.35, 2.7, .1, 3.1, GLASS(), bevel=.03); box(x + dx, f - .2, 3.35, .2, .1, 3.1, t, bevel=0)
    box(x, f, .1, 3.0, .25, 6.0, t, bevel=.05); box(x, f - .12, .2, 2.3, .1, 5.4, mat("navy", rough=.5), bevel=.03); box(x, f - 1.4, .1, 4.4, 2.6, .5, mat("curb", rough=.8), bevel=.05); cyl(x, f + .1, h + 1.6, 1.0, .3, t, verts=24, bevel=.03).rotation_euler = (math.pi / 2, 0, 0)

def grants():
    """A house getting fixed up, with the money that pays for it."""
    slab(47, 25); lawn(0, 0, 46.4, 24.4); paved(0, -9.6, 46.4, 5.0); house(-4, 3.6); wood = mat("#c9955f", rough=.7)
    for x in (6.2, 7.9): tilt(grab(lambda: box(x, -3.9, .1, .28, .28, 13.6, wood, bevel=.04)), (x, -3.9, .1), rx=-.24)                             # a ladder to the roof
    for k in range(10): z = 1.2 + k * 1.25; box(7.05, -3.9 + z * .245, z, 1.7, .22, .22, wood, bevel=.03)
    person(7.05, -2.2, "#e07a3f", h=.96, z=6.4); sphere(7.05, -2.2, 6.4 + 1.8 * 2.3 * .96, .52, mat("#f2c53d", rough=.4), sub=2, sz=.7)
    box(-13.6, -4.4, .1, 4.8, 2.2, .3, wood, bevel=.05); box(-13.6, -4.1, .4, 4.8, 2.2, .3, wood, bevel=.05); box(-13.4, -4.4, .7, 4.8, 2.2, .3, wood, bevel=.05); box(-1.0, -6.0, .1, 3.0, 1.7, 1.6, mat("star", rough=.4), bevel=.15); box(-1.0, -6.0, 1.9, 1.4, .3, .5, "steel", bevel=.05)
    G = mat("#f0b323", rough=.35, metal=.4)
    for x, y, n in ((14.4, 1.4, 7), (19.6, 3.4, 10), (17.6, -2.8, 4)):
        for k in range(n): cyl(x + ((k * 37) % 9 - 4) * .035, y + ((k * 53) % 9 - 4) * .035, .12 + k * .98, 2.45, .9, G, verts=48, bevel=.09)
    tree(-19.6, 6.0, 2.3); shrub(-12.6, -1.9, 2.0); person(1.8, -8.8, "navy", z=.13)

def padlock(x, y, z=.13, s=1.0):
    m = mat("#2b5da0", rough=.4); box(x, y, z, 11 * s, 5.0 * s, 9.4 * s, m, bevel=.7 * s); st = mat("#c3cbd2", rough=.3, metal=.5); R = 3.4 * s; Z = z + 12.0 * s
    tube([(x - R, y, z + 8.8 * s), (x - R, y, Z)] + [(x - R * math.cos(math.pi * k / 24), y, Z + R * math.sin(math.pi * k / 24)) for k in range(1, 24)] + [(x + R, y, Z), (x + R, y, z + 8.8 * s)], .88 * s, st)
    lying(cyl(x, y - 2.6 * s, z, 1.25 * s, .3, "gold", verts=28, bevel=.04)).location.z = z + 5.6 * s; box(x, y - 2.72 * s, z + 2.6 * s, .95 * s, .2, 2.9 * s, "gold", bevel=.05)
def legal():
    """A padlock and the paperwork."""
    base(); padlock(-7.5, 3.0, s=1.12); k = lambda: sheet(0, 0, 0, 10, 13, lines=8, h=.25)
    for x, y, rz, z in ((11.4, 2.6, -.16, .14), (13.6, 1.2, .12, .5)): o = grab(k); tilt(o, (0, 0, 0), rz=rz); [setattr(q, "location", (q.location.x + x, q.location.y + y, q.location.z + z)) for q in o]
    star(16.6, -3.4, 2.5, r=1.5, thick=.5); person(1.6, -7.2, "gold", z=.13); person(-18.4, -5.6, "star", z=.13)

def homes():
    """A crane setting a small house on top of an unfinished building."""
    slab(47, 25); lawn(0, 0, 46.4, 24.4, col="#d9d3c2"); paved(0, -9.8, 46.4, 4.6); x, y = -7, 3; c = mat("#e6e9ec", rough=.7)
    for f in range(3):
        z = .1 + f * 3.9; box(x, y, z, 20, 12, 3.6, mat("#cfd8e2", rough=.7), bevel=.06); box(x, y, z + 3.6, 20.6, 12.6, .3, W_(), bevel=.05)
        for k in range(6): box(x - 8.1 + k * 3.24, y - 6.02, z + .8, 2.0, .14, 2.2, GLASS(), bevel=.03)
        for k in range(3): box(x + 10.02, y - 3.6 + k * 3.6, z + .8, .14, 2.0, 2.2, GLASS(), bevel=.03)
    z = .1 + 3 * 3.9
    for dx in (-9.4, -3.2, 3.2, 9.4):
        for dy in (-5.4, 5.4): box(x + dx, y + dy, z, .55, .55, 3.6, c, bevel=.04)
    box(x, y, z + 3.6, 20.6, 12.6, .35, c, bevel=.05)
    red = mat("star", rough=.55); box(9.6, 4.2, .1, 1.7, 1.7, 28, red, bevel=.05); [box(9.6, 4.2, 1.6 + q * 2.6, 1.82, 1.82, .16, W_(), bevel=0) for q in range(10)]; box(-1.6, 4.2, 26.6, 26, 1.4, 1.4, red, bevel=.05); box(15.4, 4.2, 25.6, 4.4, 2.2, 2.6, mat("#8a97a6", rough=.8), bevel=.1); box(9.6, 4.2, 28.0, 2.2, 2.2, 1.6, W_(), bevel=.1)
    for k in range(4): box(18.6, 6.6 - k * .5, .1 + k * .42, 6.2, 2.4, .4, mat("#c9955f", rough=.7), bevel=.05)
    for X, Y in ((17.4, -3.4), (20.4, -4.2)): person(X, Y, "#e07a3f", z=.1); sphere(X, Y, .1 + 1.8 * 2.3, .54, mat("#f2c53d", rough=.4), sub=2, sz=.7)
def homes_load(x, y, z):
    cyl(x, y + 1.2, z + 9.4, .12, 9, "ink", verts=8, bevel=0); [tube([(x, y + 1.2, z + 9.6), (x + a * 3.2, y + b * 2.4, z + 4.1)], .07, INKY(), sides=8) for a in (-1, 1) for b in (-1, 1)]
    box(x, y, z, 7.4, 5.6, 4.0, mat("#e09a2b", rough=.7), bevel=.08); gable(x, y, z + 4.0, 7.4, 5.6, 2.9, mat("#5c6670", rough=.8), over=.4); box(x + 1.7, y - 2.85, z + 1.2, 1.7, .12, 1.7, GLASS(), bevel=.03); box(x - 1.5, y - 2.85, z, 1.5, .12, 3.0, W_(), bevel=.03)

def zoning():
    """One small house, and the glass box of what its lot allows."""
    slab(47, 25); lawn(0, 0, 46.4, 24.4); paved(0, -10.4, 46.4, 3.6); house(0, 2.6, w=11, d=10, h=5.4, brick="#c9955f"); n = mat("#2b5da0", rough=.5)
    for a in ((0, -6.6, 18.4, .5), (0, 10.0, 18.4, .5), (-9.2, 1.7, .5, 17.0), (9.2, 1.7, .5, 17.0)): box(a[0], a[1], .1, a[2], a[3], .18, n, bevel=.02)
    for x, h in ((-17.4, 7.4), (17.4, 10.8)):                                                                                                   # the neighbors
        box(x, 2.8, .1, 9.0, 11, h, mat("#dfe5ea", rough=.8), bevel=.08); box(x, 2.8, h + .1, 9.4, 11.4, .5, mat("#b9c2ca", rough=.8), bevel=.06)
        for z in range(int(h // 3.6)):
            for dx in (-2.3, 2.3): box(x + dx, -2.75, 1.4 + z * 3.6, 1.9, .14, 2.0, GLASS(), bevel=.03)
    tree(-20.6, -7.2, 1.7); tree(20.4, -7.2, 1.9); person(-3.4, -9.6, "star", z=.13)
def glass_floor(f):
    g = mat("#7dabe0", rough=.15, alpha=.2, spec=.8); e = mat("#2b5da0", rough=.4); z = .3 + f * 4.1; box(0, 2.0, z, 16.2, 14.4, 4.0, g, bevel=0)
    for X in (-8.1, 8.1):
        for Y in (-5.2, 9.2): box(X, Y, z, .22, .22, 4.1, e, bevel=0)
    for Y in (-5.2, 9.2): box(0, Y, z + 4.0, 16.4, .22, .22, e, bevel=0)
    for X in (-8.1, 8.1): box(X, 2.0, z + 4.0, .22, 14.4, .22, e, bevel=0)

def key(x, y, z, s=1.0, m=None):
    m = m or mat("#f0b323", rough=.3, metal=.45)
    tube([(x + 3.0 * s * math.cos(2 * math.pi * k / 40), y + 3.0 * s * math.sin(2 * math.pi * k / 40), z + .75 * s) for k in range(40)], .78 * s, m, closed=True)
    box(x + 9.0 * s, y, z, 11.4 * s, 1.4 * s, 1.4 * s, m, bevel=.2); box(x + 11.6 * s, y - 1.9 * s, z, 1.3 * s, 2.8 * s, 1.4 * s, m, bevel=.15); box(x + 14.0 * s, y - 2.3 * s, z, 1.3 * s, 3.6 * s, 1.4 * s, m, bevel=.15)
def affordable():
    """An apartment building with lights on, and a big key."""
    slab(47, 25); lawn(0, 0, 46.4, 24.4); paved(0, -8.4, 46.4, 7.4); x, y = 6.5, 5.0; box(x, y, .1, 27, 11, 19, mat("#eceae2", rough=.8), bevel=.1); box(x, y, 19.1, 27.8, 11.8, .8, W_(), bevel=.1); r = random.Random(4); on = mat("#46b36b", rough=.4, emit=.35)
    for f in range(4):
        for k in range(7):
            if f == 0 and k == 3: box(x, -.55, .1, 3.2, .25, 4.2, mat("navy", rough=.5), bevel=.05); continue
            box(x - 11.1 + k * 3.7, -.52, 1.5 + f * 4.6, 2.5, .16, 2.9, W_(), bevel=.04); box(x - 11.1 + k * 3.7, -.62, 1.75 + f * 4.6, 2.0, .1, 2.4, on if r.random() < .55 else GLASS(), bevel=.02)
    for f in range(4): [box(x + 13.55, 1.7 + k * 3.3, 1.75 + f * 4.6, .12, 1.8, 2.4, on if r.random() < .5 else GLASS(), bevel=.02) for k in range(3)]
    tree(-13.0, 6.4, 2.6); tree(-19.4, 3.0, 2.0); person(8.8, -6.0, "star", z=.13); person(11.6, -6.6, "gold", z=.13, h=.7)
def rents():
    """An apartment with the front wall off: four rooms, somebody home."""
    base(); wall = mat("#f3efe6", rough=.8, emit=.22); fl = mat("#d9b384", rough=.7, emit=.12); x0, w, d = -2, 34, 11; y = 4.4
    for f in range(2):
        z = .13 + f * 8.0; box(x0, y, z, w, d, .5, fl, bevel=.04); box(x0, y + d / 2 - .2, z + .5, w, .4, 7.5, mat(("#cfe0ee", "#f6dfb8")[f], rough=.85, emit=.38), bevel=.02)
        for X in (-w / 2 + .25, 0, w / 2 - .25): box(x0 + X, y, z + .5, .5, d, 7.5, wall, bevel=.03)
    box(x0, y, 16.13, w + .8, d + .8, .8, mat("#8a97a6", rough=.8), bevel=.08); z = 8.63
    box(-13.4, 6.6, .63, 7.0, 3.0, 1.5, mat("#2b5da0", rough=.7), bevel=.3); box(-13.4, 8.2, .63, 7.0, 1.0, 3.6, mat("#2b5da0", rough=.7), bevel=.3); box(-13.2, 2.6, .63, 4.4, 2.0, 1.2, fl, bevel=.08); cyl(-5.4, 7.6, .63, .14, 5.2, "steel", verts=10, bevel=0); cyl(-5.4, 7.6, 5.0, 1.3, 1.6, mat("#fff4d6", rough=.5, emit=.5), verts=24, bevel=.05, r2=.8)
    box(4.2, 8.4, .63, 9.6, 2.4, 3.0, W_(), bevel=.1); box(4.2, 8.3, 3.63, 9.8, 2.7, .3, "steel", bevel=.03); box(11.6, 8.0, .63, 3.0, 3.0, 6.2, mat("#dfe5ea", rough=.4), bevel=.15); box(4.2, 9.5, 5.4, 7.6, 1.0, 1.9, W_(), bevel=.08); cyl(5.4, 3.4, .63, .3, 2.4, "steel", verts=12, bevel=0); cyl(5.4, 3.4, 3.0, 2.1, .3, fl, verts=32, bevel=.04)
    box(-13.6, 6.6, z, 6.0, 6.6, 1.5, W_(), bevel=.25); box(-13.6, 5.6, z + 1.3, 6.1, 4.6, .6, mat("#e07a3f", rough=.8), bevel=.2); box(-13.6, 9.6, z, 6.4, .5, 4.0, fl, bevel=.1); [box(-13.6 + s * 1.5, 8.6, z + 1.5, 2.4, 1.4, .6, W_(), bevel=.2) for s in (-1, 1)]; box(-6.2, 8.4, z, 3.6, 1.8, 6.0, fl, bevel=.08)
    box(4.0, 7.6, z, 6.4, 3.0, .3, fl, bevel=.05); box(4.0, 7.6, z + 2.7, 6.4, 2.6, .35, fl, bevel=.05); [box(4.0 + s * 2.8, 7.6, z, .35, 2.2, 2.8, fl, bevel=.03) for s in (-1, 1)]; box(4.0, 8.4, z + 3.0, 2.8, .25, 1.9, INKY(), bevel=.05); person(4.0, 4.4, "navy", z=z); box(11.4, 8.8, z, 4.4, 1.6, 5.8, mat("#a9764f", rough=.7), bevel=.08)
    [box(9.8 + (i % 4) * 1.05, 8.0, z + 3.2 + (i // 4) * -1.9, .8, .7, 1.5, mat(("star", "gold", "navy", "#2e9d57", "#7a5ea8", "#41b6e6", "gold", "star")[i], rough=.7), bevel=.03) for i in range(8)]
    k = grab(lambda: key(0, 0, 0, s=.52)); [setattr(q, "location", (q.location.x + 15.0, q.location.y - 6.2, q.location.z + .14)) for q in k]

def bike(x, y, z=.1, col="star", rider="gold"):
    k = INKY()
    for dx in (-1.05, 1.05):
        tube([(x + dx + .82 * math.cos(2 * math.pi * a / 24), y, z + .92 + .82 * math.sin(2 * math.pi * a / 24)) for a in range(24)], .1, k, closed=True, sides=8)
    c = mat(col, rough=.4)
    for (ax, az), (bx, bz) in (((-1.05, .92), (-.25, .95)), ((-.25, .95), (.75, 1.9)), ((-.35, 1.95), (.75, 1.9)), ((-.25, .95), (-.4, 2.2)), ((1.05, .92), (.7, 2.3)), ((-1.05, .92), (-.35, 1.95))):
        L = math.hypot(bx - ax, bz - az); o = cyl(0, 0, 0, .1, L, c, verts=8, bevel=0); o.location = (x + (ax + bx) / 2, y, z + (az + bz) / 2); o.rotation_euler = (0, math.atan2(bx - ax, bz - az), 0)
    person(x - .1, y, rider, h=.86, z=z + 1.4)
def streets():
    """One street, four ways to get down it."""
    slab(48, 27); asp = mat("#b9c0c2", rough=.9); box(0, -1.2, 0, 47.6, 19.6, .06, asp, bevel=.02); box(0, 10.9, 0, 47.6, 4.6, .2, mat("curb", rough=.85), bevel=.05); box(0, -12.1, 0, 47.6, 2.2, .2, mat("curb", rough=.85), bevel=.05)
    box(0, 6.5, .06, 47.6, 3.4, .03, mat("#5fae74", rough=.9), bevel=0); box(0, 1.9, .06, 47.6, 4.6, .03, mat("#c8553d", rough=.9), bevel=0); box(0, 4.55, .06, 47.6, .5, .45, mat("curb", rough=.8), bevel=.05)
    for k in range(9): box(-21 + k * 5, -3.9, .06, 2.6, .24, .03, "white", bevel=0)
    for k in range(10): box(-15.6, -10.0 + k * 1.95, .09, 6.4, .95, .03, "white", bevel=0)
    for x, y in ((-20.6, 9.9), (-20.6, -11.8)):
        cyl(x, y, .2, .22, 9.4, "steel", verts=12, bevel=0); box(x, y - .1, 7.0, 1.3, 1.1, 3.4, INKY(), bevel=.12)
        for i, c in enumerate(("#e4002b", "#e8b04a", "#46b36b")): lying(cyl(x, y - .72, 0, .38, .2, mat(c, rough=.4, emit=.8 if i == 2 else 0), verts=16, bevel=0)).location.z = 9.75 - i * 1.02
    for x in (-9, 0, 8.4): tree(x, 11.2, 1.7, z=.2)
    box(17, 10.9, .2, 9, .4, 4.6, mat("#a9d2ea", rough=.2, alpha=.45), bevel=.03); box(17, 10.3, 4.8, 9.8, 2.8, .35, "navy", bevel=.08); person(15.4, 10.2, "#7a5ea8", z=.2); person(18.6, 10.3, "star", z=.2)

def plane(x, y, z, s=1.0):
    w = W_(); lying(cyl(x, y, 0, 1.3 * s, 11 * s, w, verts=28, bevel=.1), 1).location.z = z; sphere(x + 5.5 * s, y, z, 1.3 * s, w, sx=1.5); sphere(x - 5.5 * s, y, z, 1.28 * s, w, sx=2.0)
    prism([(x + 1.6 * s, y), (x - 2.6 * s, y - 8.6 * s), (x - 4.0 * s, y - 8.6 * s), (x - 1.6 * s, y), (x - 4.0 * s, y + 8.6 * s), (x - 2.6 * s, y + 8.6 * s)], z - .5 * s, .35 * s, mat("#dfe5ea", rough=.5)); box(x - 6.6 * s, y, z + .6 * s, 2.0 * s, .35 * s, 3.4 * s, mat("star", rough=.5), bevel=.1); box(x - 6.8 * s, y, z + .5 * s, 1.6 * s, 5.4 * s, .3 * s, mat("#dfe5ea", rough=.5), bevel=.05)
    for k in range(7): box(x - 3.4 * s + k * 1.1 * s, y - 1.27 * s, z + .15 * s, .5 * s, .12, .5 * s, GLASS(), bevel=.02)
def capital():
    """What the building budget goes to first: airports, water and sewers."""
    e = mat("#b99d7c", rough=.95); box(0, 2.6, -7.2, 47, 19.8, 7.2, e, bevel=.35); box(0, -9.9, -7.2, 47, 5.2, 1.4, e, bevel=.3); box(0, 2.6, 0, 46.6, 19.4, .16, mat("#b5cf9c", rough=.95), bevel=.05)
    for y, z, r, c in ((-9.0, -4.0, 1.75, "#41b6e6"),): lying(cyl(0, y, 0, r, 46, mat(c, rough=.35), verts=36, bevel=.05), 1).location.z = z
    for x in (-15.4, 0, 15.4): lying(cyl(x, -9.0, 0, 2.15, 1.3, mat("#2b5da0", rough=.4), verts=36, bevel=.12), 1).location.z = -4.0
    for x in (-8, 9): box(x, -9.0, -5.8, 2.2, 3.4, .7, mat("curb", rough=.8), bevel=.05)
    box(6.4, 5.4, .16, 33, 9.6, .08, mat("#a7aeb2", rough=.9), bevel=.02); [box(-3.6 + k * 4.4, 5.4, .24, 2.4, .5, .02, "white", bevel=0) for k in range(-1, 6)]
    x, y = -16.2, 1.2; s = mat("#dfe5ea", rough=.5)                                                                                             # the water tower
    for a in range(5): t = 2 * math.pi * a / 5 + .3; cyl(x + 3.0 * math.cos(t), y + 3.0 * math.sin(t), .16, .28, 9.4, s, verts=12, bevel=0)
    cyl(x, y, .16, .5, 9.4, s, verts=16, bevel=0); cyl(x, y, 9.2, 2.6, 1.4, s, verts=40, bevel=.05, r2=4.7); cyl(x, y, 10.6, 4.7, 4.0, s, verts=40, bevel=.1); cyl(x, y, 14.6, 4.7, 1.9, s, verts=40, bevel=.05, r2=.7); cyl(x, y, 12.0, 4.76, 1.0, mat("star", rough=.5), verts=40, bevel=.02)
    box(20.2, 11.2, .16, 3.0, 3.0, 9.0, W_(), bevel=.1); cyl(20.2, 11.2, 9.1, 2.0, 2.4, GLASS(), verts=8, bevel=.05, r2=2.6); cyl(20.2, 11.2, 11.5, 2.8, .5, s, verts=8, bevel=.05)
    for X, Y in ((-6.4, -4.6), (-3.6, -5.0)): person(X, Y, "#e07a3f", z=.16); sphere(X, Y, .16 + 1.8 * 2.3, .54, mat("#f2c53d", rough=.4), sub=2, sz=.7)
    [clay.cyl(x, -5.9, .16, .62, 1.7, mat("#e07a3f", rough=.5), verts=14, bevel=.02, r2=.12) for x in (1.6, 6.4, 11.2)]

S = dict(news=news, press=press, learn=learn, about=about, grants=grants, legal=legal, homes=homes, zoning=zoning, affordable=affordable, rents=rents, streets=streets, capital=capital, ballot=ballot)
EXTRA = {"ballot": lambda: (put_pencil(-14.5, -1.9), mark(-14.5, 2.6), mark(2.3, -1.9)), "rents": lambda: person(-8.2, 4.0, "star", z=.63), "about": lambda: put_pencil(-.4, -1.6), "homes": lambda: homes_load(-8, 3, 16.6), "zoning": lambda: [glass_floor(f) for f in range(4)], "affordable": lambda: key(-19, -8.6, .14, .92), "streets": lambda: (clay.bus(4, 1.9, stripe="navy"), bike(-4, 6.5), bike(9, 6.4, col="navy", rider="#2e9d57"), clay.car(-3, -6.4, "#2b5da0"), clay.car(16, -6.4, "#d7a13b")), "capital": lambda: plane(8, 5.4, 6.4)}
if __name__ == "__main__":
    from alive import street_cam
    out = sys.argv[2]; os.makedirs(out, exist_ok=True)
    for k in (S if sys.argv[1] == "all" else sys.argv[1].split(",")):
        kit.reset(); random.seed(1); PS[0] = 1.5 if k == "streets" else 2.3; S[k](); EXTRA.get(k, lambda: None)(); street_cam(target=(0, 0, 3), elev=23, azim=-66, sun=(48, -25)); kit.render(os.path.join(out, k + ".png"), 480, 350, samples=10); print("done", k)
