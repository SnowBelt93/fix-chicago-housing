"""The home page city: one clay Chicago with landmarks you can name, always moving (8-second loop).
    python3.11 tools/art/city.py <day|night|snow|snownight> <outdir> <frames> <w> <h> <samples> [only,these,frames]
East is the lake (right), north is up and to the right. Landmarks are simplified from the real buildings and carry no signs:
Willis Tower, 875 N. Michigan (Hancock), Marina City, Wrigley Building, Tribune Tower, Merchandise Mart, Aon Center,
St. Regis, Aqua, Carbide & Carbon, Crain (150 N. Michigan), 860-880 Lake Shore Drive, Water Tower, City Hall, the Art
Institute, Buckingham Fountain, Navy Pier with its wheel, the Harbor Light, the river and its bridges, the Loop L."""
import sys, os, math, random, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bpy
from mathutils import Vector
from home_motion import *
import home_motion as hm

V = Vector
STONE, BUFF, BRIDGE, WATER = "#e6dfd0", "#d8cbb0", "#7d3f34", "#8fc3de"

# ---------- windows: one mesh per building, each pane its own island so a shader can light them one by one ----------
def winmat():
    m = bpy.data.materials.get("wingrid")
    if m: return m
    m = bpy.data.materials.new("wingrid"); m.use_nodes = True; nt = m.node_tree; b = nt.nodes["Principled BSDF"]
    g = nt.nodes.new("ShaderNodeNewGeometry"); r = nt.nodes.new("ShaderNodeValToRGB")
    r.color_ramp.elements[0].color = hexrgb("#3f6c9b"); r.color_ramp.elements[1].color = hexrgb("#86b2d3")
    nt.links.new(g.outputs["Random Per Island"], r.inputs[0]); nt.links.new(r.outputs[0], b.inputs["Base Color"]); b.inputs["Roughness"].default_value = 0.18
    return m
class Win:
    def __init__(s): s.v, s.f = [], []
    def grid(s, p0, du, dv, nu, nv, fu=0.6, fv=0.6, off=0.06, skip=None):
        """nu x nv panes over the wall that starts at p0 and spans du (across) and dv (up)."""
        p0, du, dv = V(p0), V(du), V(dv); n = du.cross(dv).normalized() * off
        for j in range(nv):
            for i in range(nu):
                if skip and skip(i, j): continue
                a = p0 + du * ((i + (1 - fu) / 2) / nu) + dv * ((j + (1 - fv) / 2) / nv) + n; u, w = du * (fu / nu), dv * (fv / nv)
                k = len(s.v); s.v += [a, a + u, a + u + w, a + w]; s.f.append((k, k + 1, k + 2, k + 3))
    def box(s, x, y, z, w, d, h, cw, ch, **k):
        """The two walls the camera sees (-y and +x) of a box centered at x, y."""
        nv = max(1, round(h / ch))
        s.grid((x - w / 2, y - d / 2, z), (w, 0, 0), (0, 0, h), max(1, round(w / cw)), nv, **k)
        s.grid((x + w / 2, y - d / 2, z), (0, d, 0), (0, 0, h), max(1, round(d / cw)), nv, **k)
    def done(s, m=None):
        me = bpy.data.meshes.new("win"); me.from_pydata(s.v, [], s.f); me.update(); o = bpy.data.objects.new("win", me)
        bpy.context.scene.collection.objects.link(o); o.data.materials.append(m or winmat()); return o
class Strips:
    """Flat bands laid on walls (mullions, braces), one mesh."""
    def __init__(s): s.v, s.f = [], []
    def line(s, a, b, n, w):
        a, b, n = V(a), V(b), V(n).normalized(); t = (b - a).normalized().cross(n) * w / 2; o = n * 0.1; k = len(s.v)
        s.v += [a - t + o, b - t + o, b + t + o, a + t + o]; s.f.append((k, k + 1, k + 2, k + 3))
    def done(s, m): return Win.done(s, m if not isinstance(m, str) else mat(m))

def tank(x, y, z, s=1.0):
    for dx, dy in ((-.6, -.6), (.6, -.6), (.6, .6), (-.6, .6)): box(x + dx * s, y + dy * s, z, .12, .12, 1.3 * s, "steel", bevel=0)
    cyl(x, y, z + 1.3 * s, .95 * s, 1.7 * s, mat("#8a5f45", rough=.9), verts=16, bevel=.02); cyl(x, y, z + 3 * s, 1.05 * s, .7 * s, mat("#5f5b57", rough=.9), verts=16, bevel=0, r2=.05)
def office(x, y, w, d, h, col="#cfc6b4", cw=1.15, ch=1.5, fu=.55, fv=.55, roof=True, rough=.75, crown=None):
    box(x, y, 0, w, d, h, mat(col, rough=rough), bevel=.05); W = Win(); W.box(x, y, 1.8, w, d, h - 2.4, cw, ch, fu=fu, fv=fv); W.done()
    box(x, y, h, w + .3, d + .3, .45, mat(crown or col, rough=rough), bevel=.05); box(x, y, h + .05, w - .5, d - .5, .43, mat("#8e8b86", rough=.95), bevel=.02)
    if roof: box(x - w * .15, y + d * .1, h + .45, w * .35, d * .35, 1.5, mat("#b9bcbf", rough=.7), bevel=.05)

# ---------- landmarks ----------
def willis(x, y, t=3.1, FH=.5):
    H = {(-1, 1): 50, (1, -1): 50, (1, 1): 66, (-1, -1): 66, (0, 1): 90, (1, 0): 90, (0, -1): 90, (-1, 0): 108, (0, 0): 108}
    g, belt = mat("#24272c", rough=.3, spec=.5), mat("#121417", rough=.6); W = Win(); S = Strips()
    for (i, j), f in H.items():
        cx, cy, h = x + i * t, y + j * t, f * FH; box(cx, cy, 0, t, t, h, g, bevel=.03)
        for b0 in (29, 64, 88, 104):
            if b0 + 2 <= f: box(cx, cy, b0 * FH, t + .08, t + .08, 2 * FH, belt, bevel=0)
        ly, lx = H.get((i, j - 1), 0) * FH, H.get((i + 1, j), 0) * FH
        if h > ly: W.grid((cx - t / 2, cy - t / 2, max(ly, 1)), (t, 0, 0), (0, 0, h - max(ly, 1)), 4, max(1, int((h - ly) / 1.1)), fu=.62, fv=.5, off=.05)
        if h > lx: W.grid((cx + t / 2, cy - t / 2, max(lx, 1)), (0, t, 0), (0, 0, h - max(lx, 1)), 4, max(1, int((h - lx) / 1.1)), fu=.62, fv=.5, off=.05)
    W.done(); box(x, y, 0, 3 * t + 1.6, 3 * t + 1.6, .4, "stone", bevel=.05)
    for i in (-1, 0): box(x + i * t, y, 108 * FH, 1.1, 1.1, .8, "steel", bevel=.03); cyl(x + i * t, y, 108 * FH + .8, .2, 8.0, mat("#e9ecef", rough=.5), verts=10, bevel=0, r2=.08)
