"""Clay icons for the race for mayor's issues that the older sets don't cover. Same tile, light and framing as icons2.py. No text, no real badges.
    python3.11 tools/art/icons5.py <name|all|a,b> <outdir> [size]"""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bpy
from kit import *
from icons import tile, lawn, walk, pitched, T
from learn import person
import icons2, importlib.util, kit as _k
_sp = importlib.util.spec_from_file_location("kit_own", os.path.join(os.path.dirname(os.path.abspath(__file__)), "kit.py")); K0 = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(K0); K0.mat = _k.mat
box, cyl, sphere = K0.box, K0.cyl, K0.sphere                       # kit's own builders: clay.py swaps in faster ones whose parts can't be turned in place
WH = lambda x, y, z=.55, r=.55, w=.3: setattr(cyl(x, y, z, r, w, "ink", verts=20, bevel=0.02), "rotation_euler", (math.pi / 2, 0, 0))

def m_police():
    tile(); box(0, -.4, 0, T, 6.4, .05, mat("street", rough=.9), bevel=0)
    for k in range(3): box(-3 + k * 3, 2.1, .06, 1.5, .2, .03, "white", bevel=0)
    w, b, g = mat("#f4f6f8", rough=.35), mat("navy", rough=.4), mat("#26313d", rough=.2)
    box(0, -1, .5, 7.4, 3.1, 1.25, w, bevel=.28); box(0, -1, .75, 3.0, 3.16, .8, b, bevel=.1); box(-.2, -1, 1.7, 3.9, 2.6, 1.2, g, bevel=.3); box(-.2, -1, 2.75, 3.3, 2.3, .18, w, bevel=.08)
    box(-.2, -1.6, 2.95, .8, .95, .42, mat("star", rough=.3, emit=.9), bevel=.1); box(-.2, -.4, 2.95, .8, .95, .42, mat("flag", rough=.3, emit=.9), bevel=.1)
    for x in (-2.3, 2.3): WH(x, -2.6, .72, .72)
    for y in (-2.0, 0): box(-3.7, y, 1.05, .1, .6, .35, mat("gold", rough=.3), bevel=.03)

def m_care():
    tile(); lawn(0, 0, T, T); walk(0, -3.6, T, 1.6)
    box(0, .9, 0, 6.6, 4.6, 3.4, mat("#f1ece0", rough=.7), bevel=.08); box(0, .9, 3.4, 7.0, 5.0, .35, mat("#2e8f58", rough=.6), bevel=.06)
    box(0, -1.5, 0, 1.5, .2, 2.3, mat("#9fc7e2", rough=.15), bevel=.03); box(0, -1.9, 2.45, 2.5, 1.2, .2, mat("#2e8f58", rough=.6), bevel=.04)
    for x in (-2.2, 2.2): box(x, -1.44, 1.1, 1.2, .12, 1.3, mat("#9fc7e2", rough=.15), bevel=.03)
    h = mat("star", rough=.45)                                                                          # a heart on the roof
    for s in (-1, 1): o = cyl(s * .61, .45, 5.61, .86, .5, h, verts=32, bevel=.05); o.rotation_euler = (math.pi / 2, 0, 0)
    o = box(-.61, .2, 4.39, 1.72, .5, 1.72, h, bevel=.04); o.rotation_euler = (0, math.pi / 4, 0)
    person(-1.8, -3.4); person(-1.0, -3.7)

