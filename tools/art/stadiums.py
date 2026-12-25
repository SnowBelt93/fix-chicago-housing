"""One clay scene for each place the Bears could play: the same plain dome, and the one or two things you'd know that place by.
    python3.11 tools/art/alive.py bears <dir>, node tools/art/alive_put.mjs <dir>        the nine places, with what moves there
    python3.11 tools/art/stadiums.py mark,bowl <dir> 32, python3 tools/art/stadiums.py put <dir>      the map's dome and the open bowl
    python3.11 tools/art/stadiums.py glb bears/data/dome.glb                              the dome as a 3D model for the map up close
    python3.11 tools/art/stadiums.py <name|all> <dir> 6                                   a quick look
No team colors, marks or words. The scenes stand for the places; they are not site plans."""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
if len(sys.argv) > 1 and sys.argv[1] == "put":
    from PIL import Image
    import glob, shutil
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "shape", "art", "bears"); os.makedirs(out, exist_ok=True)
    for f in glob.glob(sys.argv[2] + "/*.png"):                      # only the map's little dome and the open bowl; the places come from alive.py
        im = Image.open(f).convert("RGBA"); n = os.path.basename(f)[:-4]
        if n == "bowl": im.save(f"{out}/bowl.webp", quality=88); shutil.copy(f[:-4] + ".json", out + "/bowl.json"); continue      # not cropped: the seats are placed on it
        if n != "mark": continue
        a = im.getchannel("A").point(lambda v: 255 if v > 90 else 0).getbbox(); im = im.crop((a[0] - 6, a[1] - 6, a[2] + 6, a[3] + 6)); im.thumbnail((260, 260)); im.save(f"{out}/mark.webp", quality=90)
    for k in "hammond arlington southworks lakefront soldier reese bridgeport onecentral pin".split():                              # small stills for lists
        s = Image.open(f"{out}/{k}.webp").convert("RGBA"); s.thumbnail((240, 240)); s.save(f"{out}/{k}-s.webp", quality=88)
    sys.exit()
import bpy
from clay import *
W, D = 82, 60
LIVE = [False]                                                 # True while alive.py draws the still part: what moves is left out
def mv(fn, *a, **k):
    if not LIVE[0]: fn(*a, **k)
def carY(x, y, c, z=.13):
    """A car pointing up the picture, along y."""
    box(x, y, z + .28, 1.8, 4.3, .62, mat(c, rough=.35, spec=.6), bevel=.2); box(x, y, z + .86, 1.6, 2.3, .56, mat("#4f6f8f", rough=.15, spec=.7), bevel=.2)
    for dx in (-.86, .86):
        for dy in (-1.3, 1.3): o = cyl(x + dx, y + dy, z, .33, .22, mat("#1f2227", rough=.8), verts=14, bevel=.03); o.location = (x + dx, y + dy, z + .33); o.rotation_euler = (0, math.pi / 2, 0)
def trainY(x, y, z=.7, cars=2):
    for k in range(cars): box(x, y - k * 19.5, z, 3, 18.8, 4.3, mat("#b9bfc6", rough=.35, metal=.4), bevel=.25); box(x + 1.52, y - k * 19.5, z + 1.7, .05, 16.5, .8, "glassdk", bevel=.01); box(x + 1.52, y - k * 19.5, z + 3.3, .05, 16.5, .7, "glassdk", bevel=.01); box(x + 1.53, y - k * 19.5, z + 2.7, .05, 18.8, .3, mat("#e07a3f"), bevel=0)
