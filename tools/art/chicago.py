"""The home page city: a clay Chicago that fills the whole screen, seen from over the lake, always moving (8-second loop).
    python3.11 tools/art/chicago.py <season-hour, see dress()> <outdir> <frames> <w> <h> <samples> [only,these,frames]
The ground plan comes first: water, parks and the street grid. What is left between the streets are the blocks, and every
building is fitted inside a block (place() and fill()), so nothing can stand on a street, a park path or another building.
Places are given as (e, n): east and north of State and Madison, 1 unit = about 22 m, squeezed 40% north of the river and
south of Van Buren. The model looks west: x = north, y = west, so every front (-y) faces the lake and the camera."""
import sys, os, math, random, json, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import city as K
from city import *
import clay
from shapely import affinity
from shapely.prepared import prep
import numpy as np
# downtown blocks are drawn a little wider than life so the landmarks fit between their real streets
E0, E1 = [-160, -62, -53, -44.6, -40, -31.6, -23.6, -12, -1, 6.4, 12.6, 24.6, 35, 46.5, 160], [-166, -68, -58, -48, -43, -34.5, -26, -15, -4, 6, 14.5, 26.5, 36.6, 47.5, 161]
N0, N1 = [-160, -26, -14, 1.4, 10.6, 19.5, 28.4, 40.5, 51.5, 62.5, 75, 200], [-160, -26, -14, -2, 9, 19.5, 31, 43.5, 54.5, 66, 79, 204]
def M(p): return (float(np.interp(p[1], N0, N1)), -float(np.interp(p[0], E0, E1)))
def ln(*pts): return LineString([M(p) for p in pts])
def pg(*pts): return Polygon([M(p) for p in pts])
def rc(e0, n0, e1, n1): (a, b), (c, d) = M((e1, n0)), M((e0, n1)); return sbox(a, b, c, d)

# ---------- camera first: it decides how much ground is needed ----------
AZ, EL, WIDE, ASPECT, CU, CT = math.radians(-60), math.radians(39), 196.0, 1.9, 0.0, -4.5
RX, RY, DX, DY = -math.sin(AZ), math.cos(AZ), -math.cos(AZ), -math.sin(AZ)
def scr(x, y, z=0): return ((x * RX + y * RY - CU) / WIDE, ((x * DX + y * DY - CT) * math.sin(EL) + z * math.cos(EL)) / (WIDE / ASPECT))      # -.5..+.5 each way
def seen(x, y, pad=.02): u, v = scr(x, y); return abs(u) < .5 + pad and -.5 - pad < v < .5 + pad
VIEW = Polygon([(u * RX + v * DX, u * RY + v * DY) for u, v in ((CU + a * (WIDE / 2 + 7), CT + b * (WIDE / ASPECT / 2 / math.sin(EL) + 9)) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1)))])

# ---------- water, parks, streets ----------
COAST = [(50, -140), (50, -80), (55, -74), (55, -66), (47, -58), (47, -53), (62, -58), (68, -62), (68, -55), (52, -47), (46.5, -42), (46.5, 18), (54, 20.5), (57, 25.3), (57, 31.2), (55, 37), (55, 46), (49, 48.5), (48, 53), (48, 66), (40, 71), (34, 76), (30, 84), (28, 100), (27, 140)]
RIVER = ln((70, 28.4), (30, 28.4), (-30, 28.4), (-40, 28.4)); SOUTH = ln((-40, 29.5), (-40, -34), (-42, -56), (-47, -78), (-50, -95), (-54, -140)); NORTH = ln((-39.5, 27.5), (-43, 36), (-50, 47), (-58, 58), (-64, 72), (-72, 95), (-80, 140))
WET = unary_union([RIVER.buffer(2.9, cap_style=2), SOUTH.buffer(2.7), NORTH.buffer(2.3)]); LAND = pg(*COAST, (-190, 140), (-190, -140)); DRY = LAND.difference(WET).intersection(VIEW)
LOOPL = M((6.4, -26)) + M((-23.6, 19.5))                                                          # the elevated Loop: Van Buren, Wabash, Lake, Wells
LSD = ln((43.5, -140), (43.5, -80), (42.6, -66), (42.4, 20), (45, 28), (45, 46), (44.4, 64), (34, 72.5), (27, 82), (24.5, 100), (23, 140)); MICH = ln((12.6, -140), (12.6, 26), (13.6, 33), (13.6, 70), (17, 77), (18, 140)); KENN = ln((-62, -140), (-62, 14), (-64, 30), (-73, 45), (-88, 62), (-120, 90))
NS = [(-23.6, -140, 140), (-12, -140, 25), (-12, 40.5, 140), (-1, -140, 140), (6.4, -140, 23), (-44.6, -140, 24), (-53, -140, 30), (-34, 62.5, 140), (6.2, 40.5, 140), (24.6, 32, 68), (35, 40.5, 60), (27, 10.6, 24)]            # east, from north, to north
EW = [(-127, -62, 18.6), (-102, -62, 18.6), (-77, -62, 18.6), (-64.5, -62, 18.6), (-52, -62, 43), (-39, -62, 43), (-26, -62, 12.6), (-14, -62, 43), (1.4, -62, 12.6), (10.6, -53, 43), (19.5, -62, 13), (40.5, -46, 45), (51.5, -54, 45), (62.5, -61, 44), (75, -66, 18), (87.5, -70, 18), (100, -74, 18), (112, -78, 18)]  # north, from east, to east
WESTN, WESTE = (-127, -102, -77, -52, -26, 1.4, 19.5, 40.5, 62.5, 87.5, 112), (-76, -89, -102, -115, -128)
SUPER = [rc(-45, 52.8, -24.9, 68.5)]                                                         # the ballpark's own block
def lines():
    """(line, half width) for every street."""
    o = [(LSD, 1.75), (MICH, 1.4), (KENN, 2.2)]
    o += [(ln((e, a), (e, b)), 1.6 if e in (-23.6, 6.4) else 1.0 if e == -1 else .85) for e, a, b in NS]; o += [(ln((a, n), (b, n)), 1.6 if n in (19.5, -26) else .85) for n, a, b in EW]
    west = LineString(list(KENN.coords) + [(140, 230), (-140, 230)]); W = Polygon(west.coords)
    o += [(g, 1.6 if n == 19.5 else .9) for n in WESTN for g in [ln((-62, n), (-190, n)).intersection(W)]] + [(g, .85) for e in WESTE for g in [ln((e, -140), (e, 140)).intersection(W)]]
    return o
STREETS = lines(); ROAD = unary_union([l.buffer(w, cap_style=2) for l, w in STREETS]).difference(unary_union(SUPER)).union(KENN.buffer(2.2))
PARK = unary_union([rc(14.5, -51.4, 40.4, 9.9), pg((14, -60), (40, -60), (40, -52), (14, -52)), pg((44, -56), (44, -48), (52, -48), (67, -56), (67, -61), (60, -59)), rc(19, -140, 54, -61), pg((14.6, 71.5), (32, 71.5), (32, 76), (26, 84), (24, 140), (14.6, 140))]).difference(rc(44, -51, 60, 40)).intersection(DRY)
BEACH = [pg((46.4, 52), (50.6, 52), (50.6, 66.5), (46.4, 66.5)), pg((38, 71), (34.5, 79.5), (31, 88), (28.4, 87), (31.5, 78), (36, 72))]
SIDE = .55                                                                                    # sidewalk between a street and the building line
BLOCKS = DRY.buffer(-1.0).difference(ROAD.buffer(SIDE)).difference(PARK.buffer(.4)).difference(LSD.buffer(3.4)).difference(rc(41.2, -140, 80, 140)).difference(rc(-39, 24.6, 41, 26.6))
FREE = [BLOCKS]; PFREE = [PARK.buffer(-.4).difference(ROAD.buffer(.7))]; SPOT = {}

# ---------- landmarks new to this version ----------
def allsides(on):
    """Models that get turned need windows on all four walls."""
    def bx(s, x, y, z, w, d, h, cw, ch, **k):
        nv = max(1, round(h / ch)); a, b = max(1, round(w / cw)), max(1, round(d / cw))
        s.grid((x - w / 2, y - d / 2, z), (w, 0, 0), (0, 0, h), a, nv, **k); s.grid((x + w / 2, y - d / 2, z), (0, d, 0), (0, 0, h), b, nv, **k)
        s.grid((x + w / 2, y + d / 2, z), (-w, 0, 0), (0, 0, h), a, nv, **k); s.grid((x - w / 2, y + d / 2, z), (0, -d, 0), (0, 0, h), b, nv, **k)
    Win.box = bx if on else TWO