def m_school():
    tile(); lawn(0, 0, T, T); walk(0, -3.7, T, 1.5)
    r, s = mat("#a65a42", rough=.75), mat("#efe6d2", rough=.7); gl = mat("#9fc7e2", rough=.15)
    box(0, 1.2, 0, 7.6, 3.8, 3.9, r, bevel=.06); box(0, 1.2, 3.9, 7.9, 4.1, .3, s, bevel=.05); box(0, -.6, 0, 2.3, .9, 4.7, r, bevel=.06); pitched(0, -.6, 4.7, 2.7, 1.3, .9, s)
    box(0, -1.08, 0, 1.2, .1, 1.8, mat("#7a4a2a", rough=.5), bevel=.02)
    for x in (-3, -1.9, 1.9, 3):
        for z in (.8, 2.4): box(x, -.72, z, .75, .1, 1.0, gl, bevel=.02)
    box(0, 1.2, 4.2, 1.3, 1.3, 1.1, s, bevel=.05); pitched(0, 1.2, 5.3, 1.7, 1.7, .9, mat("#3b4754", rough=.6)); sphere(0, .5, 4.75, .26, mat("gold", rough=.3, metal=.7), sub=2)
    y = mat("#f0b323", rough=.45); box(2.2, -3.1, .45, 4.0, 1.7, 1.7, y, bevel=.2); box(4.1, -3.1, .45, .9, 1.5, .9, y, bevel=.12)
    for k in range(4): box(.75 + k * .85, -3.97, 1.25, .58, .06, .55, mat("#26313d", rough=.2), bevel=.01)
    for x in (1.0, 3.4): WH(x, -3.95, .45, .45, .2)

def m_globe():
    tile(); walk(0, 0, T, T); w = mat("#a5713f", rough=.5)
    cyl(0, 0, 0, 1.9, .35, w, verts=40, bevel=.08); cyl(0, 0, .35, .28, 1.1, w, verts=16, bevel=.02)
    sphere(0, 0, 3.6, 2.35, mat("#5fa6d8", rough=.35), sub=5)
    g = mat("#7fb069", rough=.7)                                                                        # soft land shapes, no real borders
    for a, e, s in ((-95, 22, 1.15), (-60, 38, .85), (-120, -8, .8), (-52, -14, 1.05), (-30, 12, .8), (-150, 25, 1.0), (-85, -38, .7), (10, 10, 1.0), (-80, 5, .55), (60, 28, 1.15), (95, 5, .9), (120, -22, .95), (150, 30, 1.0), (175, 0, .8), (40, -25, .8), (200, -30, .7)):
        a, e = math.radians(a), math.radians(e); sphere(2.35 * .7 * math.cos(e) * math.cos(a) * 1.0, 2.35 * .7 * math.cos(e) * math.sin(a), 3.6 + 2.35 * .7 * math.sin(e), .76 * s, g, sub=4)
    bpy.ops.mesh.primitive_torus_add(location=(0, 0, 3.6), major_radius=2.72, minor_radius=.12, rotation=(math.pi / 2, 0, math.radians(38)), major_segments=64); bpy.context.object.data.materials.append(mat("gold", rough=.3, metal=.7))
    b = mat("star", rough=.5); box(3.4, -2.6, 0, 1.9, 1.0, 1.5, b, bevel=.15); box(3.4, -2.6, 1.5, .7, .2, .3, "ink", bevel=.05)

def m_water():
    tile(); lawn(0, 0, T, T); walk(0, -3.2, T, 2.4); r = mat("star", rough=.4); s = mat("#d9dee4", rough=.3, metal=.5)
    cyl(-1.2, -1.2, 0, 1.25, .4, r, verts=32, bevel=.06); cyl(-1.2, -1.2, .4, .95, 3.0, r, verts=32, bevel=.06); cyl(-1.2, -1.2, 3.3, 1.2, .35, r, verts=32, bevel=.06); sphere(-1.2, -1.2, 3.6, 1.0, r, sub=4, sz=.75); cyl(-1.2, -1.2, 4.2, .28, .5, s, verts=6, bevel=.02)
    for d in (0, math.pi / 2):
        o = cyl(-1.2 + 1.25 * math.sin(d), -1.2 - 1.25 * math.cos(d), 2.1, .52, .8, s, verts=24, bevel=.04); o.rotation_euler = (math.pi / 2, 0, d)
    w = mat("#6db7e8", rough=.08, spec=.7)
    for i in range(13): u = i / 12; sphere(.35 + u * 2.9, -1.2 - .1 * u, 2.45 + 1.0 * u - 3.2 * u * u, .34 + .16 * u, w, sub=3)
    cyl(3.0, -1.4, .1, 1.7, .1, w, verts=40, bevel=.04)