WATER = lambda: mat("#6db7e8", rough=.12, spec=.6)
def ell(x, y, rx, ry, n=72, a0=0, a1=2 * math.pi): return [(x + rx * math.cos(a0 + (a1 - a0) * i / n), y + ry * math.sin(a0 + (a1 - a0) * i / n)) for i in range(n)]
def land(col=GRASS, w=W, d=D): slab(w, d, thick=1.6); box(0, 0, 0, w - 1, d - 1, .1, mat(col, rough=.95), bevel=.05)
def water(x, y, w, d): box(x, y, .02, w, d, .16, WATER(), bevel=.02)
def dome(x=0, y=0, s=1.0, roof="#f6f8fa", band="#2b5da0", z=0):
    rx, ry = 16.5 * s, 13.2 * s; prism(ell(x, y, rx + 3.2, ry + 3.2), z, .2, mat("#dfe3e7", rough=.8)); prism(ell(x, y, rx, ry), z, 7.8 * s, mat("#e3e7ec", rough=.55), bevel=.1); gl = mat("#7fb0d6", rough=.12, spec=.6)
    for i in range(44):
        a = i / 44 * 2 * math.pi; box(x + (rx + .1) * math.cos(a), y + (ry + .1) * math.sin(a), z, .5, .5, 7.8 * s, mat("#ffffff", rough=.5), bevel=.04, rot=a)
    prism(ell(x, y, rx + .12, ry + .12), z + 1.2 * s, 2.3 * s, gl); prism(ell(x, y, rx + .7, ry + .7), z + 7.6 * s, 1.2 * s, mat(band, rough=.45), bevel=.1)
    sphere(x, y, z + 8.5 * s, rx - .4, mat(roof, rough=.28, spec=.55), sub=5, sy=ry / rx, sz=.34); sphere(x, y, z + 9.1 * s, rx * .55, mat("#a9d0ea", rough=.1, spec=.7), sub=5, sy=ry / rx, sz=.32)
def lot(x, y, cols, rows, seed=1, fill=.8):
    r = random.Random(seed); box(x, y, .06, cols * 5.2 + 1, rows * 3.0 + 1, .06, mat("#8f959c", rough=.95), bevel=.02)
    for i in range(cols):
        for j in range(rows):
            if r.random() < fill: car(x - cols * 2.6 + 2.6 + i * 5.2, y - rows * 1.5 + 1.5 + j * 3.0, r.choice(["#e6e8eb", "#2f3a46", "#b9c0c8", "#5f7d8c", "#c8354a", "#2b5da0", "#e09a2b"]), z=.12, flip=r.random() < .5)
def fans(x0, x1, y0, y1, n, seed=3): crowd(x0, x1, y0, y1, n, h=1.5, seed=seed, z=.2)
def boat(x, y, s=1.0, sail=True):
    box(x, y, .1, 5 * s, 1.8 * s, .9 * s, mat("#f4f5f6", rough=.4), bevel=.3)
    if sail:
        cyl(x, y, .9 * s, .1 * s, 7 * s, "steel", verts=8, bevel=0); me = bpy.data.meshes.new("sail"); me.from_pydata([(x, y, 1.6 * s), (x + 2.6 * s, y, 1.6 * s), (x, y, 7.6 * s), (x - .15, y, 1.6 * s), (x - 1.7 * s, y, 1.6 * s), (x - .15, y, 6.6 * s)], [], [(0, 1, 2), (3, 5, 4)]); me.update()
        from clay import _obj
        _obj(me, "sail", mat("#ffffff", rough=.6), 0)
def colonnade(x, y, L, h=7.0, d=3.2, rot=0):
    st = mat("#e8dfc9", rough=.7); c, s = math.cos(rot), math.sin(rot); box(x, y, 0, L, d + .8, 1.4, st, bevel=.06, rot=rot); n = int(L / 1.7)
    for k in range(n):
        for e in (-1, 1): u = -L / 2 + .8 + k * (L - 1.6) / (n - 1); v = e * (d / 2 - .4); cyl(x + u * c - v * s, y + u * s + v * c, 1.4, .36, h, st, verts=14, bevel=.02)
    box(x, y, 1.4 + h, L + .4, d + .6, 1.1, st, bevel=.06, rot=rot)
def road(x, y, w, d): box(x, y, .07, w, d, .06, mat("#b3b9bd", rough=.95), bevel=.01)
def reeds(x, y, n, seed=1):
    r = random.Random(seed)
    for _ in range(n): cyl(x + r.uniform(-3, 3), y + r.uniform(-2, 2), .1, .09, 1.2 + r.random() * 1.4, mat(r.choice(["#a9a45c", "#8a9a4e", "#c2b56a"]), rough=.95), verts=6, bevel=0)