def frustum(x, y, z, w0, d0, w1, d1, h, m, bevel=.03):
    vs = [(x + sx * w0 / 2, y + sy * d0 / 2, z) for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1))] + [(x + sx * w1 / 2, y + sy * d1 / 2, z + h) for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
    me = bpy.data.meshes.new("fr"); me.from_pydata(vs, [], [(0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)]); me.update()
    from clay import _obj
    return _obj(me, "fr", m, bevel)
def hancock(x, y, H=43):
    w0, d0, w1, d1 = 11.5, 7.6, 7.2, 4.8; blk = mat("#25282d", rough=.4, spec=.5); frustum(x, y, 0, w0, d0, w1, d1, H, blk)
    P = lambda f, u, v: (x + (u - .5) * (w0 + (w1 - w0) * v), y - (d0 + (d1 - d0) * v) / 2, H * v) if f else (x + (w0 + (w1 - w0) * v) / 2, y + (u - .5) * (d0 + (d1 - d0) * v), H * v)
    W, S = Win(), Strips(); n = 5
    for f, nu in ((1, 11), (0, 7)):
        N = (0, -1, .05) if f else (1, 0, .05)
        for j in range(30):
            for i in range(nu):
                a, b, c, d = (V(P(f, (i + e) / nu, .05 + .93 * (j + g) / 30)) + V(N) * .05 for e, g in ((.2, .25), (.8, .25), (.8, .75), (.2, .75))); k = len(W.v); W.v += [a, b, c, d]; W.f.append((k, k + 1, k + 2, k + 3))
        for q in range(n):
            v0, v1 = .02 + .95 * q / n, .02 + .95 * (q + 1) / n; S.line(P(f, 0, v0), P(f, 1, v1), N, .42); S.line(P(f, 1, v0), P(f, 0, v1), N, .42); S.line(P(f, 0, v1), P(f, 1, v1), N, .5)
        for u in (0.02, .98): S.line(P(f, u, 0), P(f, u, 1), N, .5)
    W.done(); S.done(mat("#4a4f57", rough=.45, metal=.2)); box(x, y, H, w1 - .8, d1 - .8, 1.2, mat("#e9ecef", rough=.6), bevel=.03)
    for s in (-1, 1): cyl(x + s * 1.9, y, H + 1.2, .22, 5, mat("#e9ecef", rough=.5), verts=10, bevel=0); cyl(x + s * 1.9, y, H + 6.2, .13, 5.5, "star", verts=8, bevel=0, r2=.05)
def marina(x, y, H=24, r=3.0):
    wh = mat("#dcd6c8", rough=.75); cyl(x, y, 0, r * .62, H, mat("#5c6b7a", rough=.4), verts=24, bevel=0); n = 26
    for k in range(n):
        z = 1.4 + k * (H - 2) / n; park = k < 9; pts = []
        for a in range(64):
            t = a / 64 * 2 * math.pi; rr = r * (.94 if park else .86 + .14 * abs(math.sin(t * 8))); pts.append((x + rr * math.cos(t), y + rr * math.sin(t)))
        prism(pts, z, .3 if park else .42, wh, bevel=0)
    W = Win()
    for k in range(9, n):
        z = 1.4 + k * (H - 2) / n + .42
        for a in range(16):
            t = (a + .5) / 16 * 2 * math.pi
            if math.cos(t + math.radians(60)) < -.2: continue
            c, s = math.cos(t), math.sin(t); p = V((x + r * .7 * c, y + r * .7 * s, z)); u = V((-s, c, 0)) * .7; k0 = len(W.v); W.v += [p - u / 2, p + u / 2, p + u / 2 + V((0, 0, .42)), p - u / 2 + V((0, 0, .42))]; W.f.append((k0, k0 + 1, k0 + 2, k0 + 3))
    W.done(); cyl(x, y, H, r * .4, 2.0, wh, verts=20, bevel=.03); cyl(x, y, 0, r * 1.02, .5, wh, verts=32, bevel=.03)
def clock(x, y, z, r, face):
    o = cyl(0, 0, 0, r, .12, mat("#fdfbf3", rough=.4, emit=.35), verts=28, bevel=.02); o.location = (x, y, z); o.rotation_euler = (math.pi / 2, 0, 0) if face == "-y" else (0, math.pi / 2, 0)
    if face == "-y": box(x, y - .1, z, .14, .05, r * .75, "ink", bevel=0); box(x + r * .28, y - .1, z - .06, r * .55, .05, .13, "ink", bevel=0)
    else: box(x + .1, y, z, .05, .14, r * .75, "ink", bevel=0); box(x + .1, y + r * .28, z - .06, .05, r * .55, .13, "ink", bevel=0)
def wrigley(x, y):
    w = mat("#f4f1e8", rough=.6); W = Win()
    box(x, y, 0, 10, 7.5, 13, w, bevel=.05); W.box(x, y, 1, 10, 7.5, 11.4, .85, 1.15, fu=.45); box(x, y, 13, 10.5, 8, .6, w, bevel=.06)
    box(x, y, 13.6, 4.6, 4.6, 6.4, w, bevel=.05); W.box(x, y, 13.8, 4.6, 4.6, 3, .8, 1.15, fu=.45); box(x, y, 20, 5, 5, .5, w, bevel=.05)
    clock(x, y - 2.34, 18.3, 1.25, "-y"); clock(x + 2.34, y, 18.3, 1.25, "+x")
    for sx in (-1, 1):
        for sy in (-1, 1): cyl(x + sx * 2.1, y + sy * 2.1, 20.5, .3, 1.5, w, verts=8, bevel=0, r2=.05)
    cyl(x, y, 20.5, 1.7, 2.6, w, verts=8, bevel=.04); cyl(x, y, 23.1, 1.1, 1.6, w, verts=8, bevel=.03); cyl(x, y, 24.7, .8, 1.9, mat("#cfd6d2", rough=.5), verts=8, bevel=0, r2=.05); W.done()
    box(x + 1, y + 9.5, 0, 9, 7, 13.5, w, bevel=.05); W2 = Win(); W2.box(x + 1, y + 9.5, 1, 9, 7, 11.6, .85, 1.15, fu=.45); W2.done()
def tribune(x, y):
    s = mat("#d5cbb6", rough=.8); W = Win(); box(x, y, 0, 8, 7.5, 21, s, bevel=.05)
    for sx in range(5): box(x - 4 + sx * 2, y - 3.85, 0, .5, .4, 22, s, bevel=.03)
    for sy in range(5): box(x + 4.1, y - 3.75 + sy * 1.87, 0, .4, .5, 22, s, bevel=.03)
    W.grid((x - 4, y - 3.75, 1), (8, 0, 0), (0, 0, 19.5), 8, 17, fu=.4, fv=.55); W.grid((x + 4, y - 3.75, 1), (0, 7.5, 0), (0, 0, 19.5), 8, 17, fu=.4, fv=.55)
    cyl(x, y, 21, 2.6, 6.2, s, verts=8, bevel=.05); cyl(x, y, 27.2, 2.9, .5, s, verts=8, bevel=.04)
    for k in range(8):                                                                       # the flying buttresses around the crown
        a = (k + .5) / 8 * 2 * math.pi; cx, cy = x + 3.7 * math.cos(a), y + 3.7 * math.sin(a); box(cx, cy, 21, .55, .55, 4.2, s, bevel=.03, rot=a); cyl(cx, cy, 25.2, .32, 1.3, s, verts=6, bevel=0, r2=.03)
        o = box(0, 0, 0, 1.7, .3, .4, s, bevel=.02); o.location = (x + 3.0 * math.cos(a), y + 3.0 * math.sin(a), 25.0); o.rotation_euler = (0, .6, a); cyl(x + 2.4 * math.cos(a), y + 2.4 * math.sin(a), 27.7, .2, 1.0, s, verts=6, bevel=0, r2=.02)
    W.done()
def mart(x, y):
    s = mat(BUFF, rough=.8); W = Win(); box(x, y, 0, 21, 11, 9.5, s, bevel=.06); W.box(x, y, 1.6, 21, 11, 7.4, .8, 1.05, fu=.5, fv=.6)
    box(x, y, 9.5, 21.4, 11.4, .5, s, bevel=.05); box(x, y, 10, 17, 8, 2, s, bevel=.05); W.box(x, y, 10.1, 17, 8, 1.8, .9, .95, fu=.5)
    box(x, y - 2, 10, 7, 6.5, 5.4, s, bevel=.05); W.box(x, y - 2, 12, 7, 6.5, 3.2, .8, 1.05, fu=.5); hip(x, y - 2, 15.4, 7.2, 6.7, 1.8, mat("#8fa79a", rough=.8))
    for sx in (-1, 1): box(x + sx * 9.2, y - 4.2, 9.5, 2.6, 2.6, 2.6, s, bevel=.05); hip(x + sx * 9.2, y - 4.2, 12.1, 2.8, 2.8, 1.1, mat("#8fa79a", rough=.8))
    W.done()
def aon(x, y, H=39):
    box(x, y, 0, 7.4, 7.4, H, mat("#5b6673", rough=.35), bevel=.05); w = mat("#f1efe9", rough=.6)
    for k in range(15): u = -3.7 + 7.4 * k / 14; box(x + u, y - 3.78, 0, .27, .3, H, w, bevel=0); box(x + 3.78, y + u, 0, .3, .27, H, w, bevel=0)
    box(x, y, H, 7.8, 7.8, 1.0, w, bevel=.05); box(x, y, H - 8, 7.72, 7.72, .8, w, bevel=0); W = Win(); W.box(x, y, 2, 7.4, 7.4, H - 3, .53, 1.2, fu=.5, fv=.6, off=.04); W.done()
def regis(x, y):
    for dx, dy, n, c in ((-4.0, -.6, 4, "#8fc0cf"), (0, 0, 5, "#6fa5ba"), (4.0, .6, 6, "#5589a5")):
        m = mat(c, rough=.12, spec=.7); W = Win(); h = 7.0
        for k in range(n):
            a, b = (3.5, 4.5) if k % 2 == 0 else (4.5, 3.5); frustum(x + dx, y + dy, k * h, a, a, b, b, h, m, bevel=.02)
            for f in range(5):
                v = (f + .5) / 5; s = a + (b - a) * v; W.grid((x + dx - s / 2, y + dy - s / 2, k * h + v * h - .3), (s, 0, 0), (0, 0, .6), 5, 1, fu=.78, fv=.8, off=.12); W.grid((x + dx + s / 2, y + dy - s / 2, k * h + v * h - .3), (0, s, 0), (0, 0, .6), 5, 1, fu=.78, fv=.8, off=.12)
        W.done(); box(x + dx, y + dy, n * h, 3.0, 3.0, .7, "steel", bevel=.03)
def aqua(x, y, H=31, w=8.6, d=5.6):
    box(x, y, 0, w - .5, d - .5, H, mat("#5f8fae", rough=.12, spec=.7), bevel=.02); wh = mat("#f3f4f2", rough=.6); n = 27
    for k in range(n):
        z = 1.6 + k * (H - 2) / n; pts = []
        for s in range(4):
            L, nx, ny, x0, y0, tx, ty = ((w, 0, -1, -w / 2, -d / 2, 1, 0), (d, 1, 0, w / 2, -d / 2, 0, 1), (w, 0, 1, w / 2, d / 2, -1, 0), (d, -1, 0, -w / 2, d / 2, 0, -1))[s]
            for q in range(14): u = q / 14 * L; b = .42 * (math.sin(u * 1.25 + k * .33 + s * 2) + math.sin(u * .6 - k * .21 + s)); b *= math.sin(math.pi * q / 14); pts.append((x + x0 + tx * u + nx * (.15 + max(b, -.1)), y + y0 + ty * u + ny * (.15 + max(b, -.1))))
        prism(pts, z, .24, wh, bevel=0)
    W = Win(); W.box(x, y, 1.9, w - .5, d - .5, H - 2.2, .8, (H - 2) / n, fu=.7, fv=.5, off=.05); W.done(); box(x, y, H, w - 1.5, d - 1.5, .9, "steel", bevel=.04)
def carbide(x, y):
    g = mat("#1f3b33", rough=.5); gold = mat("gold", rough=.35, metal=.5); box(x, y, 0, 6, 6.4, 17, g, bevel=.05); box(x, y, 17, 4, 4, 5.5, g, bevel=.04); box(x, y, 22.5, 2.6, 2.6, 2.2, g, bevel=.03)
    for z, s in ((17, 6.2), (22.5, 4.2)): box(x, y, z - .3, s, s + (.4 if s > 5 else 0), .4, gold, bevel=.03)
    cyl(x, y, 24.7, 1.1, 1.8, gold, verts=8, bevel=.04, r2=.5); cyl(x, y, 26.5, .15, 2.2, gold, verts=6, bevel=0, r2=.03); W = Win(); W.box(x, y, 1.4, 6, 6.4, 15, .85, 1.2, fu=.42); W.box(x, y, 17.4, 4, 4, 4.6, .8, 1.15, fu=.42); W.done()
def crain(x, y, H=24):
    """150 N. Michigan: the slanted diamond roof, facing the park."""
    w = 7.0; hi, lo = H + 4, H - 4.5; vs = [(x - w / 2, y - w / 2, 0), (x + w / 2, y - w / 2, 0), (x + w / 2, y + w / 2, 0), (x - w / 2, y + w / 2, 0), (x - w / 2, y - w / 2, H), (x + w / 2, y - w / 2, lo), (x + w / 2, y + w / 2, H), (x - w / 2, y + w / 2, hi)]
    me = bpy.data.meshes.new("cr"); me.from_pydata(vs, [], [(0, 3, 2, 1), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7), (4, 5, 6), (4, 6, 7)]); me.update()
    from clay import _obj
    _obj(me, "cr", mat("#eef0f1", rough=.5), .03); W = Win(); W.box(x, y, 1, w, w, lo - 1.4, w, 1.15, fu=.94, fv=.5); W.done()
    S = Win(); a, b, c, d = V(vs[4]), V(vs[5]), V(vs[6]), V(vs[7])
    for k in range(9):
        t0, t1 = (k + .2) / 9, (k + .72) / 9; p = [a.lerp(b, t0), a.lerp(b, t1), c.lerp(b, t1), c.lerp(b, t0)]; n = (b - a).cross(c - a).normalized() * .08; k0 = len(S.v); S.v += [q + n for q in p]; S.f.append((k0, k0 + 1, k0 + 2, k0 + 3))
        p = [a.lerp(d, t0), a.lerp(d, t1), c.lerp(d, t1), c.lerp(d, t0)]; k0 = len(S.v); S.v += [q + V((0, 0, .1)) + n for q in p]; S.f.append((k0, k0 + 3, k0 + 2, k0 + 1))
    S.done()
def mies(x, y, H=17, w=6.2, d=4.0):
    st = mat("#1f2227", rough=.45, metal=.3); box(x, y, 1.4, w, d, H, mat("#5b6f82", rough=.1, spec=.7), bevel=.02); box(x, y, 0, w - 1.4, d - 1.2, 1.4, mat("#9fb6c6", rough=.1), bevel=.02)
    for sx in (-1, 0, 1):
        for sy in (-1, 1): box(x + sx * (w / 2 - .15), y + sy * (d / 2 - .15), 0, .28, .28, 1.4, st, bevel=0)
    W = Win(); W.box(x, y, 1.6, w, d, H - .2, .55, .75, fu=.7, fv=.66, off=.04); W.done()
    for k in range(12): box(x - w / 2 + k * w / 11, y - d / 2 - .08, 1.4, .1, .16, H, st, bevel=0)
    for k in range(8): box(x + w / 2 + .08, y - d / 2 + k * d / 7, 1.4, .16, .1, H, st, bevel=0)
    box(x, y, 1.4 + H, w + .15, d + .15, .5, st, bevel=.02)