# the five questions about a stadium site (trains uses icons2's train)
def auto(x, y, c, z=.08, s=1.0, flip=False):
    f = -1 if flip else 1; box(x, y, z + .2, 2.5 * s, 1.15 * s, .5, mat(c, rough=.35), bevel=.14); box(x - f * .12, y, z + .68, 1.35 * s, 1.0 * s, .42, mat("#4f6f8f", rough=.15), bevel=.12)
    for dx in (-.75, .75):
        for dy in (-.55, .55): o = cyl(x + dx * s, y + dy * s, z + .02, .26, .16, "ink", verts=16, bevel=.02); o.rotation_euler = (math.pi / 2, 0, 0); o.location = (x + dx * s, y + dy * s, z + .27)
def s_traffic():
    tile(); box(0, -.6, 0, T, 7.4, .06, mat("street", rough=.9), bevel=0)
    for y in (-1.85, .65):
        for k in range(4): box(-3.8 + k * 2.5, y, .07, 1.2, .12, .02, "white", bevel=0)
    for y, L in ((-3.1, ("#c8354a", "#e6e8eb", "#2f3a46")), (-.6, ("#e09a2b", "#2b5da0", "#b9c0c8")), (1.9, ("#f4f5f6", "#8f3b34", "#5f7d8c"))):
        for k, c in enumerate(L): auto(-3.2 + k * 3.1 + (.35 if y == -.6 else 0), y, c)
    cyl(3.9, 4.2, 0, .16, 4.4, "steel", verts=12); box(3.9, 4.1, 3.3, .9, .7, 2.3, mat("#26313d", rough=.5), bevel=.12)
    for z, c, e in ((5.1, "star", 1.4), (4.4, "#7a6a2a", 0), (3.7, "#2a5a3c", 0)): sphere(3.9, 3.72, z, .27, mat(c, rough=.3, emit=e), sub=3)
def s_lot():
    tile(); box(0, 0, 0, T - .6, T - .6, .06, mat("#8f959c", rough=.95), bevel=.02)
    for y, L in ((3.1, ("#e6e8eb", "#2b5da0", None, "#c8354a")), (-1.6, ("#2f3a46", None, "#e09a2b", "#b9c0c8"))):
        for k in range(5): box(-3.6 + k * 1.8, y, .07, .1, 2.9, .02, "white", bevel=0)
        for k, c in enumerate(L):
            if c: x = -2.7 + k * 1.8; box(x, y, .28, 1.15, 2.4, .5, mat(c, rough=.35), bevel=.14); box(x, y, .76, 1.0, 1.3, .42, mat("#4f6f8f", rough=.15), bevel=.12)
    cyl(3.6, -3.9, 0, .13, 3.2, "steel", verts=12); box(3.6, -3.95, 2.7, 1.9, .22, 1.9, "navy", bevel=.14)
    w = "white"; box(3.25, -4.08, 3.0, .26, .06, 1.3, w, bevel=0); box(3.6, -4.08, 4.08, .6, .06, .22, w, bevel=0); box(3.6, -4.08, 3.55, .6, .06, .22, w, bevel=0); box(3.92, -4.08, 3.6, .24, .06, .65, w, bevel=0)      # the usual parking sign
def s_hotel():
    tile(); walk(0, -3.7, T, 1.8); w, g = mat("#f1ece0", rough=.65), mat("#9fc7e2", rough=.15); lit = mat("#ffd98a", rough=.4, emit=.5)
    box(-.4, 1.1, 0, 7.2, 4.6, 6.6, w, bevel=.08); box(-.4, 1.1, 6.6, 7.5, 4.9, .3, "navy", bevel=.05); box(-.4, -1.22, .1, 6.6, .1, 1.45, g, bevel=.02)
    for r in range(4):
        for c in range(6): box(-3.25 + c * 1.14, -1.24, 2.1 + r * 1.12, .68, .1, .76, lit if (r * 5 + c * 3) % 7 == 0 else g, bevel=.02)
        for c in range(3): box(3.24, -.2 + c * 1.35, 2.1 + r * 1.12, .1, .7, .76, lit if (r + c) % 4 == 0 else g, bevel=.02)
    box(-.4, -2.4, 1.75, 3.0, 2.3, .22, "star", bevel=.06)
    for x in (-1.7, .9): cyl(x, -3.4, 0, .08, 1.75, "gold", verts=10, bevel=0)
    for x, y, h, c in ((2.3, -3.2, 1.25, "star"), (3.2, -3.5, 1.0, "flag"), (3.95, -3.0, .8, "gold")): box(x, y, .15, .72, .42, h, c, bevel=.1); box(x, y, .15 + h, .3, .1, .25, "ink", bevel=.04)
    person(-2.7, -3.5)