def hammond():                                                                                     # two lakes, marsh, a mill stack and the Skyway's steel bridge
    land("#bccb9a"); prism([(-40, -29), (-14, -29), (-18, -14), (-27, -3), (-31, 12), (-40, 15)], .08, .12, WATER()); prism([(28, 29), (40, 29), (40, -2), (33, 4), (30, 14)], .08, .12, WATER()); dome(3, -3)
    for i, (x, y) in enumerate(((-15, -20), (-25, 1), (-30, 17), (27, 17), (31, -1), (-12, -26))): reeds(x, y, 16, i)
    mv(boat, -31, -14, .9); boat(-26, -22, .6, False)
    st = mat("#5b6f82", rough=.5, metal=.3); road(0, 22, W - 2, 5); box(-6, 22, 7, 60, 4.6, .6, mat("#aab3bb", rough=.8), bevel=.05)
    for x in (-34, -20, 8, 22): box(x, 22, 0, 1.6, 3.6, 7, mat("#c2c0b8", rough=.9), bevel=.06)
    for e in (-1, 1):
        P = [(-20, 7.6), (-13, 13.5), (-6, 15.5), (1, 13.5), (8, 7.6)]
        for (x0, z0), (x1, z1) in zip(P, P[1:]):
            for k in range(12): u = k / 11; box(x0 + (x1 - x0) * u, 22 + e * 2.3, z0 + (z1 - z0) * u, .8, .35, .7, st, bevel=0)
        for x, z in P[1:4]: box(x, 22 + e * 2.3, 7.4, .35, .35, z - 7.2, st, bevel=0)
    for x, c in ((-28, "#c8354a"), (-9, "#e6e8eb"), (4, "#2b5da0"), (15, "#e09a2b")): mv(car, x, 21.4, c, z=7.6)
    cyl(33, -20, 0, 1.5, 19, mat("#a65a42", rough=.85), verts=24, r2=1.0); cyl(33, -20, 16, 1.2, 1.4, mat("#f4f5f6", rough=.7), verts=24); box(29, -13, 0, 13, 8, 6, mat("#9a6a55", rough=.85), bevel=.08); fans(-10, 16, -21, -19, 14)

def arlington():                                                                                   # the commuter train, the old racetrack's oval, open lots
    land(); tan = mat("#d9b98a", rough=.95); prism(ell(4, 1, 34, 24.5), .1, .1, tan); prism(ell(4, 1, 29.5, 20), .1, .16, mat(GRASS, rough=.95)); dome(4, 1)
    for a in range(60): t = a / 60 * 6.283; box(4 + 34.3 * math.cos(t), 1 + 24.8 * math.sin(t), 0, .12, .12, 1.3, "white", bevel=0) if abs(1 + 24.8 * math.sin(t)) < 28 and abs(4 + 34.3 * math.cos(t)) < 40 else None
    box(0, 26.4, .08, W - 1.5, 5, .12, mat("#b7b2a8", rough=.95), bevel=.02); track(-40, 40, 26.4, z=.1); mv(commuter, -20, 26.4, .2, cars=2); box(8, 23.2, 0, 34, 2, 1.2, mat("#d6dbe0", rough=.7), bevel=.05)
    for x in (-4, 6, 16, 24): box(x, 23.2, 1.2, .3, .3, 3.2, "steel", bevel=.02)
    box(10, 23.2, 4.4, 32, 2.8, .25, mat("navy", rough=.5), bevel=.04); fans(-6, 24, 22.6, 23.8, 12); fans(-6, 16, -16.5, -15, 14, 5); lot(-29, -23, 4, 3, 2); lot(29, -23, 4, 3, 4)
    for x, y in ((-38, 0), (-37, 12), (38, 10), (39, -8), (-37, -10)): tree(x, y, 1.4)