TWO = Win.box
def curved(pts, h, col, cw=1.0, ch=1.1, rough=.12, fu=.86, fv=.7, face=lambda nx, ny: ny < .3 or nx > .1):
    """A glass building of any outline (counter-clockwise), windows on the walls we can see."""
    prism(pts, 0, h, mat(col, rough=rough, spec=.7), bevel=.02); W = Win()
    for (x0, y0), (x1, y1) in zip(pts, pts[1:] + pts[:1]):
        L = math.hypot(x1 - x0, y1 - y0)
        if L > .15 and face((y1 - y0) / L, -(x1 - x0) / L): W.grid((x0, y0, 1.0), (x1 - x0, y1 - y0, 0), (0, 0, h - 1.4), max(1, round(L / cw)), max(1, round((h - 1.4) / ch)), fu=fu, fv=fv)
    W.done()
def wacker333():
    """The green glass bow at the river's bend."""
    r = 9.5; arc = [(-6.2 + 0, 0)]; pts = [(r * math.cos(a) - 5.6, r * math.sin(a) - 4.6) for a in [math.radians(4 + k * 9) for k in range(10)]]; curved(pts + [(-5.0, -4.2), (3.6, -4.2)], 17, "#5f9a86"); prism([(x * .96, y * .96) for x, y in pts + [(-5.0, -4.2), (3.6, -4.2)]], 17, .5, mat("#3f6f62", rough=.5), bevel=0)
def library():
    """The main public library: red brick, tall arches, and the big green owls and leaves at the roof corners (simplified)."""
    b, g, st = mat("#a34a3a", rough=.85), mat("#5f9484", rough=.55), mat("#cbb9a0", rough=.8); box(0, 0, 0, 10, 8, 1.8, st, bevel=.04); box(0, 0, 1.8, 10, 8, 7.4, b, bevel=.04); box(0, 0, 9.2, 10.5, 8.5, .5, g, bevel=.04); box(0, 0, 9.7, 8.4, 6.4, 1.7, mat("#7fa7a0", rough=.3), bevel=.04); W = Win()
    gl = mat("#4b6f8c", rough=.15, spec=.6)
    for k in range(5): x = -3.7 + k * 1.85; box(x, -4.02, 2.4, 1.05, .1, 5.0, gl, bevel=0); o = cyl(0, 0, 0, .525, .1, gl, verts=20, bevel=0); o.location = (x, -4.02, 7.4); o.rotation_euler = (math.pi / 2, 0, 0)
    for k in range(4): y = -2.8 + k * 1.85; box(5.02, y, 2.4, .1, 1.05, 5.0, gl, bevel=0); o = cyl(0, 0, 0, .525, .1, gl, verts=20, bevel=0); o.location = (5.02, y, 7.4); o.rotation_euler = (0, math.pi / 2, 0)
    for x, y in ((-4.6, -3.6), (4.6, -3.6), (4.6, 3.6), (-4.6, 3.6), (0, -3.8)): box(x, y, 9.7, 1.2, 1.2, .8, g, bevel=.05); sphere(x, y, 11.2, .8, g, sub=2, sz=1.15); [cyl(x + s * .4, y, 11.7, .22, .8, g, verts=6, bevel=0, r2=.02) for s in (-1, 1)]
    W.done()
def union_station():
    s = mat("#ded5c2", rough=.8); box(0, 0, 0, 12, 7, 4.6, s, bevel=.05); box(0, 0, 4.6, 12.4, 7.4, .45, s, bevel=.04); box(0, .4, 5.0, 8, 4.6, 1.5, s, bevel=.04); W = Win(); W.box(0, 0, 3.0, 12, 7, 1.3, 1.1, 1.3, fu=.45); W.done()
    o = cyl(0, 0, 0, 1.9, 7.0, mat("#a9c9da", rough=.15), verts=32, bevel=0); o.location = (0, .4, 6.4); o.rotation_euler = (0, math.pi / 2, 0)
    for k in range(9): cyl(-4.4 + k * 1.1, -4.0, 0, .28, 3.2, s, verts=12, bevel=0)
    box(0, -4.0, 3.2, 10.2, 1.0, .6, s, bevel=.03)
def prudential2(H=30):
    """The stepped chevron tower with the spire."""
    g = mat("#8b8f96", rough=.45); W = Win(); w = 5.6; box(0, 0, 0, w, w, H * .72, g, bevel=.04); W.box(0, 0, 1, w, w, H * .72 - 1.4, .6, 1.1, fu=.55)
    for k in range(4): q = w * (1 - .16 * (k + 1)); box(0, 0, H * .72 + k * 1.6, q, q, 1.7, g, bevel=.03); W.box(0, 0, H * .72 + k * 1.6 + .1, q, q, 1.4, .6, 1.3, fu=.55)
    cyl(0, 0, H * .72 + 6.4, 1.35, 4.2, mat("#a9b4bd", rough=.3), verts=4, bevel=0, r2=.1); cyl(0, 0, H * .72 + 10, .12, 5, mat("#e9ecef", rough=.4), verts=8, bevel=0, r2=.04); W.done()
def wacker311(H=24):
    """The tower with the glass drum on top, lit at night."""
    p = mat("#b7a08f", rough=.7); lit = mat("#e9f3f8", rough=.2, emit=.35); W = Win(); w = 5.4; box(0, 0, 0, w, w, H * .7, p, bevel=.04); W.box(0, 0, 1, w, w, H * .7 - 1.3, .75, 1.1, fu=.5); cyl(0, 0, H * .7, 2.55, H * .3, p, verts=8, bevel=.03); cyl(0, 0, H, 1.55, 4.2, lit, verts=28, bevel=.03); cyl(0, 0, H + 4.2, 1.7, .3, p, verts=28, bevel=0)
    for k in range(4): a = math.pi / 4 + k * math.pi / 2; cyl(2.0 * math.cos(a), 2.0 * math.sin(a), H, .55, 2.4, lit, verts=16, bevel=.02)
    for k in range(8): a = (k + .5) * math.pi / 4; [box(2.37 * math.cos(a), 2.37 * math.sin(a), H * .7 + .6 + q * 1.15, .1, .9, .65, "glassdk", bevel=0, rot=a) for q in range(7)]
    W.done()
def chase(H=27):
    """The sweeping tower that flares at its base."""
    st = mat("#d9d3c6", rough=.6); N = 12; f = lambda v: 2.3 + 2.6 * (1 - v) ** 2.6; gl = Win()
    for k in range(N): a, b = f(k / N), f((k + 1) / N); frustum(0, 0, H * k / N, 8.4, a * 2, 8.4, b * 2, H / N, st, bevel=0)
    for j in range(24):
        v = (j + .3) / 24; d = f(v); d2 = f(min(1, v + .022)); gl.grid((-3.9, -d, H * v), (7.8, 0, 0), (0, d - d2, H * .024), 12, 1, fu=.7, fv=.9, off=.07); gl.grid((4.2, -d + .2, H * v), (0, 2 * d - .4, 0), (0, 0, H * .022), max(3, int(d * 1.6)), 1, fu=.6, fv=.9, off=.06)
    gl.done(); box(0, 0, H, 7.6, 3.8, .7, "steel", bevel=.03)
def bigred(H=23):
    r = mat("#a3271f", rough=.5); box(0, 0, 0, 6.4, 4.4, H, r, bevel=.03); W = Win(); W.box(0, 0, 1, 6.4, 4.4, H - 1.6, .72, 1.02, fu=.66, fv=.62); W.done(); box(0, 0, H, 5.6, 3.6, .7, r, bevel=.03)
def lakepoint(H=27):
    """The black three-leaf tower by Navy Pier."""
    pts = []
    for k in range(72): a = 2 * math.pi * k / 72; r = 2.5 + 1.75 * max(0, math.cos(1.5 * (((a + math.pi / 3) % (2 * math.pi / 3)) - math.pi / 3))) ** 1.6; pts.append((r * math.cos(a + .5), r * math.sin(a + .5)))
    prism([(x * 1.35, y * 1.35) for x, y in pts], 0, 1.8, mat("#8b8579", rough=.8), bevel=.03); curved(pts, H, "#3a3632", cw=.55, ch=.85, rough=.2, fu=.8, fv=.62); cyl(0, 0, H, 1.7, 1.2, mat("#3a3632", rough=.4), verts=24, bevel=.02)