def s_homes():
    tile(); lawn(0, 0, T, T); walk(0, -3.9, T, 1.3); g = mat("#9fc7e2", rough=.15); lit = mat("#ffd98a", rough=.4, emit=.6)
    for x, c, rf, h in ((-3.2, "#a65a42", "#5b5550", 2.5), (0, "#e4d6b8", "#7a4a3a", 3.3), (3.2, "#8fa9b8", "#4c5560", 2.5)):
        box(x, .6, 0, 2.5, 4.6, h, mat(c, rough=.75), bevel=.05); pitched(x, .6, h, 2.9, 5.0, 1.3, mat(rf, rough=.8)); box(x + .55, -1.75, .2, .62, .1, 1.35, "navy", bevel=.02); box(x - .5, -1.75, .85, .75, .1, .75, lit, bevel=.02); box(x + .55, -2.1, 0, .9, .8, .22, "white", bevel=.04)
        if h > 3: box(x, -1.75, 2.15, 1.5, .1, .7, g, bevel=.02)
    for x in (-1.6, 1.6): cyl(x, -2.4, 0, .1, .8, "trunk", verts=8, bevel=0); sphere(x, -2.4, 1.25, .62, mat("#7fa36b", rough=.9), sub=3)
    person(-3.4, -3.8); person(-2.7, -3.9); person(2.6, -3.8)

# the seven yes-or-no questions, and the page's own sections (alive.py moves them)
def sensor(rings=3):
    """A listening post: a light pole with a small microphone box. rings = how many sound rings show."""
    cyl(0, .6, 0, .75, .3, "steel", verts=24, bevel=.04); cyl(0, .6, .3, .2, 6.2, "steel", verts=16, bevel=.02); box(0, .3, 5.4, 2.0, 1.5, 1.5, mat("#f4f6f8", rough=.35), bevel=.22); cyl(0, .6, 6.9, .1, .9, "ink", verts=10, bevel=0); sphere(0, .6, 7.9, .2, mat("star", emit=.8), sub=3)
    for x in (-.5, .5):
        o = cyl(x, -.46, 5.85, .36, .12, "ink", verts=24, bevel=.02); o.rotation_euler = (math.pi / 2, 0, 0); o.location = (x, -.46, 6.15)
def ring(k, m="navy"):
    for s in (-1, 1):
        a0 = 0 if s > 0 else math.pi; R = 1.9 + k * 1.05; pts = [(R * math.cos(a0 + t * .1), 6.15 + R * math.sin(a0 + t * .1)) for t in range(-7, 8)]
        for (x0, z0), (x1, z1) in zip(pts, pts[1:]):
            o = box((x0 + x1) / 2, .3, (z0 + z1) / 2 - .15, math.hypot(x1 - x0, z1 - z0) + .06, .3, .3, m, bevel=.03); o.rotation_euler = (0, -math.atan2(z1 - z0, x1 - x0), 0)
def q_shot():
    tile(); walk(0, -3.4, T, 2.0); lawn(0, 1.4, T, 6.6); sensor()
    for k in range(3): ring(k)