def watertower(x, y):
    s = mat("#e3d6b4", rough=.85); box(x, y, 0, 3.6, 3.6, 2.6, s, bevel=.06); box(x, y, 2.6, 2.6, 2.6, 1.6, s, bevel=.05)
    for a, z, w in ((1.8, 0, 3.3), (1.3, 2.6, 2.4)):
        for sx in (-1, 1):
            for sy in (-1, 1): cyl(x + sx * a, y + sy * a, z, .24, w, s, verts=8, bevel=.02); cyl(x + sx * a, y + sy * a, z + w, .27, .5, s, verts=8, bevel=0, r2=.03)
    cyl(x, y, 4.2, .85, 5.6, s, verts=8, bevel=.03); cyl(x, y, 9.8, 1.15, .7, s, verts=8, bevel=.03); cyl(x, y, 10.5, .6, 1.0, mat("#8fb09f", rough=.6), verts=8, bevel=.02, r2=.1)
    box(x, y - 1.83, .1, .9, .06, 1.7, "#5b3a26", bevel=.01)
def institute(x, y):
    s = mat("#dcd3c0", rough=.8); box(x, y, 0, 15, 7, 4.6, s, bevel=.05); box(x, y, 4.6, 15.5, 7.5, .5, s, bevel=.05); box(x, y, 5.1, 12, 4.6, .9, mat("#9fb8a8", rough=.8), bevel=.04)
    box(x, y - 4.1, 0, 6, 1.6, 5, s, bevel=.05); W = Win(); W.box(x, y, 1.2, 15, 7, 2.6, 1.3, 2.6, fu=.4, fv=.75); W.done()
    for k in range(5):
        o = cyl(0, 0, 0, .55, .06, mat("#3b4652", rough=.4), verts=20, bevel=0); o.location = (x - 2.2 + k * 1.1, y - 4.93, 2.6); o.rotation_euler = (math.pi / 2, 0, 0); box(x - 2.2 + k * 1.1, y - 4.92, .8, 1.0 if False else .8, .06, 1.7, mat("#3b4652", rough=.4), bevel=0)
    for k in range(4): box(x, y - 5.2 - k * .45, 0, 6.4 + k * .3, .47, .8 - k * .2, s, bevel=.01)
    for sx in (-1, 1):                                                                       # the two bronze lions
        bz = mat("#4f8272", rough=.6); box(x + sx * 4.3, y - 5.6, 0, 1.1, 2.0, .9, s, bevel=.03); box(x + sx * 4.3, y - 5.6, 1.4, .5, 1.5, .55, bz, bevel=.15); sphere(x + sx * 4.3, y - 6.5, 2.1, .42, bz, sub=2)
        for dy in (-.55, .55): box(x + sx * 4.3, y - 5.6 + dy, .9, .4, .2, .6, bz, bevel=.03)
def headlong():
    pass
def pier(x0, y):
    """Navy Pier: head house with twin towers, the long hall with its glass vault, the wheel, and the domed ballroom at the end."""
    L = 35; br, st = mat("#a9604a", rough=.85), mat("#e6dfd0", rough=.75); box(x0 + L / 2, y, -1.0, L, 9.4, 1.0, mat("#cfc9bb", rough=.9), bevel=.06); box(x0 + L / 2, y, 0, L, 9.4, .12, mat("#d9cfb8", rough=.9), bevel=.02)
    for k in range(17):
        for s in (-1, 1): cyl(x0 + 1 + k * 2.1, y + s * 4.6, -1.0, .22, 1.0, mat("#6d5a48", rough=.9), verts=8, bevel=0)
    W = Win(); box(x0 + 3.4, y + .6, .1, 4.6, 7.4, 3.6, br, bevel=.05); W.box(x0 + 3.4, y + .6, .5, 4.6, 7.4, 2.9, .9, 1.3, fu=.5); box(x0 + 3.4, y + .6, 3.7, 4.9, 7.7, .35, st, bevel=.04)
    for s in (-1, 1): box(x0 + 3.4, y + .6 + s * 2.8, 3.7, 1.7, 1.7, 3.0, br, bevel=.04); box(x0 + 3.4, y + .6 + s * 2.8, 6.7, 2.0, 2.0, .3, st, bevel=.03); hip(x0 + 3.4, y + .6 + s * 2.8, 7.0, 2.0, 2.0, 1.3, mat("#7fa394", rough=.7))
    box(x0 + 18.5, y + 2.3, .1, 21, 3.8, 2.6, br, bevel=.04); W.grid((x0 + 8, y + .4, .5), (21, 0, 0), (0, 0, 1.9), 20, 1, fu=.55, fv=.85); box(x0 + 18.5, y + 2.3, 2.7, 21.3, 4.1, .3, st, bevel=.03)
    o = cyl(0, 0, 0, 1.75, 20.4, mat("#a9d2ea", rough=.1, spec=.7), verts=32, bevel=0); o.location = (x0 + 18.5, y + 2.3, 2.9); o.rotation_euler = (0, math.pi / 2, 0)
    for k in range(12): r = cyl(0, 0, 0, 1.82, .16, "white", verts=32, bevel=0); r.location = (x0 + 8.5 + k * 1.82, y + 2.3, 2.9); r.rotation_euler = (0, math.pi / 2, 0)
    bx = x0 + 31.4; box(bx, y, .1, 4.2, 6.6, 2.6, br, bevel=.04); cyl(bx + .4, y, 2.7, 3.0, .4, st, verts=40, bevel=.03); sphere(bx + .4, y, 3.0, 2.85, mat("#7fa394", rough=.55), sub=4, sz=.75); W.box(bx, y, .4, 4.2, 6.6, 2.1, .8, 2.1, fu=.5, fv=.8)
    for s in (-1, 1): box(bx - 1.6, y + s * 3.0, 2.7, 1.3, 1.3, 2.6, br, bevel=.03); hip(bx - 1.6, y + s * 3.0, 5.3, 1.6, 1.6, 1.1, mat("#7fa394", rough=.7))
    W.done()
    for k in range(6): lamp(x0 + 9 + k * 4, y - 4.2, h=2.6)
    crowd(x0 + 7, x0 + 34, y - 4.2, y - 1.2, 22, h=1.05, seed=9, z=.12)
    for k, c in enumerate(("#e4002b", "#41b6e6", "#f2c53d", "#2e9d57")): cyl(x0 + 21 + k * 2.1, y - 2.6, .1, .06, 1.7, "steel", verts=6, bevel=0); cyl(x0 + 21 + k * 2.1, y - 2.6, 1.7, .95, .6, mat(c, rough=.6), verts=10, bevel=0, r2=.05)
def wheel(R=6.6):
    """Hangs from its own center (the group's empty); 21 gondolas."""
    wh = mat("#f4f6f8", rough=.4); S = []
    for s in (-.55, .55):
        bpy.ops.mesh.primitive_torus_add(location=(0, s, 0), rotation=(math.pi / 2, 0, 0), major_radius=R, minor_radius=.13, major_segments=64); bpy.context.object.data.materials.append(wh)
        bpy.ops.mesh.primitive_torus_add(location=(0, s, 0), rotation=(math.pi / 2, 0, 0), major_radius=R * .72, minor_radius=.07, major_segments=48); bpy.context.object.data.materials.append(wh)
    for k in range(21):
        a = k / 21 * 2 * math.pi; o = box(0, 0, 0, R, .07, .07, wh, bevel=0); o.location = (R / 2 * math.cos(a), 0, R / 2 * math.sin(a)); o.rotation_euler = (0, -a, 0)
        g = sphere(R * 1.055 * math.cos(a), 0, R * 1.055 * math.sin(a), .56, mat("navy" if k % 3 else "star", rough=.35, emit=.12), sub=2, sy=1.25)
    o = cyl(0, 0, 0, .6, 1.9, wh, verts=20, bevel=.05); o.location = (0, 0, 0); o.rotation_euler = (math.pi / 2, 0, 0)
def wheel_legs(x, y, z, R):
    wh = mat("#dfe5ea", rough=.4)
    for s in (-1, 1):
        for q in (-1, 1):
            a, b = V((x + q * 3.6, y + s * 1.5, .1)), V((x, y + s * .9, z)); d = b - a; o = cyl(0, 0, 0, .2, d.length, wh, verts=10, bevel=0); o.location = (a + b) / 2; o.rotation_euler = d.to_track_quat("Z", "Y").to_euler()
def lighthouse(x, y):
    box(x, y, -1, 6.5, 2.6, 1.3, mat("#b7b2a8", rough=.95), bevel=.15); w = mat("#f4f6f8", rough=.5); cyl(x, y, .3, .95, 5.0, w, verts=24, bevel=.03, r2=.7); cyl(x, y, 5.3, 1.05, .25, "ink", verts=20, bevel=.02); cyl(x, y, 5.5, .55, .9, mat("#ffe9a8", rough=.3, emit=1.6), verts=16, bevel=0); cyl(x, y, 6.4, .8, .8, "star", verts=16, bevel=0, r2=.08)
    for s in (-1, 1): box(x + s * 2.0, y, .3, 1.5, 1.7, 1.2, w, bevel=.03); hip(x + s * 2.0, y, 1.5, 1.8, 2.0, .8, mat("star", rough=.7))
    for k in range(9): box(x - 6 - k * 2.0, y - .3 * math.sin(k), -1, 1.9, 1.5, .75 + .1 * (k % 2), mat("#aaa59b", rough=.95), bevel=.2)
def fountain(x, y):
    p, w = mat("#d9b9a6", rough=.7), mat("#9fd0ea", rough=.1, spec=.7); cyl(x, y, 0, 6.2, .5, p, verts=48, bevel=.05); cyl(x, y, .5, 5.8, .06, w, verts=48, bevel=0)
    for r, z in ((2.6, 1.5), (1.7, 2.5), (.95, 3.3)): cyl(x, y, .4, r * .45, z, p, verts=20, bevel=0); cyl(x, y, z, r, .35, p, verts=32, bevel=.05, r2=r * 1.08); cyl(x, y, z + .33, r * .95, .05, w, verts=32, bevel=0)
    for k in range(4): a = k * math.pi / 2 + .78; sphere(x + 4.2 * math.cos(a), y + 4.2 * math.sin(a), .85, .4, mat("#5d9484", rough=.5), sub=2, sx=1.6)
def jets(x, y):
    j = mat("#eaf6fd", rough=.2, alpha=.75, emit=.25); cyl(x, y, 3.6, .16, 4.2, j, verts=8, bevel=0, r2=.32)
    for k in range(12): a = k / 12 * 2 * math.pi; o = cyl(0, 0, 0, .07, 3.0, j, verts=6, bevel=0, r2=.13); o.location = (x + 3.6 * math.cos(a), y + 3.6 * math.sin(a), 1.7); o.rotation_euler = (0, -.62, a)