def soldier():
    """Soldier Field, long side north-south (x): the 1924 limestone walls and double colonnades, with the 2003 steel-and-glass
    seating bowl rising out of them, higher on the west. No team marks."""
    st, st2, dk = mat("#eae2d0", rough=.8), mat("#d9cfb9", rough=.85), mat("#8b8374", rough=.9); steel, sil = mat("#aeb7c0", rough=.35, metal=.3), mat("#dfe4e8", rough=.35, metal=.2); L, D = 25.0, 17.4
    box(0, 0, 0, L + 1.6, D + 2.2, .35, st2, bevel=.04); box(0, 0, .3, L, D, .5, st, bevel=.04)
    W = Win()
    for s in (-1, 1):
        y = s * (D / 2 - 1.3); box(0, y, .8, 18.4, 2.3, 2.3, st, bevel=.04); box(0, y, 3.1, 18.8, 2.7, .28, st, bevel=.03)
        for k in range(15): box(-8.4 + k * 1.2, y + s * 1.16, .9, .66, .06, 1.55, dk, bevel=0); o = cyl(0, 0, 0, .33, .06, dk, verts=16, bevel=0); o.location = (-8.4 + k * 1.2, y + s * 1.16, 2.45); o.rotation_euler = (math.pi / 2, 0, 0)
        for k in range(16): [cyl(-9.0 + k * 1.2, y + q, 3.38, .25, 2.7, st, verts=12, bevel=0, r2=.21) for q in (-.85, .85)]
        for k in range(16): [box(-9.0 + k * 1.2, y + q, 6.06, .62, .62, .16, st, bevel=0) for q in (-.85, .85)]
        box(0, y, 6.2, 18.9, 2.5, .62, st, bevel=.03); box(0, y, 6.8, 19.3, 2.9, .22, st, bevel=.03)
        for e in (-1, 1):                                                                    # the little temples at each end
            x = e * 10.7; box(x, y, .8, 2.7, 3.1, 5.9, st, bevel=.05); box(x, y, 6.7, 3.0, 3.4, .32, st, bevel=.03); box(x, y, 7.0, 2.3, 2.7, .55, st, bevel=.03); box(x, y + s * 1.58, 3.3, .9, .05, 2.5, dk, bevel=0); box(x + e * 1.38, y, 3.3, .05, .9, 2.5, dk, bevel=0); [cyl(x + q, y + s * 1.75, 3.2, .17, 2.9, st, verts=10, bevel=0) for q in (-.8, .8)]
    for e in (-1, 1):                                                                        # north and south walls
        box(e * (L / 2 - .7), 0, .8, 1.2, D - 5.6, 2.6, st, bevel=.04); [box(e * (L / 2 - .08), -4.6 + k * 1.32, .9, .06, .7, 1.7, dk, bevel=0) for k in range(8)]
    fld = mat("#67a857", rough=.95); box(0, 0, .8, 14.2, 6.6, .12, fld, bevel=0)
    for k in range(5): box(-4.6 + k * 2.3, 0, .9, 1.15, 5.4, .03, mat("#78b866", rough=.95), bevel=0)
    for k in range(11): box(-5.75 + k * 1.15, 0, .93, .07, 5.4, .02, "white", bevel=0)
    for e in (-1, 1): box(e * 6.3, 0, .92, 1.0, 5.4, .03, mat("#2f4d78", rough=.9), bevel=0); box(0, e * 2.75, .93, 13.7, .09, .02, "white", bevel=0); y_ = mat("#f0c832", rough=.5); box(e * 7.0, 0, .9, .1, .1, .9, y_, bevel=0); box(e * 7.0, 0, 1.75, .09, 1.2, .09, y_, bevel=0); [box(e * 7.0, q, 1.8, .08, .08, 1.3, y_, bevel=0) for q in (-.6, .6)]
    # the bowl: rows of seats on a rounded rectangle, tall along the sides, open at the ends
    N, ROWS = 96, 15
    def at(a, t, out=0):
        c, sn = math.cos(a), math.sin(a); p = 2.6; q = (abs(c) ** p + abs(sn) ** p) ** (-1 / p); rx, ry = 7.6 + 2.9 * t + out, 3.6 + 3.4 * t + out; side = abs(sn * q) ** 3.0; H = 1.7 + side * (8.4 if sn > 0 else 6.2); return V((rx * c * q, ry * sn * q, 1.0 + H * t ** 1.25))
    seats = [mat("#3d5f8f", rough=.8), mat("#5a7ba8", rough=.8), mat("#c3cbd3", rough=.7)]; layers = [([], []) for _ in range(3)]
    for k in range(N):
        a0, a1 = 2 * math.pi * k / N, 2 * math.pi * (k + 1) / N
        for q in range(ROWS):
            v, f = layers[2 if q in (5, 10) or k % 8 == 0 else (0 if q < 10 else 1)]; t0, t1 = q / ROWS, (q + 1) / ROWS; A, B, C, E = at(a0, t0), at(a1, t0), at(a1, t1), at(a0, t1); up = V((0, 0, 1)); hh = max(0, C.z - B.z)
            i = len(v); v += [A, B, B + up * hh, A + up * hh, C, E]; f += [(i + 1, i, i + 3, i + 2), (i + 2, i + 3, i + 5, i + 4)]
    for (v, f), m in zip(layers, seats): me = bpy.data.meshes.new("seats"); me.from_pydata(v, [], f); me.update(); o = bpy.data.objects.new("seats", me); bpy.context.scene.collection.objects.link(o); o.data.materials.append(m)
    v, f = [], []
    for k in range(N): v += [at(2 * math.pi * k / N, 1), at(2 * math.pi * k / N, 1, .28) + V((0, 0, .12)), (lambda p: V((p.x, p.y, max(.8, p.z * .34))))(at(2 * math.pi * k / N, .8, .25))]
    for k in range(N): i, j = k * 3, (k + 1) % N * 3; f += [(i, i + 1, j + 1, j), (i + 1, i + 2, j + 2, j + 1)]
    me = bpy.data.meshes.new("shell"); me.from_pydata(v, [], f); me.update(); o = bpy.data.objects.new("shell", me); bpy.context.scene.collection.objects.link(o); o.data.materials.append(steel); [setattr(p, "use_smooth", True) for p in me.polygons]
    for k in range(N):                                                                       # glass bands on the outside of the shell
        p0, p1, l0, l1 = v[k * 3 + 1], v[(k + 1) % N * 3 + 1], v[k * 3 + 2], v[(k + 1) % N * 3 + 2]
        if p0.z < 5: continue
        for t in (.12, .3, .48, .66): a, b, c, d = p0.lerp(l0, t), p1.lerp(l1, t), p1.lerp(l1, t + .11), p0.lerp(l0, t + .11); n = (b - a).cross(c - a).normalized(); n = n if n.dot(V((a.x, a.y, 0))) > 0 else -n; i = len(W.v); W.v += [q + n * .05 for q in (d.lerp(c, .06), c.lerp(d, .06), b.lerp(a, .06), a.lerp(b, .06))]; W.f.append((i, i + 1, i + 2, i + 3))
    W.done()
    for k in range(18): a = math.pi * (.16 + .68 * k / 17); p = at(a, 1, .1); box(p.x, p.y - .5, p.z + .55, .92, 1.5, .1, sil, bevel=0); box(p.x, p.y, p.z, .09, .09, .6, sil, bevel=0)      # west canopy
    for s in (-1, 1):
        for q in (.3, .42, .58, .7): p = at(s * math.pi * q, 1, .1); box(p.x, p.y, p.z, .1, .1, 1.9, "steel", bevel=0); box(p.x, p.y, p.z + 1.8, 1.5, .16, .6, mat("#fff4d6", rough=.3, emit=.8), bevel=0)
    for e in (-1, 1): box(e * 11.0, 0, 2.6, .35, 5.6, 3.0, "steel", bevel=.03); box(e * 11.0 - e * .2, 0, 2.8, .06, 5.2, 2.6, mat("#5b87b8", rough=.3, emit=.5), bevel=0); [box(e * 11.0, q, .8, .22, .22, 2, "steel", bevel=0) for q in (-2.2, 2.2)]
    r_ = random.Random(3)
    for k in range(20): person(-11 + 22 * r_.random(), -D / 2 - .5 - .5 * r_.random(), h=.8, z=.35)
def cultural():
    s = mat("#d9d0bc", rough=.8); box(0, 0, 0, 13, 5.4, 5.4, s, bevel=.05); box(0, 0, 5.4, 13.5, 5.9, .5, s, bevel=.04); W = Win(); W.box(0, 0, .8, 13, 5.4, 4.0, 1.25, 4.0, fu=.42, fv=.84); W.done(); sphere(-3.4, 0, 5.8, 1.5, mat("#8fb3c4", rough=.2, spec=.6), sub=3, sz=.55); sphere(3.4, 0, 5.8, 1.3, mat("#8fb3c4", rough=.2, spec=.6), sub=3, sz=.55)