def cap(x, y, z, s=1.0):
    n = mat("#22477f", rough=.6); a = cyl(x, y, z, 1.5 * s, .7 * s, n, verts=40, bevel=.04); b = cyl(x, y, z + .7 * s, 1.55 * s, .75 * s, n, verts=40, bevel=.1, r2=2.1 * s); cyl(x, y, z + 1.42 * s, 2.05 * s, .22 * s, n, verts=40, bevel=.1)
    cyl(x, y, z + .08 * s, 1.56 * s, .34 * s, mat("ink", rough=.4), verts=40, bevel=.02); v = cyl(x, y - .95 * s, z - .02, 1.35 * s, .16 * s, mat("ink", rough=.15), verts=40, bevel=.04); v.scale = (1, .85, 1)
    import clay; clay.star(x, y - 1.92 * s, z + 1.02 * s, r=.62 * s, m=mat("gold", rough=.3, metal=.6), thick=.18)
def q_cops():
    tile(); walk(0, 0, T, T); cyl(0, .5, .1, 2.5, 1.5, mat("#efe6d2", rough=.7), verts=48, bevel=.1); cap(0, .5, 1.75, 1.35)
def tower(x, y, w, d, n, fh=1.25):
    box(x, y, 0, w, d, n * fh + .5, mat("#8fb3d3", rough=.25), bevel=.08); box(x, y, n * fh + .5, w + .25, d + .25, .3, "white", bevel=.05)
    for k in range(n + 1): box(x, y - d / 2 - .02, .35 + k * fh, w + .06, .12, .2, "white", bevel=.02); box(x + w / 2 + .02, y, .35 + k * fh, .12, d + .06, .2, "white", bevel=.02)
def q_head():
    tile(); lawn(0, 1.6, T, 6.4); walk(0, -3.1, T, 3.4); tower(-1.2, 1.6, 5.2, 4.2, 5); box(-1.2, -.55, .1, 1.5, .12, 1.5, "navy", bevel=.02)
    for k, x in enumerate((-3.4, -1.7, 0, 1.7, 3.4)): person(x, -3.2, ("navy", "star", "gold", "green", "#7a5ea8")[k], 1.55)
def q_flats():
    tile(); lawn(0, .6, T, 7.4); walk(0, -3.9, T, 1.5); gl = mat("#9fc7e2", rough=.15); lit = mat("#ffd98a", rough=.4, emit=.6)
    for x, c, n in ((-3.05, "#d8d0bd", 2), (0, "#a65a42", 3), (3.05, "#c9a06a", 4)):
        h = n * 1.65; box(x, .8, 0, 2.6, 4.8, h, mat(c, rough=.75), bevel=.05); box(x, .8, h, 2.85, 5.05, .32, "stone", bevel=.05); box(x + .68, -1.65, .15, .66, .1, 1.25, "navy", bevel=.02)
        for f in range(n): box(x - .45, -1.65, .5 + f * 1.65, 1.1, .1, .85, lit if (f + n) % 3 == 0 else gl, bevel=.02); f and box(x + .7, -1.65, .5 + f * 1.65, .6, .1, .85, gl, bevel=.02)
def lectern(x, y, c="#a5713f", s=1.0, z=.1):
    w, t = mat(c, rough=.5), mat("#c08a52", rough=.45); box(x, y, z, 2.6 * s, 1.7 * s, 3.3 * s, w, bevel=.1); box(x, y - .05, z + 3.3 * s, 3.1 * s, 2.2 * s, .3 * s, t, bevel=.07)
    import clay; clay.star(x, y - .92 * s, z + 1.9 * s, r=.78 * s, m="star", thick=.18); cyl(x, y + .3, z + 3.6 * s, .09 * s, 1.2 * s, "ink", verts=10, bevel=0); sphere(x, y + .3, z + 5.0 * s, .32 * s, "ink", sub=3)
def m_vs():
    tile(); walk(0, 0, T, T); box(0, 3.9, .1, T - .6, .5, 6.4, mat("#2b5da0", rough=.7), bevel=.1)
    for k in range(4): box(-3.3 + k * 2.2, 3.55, .1, 1.1, .3, 6.4, mat("#3a70b8", rough=.7), bevel=.12)
    lectern(-2.35, -.6); lectern(2.35, -.6)