def bridge(x, y, L, w, along="y", houses=False, z=1.1):
    """A red-brown Chicago bascule bridge over the river, trusses along both sides."""
    m = mat(BRIDGE, rough=.65); rot = math.pi / 2 if along == "y" else 0
    def b(u, v, zz, a, c, h, mm, bev=.03): box(x + (u if along == "x" else v), y + (v if along == "x" else u), zz, a if along == "x" else c, c if along == "x" else a, h, mm, bevel=bev)
    b(0, 0, z - .5, L, w, .4, m); b(0, 0, z - .1, L, w - .6, .12, mat(ASPHALT, rough=.9))
    n = 8
    for s in (-1, 1):
        b(0, s * w / 2, z - .7, L, .22, .8, m); b(0, s * w / 2, z + .75, L, .16, .14, m)
        for k in range(n + 1): b(-L / 2 + L * k / n, s * w / 2, z, .14, .14, .8, m, 0)
    if houses:
        for u in (-1, 1):
            for v in (-1, 1): b(u * (L / 2 + .4), v * (w / 2 + .9), 0, 1.7, 1.7, 3.0, mat(STONE, rough=.75)); X, Y = (x + v * (w / 2 + .9), y + u * (L / 2 + .4)) if along == "y" else (x + u * (L / 2 + .4), y + v * (w / 2 + .9)); hip(X, Y, 3.0, 2.0, 2.0, .9, mat("#7fa394", rough=.7))
def elev(pts, z=5.2, w=3.5):
    """The L at city scale: a dark steel deck with two tracks on bents; pts is a polyline."""
    m = mat("steel", rough=.6); r = mat("#8a9099", rough=.4, metal=.4)
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        L = math.hypot(x1 - x0, y1 - y0); a = math.atan2(y1 - y0, x1 - x0); cx, cy = (x0 + x1) / 2, (y0 + y1) / 2; nx, ny = -math.sin(a), math.cos(a)
        box(cx, cy, z, L + .3, w, .55, m, bevel=.03, rot=a)
        for s in (-1, 1): box(cx + nx * s * w / 2, cy + ny * s * w / 2, z + .3, L + .3, .16, .75, m, bevel=0, rot=a)
        for s in (-1.25, -.45, .45, 1.25): box(cx + nx * s, cy + ny * s, z + .55, L + .2, .08, .08, r, bevel=0, rot=a)
        for k in range(max(1, int(L / 5.5)) + (0 if L < 5 else 1)):
            t = k * 5.5 + 1.2
            if t > L: break
            bx, by = x0 + math.cos(a) * t, y0 + math.sin(a) * t
            for s in (-1, 1): box(bx + nx * s * w * .43, by + ny * s * w * .43, 0, .3, .3, z, m, bevel=0)
            box(bx, by, z - .35, .3, w * .95, .35, m, bevel=0, rot=a)
def station(x, y, L=11, z=5.2, along="x"):
    w = mat("#b89a78", rough=.9); nv = mat("navy", rough=.5)
    for s in (-1, 1):
        for q, (zz, th, d, mm) in enumerate(((z + .5, .22, 1.7, w), (z + 2.9, .14, 1.9, nv))): c = s * 2.7; box(x + (0 if along == "x" else c), y + (c if along == "x" else 0), zz, L if along == "x" else d, d if along == "x" else L, th, mm, bevel=.02)
        for k in range(5): u, c = -L / 2 + .6 + k * (L - 1.2) / 4, s * 3.2; box(x + (u if along == "x" else c), y + (c if along == "x" else u), 0, .16, .16, z + 2.9, "steel", bevel=0)

def ballpark(x, y, R=9.0):
    """The old North Side ballpark: home plate at the lower left, ivy on the outfield wall, the green hand-turned scoreboard."""
    gr, dirt = mat("#7fb069", rough=.95), mat("#b98a5e", rough=.95); cyl(x, y, 0, R + 3.6, .1, mat("curb", rough=.85), verts=64, bevel=0); cyl(x, y, .02, R, .16, gr, verts=64, bevel=0)
    for k in range(5): box(x + 1.5, y - 6 + k * 3, .12, 13 - abs(k - 2) * 2, 1.5, .08, mat("#8fbe78", rough=.95), bevel=0, rot=0)
    hx, hy = x - 5.2, y - 5.2; q = 5.0
    box(hx + q * .7, hy + q * .7, .14, q * 1.5, q * 1.5, .1, dirt, bevel=.02); box(hx + q * .62 + .3, hy + q * .62 + .3, .16, q * .82, q * .82, .1, gr, bevel=.02); cyl(hx + q * .64 + .3, hy + q * .64 + .3, .2, .55, .1, dirt, verts=16, bevel=0)
    for dx, dy in ((0, 0), (q, 0), (q, q), (0, q)): box(hx + .6 + dx, hy + .6 + dy, .22, .35, .35, .08, "white", bevel=0, rot=0)
    st = [mat(c, rough=.8) for c in ("#5f8f7a", "#4f7f6b", "#6d9c86")]; cr = mat("#e9e6dc", rough=.8)
    for k in range(26):                                                                      # grandstand wraps home plate
        a = math.radians(140 + k * 170 / 25); c, sn = math.cos(a), math.sin(a)
        for t in range(3): r = R + .3 + t * 1.05; box(x + r * c, y + r * sn, 0, 1.05, r * .125, 1.0 + t * .95, st[(k + t) % 3], bevel=.02, rot=a)
        if k % 5 == 0: cyl(x + (R + 3.2) * c, y + (R + 3.2) * sn, 0, .12, 5.2, "steel", verts=6, bevel=0)
        r = R + 2.5; box(x + r * c, y + r * sn, 4.9, 2.4, (r) * .125, .16, cr, bevel=0, rot=a)
    for k in range(20): a = math.radians(-50 + k * 190 / 19); r = R + .1; box(x + r * math.cos(a), y + r * math.sin(a), 0, .4, r * .185, 1.15, mat("#5f8f4e" if k % 2 else "#547f45", rough=.95), bevel=.05, rot=a)
    a = math.radians(48); c, sn = math.cos(a), math.sin(a); bx, by = x + (R + 2.0) * c, y + (R + 2.0) * sn
    for t in range(3): r = R + 1.0 + t * .7; [box(x + r * math.cos(math.radians(g)), y + r * math.sin(math.radians(g)), 0, .7, r * .13, .9 + t * .5, st[1], bevel=0, rot=math.radians(g)) for g in range(14, 86, 7)]
    box(bx, by, 1.5, .8, 5.0, 3.4, mat("#1f5a43", rough=.6), bevel=.05, rot=a); o = cyl(0, 0, 0, .55, .12, mat("#fdfbf3", rough=.4, emit=.3), verts=20, bevel=0); o.location = (bx - .45 * c, by - .45 * sn, 5.4); o.rotation_euler = (0, math.pi / 2, a)
    box(bx, by, 4.9, .5, 1.4, 1.2, mat("#1f5a43", rough=.6), bevel=.04, rot=a); S = Win(); u, n = V((-sn, c, 0)), V((-c, -sn, 0)); S.grid(V((bx, by, 1.8)) - u * -2.3 + n * .42, u * -4.6, V((0, 0, 2.7)), 9, 5, fu=.5, fv=.45, off=.04); S.done(mat("#dfe7dc", rough=.6))
    for g in (100, 160, 215, 262, 310): a = math.radians(g); lx, ly = x + (R + 3.4) * math.cos(a), y + (R + 3.4) * math.sin(a); cyl(lx, ly, 0, .14, 8.4, "steel", verts=8, bevel=0); box(lx, ly, 8.2, 1.9, .3, 1.1, mat("#fff4d6", rough=.3, emit=.7), bevel=.02, rot=a + math.pi / 2)
def theatre(x, y):
    """The Chicago Theatre: a cream arch over a red marquee, the tall upright sign lit with bulbs (no lettering)."""
    c, r, bulb = mat("#e8d9b5", rough=.7), mat("#c4161c", rough=.45), mat("#ffe9a8", rough=.3, emit=1.4); W, D, H = 7.4, 9.0, 9.4; y0 = y - D / 2
    box(x, y, 0, W, D, H, c, bevel=.05); box(x, y0 + .4, H, W + .3, 1.0, .5, c, bevel=.04); box(x, y0 + .4, H + .5, 3.4, .8, .8, c, bevel=.04); box(x, y + 1.6, H, 5.6, 5.4, 1.6, mat("#b9ad94", rough=.8), bevel=.05)
    box(x, y0 - .05, 3.4, 4.6, .12, 2.4, mat("#3f5f82", rough=.2, spec=.6), bevel=0); o = cyl(0, 0, 0, 2.3, .12, mat("#3f5f82", rough=.2, spec=.6), verts=40, bevel=0); o.location = (x, y0 - .02, 5.8); o.rotation_euler = (math.pi / 2, 0, 0)
    for k in range(13): a = math.pi * k / 12; box(x + 2.55 * math.cos(a), y0 - .12, 5.8 + 2.55 * math.sin(a) - .2, .5, .3, .42, c, bevel=.02)
    for u in (-1.15, 0, 1.15): box(x + u, y0 - .13, 3.4, .14, .1, 4.4 - abs(u) * .4, c, bevel=0)
    W2 = Win(); W2.box(x, y, 1, W, D, H - 2, 1.5, 1.9, fu=.4, skip=lambda i, j: False); W2.done() if False else None
    box(x, y0 - 1.1, 2.5, 6.2, 2.2, .9, r, bevel=.05); box(x, y0 - 2.23, 2.62, 5.8, .05, .62, "#fbf7ea", bevel=0); box(x, y0 - 1.2, .1, 5.6, .5, 2.2, mat("#2f4a63", rough=.2), bevel=.02)
    box(x + 4.1, y0 - .9, 3.6, .5, 1.5, 7.4, r, bevel=.05); box(x + 4.1, y0 - .9, 11, .7, 1.8, .4, r, bevel=.04)
    for k in range(13):
        for d in (-1.6, -.2): sphere(x + 4.4, y0 + d, 3.9 + k * .56, .11, bulb, sub=1)
        sphere(x + 4.1, y0 - 1.72, 3.9 + k * .56, .11, bulb, sub=1)
    for k in range(16): sphere(x - 2.9 + k * .39, y0 - 2.25, 2.5, .1, bulb, sub=1); sphere(x - 2.9 + k * .39, y0 - 2.25, 3.42, .1, bulb, sub=1)

def bowl(x, y):
    """Soldier Field: the two classical colonnades with the newer glass bowl between them (no team marks)."""
    st, sl, gl = mat("#e2dac8", rough=.8), mat("#c7ccd1", rough=.5), mat("#86aac4", rough=.15, spec=.7); box(x, y, 0, 15, 20, .9, st, bevel=.06); box(x, y, .9, 6.6, 12.4, .1, mat("#6fa860", rough=.95), bevel=0)
    for k in range(11): box(x, y - 5.5 + k * 1.1, 1.0, 5.6, .09, .03, "white", bevel=0)
    n = 40
    for k in range(n):
        a = 2 * math.pi * k / n; c, sn = math.cos(a), math.sin(a); side = abs(c) ** .7
        for t in range(4): rx, ry = 4.0 + t * .72, 6.9 + t * .62; box(x + rx * c, y + ry * sn, .9, .85, 1.35, .7 + t * (.75 + .55 * side), mat(("#aeb9c4", "#9fabb8")[(k + t) % 2], rough=.7), bevel=0, rot=math.atan2(sn * rx, c * ry))
        if abs(c) > .45: rx, ry = 7.0, 8.9; box(x + rx * c, y + ry * sn, 1, .3, 1.55, 5.6, gl, bevel=0, rot=math.atan2(sn * rx, c * ry)); box(x + (rx + .1) * c, y + ry * sn, 6.5, .7, 1.6, .3, sl, bevel=0, rot=math.atan2(sn * rx, c * ry))
    for s in (-1, 1):
        box(x + s * 8.6, y, 0, 2.6, 13.5, 2.0, st, bevel=.04); box(x + s * 8.6, y, 4.9, 2.7, 13.7, .7, st, bevel=.04)
        for k in range(12): [cyl(x + s * 8.6 + q, y - 6.3 + k * 1.145, 2.0, .24, 2.9, st, verts=10, bevel=0) for q in (-.85, .85)]
        for e in (-1, 1): box(x + s * 8.6, y + e * 7.4, 0, 2.9, 1.8, 6.0, st, bevel=.05)