def drake():
    s = mat("#ddd3bd", rough=.8); W = Win()
    for x in (-3.3, 3.3): box(x, 0, 0, 3.4, 6.6, 9.4, s, bevel=.05); W.box(x, 0, .8, 3.4, 6.6, 8.2, .75, 1.1, fu=.42)
    box(0, 1.4, 0, 4, 3.8, 9.4, s, bevel=.05); W.box(0, 1.4, .8, 4, 3.8, 8.2, .75, 1.1, fu=.42); box(0, .2, 0, 10, 6.8, 1.6, s, bevel=.04); box(0, 1.4, 9.4, 10.2, 4.2, .5, s, bevel=.03); W.done()
def pavilion():
    """The bandshell in Millennium Park: curling steel around a wooden stage, a trellis over the lawn."""
    st, wd = mat("#dfe4e9", rough=.3, metal=.35), mat("#b9824f", rough=.7); box(0, 1.6, 0, 7.6, 2.6, 2.6, wd, bevel=.05); box(0, .2, 0, 7.0, .9, .5, wd, bevel=.02)
    for k in range(9):
        a = math.radians(6 + k * 168 / 8); w_ = .34 + .1 * (k % 3); me = bpy.data.meshes.new("rib"); vs = []; n = 9
        for q in range(n):
            t = q / (n - 1); R = 3.1 + 2.3 * t + (.5 if k % 2 else -.1) * math.sin(math.pi * t); y = 1.4 - 2.6 * math.sin(t * 1.9)
            for sg in (-1, 1): g_ = a + sg * w_ * (.75 + .25 * t); vs.append((R * math.cos(g_) * 1.12, y, .5 + max(0, R * math.sin(g_)) * .92))
        me.from_pydata(vs, [], [(2 * q, 2 * q + 1, 2 * q + 3, 2 * q + 2) for q in range(n - 1)]); me.update(); o = bpy.data.objects.new("rib", me); bpy.context.scene.collection.objects.link(o); o.data.materials.append(st); md = o.modifiers.new("s", "SOLIDIFY"); md.thickness = .14; [setattr(p, "use_smooth", True) for p in me.polygons]
    cyl(0, -8.0, 0, 5.6, .1, mat("#9cc486", rough=.95), verts=40, bevel=0)
    for k in range(-2, 3):                                                                   # trellis arches
        for sgn in (-1, 1):
            p = [V((k * 2.2 + sgn * 5.0 * u, -8.0 - 5.6 * math.sin(math.pi * u) * .2 + (u - .5) * 9, .2 + 4.0 * math.sin(math.pi * u))) for u in [q / 10 for q in range(11)]]
            for a, b in zip(p, p[1:]): d = b - a; o = cyl(0, 0, 0, .07, d.length, st, verts=6, bevel=0); o.location = (a + b) / 2; o.rotation_euler = d.to_track_quat("Z", "Y").to_euler()
def icerink(snow=True):
    """The skating ribbon that winds through the trees."""
    L = LineString([(5.2 * math.cos(a) + 1.1 * math.cos(3 * a), 3.9 * math.sin(a) + .8 * math.sin(2 * a)) for a in [k / 48 * 2 * math.pi for k in range(49)]]); poly(L.buffer(1.0), 0, .16, mat("#eef4f8", rough=.35)); poly(L.buffer(.72), .05, .16, mat("#cfe6f3", rough=.12, spec=.6))
    for k in range(26): p = L.interpolate(k / 26, True); person(p.x + .4 * math.sin(k * 5), p.y + .4 * math.cos(k * 3), h=.8, z=.2)
def conservatory():
    g, w = mat("#b5d6e2", rough=.12, spec=.7), mat("#f1f3f0", rough=.6)
    for x, r, L in ((0, 2.7, 4.2), (-4.6, 1.8, 5.2), (4.6, 1.8, 5.2)):
        box(x, 0, 0, r * 2, L, 1.0, w, bevel=.03); o = cyl(0, 0, 0, r, L, g, verts=36, bevel=0); o.location = (x, 0, 1.0); o.rotation_euler = (math.pi / 2, 0, 0); [setattr(q, "rotation_euler", (math.pi / 2, 0, 0)) or setattr(q, "location", (x, -L / 2 + .3 + k * (L - .6) / 4, 1.0)) for k in range(5) for q in [cyl(0, 0, 0, r * 1.025, .12, w, verts=36, bevel=0)]]
def boathouse():
    """North Avenue Beach's ship-shaped beach house, blue and white with red trim."""
    w, b = mat("#f4f6f8", rough=.5), mat("#3f8fc9", rough=.5); hull = lambda s, l: [(-l, -1.5 * s), (l * .62, -1.5 * s), (l, 0), (l * .62, 1.5 * s), (-l, 1.5 * s)]
    prism(hull(1, 6.2), 0, 1.4, b, bevel=.05); prism(hull(1.03, 6.35), 1.4, .25, w, bevel=.02); prism(hull(.78, 4.8), 1.65, 1.2, w, bevel=.04); prism(hull(.8, 4.9), 2.85, .2, b, bevel=.02); box(.8, 0, 3.0, 2.0, 1.3, 1.0, w, bevel=.04)
    for x in (-2.4, -.9): cyl(x, 0, 3.0, .42, 1.6, "star", verts=16, bevel=.02); cyl(x, 0, 4.1, .43, .3, w, verts=16, bevel=0)
def honeycomb():
    m = mat("#b98a5e", rough=.6)
    for k in range(9): a = math.pi * k / 8; [setattr(o, "rotation_euler", (0, math.pi / 2 - a, 0)) for o in [box(2.1 * math.cos(a), 0, .4 + 1.9 * math.sin(a), .16, 3.2, .16, m, bevel=0)]]
def firehouse():
    r = mat("#a34033", rough=.8); box(0, 0, 0, 5.6, 7, 5.2, r, bevel=.04); box(0, 0, 5.2, 5.9, 7.3, .4, mat("#e6dfd0", rough=.8), bevel=.03)
    for x in (-1.3, 1.3): box(x, -3.55, .1, 2.0, .1, 2.4, "star", bevel=.02)

# ---------- fitting ----------
def footprint(e, zmax=2.6):
    bpy.context.view_layer.update(); X, Y = [], []
    for o in e.children_recursive:
        if o.type != "MESH": continue
        P = [o.matrix_world @ V(q) for q in o.bound_box]
        if min(p.z for p in P) < zmax: X += [p.x for p in P]; Y += [p.y for p in P]
    return min(X), min(Y), max(X), max(Y)
STEP = sorted([(i * .4, j * .4) for i in range(-16, 17) for j in range(-16, 17)], key=lambda p: math.hypot(*p))
def place(name, fn, e, n, s, rot=0, mirror=False, where=None, spot=None, gap=.35, reach=5.2):
    """Build a landmark, then slide it (and, if it must, shrink it) until it stands clear inside one block."""
    global _
    allsides(bool(rot)); g = group(fn); allsides(False); F = where or FREE; x, y = M((e, n)); pf = prep(F[0])
    for f in (1, .93, .86, .79, .72, .65):
        g.location = (0, 0, .08); g.rotation_euler = (0, 0, math.radians(rot)); g.scale = (s * f, s * f * (-1 if mirror else 1), s * f); x0, y0, x1, y1 = footprint(g)
        for dx, dy in STEP:
            if math.hypot(dx, dy) > reach: break
            q = sbox(x + dx + x0, y + dy + y0, x + dx + x1, y + dy + y1)
            if pf.contains(q):
                g.location = (x + dx, y + dy, .08); F[0] = F[0].difference(q.buffer(gap)); TAKEN.append((name, q))
                if f < 1 or math.hypot(dx, dy) > 2.5: print(f"  {name}: moved {math.hypot(dx, dy):.1f}, size {f}", flush=True)
                if spot: SPOT[spot] = (x + dx, y + dy, 4)
                return g
    print("  NO ROOM:", name, flush=True)
    for o in list(g.children_recursive) + [g]: bpy.data.objects.remove(o)