def m_split():
    """Two signs on one post, pointing opposite ways."""
    tile(); lawn(0, 0, T, T); walk(0, -3.2, T, 2.2); cyl(0, .4, 0, .24, 8.0, "steel", verts=16, bevel=.02); sphere(0, .4, 8.1, .36, "star", sub=3)
    for z, s, c in ((5.7, 1, "#2b5da0"), (3.6, -1, "#e09a2b")):
        import clay; pts = [(-1.6 * s, .0), (2.6 * s, .0), (3.9 * s, .8), (2.6 * s, 1.6), (-1.6 * s, 1.6)]; o = clay.prism(pts if s > 0 else pts[::-1], 0, .42, mat(c, rough=.45), bevel=.06); o.rotation_euler = (math.pi / 2, 0, 0); o.location = (0, .1, z)
def jar():
    g, g2 = mat("#f0b323", rough=.35, metal=.35), mat("#d99a1c", rough=.4, metal=.3); r = random.Random(4)
    for lay in range(7):                                                                                # packed with coins two thirds of the way up
        for k in range(7): a = k * math.tau / 6 + lay * .5; R = 0 if k == 6 else 1.72; o = cyl(math.cos(a) * R, math.sin(a) * R, .3 + lay * .5, .98, .4, g if (k + lay) % 3 else g2, verts=28, bevel=.04)
    cyl(0, 0, .1, 3.0, 5.4, mat("#cfe6f3", rough=.04, spec=.6, alpha=.13), verts=64, bevel=.12); cyl(0, 0, .06, 3.06, .26, mat("#a9cfe4", rough=.1), verts=64, bevel=.05)
    import clay; w = mat("#2b5da0", rough=.4)
    for k in range(40): a = k * math.tau / 40; b = box(math.cos(a) * 2.72, math.sin(a) * 2.72, 5.35, .5, .62, .62, w, bevel=.03, rot=a + math.pi / 2)      # a ring for a lid, open in the middle
    clay.star(0, -3.12, 2.9, r=1.15, m="star", thick=.18)
def m_fund(): tile(); walk(0, 0, T, T); jar()
def ballotbox(x=0, y=0, w=6.6, d=4.6, h=4.6):
    import clay; box(x, y, .1, w, d, h, mat("#2b5da0", rough=.5), bevel=.14); box(x, y, h + .1, w + .5, d + .5, .55, mat("#f4f6f8", rough=.45), bevel=.1); box(x, y, h + .66, w * .62, .42, .03, "ink", bevel=0); clay.star(x, y - d / 2 - .1, h * .52, r=h * .27, m="star", thick=.22)
def ballot(x, y, z, w=3.0, h=3.6):
    """A ballot standing up: three lines and one check mark. No words."""
    p = "white"; box(x, y, z, w, .1, h, mat("#fbfbf8", rough=.7), bevel=.02); r = mat("star", rough=.5); g = mat("#aab6c2", rough=.8)
    for k in range(3): zz = z + h * (.72 - k * .23); box(x + w * .16, y - .07, zz, w * .46, .05, h * .055, g, bevel=0); box(x - w * .3, y - .07, zz - h * .025, w * .13, .05, w * .13, mat("#dfe6ec", rough=.8), bevel=0)
    zz = z + h * .5; a = box(x - w * .355, y - .13, zz - .02, w * .14, .06, .17, r, bevel=0); a.rotation_euler = (0, math.radians(45), 0); b = box(x - w * .225, y - .13, zz + .1, w * .3, .06, .17, r, bevel=0); b.rotation_euler = (0, math.radians(-52), 0)
def m_vote(): tile(); walk(0, 0, T, T); ballotbox(); ballot(0, 0, 4.0)

# who has to say yes to a promise (the mayor page's "Can a mayor do that?")
def desk(x, y, w=6.0, d=2.6, h=2.3, c="#8a5a36"):
    m, t = mat(c, rough=.5), mat("#a5713f", rough=.4); box(x, y, h, w, d, .3, t, bevel=.08); box(x, y - d / 2 + .25, .1, w - .5, .22, h, m, bevel=.05)
    for s in (-1, 1): box(x + s * (w / 2 - .55), y, .1, .9, d - .4, h, m, bevel=.05)