def fieldmuseum(x, y):
    s = mat("#efe9db", rough=.75); box(x, y, 0, 13, 7, 3.6, s, bevel=.05); box(x, y, 3.6, 13.4, 7.4, .4, s, bevel=.04); box(x, y, 4.0, 8, 5.6, 1.1, s, bevel=.04); box(x, y, 5.1, 7.4, 5.0, .3, mat("#9fb8a8", rough=.8), bevel=.03)
    for yy in (-1,): 
        box(x, y - 4.3, 0, 5.4, 1.8, .9, s, bevel=.03); box(x, y - 4.2, 3.9, 5.4, 1.6, .5, s, bevel=.03); o = gable(x, y - 4.2, 4.4, 5.4, 1.6, 1.1, s); [cyl(x - 2.3 + k * .92, y - 4.75, .9, .2, 3.0, s, verts=10, bevel=0) for k in range(6)]
    for k in range(9): cyl(x + 6.62, y - 3 + k * .75, .6, .14, 2.9, s, verts=8, bevel=0)
    W = Win(); W.box(x, y, .9, 13, 7, 2.4, 1.1, 2.4, fu=.4, fv=.8); W.done()
def shedd(x, y):
    s = mat("#efe9db", rough=.75); cyl(x, y, 0, 4.0, 2.6, s, verts=8, bevel=.05); cyl(x, y, 2.6, 2.6, 1.4, s, verts=8, bevel=.05); cyl(x, y, 4.0, 2.7, 1.4, mat("#7fa394", rough=.7), verts=8, bevel=.03, r2=.5)
    for k in range(4): a = k * math.pi / 2; box(x + 4.2 * math.cos(a), y + 4.2 * math.sin(a), 0, 2.4, 2.6, 2.7, s, bevel=.04, rot=a)
def adler(x, y):
    s = mat("#a79c93", rough=.7)
    for r, h in ((3.2, 1.3), (2.5, 2.4), (1.9, 3.1)): cyl(x, y, 0, r, h, s, verts=12, bevel=.04)
    sphere(x, y, 3.0, 1.75, mat("#6f8f86", rough=.45), sub=3, sz=.85)
def board_of_trade(x, y):
    s = mat("#cfc7b6", rough=.75); W = Win(); box(x, y, 0, 7, 5.6, 9, s, bevel=.05); W.box(x, y, 1, 7, 5.6, 7.6, .7, 1.05, fu=.42); box(x, y + .4, 9, 5, 4.4, 5, s, bevel=.05); W.box(x, y + .4, 9.1, 5, 4.4, 4.6, .7, 1.05, fu=.42); box(x, y + .6, 14, 3.4, 3.2, 3.6, s, bevel=.04); W.box(x, y + .6, 14.1, 3.4, 3.2, 3.2, .7, 1.05, fu=.42); W.done()
    frustum(x, y + .6, 17.6, 3.6, 3.4, .3, .3, 2.6, mat("#7d8a86", rough=.5)); cyl(x, y + .6, 20.0, .16, 1.5, mat("#dfe5ea", rough=.3, metal=.5), verts=8, bevel=0, r2=.08)

# ---------- the ground plan: Chicago's own geography, 1 unit = 22 m from State and Madison, squeezed 40% north of the river
# and south of Van Buren so more of it fits on a round board ----------
from shapely.geometry import Polygon, LineString, Point, MultiPolygon, box as sbox
from shapely.ops import unary_union
CX, CY, RAD = 9.0, -4.0, 88.0
DISK = Point(CX, CY).buffer(RAD, 96)
COAST = [(50, -110), (50, -80), (55, -74), (55, -66), (47, -58), (47, -53), (62, -58), (68, -62), (68, -55), (52, -47), (46.5, -42), (46.5, 18), (54, 20.5), (57, 25.3), (57, 31.2), (55, 37), (55, 46), (49, 48.5), (48, 53), (48, 66), (40, 71), (31, 76), (22, 90), (22, 110)]
RIVER = LineString([(62, 28.6), (30, 28.4), (6, 28.8), (-14, 28.0), (-30, 27.4), (-39, 27.6)]); SOUTH = LineString([(-39.5, 29.5), (-40, 10), (-40, -34), (-42, -56), (-50, -78), (-56, -95)]); NORTH = LineString([(-39, 27), (-43, 36), (-50, 47), (-58, 58), (-64, 72), (-70, 90)])
LAND = Polygon(COAST + [(-120, 110), (-120, -110)]).intersection(DISK); WET = unary_union([RIVER.buffer(2.9, cap_style=2), SOUTH.buffer(2.7), NORTH.buffer(2.3)]); DRY = LAND.difference(WET)
LOOP = (-23.6, -26.0, 6.4, 19.5)        # Wells, Van Buren, Wabash, Lake
LSD = LineString([(43.5, -110), (43.5, -80), (42.6, -66), (42.4, 20), (45, 28), (45, 46), (44.4, 64), (36, 70), (26, 77), (18, 95)])
MICH = LineString([(12.6, -95), (12.6, 26), (13.6, 33), (13.6, 72), (18, 80)]); STATE = LineString([(-1, -95), (-1, 95)]); KENN = LineString([(-49.5, -95), (-49.5, 14), (-51, 30), (-60, 45), (-72, 60), (-90, 80)]); MILW = LineString([(-46, 33), (-62, 42), (-95, 62)])
SPOT = {}
def poly(g, z, h, m, bevel=0):
    """A flat piece of any outline, holes and all."""
    m = mat(m, rough=.95) if isinstance(m, str) else m
    for q in (g.geoms if hasattr(g, "geoms") else [g]):
        if q.is_empty or q.geom_type != "Polygon" or q.area < .05: continue
        bm = bmesh.new(); edges = []
        for ring_ in [q.exterior] + list(q.interiors):
            vs = [bm.verts.new((x, y, z + h)) for x, y in list(ring_.coords)[:-1]]; edges += [bm.edges.new((a, b)) for a, b in zip(vs, vs[1:] + vs[:1])]
        bmesh.ops.triangle_fill(bm, use_beauty=True, use_dissolve=False, edges=edges); top = list(bm.faces)
        r = bmesh.ops.extrude_face_region(bm, geom=top); bmesh.ops.translate(bm, vec=(0, 0, -h), verts=[v for v in r["geom"] if isinstance(v, bmesh.types.BMVert)]); bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
        me = bpy.data.meshes.new("poly"); bm.to_mesh(me); bm.free(); from clay import _obj; _obj(me, "poly", m, bevel)
import bmesh
def on(x, y, pad=0): return DRY.buffer(-pad).contains(Point(x, y))
GX = (-83, -66); GY = (-92, -80, -68, -56, -44, -32, -20, -8, 4, 16, 28, 40, 52, 64)
def land():
    disk = lambda r, z, h, m, b: cyl(CX, CY, z, r, h, m, verts=160, bevel=b)
    disk(RAD + 2.2, -5.2, 3.6, mat("#c9a27a", rough=.6), .5); disk(RAD + 2.2, -1.75, .5, mat("#d9b58c", rough=.55), .2); disk(RAD + .2, -1.3, .6, mat(WATER, rough=.13, spec=.7), .05)     # a round wooden toy board
    poly(DRY, -1.2, 1.18, mat("#cfc9bb", rough=.9)); inner = DRY.buffer(-.45)
    west = inner.intersection(Polygon([(-120, -110), (-42.7, -110), (-42.7, 27), (-52, 47), (-75, 95), (-120, 95)]).union(sbox(-60, -110, 27.0, -51.5).difference(sbox(15.6, -63, 41, -40)))); down = inner.difference(west); poly(down, -.05, .1, "#dedfd9"); poly(west, -.05, .1, GRASS)
    # parks: Grant Park and Millennium Park, Museum Campus, the lakefront north of Oak Street
    park = unary_union([sbox(15.6, -41, 40.2, 9.5), Polygon([(16, -62), (40, -62), (40, -43), (16, -43)]), Polygon([(45.4, -56), (45.4, -48), (52, -49), (67, -56), (67, -61), (60, -58)]), sbox(28, -78, 53, -62)]).intersection(inner); poly(park, .02, .1, "#a5c78b")
    beach = Polygon([(46.4, 52), (50.6, 52), (50.6, 66.5), (41, 72.8), (32, 78), (30.4, 76), (39, 70.4), (46.4, 65)]).intersection(DISK); poly(beach, -1.2, 1.12, "#efe5cc")
    # streets as one shape, so crossings are clean
    S = [LSD.buffer(1.75), MICH.buffer(1.35), STATE.buffer(.95), KENN.buffer(2.2), MILW.buffer(1.0)]
    S += [LineString([(x, -95), (x, 95)]).intersection(west).buffer(.95, cap_style=2) for x in GX] + [LineString([(-110, y), (26, y)]).intersection(west).buffer(1.05, cap_style=2) for y in GY]
    S += [LineString([(x, -95), (x, 95)]).intersection(sbox(-36.5, -60, 12, 72)).buffer(.8, cap_style=2) for x in (-31.6, -23.6, -12.0, 6.4)] + [LineString([(-36.8, y), (12.6, y)]).buffer(.8, cap_style=2) for y in (-52, -39, -26, -14, -3.4, 7.2 - 6 + .2, 19.5, 40.5, 51.5, 62.5)]
    S += [LineString([(12.6, -14), (43, -14)]).buffer(.9), LineString([(12.6, -39), (43, -42)]).buffer(.9), LineString([(12.6, 10.6), (43, 10.6)]).buffer(.9), LineString([(13.6, 40.5), (45, 40.5)]).buffer(.8), LineString([(13.6, 51.5), (44.6, 51.5)]).buffer(.8), RIVER.parallel_offset(4.0, "left").buffer(.8).intersection(sbox(-37, 20, 46, 28))]
    R = unary_union(S).intersection(inner); poly(R, .03, .12, ASPHALT); poly(R.buffer(.42).intersection(inner).difference(R), .03, .17, "curb")
    for L, w in ((LSD, 0), (MICH, 0), (KENN, 0)):
        d = 1.0
        while d < L.length:
            a, b = L.interpolate(d), L.interpolate(d + 1.0); d += 2.6
            if on(a.x, a.y, .6): box((a.x + b.x) / 2, (a.y + b.y) / 2, .15, 1.0, .1, .01, "white", bevel=0, rot=math.atan2(b.y - a.y, b.x - a.x))

KIND = {}
def kind(name, fn):
    """Neighborhood houses: each kind is built once and stamped."""
    before = set(bpy.data.objects); fn(); c = bpy.data.collections.new("k_" + name)
    for o in [o for o in bpy.data.objects if o not in before]:
        for q in list(o.users_collection): q.objects.unlink(o)
        c.objects.link(o)
    KIND[name] = c