def southworks():                                                                                  # the lake, the old ore walls, boats and a glass lab building
    land("#c3cf9f"); water(28, 0, 25, D - 1); box(15.4, 0, 0, 1.2, D - 1, 1.0, mat("#c2c0b8", rough=.9), bevel=.05); dome(-6, -4); ore = mat("#a89f8f", rough=.95)
    for y in (17, 24): box(-14, y, 0, 44, 1.7, 7.5, ore, bevel=.12); [box(-34 + k * 5, y - 1.2, 0, 1.0, 1.0, 7.0, ore, bevel=.05) for k in range(9)]
    for y in (-16, 2, 18): box(20, y, .3, 8.5, 1.3, .5, mat("#b89a78", rough=.9), bevel=.04)
    mv(boat, 27, -13, 1.3); mv(boat, 33, 6, 1.6); boat(26, 22, 1.0); boat(24, -21, .8, False); glass_tower(-33, -24, W=9, D=10, floors=5, podium=0, glass="#7fc0c9"); fans(-14, 6, -22.5, -21, 14); lot(-14, -26, 5, 1, 3)
    for x, y in ((11, -24), (12, 12), (-36, 6), (-36, -4), (9, 24)): tree(x, y, 1.4)

def lakefront():                                                                                   # new dome, the old colonnades left standing in a park, the lake
    land(); water(31, 0, 19, D - 1); box(21.2, 0, 0, 1.2, D - 1, .9, mat("#c2c0b8", rough=.9), bevel=.05); dome(0, -12); road(-33, 0, 8, D - 1)
    colonnade(-14, 18, 24, h=6.4); colonnade(10, 18, 14, h=6.4)
    for x, y in ((-24, 25), (-16, 26), (-8, 25), (0, 26), (8, 25), (16, 25), (-24, 12), (-6, 10), (4, 11), (17, 12), (18, 2), (18, -22), (-22, -24)): tree(x, y, 1.5)
    fans(-20, 14, 13, 15, 12); mv(boat, 30, -10, 1.6); mv(boat, 35, 14, 1.2)
    for k, c in enumerate(("#c8354a", "#e6e8eb", "#2f3a46", "#2b5da0", "#e09a2b", "#b9c0c8")):
        mv(carY, -35 + (k % 2) * 4, -24 + k * 9.5, c)

def soldier():                                                                                     # the old colonnades hugging the bowl, a new roof held up over it
    land(); water(33, 0, 15, D - 1); box(25.2, 0, 0, 1.2, D - 1, .9, mat("#c2c0b8", rough=.9), bevel=.05); dome(-2, 0, 1.12)
    colonnade(-2, -20.6, 34, h=8, d=3.6); colonnade(-2, 20.6, 34, h=8, d=3.6); s = mat("#f4f5f6", rough=.45)
    for i in range(12): a = i / 12 * 6.283 + .26; cyl(-2 + 20.6 * math.cos(a), 17 * math.sin(a), 0, .55, 15, s, verts=16) if abs(math.sin(a)) < .9 else None
    fans(-22, 18, -26.5, -25, 16); mv(boat, 33, -13, 1.5); mv(boat, 34, 11, 1.1)
    for x, y in ((-36, -22), (-36, -10), (-36, 4), (-36, 18), (20, 26), (21, -25), (-26, 26)): tree(x, y, 1.5)

def reese():                                                                                       # apartment towers, and rail tracks running under the edge of the site
    land("#c3cf9f"); box(24, 0, .06, 16, D - 1, .1, mat("#b7b2a8", rough=.95), bevel=.02)
    rail = mat("steel", rough=.4, metal=.5); tie = mat("#7a5d48", rough=.9)
    for x in (19, 24, 29):
        for k in range(48): box(x, -29 + k * 1.22, .16, 2.6, .3, .1, tie, bevel=0)
        for e in (-.75, .75): box(x + e, 0, .26, .12, D - 1, .14, rail, bevel=0)
    mv(trainY, 24, 12)
    dome(-7, -8); [midrise(x, 14, W=13, floors=f, D=10, seed=i, balconies=False) for i, (x, f) in enumerate(((-33, 8), (-17, 10), (-1, 7)))]; water(37, 0, 7, D - 1); fans(-20, 6, -27, -25.6, 14)
    for x, y in ((-37, -22), (-36, -8), (12, 24), (12, 8), (-37, 4), (13, -24)): tree(x, y, 1.5)