def pen(x, y, z):
    cyl(x, y, z, .55, .22, mat("#26313d", rough=.3), verts=24, bevel=.04); o = cyl(x + .15, y, z + 1.0, .1, 2.1, mat("gold", rough=.3, metal=.6), verts=12, bevel=.02); o.rotation_euler = (0, math.radians(24), 0)
def sheet(x, y, z, w=1.9, d=1.35, rot=0.0):
    b = box(x, y, z, w, d, .05, mat("#fbfbf8", rough=.7), bevel=.01, rot=rot)
    for k in range(3): box(x - .1, y + .32 - k * .3, z + .05, w * (.66 if k < 2 else .4), .07, .02, mat("#aab6c2", rough=.8), bevel=0, rot=rot)
def w_mayor():
    tile(); walk(0, 0, T, T); box(0, 3.5, .1, 3.0, .5, 5.8, mat("#7c2f2b", rough=.6), bevel=.5); box(0, 3.0, 2.2, 2.6, 1.6, .4, mat("#7c2f2b", rough=.6), bevel=.12)
    import clay; clay.star(0, 3.18, 4.7, r=.62, m=mat("gold", rough=.3, metal=.6), thick=.12)
    desk(0, 0, 7.2, 3.0); sheet(-.4, -.4, 2.62, 2.3, 1.6, .06); pen(2.4, .2, 2.62)
    for x, c in ((-3.0, "#41b6e6"),): cyl(x, .7, 2.62, .32, .16, "steel", verts=20, bevel=.03); cyl(x, .7, 2.7, .06, 3.0, "steel", verts=8, bevel=0)
    flag5(-3.0, .7, 4.5)
def flag5(x, y, z, w=2.0, h=1.15):
    """A plain white flag with two blue bars: no stars, so it isn't the city's."""
    box(x + w / 2, y, z, w, .08, h, mat("#fbfbf8", rough=.7), bevel=.01)
    for k in (.2, .72): box(x + w / 2, y - .02, z + h * k, w, .1, h * .14, mat("#41b6e6", rough=.6), bevel=0)
def w_council():
    tile(); walk(0, 0, T, T)
    for r, (R, z, n) in enumerate(((2.5, .1, 5), (4.2, .55, 7))):
        for k in range(n):
            a = math.radians(8 + 164 * k / (n - 1)); x, y = R * math.cos(a), -1.5 + R * math.sin(a) * 1.02
            fx, fy = x - .62 * math.cos(a), y - .62 * math.sin(a); person(x, y, ("navy", "star", "gold", "green", "#7a5ea8", "#5b6b7a")[(k * 2 + r) % 6], 1.5); box(fx, fy, .05, 1.35, .42, z + .85, mat("#a5713f", rough=.5), bevel=.06, rot=a - math.pi / 2)
    lectern(0, -3.0, s=.72)
def dome(x, y, z, r, m, g):
    cyl(x, y, z, r, r * .75, m, verts=48, bevel=.05)
    for k in range(14): a = k * math.tau / 14; cyl(x + math.cos(a) * r * 1.02, y + math.sin(a) * r * 1.02, z, r * .07, r * .75, m, verts=10, bevel=0)
    cyl(x, y, z + r * .75, r * 1.12, r * .12, m, verts=48, bevel=.03); sphere(x, y, z + r * .86, r * .98, g, sub=5, sz=1.1); cyl(x, y, z + r * 1.85, r * .2, r * .4, m, verts=20, bevel=.02); sphere(x, y, z + r * 2.28, r * .2, g, sub=3); cyl(x, y, z + r * 2.4, .05, r * .95, "steel", verts=8, bevel=0)