TAKEN = []
def height(e, n, r):
    """How tall a street wall is there: highest around Wacker, LaSalle and Streeterville, low at the edges."""
    b = sum(a * math.exp(-(((e - x) / sx) ** 2 + ((n - y) / sy) ** 2)) for x, y, sx, sy, a in ((-22, -4, 15, 20, 13), (4, 24, 26, 9, 9), (27, 47, 15, 17, 14), (6, -44, 12, 14, 9), (-12, 46, 20, 18, 9), (-49, 2, 10, 22, 7), (34, 18, 9, 9, 10)))
    return max(3.6, 3.4 + 2.6 * r.random() + b * (.45 + 1.35 * r.random() ** 1.4))
def fill(r):
    """Office and apartment buildings in every downtown block, wall to wall along the sidewalk."""
    zone = unary_union([rc(-58.6, -76, 41.4, 70), rc(-34, 60, 14, 74)]); n_ = 0
    for b in sorted(parts(FREE[0].intersection(zone)), key=lambda b: b.centroid.x):
        if b.area < 5: continue
        big = [(7.6, 6.4), (6.4, 5.0), (5.0, 7.0), (5.4, 5.4), (4.4, 6.2), (6.8, 4.0)]; r.shuffle(big)
        for w0, d0 in big[:4] + [(4.4, 5.2), (5.2, 4.2), (4.0, 4.0), (3.2, 3.4), (2.6, 3.0)]:
            pb = prep(b); x0, y0, x1, y1 = b.bounds; y = y0
            while y + d0 <= y1 + .01:
                x = x0
                while x + w0 <= x1 + .01:
                    q = sbox(x + .02, y + .02, x + w0 - .02, y + d0 - .02)
                    if pb.contains(q):
                        cx, cy = q.centroid.x, q.centroid.y; b = b.difference(q.buffer(.22, join_style=2)); pb = prep(b); x += w0
                        TAKEN.append(("block", q))
                        if not seen(cx, cy, .06): continue
                        h = height(-cy, cx, r) * (1 if w0 > 4.2 else .8); h = min(h, 5.4 + r.random()) if 31 < cx < 43.5 and cy < 36 else h; tall = h > 11
                        c = r.choice(("#6f8ea6", "#8fa9b8", "#a4bccb", "#7f97a8", "#cfd6da", "#d8cbb0", "#e2dccd", "#3b3f45", "#5d7f9c")) if tall else r.choice(("#a65a42", "#b98a6e", "#cfc6b4", "#d8cbb0", "#c9a58c", "#a65a42", "#e2dccd", "#8f4a3a")); gl = c in ("#6f8ea6", "#8fa9b8", "#a4bccb", "#7f97a8", "#5d7f9c")
                        st = r.random() < .28 and tall; h0 = h * .62 if st else h
                        office(cx, cy, w0 - .35, d0 - .35, h0, c, cw=.8 if tall else .95, ch=1.1, fu=.85 if gl else .52, fv=.7 if gl else .55, rough=.2 if gl else .75, crown="stone" if not tall else None, roof=not st)
                        if st: q0 = .68; box(cx, cy, h0, (w0 - .35) * q0, (d0 - .35) * q0, h - h0, mat(c, rough=.2 if gl else .75), bevel=.04); W = Win(); W.box(cx, cy, h0 + .6, (w0 - .35) * q0, (d0 - .35) * q0, h - h0 - 1, .8, 1.1, fu=.85 if gl else .52, fv=.7 if gl else .55); W.done(); box(cx, cy, h, w0 * .3, d0 * .3, 1.2, mat("#b9bcbf", rough=.7), bevel=.04)
                        elif not tall and r.random() < .3: tank(cx + w0 * .2, cy + .6, h + .45, .7)
                        n_ += 1
                    else: x += .3
                y += .3
        for _k in range(int(b.area)):                                                        # leftovers become small plazas with trees
            x0, y0, x1, y1 = b.bounds; px, py = r.uniform(x0, x1), r.uniform(y0, y1)
            if b.buffer(-.55).contains(Point(px, py)) and seen(px, py): tree(px, py, .34 + .1 * r.random(), z=.1); b = b.difference(Point(px, py).buffer(1.3))
    FREE[0] = FREE[0].difference(zone); return n_
def parts(g): return [q for q in (g.geoms if hasattr(g, "geoms") else [g]) if q.geom_type == "Polygon" and not q.is_empty]
def homes(r):
    """Neighborhood blocks: a row of houses facing each street, back yards and trees behind."""
    clay.PS[0] = 1.0
    for n, f in (("bun", lambda: bungalow(0, 0)), ("bun2", lambda: bungalow(0, 0, brick="#b98a6e", flip=True)), ("two", lambda: flats(0, 0, floors=2, wall="#a65a42", D=11)), ("two2", lambda: flats(0, 0, floors=2, wall="#c9a78c", D=11, flip=True)), ("three", lambda: flats(0, 0, floors=3, D=12)),
                 ("three2", lambda: flats(0, 0, floors=3, wall="#b0714f", D=12, flip=True)), ("six", lambda: sixflat(0, 0, D=12)), ("cot", lambda: cottage(0, 0)), ("cot2", lambda: cottage(0, 0, col="#a9b79a", flip=True))): kind(n, f)
    A, B = ("two", "three", "cot2", "two2", "three2", "bun", "six"), ("bun", "two2", "bun2", "two", "cot", "bun", "cot2", "bun2"); W = {"six": 13, "cot": 6, "cot2": 6}; k, N = 0, 0
    for b in parts(FREE[0]):
        if b.area < 9 or not b.buffer(3).intersects(VIEW): continue
        x0, y0, x1, y1 = b.bounds; kinds = B if x0 < -60 else A; pb = prep(b); y = y0
        while y < y1 - 5:
            hit, x = 0, x0
            while x < x1 - 3.5:
                for n in (kinds[k % len(kinds)], "cot" if k % 2 else "bun2"):
                    w, d = (W.get(n, 6.4) + .8) * .6, 6.6 if n[:3] in ("bun", "cot") else 7.6; q = sbox(x, y + .1, x + w, y + .1 + d)
                    if pb.contains(q):
                        if seen(x + w / 2, y + 3, .05): stamp(n, x + w / 2, y + 1.0); N += 1
                        b = b.difference(q.buffer(.05)); x += w; k += 1; hit = 1; break
                else: x += .4
            pb = prep(b); y += 9.6 if hit else .5
        for n, w, d, sz in (("bun2", 3.9, 6.4, .52), ("cot", 3.4, 5.6, .47)):
            y = y0
            while y < y1 - d + .3:
                x, hit = x0, 0
                while x < x1 - w + .3:
                    q = sbox(x, y, x + w, y + d)
                    if pb.contains(q): seen(x + w / 2, y + 3, .05) and stamp(n, x + w / 2, y + .9, sz); N += 1; b = b.difference(q.buffer(.05)); x += w; hit = 1
                    else: x += .4
                pb = prep(b); y += d + 1.4 if hit else .5
        for _k in range(int(b.area / 3.2)):
            px, py = r.uniform(x0, x1), r.uniform(y0, y1)
            if seen(px, py) and b.buffer(-.45).contains(Point(px, py)): tree(px, py, .36 + .16 * r.random(), z=.1); b = b.difference(Point(px, py).buffer(1.25))
    return N

# ---------- the scene ----------
def ground(snow):
    global ASPHALT; ASPHALT = "#aeb5b8"; big = lambda z, h, m: poly(VIEW.buffer(30, join_style=2), z, h, m); big(-1.3, .6, mat(WATER, rough=.13, spec=.7)); poly(DRY, -1.2, 1.18, mat("#cfc9bb", rough=.9)); inner = DRY.buffer(-.35)
    down = unary_union([rc(-59.6, -61, 80, 70.5), rc(-34, 60, 14.6, 73)]); poly(inner.intersection(down), -.05, .1, "#dedfd9"); poly(inner.difference(down), -.05, .1, GRASS); poly(PARK.intersection(inner), .02, .1, "#a5c78b")
    for b in BEACH: poly(b.difference(LSD.buffer(2.2)), -1.2, 1.16, "#efe5cc")
    R = ROAD.intersection(inner); poly(R, .03, .12, ASPHALT); poly(R.buffer(.42).intersection(inner).difference(R), .03, .17, "curb")
    poly(pg((-37, 24.7), (41, 24.7), (41, 25.8), (-37, 25.8)).difference(ROAD.buffer(.3)).intersection(inner), .02, .1, mat("#d9c8a6", rough=.9))      # the Riverwalk
    for L in (LSD, MICH, KENN):
        d = 1.0
        while d < L.length:
            a, b = L.interpolate(d), L.interpolate(d + 1.0); d += 2.6
            if seen(a.x, a.y) and DRY.contains(a.buffer(.6)): box((a.x + b.x) / 2, (a.y + b.y) / 2, .15, 1.0, .1, .01, "white", bevel=0, rot=math.atan2(b.y - a.y, b.x - a.x))