def bridgeport():                                                                                  # the L, flats and bungalows, the ballpark's light towers
    land(); dome(5, -7)
    el_track([(-41, 23), (41, 23)], z=6.5); mv(ltrain, -10, 23, 7.2, cars=2, stripe="star"); el_station(18, 23, z=6.5, L=20)
    for i, (x, w) in enumerate(((-36, "#a65a42"), (-28.5, "#c9a27a"))): flats(x, -27, floors=3 - i % 2, wall=w, D=13, porch=True)
    bungalow(-34, -5, D=11); cottage(-26, -5, col="#8fa9b8", D=10); bungalow(-34, 8, D=9, brick="#b98a5a")
    for x, y in ((-15, -21), (25, -21), (26, 8), (-15, 8)):
        cyl(x, y, 0, .4, 17, "steel", verts=10); box(x, y, 16, 5, .5, 3.2, mat("#e6e8eb", rough=.4), bevel=.05)
        for k in range(4):
            for j in range(2): box(x - 1.7 + k * 1.13, y - .3, 16.4 + j * 1.4, .8, .1, .9, mat("#fff4d6", rough=.3, emit=1.0), bevel=.02)
    fans(-6, 18, -26.5, -25, 16); lot(34, -14, 2, 6, 3)
    for x, y in ((-20, -14), (-22, 3), (35, 6)): tree(x, y, 1.3)

def onecentral():                                                                                  # the smaller old bowl beside the new dome, glass towers over the tracks
    land(); water(35, 0, 11, D - 1); box(29.2, 0, 0, 1.2, D - 1, .9, mat("#c2c0b8", rough=.9), bevel=.05); dome(8, 12, .98)
    prism(ell(8, -18, 11, 8.5), .1, 3.6, mat("#dcd3bd", rough=.75), bevel=.08); prism(ell(8, -18, 8.6, 6.2), 3.4, .32, mat("#7fb069", rough=.9)); colonnade(-5.5, -18, 15, h=5, d=2.4, rot=math.pi / 2); colonnade(21.5, -18, 15, h=5, d=2.4, rot=math.pi / 2)
    glass_tower(-32, 10, W=11, D=11, floors=13); glass_tower(-31, -8, W=11, D=10, floors=9, glass="#7f9fbd"); glass_tower(-32, -25, W=11, D=9, floors=6, glass="#8fb7c9"); road(-19, 0, 7, D - 1)
    for k, c in enumerate(("#c8354a", "#e6e8eb", "#2f3a46", "#2b5da0", "#e09a2b", "#b9c0c8")):
        mv(carY, -20.8 + (k % 2) * 3.6, -25 + k * 9.6, c)
    mv(boat, 34, -8, 1.4); fans(-8, 0, -4, 0, 8)
    for x, y in ((-10, 25), (26, -6), (-11, 5), (25, 26), (26, -26)): tree(x, y, 1.4)

def redpin(x=22, y=-17):
    r = mat("star", rough=.35); cyl(x, y, .1, .3, 15, "steel", verts=12); sphere(x, y, 17, 4.6, r, sub=5); cyl(x, y, 8.2, .3, 6.0, r, verts=32, r2=3.4, bevel=0); sphere(x + 1.7, y - 3.7, 18.2, 1.3, mat("#ffffff", rough=.3), sub=3)
def pin():                                                                                         # anywhere: open land, and a red pin
    land(); dome(0, 2); mv(redpin)
    for x, y in ((-34, -20), (-30, -8), (-35, 12), (-24, 24), (30, 22), (35, 4), (4, 25), (-18, -24)): tree(x, y, 1.5)

def mark():                                                                                        # the little dome that stands on the map
    prism(ell(0, 0, 21, 17.5), -1.2, 1.2, mat(GRASS, rough=.95), bevel=.2); dome(0, 0)