def stamp(name, x, y, s=.6):
    e = bpy.data.objects.new("i_" + name, None); e.instance_type = "COLLECTION"; e.instance_collection = KIND[name]; e.location = (x, y, .1); e.scale = (s, s, s); bpy.context.scene.collection.objects.link(e); return e
def small(fn, x, y, s): e = group(fn); e.location = (x, y, .08); e.scale = (s, s, s); return e

def city():
    random.seed(7); land(); import clay; clay.PS[0] = .95; rnd = random.Random(5)
    # the Loop, inside the L
    small(lambda: city_hall(0, -5.2, W=14.0, D=10.4), -17.6 + .2, 13.2, .62); SPOT["budget"] = (-17.4, 12.4, 6)
    board_of_trade(-12.0, -21.6); small(lambda: theatre(0, 0), 2.6, 14.6, .72)
    F = [(-6.6, 14.6, 5, 4.6, 9, "#3b3f45", .7, .6), (-20.2, 5.4 - 1, 4, 3.6, 11, "#b98a6e", .5, .55), (-7.0, 5.0 - .4, 5.2, 4.4, 14, "#8fa9b8", .85, .7), (2.4, 4.6, 4.2, 4.2, 9, "#e2dccd", .5, .55), (-18.6, -1.2, 5, 2.8, 8, "#cfc6b4", .5, .55), (-6.6, -.9, 5, 3.2, 10, "#c9a58c", .5, .55), (2.6, -.9, 4.2, 3.2, 8, "#a65a42", .5, .55),
         (-18.4, -8.6, 5.4, 5.6, 15, "#7f97a8", .85, .7), (-6.6, -8.6, 5, 5.4, 18, "#d8cbb0", .5, .55), (2.6, -8.6, 4.4, 5.6, 10, "#b98a6e", .5, .55), (-19.6, -20, 3.6, 5.4, 8, "#a65a42", .5, .55), (-5.4, -20, 5, 5.6, 9, "#cfc6b4", .5, .55), (2.6, -20, 4.2, 5.8, 6, "#a65a42", .5, .55)]
    for x, y, w, d, h, c, fu, fv in F: office(x, y, w, d, h, c, fu=fu, fv=fv, cw=.95, ch=1.2, crown="stone" if c in ("#a65a42", "#b98a6e") else None, rough=.25 if fu > .8 else .75)
    # west of Wells to the river
    willis(-31.6 + 3.4, -15.6 + 2, t=2.35, FH=.385) if False else willis(-28.0, -8.6, t=2.2, FH=.385)
    for x, y, w, d, h, c, fu in ((-27.6, 11.8, 4.6, 5.4, 13, "#6f8ea6", .88), (-34.4, 11.4, 3.2, 6, 17, "#5d7f9c", .88), (-34.4, 2.0, 3.0, 6, 11, "#cfd6da", .6), (-34.4, -8.4, 3.0, 7, 15, "#a4bccb", .85), (-27.6, -20, 4.8, 5.6, 9, "#b98a6e", .5), (-34.4, -20, 3.2, 6, 12, "#d8cbb0", .5), (-34.4, 22.0, 3.2, 3.0, 12, "#7fb0a0", .85), (-28, 22.0, 5, 2.6, 7, "#e2dccd", .5)): office(x, y, w, d, h, c, fu=fu, fv=.7 if fu > .8 else .55, cw=.95, ch=1.2, rough=.2 if fu > .8 else .75)
    # Michigan Avenue wall and the towers east of it, south bank
    for y, h, c in ((-33, 6, "#a65a42"), (-22.4, 8, "#d8cbb0"), (-18.6 + .5, 6.4, "#b98a6e"), (-10.2, 9, "#e2dccd"), (-6.4 + .3, 7, "#c9a58c"), (2.9, 8, "#cfc6b4")): office(9.5, y, 3.2, 3.3, h, c, cw=.8, ch=1.05, crown="stone")
    small(lambda: crain(0, 0, H=22), 9.4, 14.6, .62) if False else crain(16.6, 14.8, H=15); small(lambda: carbide(0, 0), 9.4, 23.0, .66); small(lambda: aon(0, 0, H=38), 24.0, 15.4, .72); small(lambda: aqua(0, 0), 31.6, 20.6, .7); small(lambda: regis(0, 0), 38.0, 23.6, .72)
    office(17.2, 22.6, 4, 3.4, 12, "#3b3f45", fu=.7, fv=.6, cw=.9, ch=1.1); office(24.6, 22.8, 4, 3.2, 10, "#e2dccd", cw=.9, ch=1.1); office(31.4, 14.0, 4, 3.6, 13, "#8fa9b8", fu=.85, fv=.7, cw=.9, ch=1.1, rough=.2)
    for x, y, h, c in ((-4.4, 23.4, 9, "#cfd6da"), (3.0, 23.2, 7, "#b98a6e"), (-12.4 - 2, 23.4, 11, "#8fa9b8"), (-20.4 + .4, 23.2, 8, "#d8cbb0")): office(x, y, 4.4, 2.8, h, c, cw=.9, ch=1.1)
    # Grant Park
    small(lambda: institute(0, 0), 18.6, -5.6, .72).rotation_euler = (0, 0, math.pi / 2 * 0); small(lambda: fountain(0, 0), 29.6, -27.0, .82)
    box(28.8, 4.0, .1, 9, 5.4, .06, mat("#cfe0bd", rough=.95), bevel=0)
    for k in range(5): o = box(0, 0, 0, .9 + .3 * (k % 2), .12, 2.6 - abs(k - 2) * .3, mat("#cfd6dc", rough=.2, metal=.7), bevel=.05); o.location = (25.4 + k * 1.6, 7.6, 1.0); o.rotation_euler = (-.5, .25 * (k - 2), 0)
    PX, PY = 31.4, -8.0 + .2; box(PX, PY, .1, 8.6, 8.8, .14, mat("curb", rough=.85), bevel=.03); SPOT["pensions"] = (PX, PY, 4)
    for k, n in enumerate((6, 5, 7, 4)): small(lambda n=n: (tube(0, 0), coins(0, 0, n, r=1.55, z=.55), ring(0, 0, 10.2)), PX - 2.05 + (k % 2) * 4.1, PY - 2.1 + (k // 2) * 4.2, .84)
    for x, y in [(16.8 + 2.3 * k, yy) for k in range(10) for yy in (-15.9, -12.2, -37.4, 9.0)] + [(xx, -36 + 2.4 * k) for k in range(8) for xx in (17.0, 22.6, 36.8, 39.6)] + [(xx, -11 + 2.3 * k) for k in range(9) for xx in (39.6, 25.2)] + [(17 + rnd.random() * 22, -60 + rnd.random() * 16) for _ in range(34)] + [(30 + rnd.random() * 22, -77 + rnd.random() * 14) for _ in range(20)]:
        if on(x, y, .8) and LSD.distance(Point(x, y)) > 2.6 and not (30.5 < x < 53 and -76 < y < -53) and MICH.distance(Point(x, y)) > 2: tree(x, y, .42 + .12 * rnd.random(), z=.1)
    crowd(23, 37, -34.2, -20.4, 34, h=.9, seed=6, z=.12); crowd(24.5, 33, 1.6, 6.2, 22, h=.9, seed=7, z=.14); crowd(14.4, 15.4, -36, 9, 18, h=.9, seed=11, z=.18)
    # South Loop: low brick
    for x, y, w, d, h, c in ((-31, -32.4, 5.6, 7, 6, "#a65a42"), (-18, -32.6, 6.4, 6.6, 7, "#b98a6e"), (-6.4, -32.6, 5.6, 6.6, 5, "#cfc6b4"), (2.6, -32.6, 4.4, 6.6, 7, "#a65a42"), (-31, -45.6, 5.4, 6.4, 5, "#d8cbb0"), (-18, -45.6, 6.4, 6.4, 6, "#a65a42"), (-6.4, -45.6, 5.6, 6.4, 8, "#c9a58c"), (2.6, -45.6, 4.4, 6.4, 5, "#b98a6e"), (9.6, -45.8, 3.4, 6.4, 7, "#d8cbb0")): office(x, y, w, d, h, c, cw=.95, ch=1.2, crown="stone"); tank(x + w * .22, y + 1, h + .45, .7) if h % 2 else None
    # Museum Campus and Soldier Field
    small(lambda: fieldmuseum(0, 0), 36.2, -56.6, .82); small(lambda: shedd(0, 0), 49.6, -52.4, .62); small(lambda: adler(0, 0), 64.4, -58.6, .72); small(lambda: bowl(0, 0), 35.4, -70.6, .74); SPOT["bears"] = (35.4, -70.6, 3)
    # north bank
    small(lambda: mart(0, 0), -27.0, 35.4, .78); small(lambda: marina(0, 0), -5.0, 34.6, .86); small(lambda: marina(0, 0), .8, 35.2, .86) if False else small(lambda: marina(0, 0), 1.4 + .9, 35.2, .8)
    small(lambda: wrigley(0, 0), 9.0, 34.4, .72) if False else small(lambda: wrigley(0, 0), 18.2, 34.0, .66); small(lambda: tribune(0, 0), 19.0, 44.6, .8)
    small(lambda: hancock(0, 0, H=43), 20.6, 67.0, .8); small(lambda: watertower(0, 0), 10.2, 58.0, .8); small(lambda: mies(0, 0), 38.6, 64.6, .8); small(lambda: mies(0, 0, H=15), 34.0, 60.0, .8)
    N = [(-13.8, 35, 4.6, 5, 12, "#cfd6da", .6), (-31.4 + 3.4, 45.8, 6, 6, 8, "#a65a42", .5), (-17.8, 45.8, 7, 6, 13, "#d8cbb0", .5), (-6.4, 45.8, 5.6, 6, 16, "#8fa9b8", .85), (5.6, 45.8, 6.4, 6, 11, "#c9a58c", .5), (-17.8, 56.8, 7, 6, 9, "#b98a6e", .5), (-6.4, 56.8, 5.6, 6, 12, "#cfc6b4", .5), (3.4, 56.8, 4.4, 5, 17, "#a4bccb", .85), (-28, 56.8, 6, 6, 6, "#a65a42", .5),
         (28.6, 35, 6, 4.6, 13, "#7f9fb6", .85), (37.8, 35.4, 5, 4.6, 17, "#cfd6da", .6), (29.0, 46, 6, 6, 15, "#e2dccd", .5), (38.4, 46, 5.4, 6, 11, "#8fa9b8", .85), (21.6, 56.8 - .6, 6, 5, 11, "#d8cbb0", .5), (29.4 - .4, 56.4, 4.6, 5, 14, "#7f97a8", .85), (38.8, 56.0, 5, 5, 12, "#c9bfae", .5), (-17.8, 67.6, 7, 5, 7, "#a65a42", .5), (-6.4, 67.6, 5.6, 5, 9, "#d8cbb0", .5), (4.6, 67.6, 5.6, 5, 12, "#cfc6b4", .5), (-28, 67.4, 5, 4.6, 5, "#b98a6e", .5)]
    for x, y, w, d, h, c, fu in N:
        if on(x, y, 3): office(x, y, w, d, h, c, fu=fu, fv=.7 if fu > .8 else .55, cw=.95, ch=1.2, crown="stone" if c in ("#a65a42", "#b98a6e") else None, rough=.2 if fu > .8 else .75); tank(x - 1.2, y + 1.2, h + .45, .75) if c == "#a65a42" else None
    return more(rnd)
PX0, PYY = 54.6, 41.6
def more(rnd):
    import clay
    e = group(lambda: (pier(0, 0), wheel_legs(13.2, -2.4, 8.2, 6.6))); e.location = (PX0, PYY, 0); e.scale = (.86,) * 3
    small(lambda: lighthouse(0, 0), 84.0, 21.0, .85)
    # bridges on the real streets
    for x in (-23.6 - .0, -12.0, -1.0, 13.0): bridge(x, 28.4, 7.4, 2.5 if x != 13 else 3.2, "y", houses=x == 13)
    bridge(45, 28.6, 7.6, 3.6, "y")
    for y in (-52, -39, -26, -14, 1.4): x = -40.0 if y > -36 else -40.9 if y > -45 else -41.7; bridge(x, y, 7.4, 2.4, "x")
    # the L: the Loop, Lake Street west, the Brown Line north past the Mart, the South Side line
    x0, y0, x1, y1 = LOOP; w = 2.9; z = 4.4
    elev([(x0, y0), (x1, y0), (x1, y1), (x0, y1), (x0, y0)], z=z, w=w); elev([(x0 - 1.4, y1), (-73.5, y1)], z=z, w=w); elev([(x0, y1 + 1.4), (x0, 72)], z=z, w=w); elev([(x1, y0 - 1.4), (x1, -80)], z=z, w=w)
    station(-6, y1, L=8, z=z); station(x1, -4, L=8, z=z, along="y"); station(-8, y0, L=8, z=z); station(x0, 0, L=8, z=z, along="y"); station(-60, y1, L=8, z=z); station(x0, 46, L=7, z=z, along="y"); station(x1, -46, L=7, z=z, along="y"); SPOT["transit"] = (3, y0 + 1, 5)
    # the neighborhoods, west and northwest of the river
    clay.PS[0] = 1.0
    for n, f in (("bun", lambda: bungalow(0, 0)), ("bun2", lambda: bungalow(0, 0, brick="#b98a6e", flip=True)), ("two", lambda: flats(0, 0, floors=2, wall="#a65a42", D=11)), ("two2", lambda: flats(0, 0, floors=2, wall="#c9a78c", D=11, flip=True)), ("three", lambda: flats(0, 0, floors=3, D=12)),
                 ("three2", lambda: flats(0, 0, floors=3, wall="#b0714f", D=12, flip=True)), ("six", lambda: sixflat(0, 0, D=12)), ("cot", lambda: cottage(0, 0)), ("cot2", lambda: cottage(0, 0, col="#a9b79a", flip=True))): kind(n, f)
    BP = (-38.5, 62.5); HX, HY = -58.6, -13.6; SPOT["housing"] = (HX, HY, 7)
    keep = DRY.buffer(-1.0).difference(unary_union([KENN.buffer(3.0), MILW.buffer(1.7), LineString([(x0, 19.5), (-90, 19.5)]).buffer(2.0), Point(*BP).buffer(11), sbox(HX - 5, HY - 6.5, HX + 5, HY + 6), sbox(-42, -52.4, 120, 110), sbox(27, -110, 120, 0), MICH.buffer(1.9), STATE.buffer(1.6), LineString([(6.4, -90), (6.4, -20)]).buffer(1.9), LineString([(-31.6, -60), (-31.6, -50)]).buffer(1.3)] + [LineString([(x, -110), (x, 110)]).buffer(1.5) for x in GX]))
    mix = {0: ("two", "three", "cot2", "two2", "three2", "bun", "six"), 1: ("bun", "bun2", "two", "cot", "bun", "two2", "bun2", "cot2")}
    TAKEN = []; WD = {"six": 13, "cot": 6, "cot2": 6}
    for r, y in enumerate(GY):
        ord_ = mix[1 if y < -36 else 0]; x, k = -90.0, r * 3
        while x < 27:
            for n in (ord_[k % len(ord_)], "cot" if k % 2 else "bun"):                      # a narrow house where a wide one won't fit
                w = (WD.get(n, 6.4) + .9) * .6; dy = 8.0 if n in ("bun", "bun2", "cot", "cot2") else 9.4
                if keep.contains(sbox(x + .15, y + 1.5, x + w - .15, y + dy)): stamp(n, x + w / 2, y + 2.9); TAKEN.append(sbox(x, y + 1.3, x + w, y + dy)); x += w; k += 1; break
            else: x += .4
        for q in range(-90, 27, 3):
            for yy, s0 in ((y + 1.55, .34), (y + 10.6, .5)):
                px, py = q + rnd.random() * 1.5, yy + (rnd.random() * .5 if yy > y + 5 else 0)
                if keep.contains(Point(px, py)): tree(px, py, s0 + .15 * rnd.random(), z=.1)
        if y > -90: [person(px, y + 1.35, h=.8, z=.2) for px in [rnd.uniform(-88, 26) for _ in range(14)] if keep.buffer(.4).contains(Point(px, y + 1.5))]
    # what the rows leave open: smaller houses, brick workshops along the river, then trees
    ew = unary_union([LineString([(-110, y), (110, y)]).buffer(1.35) for y in GY]).intersection(DRY.difference(sbox(-42, -52, 120, 110))); free = keep.buffer(.45).difference(ew).difference(unary_union(TAKEN) if TAKEN else Point(0, 0).buffer(.01))
    for n, w, d, sz in (("two2", 4.3, 7.6, .6), ("cot2", 4.0, 7.0, .6), ("bun2", 3.7, 6.4, .5), ("cot", 3.2, 5.6, .47)):
        y, k = -92.0, 0
        while y < 82:
            x = -80.0
            while x < 27:
                q = sbox(x, y, x + w, y + d)
                if free.contains(q): stamp(n if k % 3 else {"two2": "two", "cot2": "cot", "bun2": "bun", "cot": "cot2"}[n], x + w / 2, y + 1.3, sz); free = free.difference(q.buffer(.25)); x += w; k += 1
                else: x += .5
            y += .8
    for w, d in ((3.0, 7.0), (2.4, 4.6)):
        for yy in range(-60, 70):
            for xx in range(-60, -38):
                q = sbox(xx, yy, xx + w, yy + d)
                if free.contains(q): office(xx + w / 2, yy + d / 2, w - .5, d - .6, 3 + (yy % 3), ("#a65a42", "#b98a6e", "#c9a58c")[yy % 3], cw=.95, ch=1.2, crown="stone"); free = free.difference(q.buffer(.4))
    for _ in range(900):
        px, py = rnd.uniform(-80, 27), rnd.uniform(-92, 80)
        if free.buffer(-.5).contains(Point(px, py)): tree(px, py, .36 + .16 * rnd.random(), z=.1); free = free.difference(Point(px, py).buffer(1.5))
    small(lambda: frame_up(0, -5, 11, 10, 6, done=3, col="#d7dadd"), HX, HY, .66)
    small(lambda: ballpark(0, 0), *BP, .72)
    crowd(47, 50.4, 53.5, 64.5, 22, h=.95, seed=8, z=-.1)
    for k in range(9): tx, ty = 47.6 + (k % 2) * 1.7, 53.4 + k * 1.3; cyl(tx, ty, -.1, .05, 1.2, "steel", verts=6, bevel=0); cyl(tx, ty, .95, .8, .4, mat(("star", "flag", "gold")[k % 3], rough=.6), verts=8, bevel=0, r2=.04)
    for k in range(18):                                                                      # Monroe Harbor
        e = group(lambda: boat(0, 0, "white" if k % 3 else "navy")); e.location = (51.5 + (k % 3) * 4.0 + .8 * (k // 3 % 2), -34 + (k // 3) * 6.4, -.75); e.rotation_euler = (0, 0, 1.35); e.scale = (.5,) * 3
    for k in range(9): box(62.5 + 1.0 * math.sin(k * .7), -38 + k * 5.2, -1.2, 1.3, 4.4, .75, mat("#aaa59b", rough=.95), bevel=.2)    # the breakwater
    return movers()

def rounded(pts, r=2.6):
    x0, y0, x1, y1 = pts; P = []
    for cx, cy, a0 in ((x1 - r, y0 + r, -90), (x1 - r, y1 - r, 0), (x0 + r, y1 - r, 90), (x0 + r, y0 + r, 180)):
        for k in range(9): a = math.radians(a0 + 90 * k / 8); P.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    return LineString(P + [P[0]])
RING = rounded(LOOP); SC = .42
def put(e, L, s, lane, z, L2, closed=False, flip=False):
    """Set a vehicle on a line at distance s, offset to its lane."""
    n = L.length; s = s % n if closed else max(0, min(n, s)); f = lambda q: L.interpolate(q % n if closed else max(0, min(n, q))); a, b = f(s - L2), f(s + L2); an = math.atan2(b.y - a.y, b.x - a.x) + (math.pi if flip else 0); cx, cy = (a.x + b.x) / 2, (a.y + b.y) / 2
    if flip: lane = lane
    e.location = (cx + math.sin(an) * lane, cy - math.cos(an) * lane, z); e.rotation_euler = (0, 0, an)
def movers():
    M = {}
    def cars_(n, stripe):
        out = []
        for _ in range(n): e = group(lambda: lcar(0, 0, 0, stripe)); e.scale = (SC, .5, .52); out.append(e)
        return out
    M["loop"], M["loop2"] = cars_(4, "#8a5a36"), cars_(4, "#e07a3f"); M["lake"], M["brown"], M["south"] = cars_(3, "#2e9d57"), cars_(3, "#8a5a36"), cars_(3, "star")
    M["crane"] = group(lambda: (hm.crane_top(0, 0, 25, jib=15), box(0, 0, 0, 1.1, 1.1, 25, mat("star", rough=.45), bevel=.04))); M["crane"].location = (-54.0, -9.2, 0); M["crane"].scale = (.68,) * 3
    M["wheel"] = group(lambda: wheel(6.6)); M["wheel"].location = (PX0 + 13.2 * .86, PYY - 2.4 * .86, 8.2 * .86); M["wheel"].scale = (.86,) * 3
    M["sail"] = [(group(lambda c=c: boat(0, 0, c)), x, y, s) for c, x, y, s in (("white", 72, -28, .85), ("navy", 80, -6, .9), ("white", 74, 8, .85), ("navy", 62, 60, .8), ("white", 72, 54, .8), ("white", 84, -30, .8), ("navy", 60, 9, .7))]
    def tour():
        prism([(-4.2, -1.0), (3.2, -1.0), (4.6, 0), (3.2, 1.0), (-4.2, 1.0)], 0, .8, mat("#f4f6f8", rough=.4), bevel=.08); box(-.8, 0, .8, 5.6, 1.7, .75, mat("navy", rough=.5), bevel=.06); box(-.8, 0, 1.55, 6.0, 1.9, .12, "white", bevel=.02)
        for k in range(9): person(-3.0 + k * .55, -.4 + .8 * (k % 2), h=.55, z=1.65)
    M["tour"] = [group(tour), group(tour)]
    M["jets"] = group(lambda: jets(0, 0)); M["jets"].location = (29.6, -27.0, .1)
    cc = ("#d7a13b", "#2b5da0", "#c9ced3", "#8f3b34", "#5f7d8c", "#6b8f71", "#e8e4d8", "#3d434b"); mk = lambda k: group(lambda: car(0, 0, cc[k % 8], z=0))
    M["cars"] = [(mk(k), L, lane, k % 2, (k * .137 + j * .31) % 1, sc) for j, (L, n, lane, sc) in enumerate(((LSD, 16, .8, .5), (KENN, 20, 1.0, .5), (MICH, 10, .6, .45), (STATE, 6, .42, .4), (LineString([(-90, 4), (-43, 4)]), 4, .5, .45), (LineString([(-90, -20), (-43, -20)]), 4, .5, .45), (LineString([(-90, 40), (-52, 40)]), 3, .5, .45), (LineString([(-90, -44), (-46, -44)]), 4, .5, .45))) for k in range(n)]
    def b(): e = group(lambda: bus(0, 0, z=0, L=9)); return e
    M["cars"] += [(b(), MICH, .6, 0, .36, .5), (b(), MICH, .6, 1, .72, .5), (b(), LineString([(-90, 4), (-43, 4)]), .5, 1, .5, .5), (b(), LineString([(-90, -20), (-43, -20)]), .5, 0, .15, .5)]
    return M
def pose(M, t):
    T = 2 * math.pi * t; P = RING.length; z = 4.4 + .56; gap = 14.6 * SC + .35
    for key, off, d, lane in (("loop", 0, 1, .68), ("loop2", .5, -1, .68)):
        for k, e in enumerate(M[key]): put(e, RING, P * (d * t + off) - d * k * gap, lane, z, 2.0, True, d < 0)
    c = smooth(.5 - .5 * math.cos(T)); c2 = smooth(.5 - .5 * math.cos(T + 2.1)); c3 = smooth(.5 - .5 * math.cos(T + 4.2))
    for k in range(3):
        M["lake"][k].location = (-72 + 3.2 + k * gap + 27 * c, 19.5 - .68, z); M["brown"][k].location = (LOOP[0] + .68, 26 + k * gap + 27 * c2, z); M["brown"][k].rotation_euler = (0, 0, math.pi / 2); M["south"][k].location = (LOOP[2] - .68, -76 + k * gap + 28 * c3, z); M["south"][k].rotation_euler = (0, 0, math.pi / 2)
    M["crane"].rotation_euler = (0, 0, math.radians(215 + 42 * math.sin(T))); M["wheel"].rotation_euler = (0, 2 * math.pi * 3 * t / 21, 0)
    for k, (e, x, y, s) in enumerate(M["sail"]): a = T + k * 1.3; e.location = (x + 2.0 * math.sin(a), y + 3.0 * math.cos(a), -.72); e.rotation_euler = (.05 * math.sin(2 * a), .05 * math.cos(2 * a), 1.2 + .35 * math.cos(a)); e.scale = (s,) * 3
    for k, e in enumerate(M["tour"]):
        a = T + k * 2.2; u = math.sin(a); q = smooth(.5 + .5 * max(-1, min(1, math.cos(a) * 6))); e.location = (16 + 30 * u, 28.5, -.72) if k == 0 else (-40.0, -8 + 20 * u, -.72); e.rotation_euler = (0, 0, math.pi * (1 - q) + (math.pi / 2 if k else 0)); e.scale = (.62,) * 3
    M["jets"].scale = (.82, .82, .82 * (1 + .16 * math.sin(3 * T)))
    for e, L, lane, flip, o, sc in M["cars"]:
        u = (t + o) % 1; u = 1 - u if flip else u; seg = CLIP.setdefault(id(L), span(L)); s = seg[0] + (seg[1] - seg[0]) * u; k = sc * max(.001, min(1, 20 * u, 20 * (1 - u)))
        put(e, L, s, lane, .15, .6, False, bool(flip)); e.scale = (k,) * 3
CLIP = {}
def span(L):
    """The stretch of a street that is on the board."""
    d = [k * .5 for k in range(int(L.length * 2)) if DISK.buffer(-2.5).contains(L.interpolate(k * .5))]; return (d[0], d[-1])

CAMERA = dict(target=(0, 0, 8), elev=42, azim=-42)
def frame(cam, aspect, margin=1.012):
    """Fill the picture with the board's rim and the tallest roofs."""
    inv = cam.matrix_world.inverted(); P = [(CX + (RAD + 2.3) * math.cos(a / 60 * math.pi), CY + (RAD + 2.3) * math.sin(a / 60 * math.pi), z) for a in range(120) for z in (-5.2, -1.2)] + [(20.6, 67, 44), (-28, -8.6, 46), (-38, 70, 15)]
    q = [inv @ V(p) for p in P]; xs, ys = [v.x for v in q], [v.y for v in q]; W = max(max(xs) - min(xs), (max(ys) - min(ys)) * aspect) * margin
    cam.data.ortho_scale = W; cam.data.shift_x = (max(xs) + min(xs)) / 2 / W; cam.data.shift_y = (max(ys) + min(ys)) / 2 / W; print("aspect that fits", round((max(xs) - min(xs)) / (max(ys) - min(ys)), 3), flush=True)
def night_windows(on, share=.5, power=2.4):
    if not on: return
    m = winmat(); nt = m.node_tree; b = nt.nodes["Principled BSDF"]; g = [n for n in nt.nodes if n.type == "NEW_GEOMETRY"][0]
    r = nt.nodes.new("ShaderNodeMath"); r.operation = "GREATER_THAN"; r.inputs[1].default_value = share; k = nt.nodes.new("ShaderNodeMath"); k.operation = "MULTIPLY"; k.inputs[1].default_value = power
    nt.links.new(g.outputs["Random Per Island"], r.inputs[0]); nt.links.new(r.outputs[0], k.inputs[0]); nt.links.new(k.outputs[0], b.inputs["Emission Strength"]); b.inputs["Emission Color"].default_value = hexrgb("#ffc870")

def weld(M):
    keep_ = set()
    def add(e): keep_.add(e); keep_.update(e.children_recursive)
    for v in M.values():
        for e in (v if isinstance(v, list) else [v]): add(e[0] if isinstance(e, tuple) else e)
    dg = bpy.context.evaluated_depsgraph_get(); by = {}; dead = set()
    for i in dg.object_instances:
        o = i.object.original
        if i.object.type != "MESH" or o in keep_ or o.is_shadow_catcher or not o.data.materials: continue
        me = bpy.data.meshes.new_from_object(i.object); me.transform(i.matrix_world.copy()); by.setdefault(o.data.materials[0].name, []).append(me); dead.add(o)
    import numpy as np
    old = []
    for n, ms in by.items():                                                                 # glue the vertex and face arrays end to end
        co, li, ls, sm_, nv, nl = [], [], [], [], 0, 0
        for m in ms:
            c = np.empty(len(m.vertices) * 3, np.float32); m.vertices.foreach_get("co", c); i = np.empty(len(m.loops), np.int32); m.loops.foreach_get("vertex_index", i); p = np.empty(len(m.polygons), np.int32); m.polygons.foreach_get("loop_start", p); f = np.empty(len(m.polygons), bool); m.polygons.foreach_get("use_smooth", f)
            co.append(c); li.append(i + nv); ls.append(p + nl); sm_.append(f); nv += len(m.vertices); nl += len(i); old.append(m)
        me = bpy.data.meshes.new("weld"); me.vertices.add(nv); me.vertices.foreach_set("co", np.concatenate(co)); me.loops.add(nl); me.loops.foreach_set("vertex_index", np.concatenate(li)); q = np.concatenate(ls); me.polygons.add(len(q)); me.polygons.foreach_set("loop_start", q); me.polygons.foreach_set("use_smooth", np.concatenate(sm_)); me.update(calc_edges=True)
        me.materials.append(bpy.data.materials[n]); bpy.context.scene.collection.objects.link(bpy.data.objects.new("weld", me))
    bpy.data.batch_remove([o for o in bpy.data.objects if o in dead or (o.instance_type == "COLLECTION" and o.instance_collection)])
    bpy.data.batch_remove(old); return [o for o in keep_ if o.type == "MESH"]
def island_lights():
    """Lit windows chosen pane by pane (works on welded meshes), not object by object."""
    for m in bpy.data.materials:
        nt = m.node_tree
        for n in [n for n in nt.nodes if n.type == "OBJECT_INFO"]:
            g = nt.nodes.new("ShaderNodeNewGeometry"); [nt.links.new(g.outputs["Random Per Island"], l.to_socket) for l in list(n.outputs["Random"].links)]

if __name__ == "__main__":
    look, out, n, w, h, sm = sys.argv[1], sys.argv[2], *(int(a) for a in sys.argv[3:7]); only = [int(a) for a in sys.argv[7].split(",")] if len(sys.argv) > 7 else None
    os.makedirs(out, exist_ok=True); reset(); sc = bpy.context.scene; M = city()
    import time; T0 = time.time(); tick = lambda n: print(n, round(time.time() - T0, 1), flush=True)
    c = rig(120, sun=(44, -28), sun_e=3.3, world="#eef3f8", world_e=.6, **CAMERA); pose(M, 0); bpy.context.view_layer.update(); frame(c, w / h)
    if look != "day": looks(look)
    tick("built"); night_windows("night" in look); island_lights(); moving = weld(M); tick("welded")
    for m in bpy.data.materials: m.cycles.emission_sampling = "NONE"                          # tens of thousands of lit panes: let paths find them, don't sample each as a lamp
    sc.render.engine = "CYCLES"; sc.render.use_persistent_data = True; sc.cycles.seed = 3; sc.cycles.denoising_prefilter = "FAST"; sc.cycles.denoising_quality = "FAST"; sc.cycles.transparent_max_bounces = 4
    sc.render.resolution_x, sc.render.resolution_y = w, h; bpy.context.view_layer.update()
    json.dump({k: [round(v, 4) for v in (lambda p: (p.x, 1 - p.y))(world_to_camera_view(sc, c, V(p)))] for k, p in SPOT.items()}, open(os.path.join(out, "spots.json"), "w")); print("objects", len(bpy.data.objects), "faces", sum(len(o.data.polygons) for o in bpy.data.objects if o.type == "MESH"), flush=True)
    # The still city is rendered once at high quality; each frame is a quick pass, used only where something moves (see home_pack.py).
    base = os.path.join(out, "base.png")
    if not os.path.exists(base):
        for o in moving: o.hide_render = True
        render(os.path.abspath(base), w, h, samples=sm * 12)
        for o in moving: o.hide_render = False
    sun = (bpy.data.objects["sun"].matrix_world.to_3x3() @ V((0, 0, -1))).normalized(); px = lambda p: (lambda q: (q.x * w, (1 - q.y) * h))(world_to_camera_view(sc, c, p))
    for i in range(n):
        if only and i not in only: continue
        cap = os.path.join(out, f"city_{i:03d}.png")
        if os.path.exists(cap): continue
        pose(M, i / n); bpy.context.view_layer.update(); R = []
        for o in moving:                                                                     # each mover's box on the picture, with its shadow
            P = [o.matrix_world @ V(q) for q in o.bound_box]; P += [q + sun * max(0, q.z / -sun.z) for q in P]; q = [px(v) for v in P]
            R.append([round(min(v[0] for v in q)) - 3, round(min(v[1] for v in q)) - 3, round(max(v[0] for v in q)) + 3, round(max(v[1] for v in q)) + 3])
        json.dump(R, open(cap[:-4] + ".json", "w")); render(os.path.abspath(cap), w, h, samples=sm); print("frame", i, flush=True)