def w_state():
    tile(); lawn(0, 0, T, T); walk(0, -3.4, 3.2, 3.0); w, g = mat("#eae4d6", rough=.7), mat("#9db7a6", rough=.45, metal=.25); gl = mat("#9fc7e2", rough=.15)
    box(0, 1.0, 0, 8.6, 4.2, 2.6, w, bevel=.06); box(0, 1.0, 2.6, 8.9, 4.5, .3, w, bevel=.05); box(0, -.9, 0, 3.6, 1.6, 2.9, w, bevel=.05); pitched(0, -.9, 2.9, 4.0, 1.9, 1.0, w)
    for x in (-1.35, -.45, .45, 1.35): cyl(x, -1.75, .3, .2, 2.4, w, verts=16, bevel=.02)
    for k in range(3): box(0, -2.0 - k * .3, 0, 3.8, .4, .45 - k * .14, w, bevel=.02)
    for x in (-3.5, -2.5, 2.5, 3.5): box(x, -1.12, .8, .55, .1, 1.1, gl, bevel=.02)
    dome(0, 1.0, 2.9, 1.65, w, g)
def w_board():
    tile(); walk(0, 0, T, T); t = mat("#a5713f", rough=.4)
    o = cyl(0, 0, 2.1, 3.0, .34, t, verts=64, bevel=.1); o.scale = (1.22, .78, 1); cyl(0, 0, .1, .7, 2.0, mat("#8a5a36", rough=.5), verts=24, bevel=.05)
    for k in range(7):
        a = math.radians(90 + k * 360 / 7); x, y = 4.25 * math.cos(a), 3.2 * math.sin(a); person(x, y, "star" if k in (1, 3, 6) else "navy", 1.5)      # seven seats, three in another color
    for x, y, r in ((-1.7, .4, .3), (1.5, .6, -.3), (.1, -1.1, 0)): sheet(x, y, 2.45, 1.4, 1.0, r)
def w_none():
    """A signpost with nothing on its signs."""
    tile(); lawn(0, 0, T, T); walk(0, -3.2, T, 2.2); cyl(0, .4, 0, .24, 8.0, "steel", verts=16, bevel=.02); sphere(0, .4, 8.1, .36, "ink", sub=3); blank(5.7, 1); blank(3.6, -1)
def blank(z, s):
    import clay; pts = [(-1.6 * s, .0), (2.6 * s, .0), (3.9 * s, .8), (2.6 * s, 1.6), (-1.6 * s, 1.6)]; o = clay.prism(pts if s > 0 else pts[::-1], 0, .42, mat("#d5dce3", rough=.6), bevel=.06); o.rotation_euler = (math.pi / 2, 0, 0); o.location = (0, .1, z); return o
def pin(x, y, z=.1, s=1.0, m="star"):
    r = mat(m, rough=.4); o = cyl(x, y, z, .02 * s, 2.2 * s, r, verts=40, bevel=0, r2=1.05 * s); sphere(x, y, z + 2.75 * s, 1.3 * s, r, sub=5); sphere(x, y - 1.02 * s, z + 3.0 * s, .52 * s, "white", sub=4)
def m_from():
    """City blocks from above with three pins: where the gifts come from."""
    tile(); b = mat("street", rough=.9); box(0, 0, 0, T, T, .06, b, bevel=0)
    for i in range(4):
        for j in range(4): box(-3.9 + i * 2.6, -3.9 + j * 2.6, .05, 2.05, 2.05, .3, mat(("#cfe0c4", "#f1ece0", "#e4eef8", "#efe6d2")[(i * 3 + j * 2) % 4], rough=.8), bevel=.08)
    pins()
def pins(): pin(-2.4, .2, .3, 1.15); pin(2.5, 2.2, .3, .85, "navy"); pin(1.9, -2.6, .3, .85, "navy")

ICONS = {k: v for k, v in list(globals().items()) if k[:2] in ("m_", "s_", "q_", "w_") and callable(v)}
if __name__ == "__main__":
    name, d = sys.argv[1], sys.argv[2]; size = int(sys.argv[3]) if len(sys.argv) > 3 else 256; os.makedirs(d, exist_ok=True); icons2.ICONS = ICONS
    for n in (ICONS if name == "all" else name.split(",")):
        try: icons2.render_icon(n, os.path.join(d, n + ".png"), size); print("ok", n, flush=True)
        except Exception: import traceback; print("FAIL", n); traceback.print_exc()