SEATS = []
def bowl():                                                                                        # the roof off: three rings of empty seats around a plain field, and where each seat is in the picture
    st = mat("#d9dee4", rough=.6); conc = mat("#c3c9d0", rough=.8); R = []
    n = 22; z = 1.2
    for i in range(n):                                                                             # the rows step up and out; a flat aisle after rows 8 and 14
        gap = (.9 if i in (8, 14) else 0); a0 = (R[-1][1] if R else 15.0) + gap; b0 = (R[-1][3] if R else 10.2) + gap; z += .55 + (.9 if i in (8, 14) else 0) + i * .022; R.append((a0, a0 + .82, b0, b0 + .82, z))
    def ring(ax, ay, bx, by, z0, h, m, k=96):
        me = bpy.data.meshes.new("ring"); vs = []; fs = []; N = 3.0
        sq = lambda t, a, b: (a * math.copysign(abs(math.cos(t)) ** (2 / N), math.cos(t)), b * math.copysign(abs(math.sin(t)) ** (2 / N), math.sin(t)))
        for i in range(k):
            t = i / k * 2 * math.pi; (x0, y0), (x1, y1) = sq(t, ax, ay), sq(t, bx, by); vs += [(x0, y0, z0), (x1, y1, z0), (x0, y0, z0 + h), (x1, y1, z0 + h)]
        for i in range(k):
            a, b = i * 4, (i + 1) % k * 4; fs += [(a, a + 2, b + 2, b), (a + 1, b + 1, b + 3, a + 3), (a + 2, a + 3, b + 3, b + 2), (a, b, b + 1, a + 1)]
        me.from_pydata(vs, [], fs); me.update()
        from clay import _obj
        return _obj(me, "ring", m, 0)
    A1, B1, Z1 = R[-1][1], R[-1][3], R[-1][4]
    prism(ell(0, 0, A1 + 9, B1 + 9), -.4, .5, mat("#dfe3e7", rough=.8)); box(0, 0, .1, 2 * 14.6, 2 * 9.6, .5, mat("#7fb069", rough=.95), bevel=.1); W_ = mat("#f4f7f2", rough=.8)
    for k in range(11): box(-11 + k * 2.2, 0, .6, .09, 14, .02, W_, bevel=0)
    for e in (-1, 1): box(0, e * 7, .6, 26.4, .12, .02, W_, bevel=0); box(e * 13.2, 0, .6, .12, 14, .02, W_, bevel=0); box(e * 12.1, 0, .6, 2.1, 13.8, .015, mat("#6a9c57", rough=.95), bevel=0); cyl(e * 13.6, 0, .6, .1, 1.6, mat("#f2c53d"), verts=8, bevel=0); box(e * 13.6, 0, 2.2, .1, 2.6, .1, mat("#f2c53d"), bevel=0); [box(e * 13.6, f * 1.3, 2.2, .1, .1, 2.6, mat("#f2c53d"), bevel=0) for f in (-1, 1)]
    for i, (a0, a1, b0, b1, z) in enumerate(R):
        ring(a0, b0, a1, b1, 0, z, st if i % 2 else mat("#cfd5dc", rough=.6))
        if i in (8, 14): ring(a0 - .9, b0 - .9, a0, b0, 0, z - .8, conc)
    ring(A1, B1, A1 + 1.0, B1 + 1.0, 0, Z1 + 1.3, mat("navy", rough=.45)); ring(A1 + 1.0, B1 + 1.0, A1 + 1.6, B1 + 1.6, 0, Z1 * .8, mat("#eef1f4", rough=.5))
    for i in range(52):
        t = i / 52 * 2 * math.pi; x = (A1 + 1.7) * math.copysign(abs(math.cos(t)) ** (2 / 3), math.cos(t)); y = (B1 + 1.7) * math.copysign(abs(math.sin(t)) ** (2 / 3), math.sin(t)); box(x, y, 0, .5, .5, Z1 * .8, mat("#c9d1da", rough=.5), bevel=0)
    for i, (a0, a1, b0, b1, z) in enumerate(R):
        a, b = (a0 + a1) / 2, (b0 + b1) / 2; m = int(2 * math.pi * math.sqrt((a * a + b * b) / 2) / .92)
        for k in range(m):
            t = (k + (i % 2) * .5) / m * 2 * math.pi
            if min(abs(((t / (2 * math.pi) * 24) % 1) - .5), 1) > .46: continue                      # the aisles
            SEATS.append((a * math.copysign(abs(math.cos(t)) ** (2 / 3), math.cos(t)), b * math.copysign(abs(math.sin(t)) ** (2 / 3), math.sin(t)), z + .3, t, i))