def bridges():
    for l, w in STREETS:
        for g in (lambda c: c.geoms if hasattr(c, "geoms") else [c])(l.intersection(WET)):
            if g.is_empty or g.length < 1 or l is KENN: continue
            c = g.interpolate(.5, True); (x0, y0), (x1, y1) = g.coords[0], g.coords[-1]
            if seen(c.x, c.y, .05): bridge(c.x, c.y, g.length + 1.8, w * 2 + .5, "x" if abs(x1 - x0) > abs(y1 - y0) else "y", houses=l is MICH)
def city(look="day"):
    random.seed(7); r = random.Random(5); season = look.split("-")[0]; snow = season in ("winter", "holiday"); warm = season == "summer"; clay.PS[0] = .95; ground(snow); P = PFREE
    # the elevated lines sit over their streets, so blocks along them are already set back
    x0, y0, x1, y1 = LOOPL; w = 2.9; z = 4.4; elev([(x0, y0), (x1, y0), (x1, y1), (x0, y1), (x0, y0)], z=z, w=w); elev([(x1, y1 + 1.4), (x1, 120)], z=z, w=w); elev([(x1 + 1.4, y1), (120, y1)], z=z, w=w); elev([(x0 - 1.4, y0), (-150, y0)], z=z, w=w)
    for x, y, a in ((x1, 6.5, "y"), (-3, y0, "x"), (x0, 6.5, "y"), (-3, y1, "x"), (46, y1, "x"), (-45.5, y0, "x"), (x1, 49, "y")): station(x, y, L=7.4, z=z, along=a)
    SPOT["transit"] = (-3, y0 - 1, 5); bridges()
    # landmarks, biggest first; each one goes to its real corner and is fitted into the block
    A = [("Willis Tower", lambda: willis(0, 0, t=2.35, FH=.315), -28.6, -7, .95), ("Marina City", lambda: (marina(0, -3.05), marina(0, 3.05)), -5.6, 34.6, .8), ("City Hall", lambda: city_hall(0, -5.2, W=14.0, D=10.4), -17.6, 14.6, .56), ("Board of Trade", lambda: board_of_trade(0, 0), -17.8, -20, 1.0),
         ("library", library, 2.6, -32.6, .66), ("theatre", lambda: theatre(0, 0), 2.6, 15.0, .7), ("311 S. Wacker", wacker311, -28, -20, .92), ("Chase Tower", chase, -6.6, -2.4, .8), ("Big Red", bigred, 9.6, -20, .78), ("Cultural Center", cultural, 9.6, 6, .52), ("Carbide", lambda: carbide(0, 0), 9.4, 14.8, .56), ("Crain", lambda: crain(0, 0, H=25), 17, 15.2, .72), ("Prudential 2", prudential2, 22.8, 15.0, .82),
         ("Aon Center", lambda: aon(0, 0, H=37), 32, 13.4, .72), ("St. Regis", lambda: regis(0, 0), 38.4, 20.4, .74), ("Aqua", lambda: aqua(0, 0), 31.0, 21.0, .7), ("Union Station", union_station, -48.8, -7, .72),
         ("Wrigley Building", lambda: wrigley(0, 0), 10.0, 35.4, .6), ("Tribune Tower", lambda: tribune(0, 0), 18.6, 37.2, .66), ("Hancock", lambda: hancock(0, 0, H=40), 18.4, 57, .8), ("Water Tower", lambda: watertower(0, 0), 10.0, 56.6, .82), ("Drake", drake, 20.6, 66.6, .6), ("880 LSD", lambda: mies(0, 0), 39.2, 55.4, .72), ("860 LSD", lambda: mies(0, 0, H=15), 39.4, 47, .72)]
    for a in A: place(*a, spot={"City Hall": "budget", "Board of Trade": "pensions"}.get(a[0]))
    place("Merchandise Mart", lambda: mart(0, 0), -31, 35.2, .56, rot=90); place("333 Wacker", wacker333, -35.4, 22.6, .5)
    FREE.append(None); PIERLOT = [unary_union([rc(46.8, 32, 54.6, 40), rc(46.8, 40, 53, 47)])]; place("Lake Point Tower", lakepoint, 50.6, 35.8, .82, where=PIERLOT)
    HB = (-51, 45.4)                                                                          # a new building going up in the West Loop
    place("new building", lambda: frame_up(0, -5, 11, 10, 6, done=3, col="#d7dadd"), -17.6, 57, .64, spot="housing")
    FREE[0] = FREE[0].difference(SUPER[0]); B = [SUPER[0].difference(ln((-23.6, -140), (-23.6, 140)).buffer(2.0))]; place("ballpark", lambda: ballpark(0, 0), -35.2, 60.5, .62, where=B)
    # parks
    place("Art Institute", lambda: institute(0, 0), 18.6, -8.6, .62, where=P); place("fountain", lambda: fountain(0, 0), 29.0, -27.0, .84, where=P, spot=None); place("bandshell", pavilion, 21.4, 3.4, .56, where=P); place("skating ribbon", icerink, 35, 1.4, .72, where=P)
    place("Field Museum", lambda: fieldmuseum(0, 0), 34.4, -57.6, .8, rot=90, where=[rc(24, -63, 41, -52.9).difference(ROAD.buffer(.3))]); place("Soldier Field", soldier, 31, -77.5, .8, where=[rc(19.4, -96, 41.4, -63.4).difference(ROAD.buffer(.3))], spot="bears"); CP = [DRY.buffer(-.4).difference(ROAD.buffer(.4)).difference(LSD.buffer(3))]; place("Shedd", lambda: shedd(0, 0), 49.6, -52.4, .62, where=CP); place("Adler", lambda: adler(0, 0), 64.4, -58.6, .72, where=CP)
    place("conservatory", conservatory, 20.6, 88, .6, where=P)
    if season == "holiday": place("tree", lambda: cyl(0, 0, 0, 2.4, 1, "curb"), 17.6, 4.5, 1, where=P)
    F = place("beach house", boathouse, 33.0, 80.4, .5, where=[BEACH[1].buffer(1.6).difference(ROAD.buffer(.3))], rot=20)
    g = group(lambda: (pier(0, 0), wheel_legs(13.2, -2.4, 8.2, 6.6))); g.location = M((53.6, 41.6)) + (0,); g.rotation_euler = (0, 0, -math.pi / 2); g.scale = (.68, -.68, .68); small(lambda: lighthouse(0, 0), *M((80, 22)), .85).rotation_euler = (0, 0, -math.pi / 2)
    print("offices", fill(r), flush=True); print("homes", homes(r), flush=True)
    # park trees along the paths, crowds, beach umbrellas
    p = P[0].difference(unary_union([q.buffer(.6) for _n, q in TAKEN])); 
    for b in parts(p):
        L = b.buffer(-1.3); 
        for ringl in ([q.exterior for q in parts(L)]):
            for k in range(int(ringl.length / 2.35)): c = ringl.interpolate(k * 2.35); seen(c.x, c.y) and tree(c.x, c.y, .44 + .08 * r.random(), z=.1)
        x0, y0, x1, y1 = b.bounds; far = b.buffer(-3)
        for _k in range(int(b.area / 11)):
            px, py = r.uniform(x0, x1), r.uniform(y0, y1)
            if seen(px, py) and far.contains(Point(px, py)): tree(px, py, .42 + .16 * r.random(), z=.1) if r.random() < .62 else person(px, py, h=.9, z=.12)
    for e0, e1, n0, n1, k, s in ((23, 35, -34, -20.6, 30, 6), (16, 27, -3.6, 1.6, 26, 7), (13.9, 14.3, -36, 9, 20, 11), (-35, 40, 24.8, 25.7, 46, 5), (47, 50.4, 53.5, 65, 20 if warm else 4, 8)) + (((-35, 40, 24.8, 25.7, 120, 15), (-34, 40, 32.4, 33.0, 90, 16)) if season == "green" else ()): crowd(M((0, n0))[0], M((0, n1))[0], M((e1, 0))[1], M((e0, 0))[1], k, h=.9, seed=s, z=.12)
    for k in range(9 if warm else 0): tx, ty = M((47.6 + (k % 2) * 1.7, 53.4 + k * 1.35)); cyl(tx, ty, -.1, .05, 1.2, "steel", verts=6, bevel=0); cyl(tx, ty, .95, .8, .4, mat(("star", "flag", "gold")[k % 3], rough=.6), verts=8, bevel=0, r2=.04)
    for k in range({"summer": 18, "fall": 9, "spring": 7, "green": 4}.get(season, 0)): b = group(lambda: boat(0, 0, "white" if k % 3 else "navy")); b.location = M((51.5 + (k % 3) * 4.0 + .8 * (k // 3 % 2), -34 + (k // 3) * 6.4)) + (-.75,); b.rotation_euler = (0, 0, -.2); b.scale = (.5,) * 3
    for k in range(9): box(*M((62.5 + math.sin(k * .7), -38 + k * 5.2)), -1.2, 4.4, 1.3, .75, mat("#aaa59b", rough=.95), bevel=.2)
    if snow: winter_lake(r)
    if season == "holiday": lights(r)
    if season == "green": green_river()
    audit(); return movers(season)
def audit():
    """Anything standing on a street? Offices and landmarks are checked by their real outlines."""
    bad = [(n, round(q.intersection(ROAD).area, 2)) for n, q in TAKEN if q.intersection(ROAD).area > .05]; cross = [(a[0], b[0]) for i, a in enumerate(TAKEN) for b in TAKEN[i + 1:] if a[0] != "block" and a[1].intersection(b[1]).area > .05]; print("on a street:", bad, "| touching:", cross, flush=True)

# ---------- everything that moves ----------
RING, SC = rounded(LOOPL), .42
def movers(season):
    Q = {}; cold = season in ("winter", "holiday")
    def cars_(n, stripe):
        out = []
        for _ in range(n): e = group(lambda: lcar(0, 0, 0, stripe)); e.scale = (SC, .5, .52); out.append(e)
        return out
    Q["loop"], Q["loop2"] = cars_(4, "#8a5a36"), cars_(4, "#e07a3f"); Q["lake"], Q["brown"], Q["south"] = cars_(3, "#2e9d57"), cars_(3, "#8a5a36"), cars_(3, "star")
    hx, hy, _z = SPOT.get("housing", (6, 57, 0)); Q["crane"] = group(lambda: (hm.crane_top(0, 0, 27, jib=15), box(0, 0, 0, 1.1, 1.1, 27, mat("star", rough=.45), bevel=.04))); Q["crane"].location = (hx + 4.0, hy + .5, 0); Q["crane"].scale = (.62,) * 3
    cx, cy = M((53.6, 41.6)); Q["wheel"] = group(lambda: wheel(6.6)); Q["wheel"].location = (cx + 2.4 * .68, cy - 13.2 * .68, 8.2 * .68); Q["wheel"].scale = (.68,) * 3
    Q["sail"] = [(group(lambda c=c: boat(0, 0, c)), *M((e, n)), s) for c, e, n, s in (("white", 72, -28, .85), ("navy", 80, -6, .9), ("white", 74, 8, .85), ("navy", 62, 66, .8), ("white", 74, 56, .8), ("white", 88, -34, .8), ("navy", 92, 12, .7), ("white", 62, 88, .75))[:{"summer": 8, "fall": 5, "spring": 3, "green": 2}.get(season, 0)]]
    def tour():
        prism([(-4.2, -1.0), (3.2, -1.0), (4.6, 0), (3.2, 1.0), (-4.2, 1.0)], 0, .8, mat("#f4f6f8", rough=.4), bevel=.08); box(-.8, 0, .8, 5.6, 1.7, .75, mat("navy", rough=.5), bevel=.06); box(-.8, 0, 1.55, 6.0, 1.9, .12, "white", bevel=.02)
        for k in range(9): person(-3.0 + k * .55, -.4 + .8 * (k % 2), h=.55, z=1.65)
    Q["tour"] = [] if cold else [group(tour), group(tour)]; f = [q for n, q in TAKEN if n == "fountain"]; c = f[0].centroid if f else Point(-27, -29); Q["jets"] = group(lambda: jets(0, 0)); Q["jets"].location = (c.x, c.y, .1)
    cc = ("#d7a13b", "#2b5da0", "#c9ced3", "#8f3b34", "#5f7d8c", "#6b8f71", "#e8e4d8", "#3d434b"); mk = lambda k: group(lambda: car(0, 0, cc[k % 8], z=0))
    route = [(LSD, 16, .85, .5), (KENN, 14, 1.0, .5), (MICH, 12, .65, .45), (ln((-1, -70), (-1, 90)), 8, .45, .4), (ln((-52, -14), (42, -14)), 6, .42, .42), (ln((-52, 10.6), (42, 10.6)), 6, .42, .42), (ln((-40, 40.5), (44, 40.5)), 6, .42, .42), (ln((-40, 51.5), (44, 51.5)), 5, .42, .42), (ln((-12, -60), (-12, 90)), 6, .42, .4)]
    Q["cars"] = [(mk(k), L, lane, k % 2, (k * .137 + j * .31) % 1, sc) for j, (L, n, lane, sc) in enumerate(route) for k in range(n)]
    b = lambda: group(lambda: bus(0, 0, z=0, L=9)); Q["cars"] += [(b(), MICH, .65, 0, .36, .46), (b(), MICH, .65, 1, .72, .46), (b(), route[3][0], .45, 1, .5, .42), (b(), route[4][0], .42, 0, .15, .42)]
    return Q
SPAN = {}
def span(L):
    d = [k * .5 for k in range(int(L.length * 2)) if (lambda p: seen(p.x, p.y, .04) and not (L is LSD and False))(L.interpolate(k * .5))]; return (d[0], d[-1])
def pose(Q, t):
    T = 2 * math.pi * t; P = RING.length; z = 4.4 + .56; gap = 14.6 * SC + .35
    for key, off, d, lane in (("loop", 0, 1, .68), ("loop2", .5, -1, .68)):
        for k, e in enumerate(Q[key]): put(e, RING, P * (d * t + off) - d * k * gap, lane, z, 2.0, True, d < 0)
    c, c2, c3 = (smooth(.5 - .5 * math.cos(T + a)) for a in (0, 2.1, 4.2)); x0, y0, x1, y1 = LOOPL
    for k in range(3):
        Q["lake"][k].location = (x1 - .68, y1 + 4 + k * gap + 17 * c, z); Q["lake"][k].rotation_euler = (0, 0, math.pi / 2); Q["brown"][k].location = (26 + k * gap + 15 * c2, y1 + .68, z); Q["south"][k].location = (-78 + k * gap + 32 * c3, y0 - .68, z)
    Q["crane"].rotation_euler = (0, 0, math.radians(200 + 42 * math.sin(T))); Q["wheel"].rotation_euler = (0, 2 * math.pi * 3 * t / 21, 0)
    for k, (e, x, y, s) in enumerate(Q["sail"]): a = T + k * 1.3; e.location = (x + 3.0 * math.sin(a), y + 2.0 * math.cos(a), -.72); e.rotation_euler = (.05 * math.sin(2 * a), .05 * math.cos(2 * a), -.3 + .35 * math.cos(a)); e.scale = (s,) * 3
    for k, e in enumerate(Q["tour"]):
        a = T + k * 2.2; u = math.sin(a); q = smooth(.5 + .5 * max(-1, min(1, math.cos(a) * 6))); E, N = (18 + 34 * u, 28.4) if k == 0 else (-40.0, -4 + 20 * u); e.location = M((E, N)) + (-.72,); e.rotation_euler = (0, 0, math.pi * (1 - q) + (0 if k else -math.pi / 2)); e.scale = (.62,) * 3
    Q["jets"].scale = (.82, .82, .82 * (1 + .16 * math.sin(3 * T)))
    for e, L, lane, flip, o, sc in Q["cars"]:
        u = (t + o) % 1; u = 1 - u if flip else u; a, b = SPAN.setdefault(id(L), span(L)); s = a + (b - a) * u; k = sc * max(.001, min(1, 24 * u, 24 * (1 - u))); p = L.interpolate(s); up = smooth(1 - WET.distance(p) / 2.0) * .95
        put(e, L, s, lane, .15 + up, .6, False, bool(flip)); e.scale = (k,) * 3

# ---------- season, hour and the calendar: <spring|summer|fall|winter|holiday|green>-<day|gold|night> ----------
def tint(names, cols):
    """Recolor leaves or grass; each clump of leaves gets its own color."""
    for m in bpy.data.materials:
        if not any(n in m.name for n in names): continue
        nt = m.node_tree; b = nt.nodes["Principled BSDF"]
        if len(cols) == 1: b.inputs["Base Color"].default_value = hexrgb(cols[0]); continue
        g = nt.nodes.new("ShaderNodeNewGeometry"); k = nt.nodes.new("ShaderNodeValToRGB"); k.color_ramp.interpolation = "CONSTANT"
        while len(k.color_ramp.elements) < len(cols): k.color_ramp.elements.new(1)
        for i, c in enumerate(cols): k.color_ramp.elements[i].position = i / len(cols); k.color_ramp.elements[i].color = hexrgb(c)
        nt.links.new(g.outputs["Random Per Island"], k.inputs[0]); nt.links.new(k.outputs[0], b.inputs["Base Color"])
LEAF = ("#7fa36b", "#6b9159", "#8db27a")
def dress(look):
    season, hour = look.split("-"); cold = season in ("winter", "holiday")
    if season in ("spring", "green"): tint(LEAF, ("#a7cc82", "#f4bccb", "#b8d793", "#f9d7df", "#9cc476")); tint(("#a5c78b", GRASS), ("#b4d68f",))
    if season == "fall": tint(LEAF, ("#d9822f", "#c1452b", "#e6b13c", "#a9a24a", "#e0993a", "#b5542c")); tint(("#a5c78b", GRASS), ("#b9bd84",))
    if cold or hour == "night": looks(("snow" if cold else "") + ("night" if hour == "night" else ""))
    night_windows(hour == "night")
    if hour == "gold":                                                                       # the last half hour before sunset, lights coming on
        L = bpy.data.objects["sun"]; L.data.energy = 4.2; L.data.color = (1, .60, .30); L.rotation_euler = (math.radians(90 - 17), 0, math.radians(-58 + 90)); w = bpy.context.scene.world.node_tree.nodes["Background"]; w.inputs[0].default_value = hexrgb("#c3b4d8"); w.inputs[1].default_value = .62; night_windows(True, .74, 1.5)
        for m in bpy.data.materials:
            if WATER in m.name: m.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = hexrgb("#86a9cf")
def winter_lake(r):
    """Pancake ice along the shore."""
    sh = LAND.buffer(17).intersection(VIEW).difference(LAND.buffer(.5)); near = LAND.buffer(8); x0, y0, x1, y1 = sh.bounds; ice = mat("#eef5fa", rough=.4); used = []
    for _k in range(5200):
        px, py = r.uniform(x0, x1), r.uniform(y0, y1); q = Point(px, py); d = LAND.distance(q); rad = r.uniform(.5, 2.3) * (1.15 - d / 22)
        if d > 16 or r.random() < (d / 17) ** 1.2 or not sh.contains(q) or not seen(px, py) or any((px - a) ** 2 + (py - b) ** 2 < (rad + c + .12) ** 2 for a, b, c in used): continue
        used.append((px, py, rad)); n = r.randint(6, 9); a0 = r.random() * 6; prism([(px + rad * r.uniform(.82, 1.05) * math.cos(a0 + 2 * math.pi * k / n), py + rad * r.uniform(.82, 1.05) * math.sin(a0 + 2 * math.pi * k / n)) for k in range(n)], -.76, .17, ice, bevel=0)
def lights(r):
    """Michigan Avenue's trees wrapped in white lights, and the big tree in the park."""
    b = [mat("#fff1c4", rough=.4, emit=3.2), mat("#ffd9a0", rough=.4, emit=3.0)]
    for side in (-1, 1):
        L = MICH.parallel_offset(1.95, "left" if side > 0 else "right")
        for k in range(int(L.length / 2.1)):
            p = L.interpolate(k * 2.1)
            if not seen(p.x, p.y) or ROAD.buffer(.25).contains(p) or WET.distance(p) < 1.5: continue
            cyl(p.x, p.y, .1, .07, 1.1, "trunk", verts=6, bevel=0); sphere(p.x, p.y, 1.6, .62, mat("#6d6258", rough=.9), sub=1)
            for q in range(15): a, h = q * 2.4, -1 + 2 * (q + .5) / 15; c = math.sqrt(1 - h * h); sphere(p.x + .68 * c * math.cos(a), p.y + .68 * c * math.sin(a), 1.6 + .68 * h, .085, b[q % 2], sub=1)
    x, y = [(q.centroid.x, q.centroid.y) for n, q in TAKEN if n == "tree"][0]
    for k in range(5): cyl(x, y, .4 + k * 1.15, 2.2 - k * .4, 1.9, mat("#3f6b4a", rough=.9), verts=18, bevel=0, r2=.25)
    cc = [mat(c, rough=.4, emit=2.6) for c in ("#ffe9a8", "#ff5a4a", "#6fc3ff", "#ffe9a8", "#8be08b")]
    for k in range(120): t = (k + .5) / 120; a = k * 2.4; R = 2.15 * (1 - t) + .15; sphere(x + R * math.cos(a), y + R * math.sin(a), .7 + 6.0 * t, .13, cc[k % 5], sub=1)
    star(x, y, 7.0, r=.6, m=mat("#ffe9a8", rough=.3, emit=3))
def green_river(): poly(unary_union([RIVER.buffer(2.9, cap_style=2)]).intersection(VIEW).difference(rc(50, 0, 160, 60)), -1.2, .56, mat("#3fbf4d", rough=.2, spec=.6, emit=.12))

if __name__ == "__main__":
    look, out, n, w, h, sm = sys.argv[1], sys.argv[2], *(int(a) for a in sys.argv[3:7]); only = [int(a) for a in sys.argv[7].split(",")] if len(sys.argv) > 7 else None
    T0 = time.time(); tick = lambda q: print(q, round(time.time() - T0, 1), flush=True)
    os.makedirs(out, exist_ok=True); reset(); sc = bpy.context.scene; Q = city(look); tick("built")
    c = rig(WIDE, target=(CU * RX + CT * DX, CU * RY + CT * DY, 0), elev=math.degrees(EL), azim=math.degrees(AZ), dist=400, sun=(42, -28), sun_e=3.3, world="#eef3f8", world_e=.6); c.data.clip_end = 2000; pose(Q, 0); bpy.context.view_layer.update()
    dress(look); island_lights(); moving = weld(Q); tick("welded")
    for m in bpy.data.materials: m.cycles.emission_sampling = "NONE"
    sc.render.engine = "CYCLES"; sc.render.use_persistent_data = True; sc.cycles.seed = 3; sc.cycles.denoising_prefilter = "FAST"; sc.cycles.denoising_quality = "FAST"; sc.cycles.transparent_max_bounces = 4; sc.render.resolution_x, sc.render.resolution_y = w, h; bpy.context.view_layer.update()
    json.dump({k: [round(v, 4) for v in (lambda p: (p.x, 1 - p.y))(world_to_camera_view(sc, c, V(p)))] for k, p in SPOT.items()}, open(os.path.join(out, "spots.json"), "w")); print("faces", sum(len(o.data.polygons) for o in bpy.data.objects if o.type == "MESH"), flush=True)
    if os.environ.get("CLOSE"):
        nm, wd = os.environ["CLOSE"].split(","); q = [q for n_, q in TAKEN if n_ == nm][0].centroid; c.data.ortho_scale = float(wd); d_ = c.matrix_world.to_quaternion() @ V((0, 0, 1)); c.location = V((q.x, q.y, 3)) + d_ * 400
    if only == [-1]: pose(Q, .1); render(os.path.abspath(os.path.join(out, "still.png")), w, h, samples=sm, transparent=False); sys.exit()
    base = os.path.join(out, "base.png")
    if not os.path.exists(base):
        for o in moving: o.hide_render = True
        render(os.path.abspath(base), w, h, samples=sm * 12, transparent=False)
        for o in moving: o.hide_render = False
    sun = (bpy.data.objects["sun"].matrix_world.to_3x3() @ V((0, 0, -1))).normalized(); px = lambda p: (lambda q: (q.x * w, (1 - q.y) * h))(world_to_camera_view(sc, c, p))
    for i in range(n):
        cap = os.path.join(out, f"city_{i:03d}.png")
        if (only and i not in only) or os.path.exists(cap): continue
        pose(Q, i / n); bpy.context.view_layer.update(); R = []
        for o in moving:
            P = [o.matrix_world @ V(q) for q in o.bound_box]; P += [q + sun * max(0, q.z / -sun.z) for q in P]; q = [px(v) for v in P]
            R.append([round(min(v[0] for v in q)) - 3, round(min(v[1] for v in q)) - 3, round(max(v[0] for v in q)) + 3, round(max(v[1] for v in q)) + 3])
        json.dump(R, open(cap[:-4] + ".json", "w")); render(os.path.abspath(cap), w, h, samples=sm, transparent=False); print("frame", i, flush=True)