def seats_json(path, w, h):
    """Where every seat lands in the picture, as [x, y, angle] in thousandths of the picture; seats the front wall hides are left out."""
    import json
    from mathutils import Vector
    from bpy_extras.object_utils import world_to_camera_view
    sc = bpy.context.scene; cam = sc.camera; sc.render.resolution_x, sc.render.resolution_y, sc.render.resolution_percentage = w, h, 100; bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get(); back = cam.matrix_world.to_quaternion() @ Vector((0, 0, 1)); out = []
    for x, y, z, t, i in SEATS:
        p = Vector((x, y, z)); hit = sc.ray_cast(dg, p + back * .4, back)
        if hit[0]: continue
        c = world_to_camera_view(sc, cam, p); out.append([round(c.x * 1000, 1), round((1 - c.y) * 1000, 1), round(t / (2 * math.pi) * 1000), i])
    json.dump({"w": w, "h": h, "seats": out}, open(path, "w"), separators=(",", ":")); print("seats", len(out), "of", len(SEATS))

SITES = dict(mark=mark, bowl=bowl, hammond=hammond, arlington=arlington, southworks=southworks, lakefront=lakefront, soldier=soldier, reese=reese, bridgeport=bridgeport, onecentral=onecentral, pin=pin)
def glb(path):
    """The same dome as a real 3D model in meters (290 by 232, 62 high), for the map: bears/data/dome.glb."""
    reset(); dome(); bpy.context.view_layer.update(); objs = [o for o in bpy.context.scene.objects if o.type == "MESH"]
    for o in objs:
        for m in o.modifiers:
            if m.type == "BEVEL": m.segments = 1
        o.select_set(True)
    bpy.context.view_layer.objects.active = objs[0]; bpy.ops.object.convert(target="MESH"); bpy.ops.object.join(); o = bpy.context.object
    bpy.ops.object.transform_apply(location=True, rotation=True, scale=True); o.scale = (8.79, 8.79, 4.4); bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    bpy.ops.export_scene.gltf(filepath=path, export_format="GLB", use_selection=True, export_yup=False, export_apply=True, export_lights=False, export_cameras=False)
    print("glb", [round(v) for v in o.dimensions], os.path.getsize(path) // 1024, "KB")
if __name__ == "__main__" and sys.argv[1] == "glb": glb(os.path.abspath(sys.argv[2])); sys.exit()
if __name__ == "__main__":
    n, d = sys.argv[1:3]; s = int(sys.argv[3]) if len(sys.argv) > 3 else 40; os.makedirs(d, exist_ok=True)
    for k in (SITES if n == "all" else n.split(",")):
        try:
            reset(); random.seed(1); SITES[k](); w, h = (1000, 760) if s > 10 else (500, 380); el = 31
            if k == "bowl": w, h, el = (1200, 800, 52) if s > 10 else (600, 400, 52)
            rig(60, target=(0, 0, 3), elev=el, azim=-90 if k == "bowl" else -58, sun=(48, -25), sun_e=3.3, world="#eef3f8", world_e=.62); fit(bpy.context.scene.camera, w / h, margin=1.05); k == "bowl" or shadow_catcher(z=-1.2 if k == "mark" else -1.95); k == "bowl" and seats_json(f"{d}/bowl.json", w, h); render(os.path.abspath(f"{d}/{k}.png"), w, h, samples=s); print("ok", k, flush=True)
        except Exception: import traceback; print("FAIL", k); traceback.print_exc()
