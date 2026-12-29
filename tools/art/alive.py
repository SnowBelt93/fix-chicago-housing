"""Clay pictures that move (owner, Dec. 24, 2026: "more movement and more moving icons, high quality").
    python3.11 tools/art/alive.py <name|tops|icons|bears|a,b> <outdir>
Each scene is rendered once without its moving parts, then every moving part on its own from the same camera. The camera has no
perspective, so anything that travels in a straight line does so on screen too, and the page (shape/alive.js) can move the parts at
full frame rate. Writes <name>.webp (one sheet: the still scene, what stands in front of each lane, the parts) and <name>.json.
Then: node tools/art/alive_still.js, which saves each picture's first frame as the plain image for no-script and reduced motion."""
import sys, os, math, random, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bpy
from mathutils import Vector
from clay import *
import kit, clay, learn2 as L, icons2, icons3
from PIL import Image
TMP = "/tmp/alive"; os.makedirs(TMP, exist_ok=True)
E = {}                                                         # the scene being drawn

def bb(o):
    P = [o.matrix_world @ Vector(c) for c in o.bound_box]; return [min(p[i] for p in P) for i in range(3)] + [max(p[i] for p in P) for i in range(3)]
def px(x, y, z=0.0):
    """Scene meters to picture pixels."""
    cam = E["cam"]; v = cam.matrix_world.inverted() @ Vector((x, y, z)); s = E["scale"]; W, H = E["W"], E["H"]
    k = max(W, H) / s; return ((v.x - cam.data.shift_x * s) * k + W / 2, H / 2 - (v.y - cam.data.shift_y * s) * k)
def vec(x, y, z=0.0): a, b = px(0, 0, 0), px(x, y, z); return (b[0] - a[0], b[1] - a[1])
def new(fn):
    """Whatever fn draws, as a list of objects."""
    a = set(bpy.data.objects); fn(); bpy.context.view_layer.update(); return [o for o in bpy.data.objects if o not in a]
def pick(x0, x1, y0, y1, z0=-9, z1=99):
    """Parts already in the scene whose middle is inside this block of space."""
    bpy.context.view_layer.update(); out = []
    for o in bpy.context.scene.objects:
        if o.type != "MESH" or o.is_shadow_catcher: continue
        b = bb(o); m = [(b[i] + b[i + 3]) / 2 for i in range(3)]
        if x0 <= m[0] <= x1 and y0 <= m[1] <= y1 and z0 <= m[2] <= z1: out.append(o)
    return out
def shot(show, name, catcher=None, samples=28, alpha=False, size=(400, 400), at=(0, 0, 0), only_alpha=0):
    """Render just these objects and crop to what they cover."""
    vis = {o: o.hide_render for o in bpy.context.scene.objects}
    for o in bpy.context.scene.objects:
        if o.type == "MESH": o.hide_render = o not in show
    pl = None
    if catcher is not None:
        cz, cx, cy, cw, cd = catcher; bpy.ops.mesh.primitive_plane_add(size=1, location=(cx, cy, cz)); pl = bpy.context.object; pl.scale = (cw, cd, 1); pl.is_shadow_catcher = True
    r = bpy.context.scene.render; W, H = E["W"], E["H"]; P = []
    for o in show:
        b = bb(o)
        for i in (0, 3):
            for j in (1, 4):
                for k in (2, 5): P.append(px(b[i], b[j], b[k]))
    m = 10 if catcher is None else 10 + abs(vec(0, 0, max(bb(o)[5] for o in show) - catcher[0])[1]) * 1.3
    x0, x1 = max(0, min(p[0] for p in P) - m), min(W, max(p[0] for p in P) + 10); y0, y1 = max(0, min(p[1] for p in P) - 10), min(H, max(p[1] for p in P) + m)
    r.use_border = True; r.use_crop_to_border = False; r.border_min_x, r.border_max_x, r.border_min_y, r.border_max_y = x0 / W, x1 / W, 1 - y1 / H, 1 - y0 / H
    f = f"{TMP}/{E['name']}_{name}.png"; kit.render(f, W, H, samples=samples); r.use_border = False
    if pl: bpy.data.objects.remove(pl)
    for o, v in vis.items(): o.hide_render = v
    im = Image.open(f).convert("RGBA")
    if catcher is not None: im.putalpha(im.getchannel("A").point(lambda a: 0 if a < 9 else a))
    b = im.getchannel("A").getbbox(); return im.crop(b), b
def part(name, objs, origin, catcher=None):
    """A moving part. origin is the point (meters) its position is counted from. Hidden from the still scene."""
    im, b = shot(objs, name, catcher); o = px(*origin); E["parts"][name] = (im, o[0] - b[0], o[1] - b[1])
    for q in objs: q.hide_render = True
    return name
def clip(x0, x1, y, z0, z1, near=0.95):
    """The part of the picture over the base. Cut along the side of the vehicle that faces us, so nothing pokes past the end."""
    y -= near; z0 += 1.1; return [[round(v, 1) for v in px(*p)] for p in ((x0, y, z0), (x0, y, z1), (x1, y, z1), (x1, y, z0))]
def item(**k): E["items"].append(k)                          # K = [[seconds, meters along the way, how it gets there], ...]
def rnd(v): return [round(q, 3) for q in v]
def front(y, name, deep=0.3, lo=0.45):
    """What stands between the camera and a lane at y, cut out of the still scene."""
    hid = set(E["gone"]); S = []
    for o in bpy.context.scene.objects:
        if o.type != "MESH" or o.is_shadow_catcher or o in hid or o.hide_render: continue
        b = bb(o)
        if (b[1] + b[4]) / 2 < y - deep and b[5] > lo: S.append(o)
    if S: E["fronts"].append((name, S)); item(k="fg", s=name)
def lane(y, z, X, kind, T, n=1, stop=None, dwell=3.0, h=5, seed=0, back=False, pad=8, off=0, near=.95):
    """n parts of these kinds driving along x from one end of the base to the other, over and over. stop = where they pause (m)."""
    a, b = (X, -X) if back else (-X, X); s = -1 if back else 1; A, V = px(0, y, z), vec(1, 0); C = clip(-X, X, y, z - 1.4, z + h, near)
    for i in range(n):
        name = kind[i % len(kind)]; p = pad if isinstance(pad, (int, float)) else pad[name]
        im, ox, _ = E["parts"][name]; k = abs(vec(1, 0)[0]); ahead, behind = (im.width - ox) / k + 1, ox / k + 1             # how far the part reaches each way, so a long train starts and ends fully off the base
        if back: ahead, behind = behind, ahead
        p0, p1 = max(p, ahead), max(p, behind)
        if stop is None: K = [[0, a - s * p0], [T, b + s * p1]]
        else: go = (T - dwell) / 2; K = [[0, a - s * p0], [go, stop, "out"], [go + dwell, stop], [T, b + s * p1, "in"]]
        item(k="run", s=name, a=rnd(A), v=rnd(V), K=K, T=T, o=round(i * T / n + off, 2), c=C)

CARCOL = ["#5f7d8c", "#c9ced3", "#2b5da0", "#8f3b34", "#d7a13b", "#e8e4d8"]
def carparts(y, cols=(0, 2, 3, 4), back=False, z=0.05):
    out = []
    for c in cols:
        n = f"car{c}{'b' if back else ''}"
        if n not in E["parts"]: part(n, new(lambda: clay.car(0, y, CARCOL[c], flip=back)), (0, y, z), (z + .005, 0, y, 9, 5.4))
        out.append(n)
    return out
def buspart(y, stripe="navy", z=0.05):
    if "bus" not in E["parts"]: part("bus", new(lambda: clay.bus(0, y, stripe=stripe)), (0, y, z), (z + .005, 0, y, 18, 5.4))
    return ["bus"]
def walkers(y, X, n=5, z=0.16, seed=4, h=1.0):
    """People on the sidewalk, some each way, with a small step in their walk."""
    r = random.Random(seed); cols = ["navy", "star", "gold", "green", "#7a5ea8", "#e07a3f"]
    for i in range(n):
        c = cols[(i + seed) % 6]; nm = "p" + str((i + seed) % 6)
        yy = y + (r.random() - .5) * 1.0
        if nm not in E["parts"]: part(nm, new(lambda: clay.person(0, y, c, h=h, z=z)), (0, y, z), (z + .004, 0, y, 5, 4))
        s = 1 if i % 2 else -1; sp = 1.25 + r.random() * .5; T = round((2 * X + 4) / sp, 1)
        item(k="run", s=nm, a=rnd(px(0, yy, z)), v=rnd(vec(1, 0)), K=[[0, -s * (X + 2)], [T, s * (X + 2)]], T=T, o=round(T * (i + r.random() * .6) / n, 1), c=clip(-X, X, yy, z - 1.4, 5, .2), b=[1.9 * sp, round(abs(vec(0, 0, .09 * PS[0])[1]), 2)])

# ---------- cranes: the mast stays in the picture, the arm turns in the page (three flat-shaded boxes, a cable and its load) ----------
CR = []
def crane_mast(x, y, z, h, jib, ang=0.0, m="star", hook_box=None):
    clay.box(x, y, z, 1.2, 1.2, h, m, bevel=0.04)
    for k in range(int(h / 2.4)): clay.box(x, y, z + k * 2.4 + 1.2, 1.3, 1.3, 0.12, "white", bevel=0)
    CR.append((x, y, z + h, jib, ang)); return x + math.cos(ang) * (jib - 7), y + math.sin(ang) * (jib - 7)
def cranes(swing=70, T=16, low=9):
    for i, (x, y, z, jib, ang) in enumerate(CR):
        a = math.degrees(ang)
        item(k="crane", p=rnd(px(x, y, z)), ex=rnd(vec(1, 0)), ey=rnd(vec(0, 1)), ez=rnd(vec(0, 0, 1)), j=jib, A=[round(a, 1), round(a + swing, 1)], T=T + i * 3, o=i * 5, low=low)
    CR.clear()

# ---------- setting up a scene and saving it ----------
PARKED = [None]                                                # buses a scene keeps standing still: a test on (x, y)
def patched(fn):
    """Build one of learn2's scenes without the traffic it draws standing still."""
    keep = {k: getattr(L, k) for k in ("bus", "car", "ltrain", "crane", "commuter", "lcar")}; P = PARKED[0]
    L.car = L.ltrain = L.commuter = L.lcar = lambda *a, **k: None; L.bus = lambda x, y, *a, **k: clay.bus(x, y, *a, **k) if P and P(x, y) else None; L.crane = crane_mast
    try: fn()
    finally:
        for k, v in keep.items(): setattr(L, k, v)
def start(name, W, H, build, full, camera, catch, ps=1.0):
    E.clear(); CR.clear(); kit.reset(); random.seed(1); PS[0] = ps; full(); cam = camera(); sc = bpy.context.scene.camera
    shape = (sc.data.ortho_scale, sc.data.shift_x, sc.data.shift_y)
    kit.reset(); CR.clear(); random.seed(1); PS[0] = ps; build(); camera(fitted=shape); c = bpy.context.scene.camera
    E.update(name=name, W=W, H=H, cam=c, scale=shape[0], parts={}, items=[], fronts=[], gone=[]); E["catch"] = catch; bpy.context.view_layer.update()
def save(out, samples=44, quality=82, pad=6):
    W, H = E["W"], E["H"]; clay_c = []
    for z, cx, size in (E["catch"] if isinstance(E["catch"], (list, tuple)) else [(E["catch"], 0, 600)]):
        bpy.ops.mesh.primitive_plane_add(size=size, location=(cx, 0, z)); clay_c.append(bpy.context.object); clay_c[-1].is_shadow_catcher = True
    f = f"{TMP}/{E['name']}_base.png"; kit.render(f, W, H, samples=samples); base = Image.open(f).convert("RGBA")
    a = base.getchannel("A").point(lambda v: max(0, round((v - 26) * 255 / 229))); base.putalpha(a)                  # the faint haze around the shadow showed as a box
    for c in clay_c: bpy.data.objects.remove(c)
    cuts = {}
    for n, S in E["fronts"]:
        S = [o for o in S if not o.hide_render]                                        # not what turned into a moving part later on
        m, b = shot(S, n, samples=12); mask = Image.new("L", (W, H), 0); mask.paste(m.getchannel("A"), b[:2]); g = base.copy(); from PIL import ImageChops
        g.putalpha(ImageChops.multiply(mask, base.getchannel("A"))); cuts[n] = (g.crop(b), b)
    # crop: everything in the still, plus where the cranes' arms reach
    x0, y0, x1, y1 = a.getbbox()
    for it in E["items"]:
        if it["k"] == "crane":
            for t in range(0, 101):
                an = math.radians(it["A"][0] + (it["A"][1] - it["A"][0]) * t / 100)
                for r_ in (it["j"] - 4, -8): 
                    X = it["p"][0] + (it["ex"][0] * math.cos(an) + it["ey"][0] * math.sin(an)) * r_; Y = it["p"][1] + (it["ex"][1] * math.cos(an) + it["ey"][1] * math.sin(an)) * r_ + it["ez"][1] * 3.4
                    x0, x1, y0 = min(x0, X - 3), max(x1, X + 3), min(y0, Y - 3)
        if it["k"] == "spin": y0 = min(y0, min(it["a"][1] - E["parts"][n][2] for n in it["s"]) - 3)
        if it["k"] == "run" and it.get("up"): y0 = min(y0, it["up"])
        if it["k"] == "run" and it.get("c") and it["v"][0]:                       # room for a train at the high end of the base
            for X in (it["c"][0][0], it["c"][-1][0]): y0 = min(y0, it["a"][1] + (X - it["a"][0]) / it["v"][0] * it["v"][1] - E["parts"][it["s"] if isinstance(it["s"], str) else it["s"][0]][2] - 2)
    if W == H: x0, y0, x1, y1 = 0, 0, W, H                                   # icons keep their full square
    x0, y0, x1, y1 = int(max(0, x0)), int(max(0, y0)), int(min(W, x1 + 1)), int(min(H, y1 + 1)); w, h = x1 - x0, y1 - y0
    boxes = [(n, c[0], None) for n, c in cuts.items()] + sorted([(n, p[0], p) for n, p in E["parts"].items()], key=lambda t: -t[1].size[1])
    pos = {}; cx = cy = 0; row = 0; cy = h + pad
    for n, im, _ in boxes:
        if cx + im.size[0] > max(w, 64): cx = 0; cy += row + pad; row = 0
        pos[n] = (cx, cy); cx += im.size[0] + pad; row = max(row, im.size[1])
    sheet = Image.new("RGBA", (max([w] + [pos[n][0] + im.size[0] for n, im, _ in boxes]), cy + row), (0, 0, 0, 0)); sheet.paste(base.crop((x0, y0, x1, y1)), (0, 0))
    S = {}
    for n, im, p in boxes: sheet.paste(im, pos[n]); S[n] = [*pos[n], *im.size] + ([round(p[1], 2), round(p[2], 2)] if p else [x0 - cuts[n][1][0], y0 - cuts[n][1][1]])
    sh = lambda p: [round(p[0] - x0, 2), round(p[1] - y0, 2)]
    for it in E["items"]:
        for k in ("a", "p"):
            if k in it: it[k] = sh(it[k])
        if "c" in it: it["c"] = [sh(p) for p in it["c"]]
        it.pop("up", None)
    os.makedirs(out, exist_ok=True); sheet.save(f"{out}/{E['name']}.webp", quality=quality, method=6, alpha_quality=88)
    json.dump({"w": w, "h": h, "s": S, "i": E["items"]}, open(f"{out}/{E['name']}.json", "w"), separators=(",", ":"))
    print("SAVED", E["name"], (w, h), sheet.size, os.path.getsize(f"{out}/{E['name']}.webp") // 1024, "KB", flush=True)

def street_cam(fitted=None, target=(0, 0, 2), elev=25, azim=-73, sun=(46, -28)):
    rig(60, target=target, elev=elev, azim=azim, sun=sun, sun_e=3.3, world="#eef3f8", world_e=0.62); c = bpy.context.scene.camera
    if fitted: c.data.ortho_scale, c.data.shift_x, c.data.shift_y = fitted
    else: fit(c, E0[0] / E0[1], margin=1.04)
def icon_cam(fitted=None):
    rig(17.5, target=(0, 0, 1.3), elev=33, azim=-52, sun=(50, -25), sun_e=3.4, world="#eef3f8", world_e=0.55); c = bpy.context.scene.camera
    if fitted: c.data.ortho_scale, c.data.shift_x, c.data.shift_y = fitted
    else: fit(c, 1.0, margin=1.04)
E0 = (1240, 640)

# ---------- page tops ----------
def top(name, fn, act, ps=1.45, cam=street_cam, catch=-1.25, size=(1240, 640), parked=None):
    def go(out):
        global E0; E0 = size; PARKED[0] = parked; start(name, *size, lambda: patched(fn), fn, cam, catch, ps); act(); save(out)
    return go
def std(X, f, walk=None, two=False, n=4, T=13, stopbus=None, near=1.9, far=4.3, bus=True, wy=9.1, seed=4, nw=5, crane=True):
    """The usual street: people behind the trees, then the far lane, then the near one."""
    def act():
        walkers(f + wy, X, nw, seed=seed); front(f + wy, "fgw")
        if two: lane(f + far, 0.05, X, carparts(f + far, (1, 3), back=True), T + 2, 2, back=True, off=3)
        if bus:
            if stopbus is not None: lane(f + near, 0.05, X, buspart(f + near), T + 6, 1, stop=stopbus, dwell=3.4, off=8); 
            else: lane(f + near, 0.05, X, buspart(f + near) + carparts(f + near), T, n, pad=9)
            if stopbus is not None and two: pass
        else: lane(f + near, 0.05, X, carparts(f + near), T, n)
        if crane: cranes()
    return act
def a_transit():
    f = -16; yy = f + 20; X = 47.8
    n = part("train", new(lambda: clay.ltrain(-15.3, yy, 7.9, cars=3, stripe="star")), (0, yy, 7.9))
    lane(yy, 7.9, X, [n], 17, 1, stop=10, dwell=3.6, h=7, pad=26, off=9.0); front(yy, "fgt")
    walkers(f + 8.6, X, 6, seed=2); front(f + 8.6, "fgw")
    lane(f + 4.35, 0.05, X, carparts(f + 4.35, (1, 3), back=True), 15, 2, back=True, off=4)
    lane(f + 1.75, 0.05, X, buspart(f + 1.75) + carparts(f + 1.75, (2, 4)), 14, 3, pad=9)
def a_streets():
    f = -16; X = 45.8
    def bike():
        w = mat("#1f2227", rough=0.7); y = f + 12.6
        for dx in (-.75, .75): o = cyl(dx, y, 0, .48, .1, w, verts=20, bevel=0); o.rotation_euler = (math.pi / 2, 0, 0); o.location = (dx, y, .56)
        clay.box(0, y, .95, 1.3, .1, .1, "star", bevel=0); person(0, y, "gold", h=.82, z=.55)
    n = part("bike", new(bike), (0, f + 12.6, .06), (.07, 0, f + 12.6, 6, 2.2)); lane(f + 12.6, .06, X, [n], 13, 2, off=2); front(f + 12.6, "fgb")
    walkers(f + 8.6, X, 6, seed=3); front(f + 8.6, "fgw")
    lane(f + 4.6, 0.05, X, buspart(f + 4.6), 15, 1, stop=-18, dwell=3.2, off=6, pad=9)
    lane(f + 1.75, 0.05, X, carparts(f + 1.75, (0, 1, 3, 4)), 12, 3)
def a_capital():
    f = -15; X = 44.8; o = pick(12, 19.5, f + 2, f + 4.4, .6); n = part("roller", o, (15.5, f + 3, 0), (.085, 15.5, f + 3, 12, 5))
    item(k="run", s=n, a=rnd(px(0, f + 3, 0)), v=rnd(vec(1, 0)), K=[[0, -4], [7, 25, "io"], [8, 25], [15, -4, "io"], [16, -4]], T=16, o=5, c=clip(-X, X, f + 3, -1, 6))
    E["items"].insert(0, E["items"].pop()); walkers(f + 8.6, X, 4, seed=5); front(f + 8.6, "fgw")
def a_projects():
    f = -18; X = 51.8
    def boat():
        y = f + 3.4; clay.prism([(-4.6, y - 1.3), (3.0, y - 1.3), (5.2, y), (3.0, y + 1.3), (-4.6, y + 1.3)], .02, 1.0, mat("#f4f5f6", rough=.4), bevel=.12); clay.box(-1.0, y, 1.0, 5.0, 2.0, 1.3, mat("#f2c53d", rough=.5), bevel=.15)
        clay.box(-1.0, y - 1.02, 1.35, 4.4, .05, .6, "glassdk", bevel=0); clay.box(-1.0, y, 2.3, 5.6, 2.3, .16, "white", bevel=.04)
    n = part("boat", new(boat), (0, f + 3.4, 0), (.07, 0, f + 3.4, 16, 6.2)); walkers(f + 9.0, X, 6, seed=1, z=.2); front(f + 9.0, "fgw")
    item(k="run", s=n, a=rnd(px(0, f + 3.4, 0)), v=rnd(vec(1, 0)), K=[[0, -X - 7], [26, X + 7]], T=26, o=11, c=clip(-X, X, f + 3.4, -1, 6), b=[.35, 1.2]); cranes(swing=-75)
def a_springfield():
    f = -20
    for i, x in enumerate((-34, 34)):
        o = pick(x + .8, x + 2.4, f + 7.5, f + 8.5, 7); n = part(f"flag{i}", o, (x, f + 8, 8.3)); item(k="wave", s=n, a=rnd(px(x, f + 8, 8.3)))
    walkers(f + 5, 39.8, 9, z=.12, seed=2); front(f + 5, "fgw")
def spinstar(objs, c, frames=40):
    """A star turning in place: one half turn is enough, its back looks like its front."""
    e = bpy.data.objects.new("piv", None); bpy.context.scene.collection.objects.link(e); e.location = c; bpy.context.view_layer.update()
    for o in objs: o.parent = e; o.matrix_parent_inverse = e.matrix_world.inverted()
    N = []
    for i in range(frames): e.rotation_euler = (0, 0, math.pi * i / frames); bpy.context.view_layer.update(); im, b = shot(objs, f"st{i}", samples=16); q = px(*c); E["parts"][f"st{i:02d}"] = (im, q[0] - b[0], q[1] - b[1]); N.append(f"st{i:02d}")
    for o in objs: o.hide_render = True
    item(k="spin", s=N, a=rnd(px(*c)), T=5)
def a_decisions():
    o = pick(-2, 2, 14, 14.5, 4.2); spinstar(o, (0, 14.2, 5.6)); walkers(-14.4, 24.6, 4, z=.12, seed=1); walkers(-6.6, 24.6, 2, z=.12, seed=3); front(-6.6, "fgw")
    E["items"].sort(key=lambda t: 0 if t["k"] == "spin" else 1)
def a_about():
    f = -17; yy = f + 26; X = 49.8; n = part("train", new(lambda: clay.ltrain(-15.3, yy, 7.9, cars=3, stripe="#41b6e6")), (0, yy, 7.9))
    lane(yy, 7.9, X, [n], 13, 1, h=7, pad=26, off=6); front(yy, "fgt"); walkers(f + 8.6, X, 6, seed=2); front(f + 8.6, "fgw")
    lane(f + 4.35, 0.05, X, carparts(f + 4.35, (1, 3), back=True), 15, 2, back=True, off=4); lane(f + 1.75, 0.05, X, buspart(f + 1.75) + carparts(f + 1.75, (2, 4)), 14, 3, pad=9); cranes(low=7)
def a_learn():
    f = -17; walkers(f + 8.6, 34.8, 7, seed=1); front(f + 8.6, "fgw")
    for i, (dx, dy) in enumerate(((0, 3.2), (5.6, .3), (-5.6, 0), (2.6, -3.0), (-2.4, -3.0))):           # the neighbors around the model get excited, one after another
        x, y = 8 + dx, f + 4.2 + dy; hop(pick(x - .45, x + .45, y - .45, y + .45, .2), (x, y, 0), up=.9, T=7, o=-1.1 * i)
def a_plans():
    y, z = 2.6, 1.37 + .5
    n = part("mini", new(lambda: [clay.box(k * .95, y, z, .85, .34, .36, mat("#f4f5f6", rough=.4), bevel=.08) for k in (-1, 0, 1)]), (0, y, z))
    item(k="run", s=n, a=rnd(px(0, y, z)), v=rnd(vec(1, 0)), K=[[0, -8.5], [1.5, -8.5], [7, 6.5, "io"], [8.5, 6.5], [14, -8.5, "io"]], T=14, o=4); front(y, "fgm", .2)
def a_progress(): walkers(-13 + 6.6, 30.8, 5, seed=2); front(-13 + 6.6, "fgw"); cranes(low=8)
TK = {}
def tracker():
    """The permit tracker's bar chart of buildings (scenes.py), with its crane working on this year's."""
    import scenes; keep = scenes.crane; scenes.crane = crane_mast
    try: TK.update(scenes.tracker())
    finally: scenes.crane = keep
def trk_cam(fitted=None):
    c = kit.rig(TK["ortho"], target=TK["target"], elev=TK.get("elev", 35), azim=TK.get("azim", -45), sun=TK.get("sun", (48, -30)))
    if fitted: c.data.ortho_scale, c.data.shift_x, c.data.shift_y = fitted
    else: fit(c, E0[0] / E0[1], margin=1.05)
def a_tracker():
    cx, z = 26.7, 17.3                                                                            # scenes.py draws this crane by hand: swap its arm, counterweight and load for the moving one
    for o in pick(cx - 12, cx + 8, 1.5, 1.7, 9.6):
        b = bb(o)
        if not (abs((b[0] + b[3]) / 2 - cx) < .1 and b[5] < z + .2): o.hide_render = True
    CR.append((cx, 1.6, z, 12.6, math.pi)); cranes(swing=-62, T=14, low=6)
prog_cam = lambda fitted=None: street_cam(fitted, target=(0, 0, 3), elev=27, azim=-62, sun=(48, -25))

TOPS = {
 "progress/homes": top("homes", L.p_homes, std(43.8, -17, n=4, bus=True)), "progress/zoning": top("zoning", L.p_zoning, std(43.8, -17, seed=2)),
 "progress/affordable": top("affordable", L.p_affordable, std(43.8, -17, seed=5)), "progress/rents": top("rents", L.p_rents, std(43.8, -17, bus=False, near=1.1, seed=1, n=3, T=12)),
 "progress/transit": top("transit", L.p_transit, a_transit), "progress/streets": top("streets", L.p_streets, a_streets), "progress/capital": top("capital", L.p_capital, a_capital),
 "progress/projects": top("projects", L.p_projects, a_projects), "progress/springfield": top("springfield", L.p_springfield, a_springfield), "progress/decisions": top("decisions", L.p_decisions, a_decisions),
 "about": top("about", L.about, a_about), "learn_head": top("learn_head", L.learn_head, a_learn), "press": top("press", L.press, std(27.8, -15, two=True, wy=8.9, near=1.75, T=9, n=3, nw=3)),
 "news": top("news", L.news_head, std(27.8, -15, two=True, wy=9.4, near=1.75, T=9, n=3, nw=3, seed=2)), "grants": top("grants", L.grants, std(45.8, -17, seed=3)),
 "plans": top("plans", L.plans, a_plans, ps=1.45), "progress": top("progress", L.progress, a_progress, cam=prog_cam),
 "tracker": top("tracker", tracker, a_tracker, ps=1.0, cam=trk_cam, catch=-1.25),
}

# ---------- Learn ----------
def coins_at_later(*L_): return lambda: coins_at(*L_)()
def commuterpart(y, z): return part("metra", new(lambda: clay.commuter(-8, y, z, cars=2, stripe="#e07a3f")), (0, y, z))
def a_mega():
    f = -18; X = 51.7; y = 18 - 2.2; lane(y, .2, X, [commuterpart(y, .2)], 16, 1, h=8, pad=34, off=6); front(y, "fgt"); walkers(f + 9, X, 6, z=.2, seed=2); front(f + 9, "fgw")
    n = part("boat", pick(-47, -36, f + 2.4, f + 4.4, .3, 3), (-41, f + 3.4, 0), (.07, -41, f + 3.4, 18, 6.2))
    item(k="run", s=n, a=rnd(px(0, f + 3.4, 0)), v=rnd(vec(1, 0)), K=[[0, -X - 7], [28, X + 7]], T=28, o=6, c=clip(-X, X, f + 3.4, -1, 6), b=[.35, 1.2]); cranes()
def a_modes():
    f = -15; yy = f + 17; X = 49.7; n = part("train", new(lambda: clay.ltrain(-7.65, yy, 7.9, cars=2, stripe="star")), (0, yy, 7.9))
    item(k="run", s=n, a=rnd(px(0, yy, 7.9)), v=rnd(vec(1, 0)), K=[[0, -14], [4, 21, "out"], [8, 21], [12, 58, "in"], [14, 58]], T=14, o=5, c=clip(3.8, 40.2, yy, 6, 14)); front(yy, "fgt")
    walkers(f + 10.0, X, 5, seed=2); front(f + 10.0, "fgw"); lane(f + 6.4, .05, X, buspart(f + 6.4), 17, 1, stop=-39, dwell=3, off=6)
    n = part("tram", pick(-24, -6, f + .9, f + 3.9, .55, 5.0), (-15, f + 2.4, .05), (.055, -15, f + 2.4, 26, 5))
    item(k="run", s=n, a=rnd(px(0, f + 2.4, .05)), v=rnd(vec(1, 0)), K=[[0, -21], [2, -21], [7, -7, "io"], [9, -7], [14, -21, "io"]], T=14, o=4)
    y = f + 3.2; n = part("sub", new(lambda: clay.lcar(0, y, -6.95, stripe="navy")), (0, y, -6.95))
    item(k="run", s=n, a=rnd(px(0, y, -6.95)), v=rnd(vec(1, 0)), K=[[0, 14], [3, 39.5, "out"], [6.5, 39.5], [9.5, 64, "in"], [11, 64]], T=11, o=4, c=clip(26.3, 49.9, y, -8.3, -1.6)); front(y, "fgs", .5, lo=-9)
def a_funding():
    f = -15; yy = f + 18; X = 47.7
    for o in pick(25, 40, 0, 6, 10.5, 12.5):
        if bb(o)[3] - bb(o)[0] > 6: o.hide_render = True                                        # the girder on the hook: the page draws the crane's load
    n = part("train", new(lambda: clay.ltrain(-7.65, yy, 7.9, cars=2, stripe="lt6")), (0, yy, 7.9))
    item(k="run", s=n, a=rnd(px(0, yy, 7.9)), v=rnd(vec(1, 0)), K=[[0, -5], [3.5, -5], [7.5, -44, "in"], [8.5, -44], [12.5, -5, "out"]], T=12.5, o=1, c=clip(-22.2, 20, yy, 6, 14)); front(yy, "fgt")
    walkers(f + 8.6, X, 5, seed=1); front(f + 8.6, "fgw"); lane(f + 1.0, .05, X, carparts(f + 1.0), 13, 3); cranes(swing=60, low=11)
def a_nita():
    f = -17; X = 49.6; lane(f + 29.4, .25, X, [commuterpart(f + 29.4, .25)], 18, 1, h=8, pad=34, off=8, back=False); n = part("train", new(lambda: clay.ltrain(-7.65, f + 23.6, .25, cars=2, stripe="star")), (0, f + 23.6, .25))
    front(f + 29.4, "fga", 2.0); lane(f + 23.6, .25, X, [n], 14, 1, h=7, pad=20, off=4, stop=0, dwell=3); front(f + 23.6, "fgb", 1.0)
    y = f + 4.0; ns = [part(f"bus{i}", new(lambda: clay.bus(0, y, c, flip=True)), (0, y, .05), (.055, 0, y, 18, 6)) for i, c in enumerate(("#2e9d57", "navy", "#e07a3f"))]; lane(y, .05, X, ns, 15, 3, back=True, pad=9)
def a_riders():
    f = -17; yy = f + 14.5; X = 49.3; n = part("train", new(lambda: clay.ltrain(-7.65, yy, 7.9, cars=2, stripe="star")), (0, yy, 7.9))
    lane(yy, 7.9, X, [n], 16, 1, stop=-26, dwell=4, h=7, pad=20, off=6); front(yy, "fgt"); walkers(f + 8.2, X, 6, seed=2); front(f + 8.2, "fgw")
    lane(f + 4.3, .05, X, buspart(f + 4.3), 17, 1, stop=-12, dwell=3, off=5); lane(f + 1.75, .05, X, carparts(f + 1.75, (0, 1, 3, 4)), 13, 3)
LS = (1480, 760)
def learn(k, act, **o): return top(k, getattr(L, k), act, size=LS, **o)
LEARN = {"learn/" + k: learn(k, a) for k, a in dict(aro=std(43.8, -17, seed=2), deal=std(43.8, -17, seed=3, bus=False), illegal=std(43.8, -17, seed=1, bus=False), prerogative=std(43.8, -17, seed=5, bus=False), zoning=std(43.8, -17, seed=4),
    shortage=std(43.8, -17, seed=3, near=1.3), rents=std(43.8, -17, seed=1), history=std(47.8, -17, seed=2, T=14), megaprojects=a_mega, funding=a_funding, riders=a_riders).items()}
LEARN["learn/modes"] = learn("modes", a_modes, catch=[(-1.25, -174, 400), (-8.3, 226, 400)]); LEARN["learn/nita"] = learn("nita", a_nita, parked=lambda x, y: y > -10)
TOPS.update(LEARN)
# ---------- Learn's card pictures: one object each, and one thing on it moves ----------
import story as S
def card_cam(fitted=None):
    rig(60, target=(0, 0, 3), elev=27, azim=-58, sun=(48, -25), sun_e=3.3, world="#eef3f8", world_e=.62); c = bpy.context.scene.camera
    if fitted: c.data.ortho_scale, c.data.shift_x, c.data.shift_y = fitted
    else: fit(c, 900 / 620, margin=1.04)
def card(k, act, still=("crane", "lcar", "ltrain", "commuter", "bus", "car")):
    fn = getattr(S, "c_" + {"megaprojects": "mega"}.get(k, k))
    def bare():
        keep = {n: getattr(S, n) for n in still}
        for n in still: setattr(S, n, crane_mast if n == "crane" else (lambda *a, **q: None))
        try: fn()
        finally:
            for n, v in keep.items(): setattr(S, n, v)
    def go(out): start(k, 900, 620, bare, fn, card_cam, -1.25, 1.45); act(); save(out, samples=44, quality=84)
    return go
def cones():
    for i, x in enumerate((-6, -3, 0, 3, 6)): hop(pick(x - 1, x + 1, -10.4, -8.6, .05, 2.6), (x, -9.4, 0), up=.8, T=5, o=-.16 * i)
def gavel():
    """The gavel lifts and knocks twice, turning about the far end of its handle."""
    O = pick(-14, -2.6, -9, 3.6, 1.2, 6.5); O = [o for o in O if bb(o)[2] > .95 or bb(o)[1] < -3]; c = (-8.6, -7.2, 1.0); e = bpy.data.objects.new("piv", None); bpy.context.scene.collection.objects.link(e); e.location = c; bpy.context.view_layer.update()
    for o in O: o.parent = e; o.matrix_parent_inverse = e.matrix_world.inverted()
    pose = [0, 5, 10, 15, 20, 24]; N = []
    for i, a in enumerate(pose): e.rotation_euler = (math.radians(a), 0, 0); bpy.context.view_layer.update(); im, b = shot(O, f"g{i}", (.92, -6, 1, 7, 7) if i == 0 else None, samples=20); q = px(*c); E["parts"][f"g{i}"] = (im, q[0] - b[0], q[1] - b[1]); N.append(f"g{i}")
    for o in O: o.hide_render = True
    up = [N[1], N[2], N[3], N[4], N[5]]; knock = up + [N[5], N[5], N[3], N[1]] + [N[0]] * 4 + [N[1], N[2], N[2], N[1]]; item(k="spin", s=knock + [N[0]] * 55, a=rnd(px(*c)), T=4.5)
def c_modes_():
    n = part("train", new(lambda: clay.lcar(0, 0, 6.9)), (0, 0, 6.9)); X = 14.8
    item(k="run", s=n, a=rnd(px(0, 0, 6.9)), v=rnd(vec(1, 0)), K=[[0, -26], [3, 0, "out"], [6.5, 0], [9.5, 26, "in"], [11, 26]], T=11, o=4, c=clip(-X, X, 0, 4, 13)); front(0, "fgt"); lane(-4.6, .06, X, carparts(-4.6, (1, 2, 4), z=.06), 9, 2, off=2)
def c_funding_():
    n = part("car", new(lambda: clay.lcar(8.4, 0, .5)), (8.4, 0, .5)); item(k="run", s=n, a=rnd(px(8.4, 0, .5)), v=rnd(vec(1, 0)), K=[[0, 0], [2.6, 0], [4.8, 19, "in"], [5.6, 19], [8.4, 0, "out"]], T=8.4, o=0, c=clip(-1, 16.5, 0, -1, 8))
    coin_top(-3, 0, 2.4, k=2, T=8.4, o=0); coin_top(-9.4, 0, 2.4, k=2, T=8.4, o=-.3)
def c_nita_():
    X = 23.7; lane(6, .5, X, [part("metra", new(lambda: clay.commuter(0, 6, .5, cars=1)), (0, 6, .5))], 13, 1, h=8, pad=20, off=9); front(6, "fga", 1.0)
    lane(1, .5, X, [part("train", new(lambda: clay.ltrain(-7.3, 1, .5, cars=2)), (0, 1, .5))], 12, 1, h=7, pad=17, off=4, stop=0, dwell=3); front(1, "fgb", 1.0)
    lane(-5.2, .06, X, [part(f"bus{i}", new(lambda c=c: clay.bus(0, -5.2, stripe=c)), (0, -5.2, .06), (.085, 0, -5.2, 18, 5)) for i, c in enumerate(("navy", "star"))], 13, 2, pad=9)
def c_riders_():
    for o in pick(-13, 13, -6.4, -3.2, .1, 2.6): o.hide_render = True                                 # the crowd starts walking
    walkers(-5.4, 19, 5, z=.12, seed=2); walkers(-3.9, 19, 5, z=.12, seed=5)
CARDS = {"learn/cards/" + k: card(k, a) for k, a in dict(shortage=lambda: cranes(swing=70, low=11), rents=coins_at_later((-5.4, -1), (6.5, -6.2)), zoning=lambda: walkers(-17.95, 5.3, 2, z=.16, seed=1), illegal=cones, prerogative=gavel,
    aro=lambda: walkers(-7.9, 11.8, 5, z=.12, seed=3), deal=coins_at_later((-9.4, -3.4), (-3.6, -3.4), (2.2, -3.4)), megaprojects=lambda: walkers(-10.8, 16.8, 6, z=.12, seed=2), history=lambda: walkers(-7.6, 12.8, 3, z=.12, seed=4), modes=c_modes_, funding=c_funding_, nita=c_nita_, riders=c_riders_).items()}
TOPS.update(CARDS)

# ---------- where the Bears could play: one clay scene a site (stadiums.py), and the thing that moves there ----------
import stadiums as B
def st_cam(fitted=None):
    rig(60, target=(0, 0, 3), elev=31, azim=-58, sun=(48, -25), sun_e=3.3, world="#eef3f8", world_e=.62); c = bpy.context.scene.camera
    if fitted: c.data.ortho_scale, c.data.shift_x, c.data.shift_y = fitted
    else: fit(c, 1000 / 740, margin=1.05)
def boats(*P):
    """Sailboats that rock and drift a little."""
    for i, (x, y, s, d) in enumerate(P):
        n = part(f"boat{i}", new(lambda: B.boat(x, y, s)), (x, y, .1), (.2, x, y, 9 * s, 7 * s)); T = 26 + i * 9
        item(k="run", s=n, a=rnd(px(x, y, .1)), v=rnd(vec(0, 1)), K=[[0, -d], [T / 2, d, "io"], [T, -d, "io"]], T=T, o=i * 7, b=[.17 + i * .03, 1.6])
def laneY(x, z, Y, parts, T, back=False, off=0, h=5, pad=6, hw=1.0, f=None):
    """Things driving up or down the picture, along y. f = where they fade at the ends (a car cut off at the far edge left a corner hanging in the air)."""
    s = -1 if back else 1; C = [[round(v, 1) for v in px(*p)] for p in ((x + hw, -Y, z), (x + hw, -Y, z + h), (x - hw - 9, -Y, z + h), (x - hw - 9, Y, z + h), (x + hw, Y, z + h), (x + hw, Y, z))]
    for i, n in enumerate(parts): item(k="run", s=n, a=rnd(px(x, 0, z)), v=rnd(vec(0, 1)), K=[[0, -s * (Y + pad)], [T, s * (Y + pad)]], T=T, o=round(i * T / len(parts) + off, 2), c=C, **({"f": f} if f else {}))
def carsY(x, cols, T=11, back=False, off=0, Y=29.4):
    laneY(x, .13, Y, [part(f"cy{x}{i}", new(lambda: B.carY(x, 0, c)), (x, 0, .13), (.14, x, 0, 5.4, 9)) for i, c in enumerate(cols)], T, back, off, f=[Y - 5.5, Y - 2.2])
def s_hammond(): front(22, "fgy", lo=6); lane(21.4, 7.6, 40.4, carparts(21.4, (0, 2, 3, 4), z=7.6), 15, 4, h=4); item(k="fg", s="fgy"); boats((-32, -13, .95, 3)); walkers(-26.5, 40, 5, h=1.5, seed=2)
def s_arlington(): lane(26.4, .2, 40.4, [part("train", new(lambda: clay.commuter(-9.75, 26.4, .2, cars=2)), (0, 26.4, .2), (.23, 6, 26.4, 80, 6))], 19, 1, stop=0, dwell=4, h=9, pad=30, near=1.6); front(26.4, "fgt", lo=.3); walkers(-26.8, 40, 5, h=1.5, seed=3)
def s_southworks(): boats((27, -13, 1.3, 3), (33, 7, 1.6, 4)); walkers(-27.8, 13, 3, h=1.5, seed=4)
def s_lakefront(): boats((30, -10, 1.6, 4), (35, 14, 1.2, 3)); carsY(-35, ("#e6e8eb", "#2b5da0"), 12, back=True, off=2); carsY(-31, ("#c8354a", "#2f3a46", "#e09a2b"), 10); front_x(-31, "fgx")
def s_soldier(): boats((33, -13, 1.5, 3), (34, 11, 1.1, 4)); walkers(-27, 24, 5, h=1.5, seed=5)
def s_reese(): laneY(24, .7, 29.4, [part("tr", new(lambda: B.trainY(24, 9.75)), (24, 0, .7), None)], 17, h=5, pad=24, hw=1.6); front_x(24, "fgx"); walkers(-27.8, 15, 4, h=1.5, seed=1)
def front_x(x, name):
    """What stands in front of a lane that runs along y."""
    S = [o for o in bpy.context.scene.objects if o.type == "MESH" and not o.is_shadow_catcher and not o.hide_render and (lambda b: (b[0] + b[3]) / 2 > x + 2 and b[5] > 1)(bb(o))]
    if S: E["fronts"].append((name, S)); item(k="fg", s=name)
def s_bridgeport(): lane(23, 7.2, 40.4, [part("ltr", new(lambda: clay.ltrain(-7.65, 23, 7.2, cars=2, stripe="star")), (0, 23, 7.2), None)], 16, 1, stop=17, dwell=3.2, h=6, pad=19, near=1.5); front(23, "fgl", lo=6.6); walkers(-27.5, 40, 5, h=1.5, seed=3)
def s_onecentral(): boats((34, -8, 1.4, 4)); carsY(-20.8, ("#e6e8eb", "#2b5da0"), 12, back=True, off=3); carsY(-17.2, ("#c8354a", "#2f3a46", "#e09a2b"), 10); front_x(-17.2, "fgx")
def s_pin(): hop(new(B.redpin), (22, -17, 0), up=3.2, T=5, catcher=(.11, 22, -17, 16, 14), name="pin")
def st(name, act):
    def go(out):
        def still():
            B.LIVE[0] = True
            try: B.SITES[name]()
            finally: B.LIVE[0] = False
        start(name, 1000, 740, still, B.SITES[name], st_cam, -1.95, 1.0); act(); save(out)
    return go
BEARS = {"bears/" + k[2:]: st(k[2:], f) for k, f in dict(s_hammond=s_hammond, s_arlington=s_arlington, s_southworks=s_southworks, s_lakefront=s_lakefront, s_soldier=s_soldier, s_reese=s_reese, s_bridgeport=s_bridgeport, s_onecentral=s_onecentral, s_pin=s_pin).items()}

# ---------- icons ----------
def visit(objs, y, z, X=4.95, pad=9, T=8.5, catcher=None, h=6, half=None, name="v", off=0, back=False):
    """Something that waits in the middle of its tile, drives off the end and comes back in from the other side."""
    n = part(name, objs, (0, y, z), catcher); item(k="run", s=n, a=rnd(px(0, y, z)), v=rnd(vec(1, 0)), K=[[0, 0], [T - 3.6, 0], [T - 1.9, -pad if back else pad, "in"], [T - 1.88, pad if back else -pad], [T, 0, "out"]], T=T, o=off, f=[2.2, 7], c=clip(-X, X, y if half is None else half, z - 2.5, z + h))
def hop(objs, origin, up=1.1, T=6, o=0, catcher=None, name=None):
    """A quick jump and a small bounce, like a coin being tossed."""
    n = part(name or f"h{len(E['parts'])}", objs, origin, catcher); q = px(*origin)
    item(k="run", s=n, a=rnd(q), v=rnd(vec(0, 0, 1)), K=[[0, 0], [T - .95, 0], [T - .62, up, "out"], [T - .29, 0, "in"], [T - .19, up * .13, "out"], [T - .09, 0, "in"], [T, 0]], T=T, o=o, up=q[1] - abs(vec(0, 0, up + 1.6)[1]))
def stroll(y, n=2, z=.12, seed=0): walkers(y, 4.9, n, z=z, seed=seed)
def coin_top(x, y, r=1.6, k=1, **kw):
    """The top k coins of the stack standing here."""
    P = sorted(pick(x - .4, x + .4, y - .4, y + .4), key=lambda o: -bb(o)[5]); P = [o for o in P if abs(bb(o)[3] - bb(o)[0]) < r * 2.6][:k]
    for i, o in enumerate(P): b = bb(o); hop([o], (x, y, b[2]), up=1.5 - i * .55, **{**kw, "o": kw.get("o", 0) - i * .06})
def i_build():
    for i, x in enumerate((-2.3, 2.4)): hop(pick(x - 2.35, x + 2.35, -1.75, 4.2, .12), (x, 1.0, 0), up=.75, T=6, o=.35 * i)
def i_train(): visit(pick(-3.6, 4.8, -.8, 2.0, 3.72), .6, 3.75, half=.6, X=5.0)
def i_stadium():
    P = pick(-4, 4, -4.4, -3.5, .2); C = [new(lambda c=c: (clay.box(0, -3.9, .12, 1.3, .75, .32, mat(c, rough=.4), bevel=.1), clay.box(0, -3.9, .42, .7, .62, .24, "glassdk", bevel=.06))) for c in ("#41b6e6", "#c8102e", "#2f3a46")]
    for o in P: o.hide_render = True
    N = [part(f"c{i}", o, (0, -3.9, .1), (.13, 0, -3.9, 3, 1.4)) for i, o in enumerate(C)]; lane(-3.9, .1, 4.9, N, 7, 3, h=3, pad=1.2, near=.4)
def i_elevated(): visit(pick(-6, 6, -1.6, 2.4, 4.9 + .75), .4, 5.1, X=5.2, half=.4)
def i_streetcar(): visit(pick(-4.5, 4.5, -1.4, 1.4, .5, 4.85), 0, .3, catcher=(.08, 0, 0, 14, 6))
def i_brt(): visit(pick(-5.2, 4, -3.0, .1, .2), -1.4, .05, catcher=(.04, 0, -1.4, 16, 3))
def i_metra(): visit(pick(-6, 6, -1.6, 2, .55), .2, .5)
def i_infill():
    n = part("tr", new(lambda: kit.box(0, .4, 5.15, 9.0, 2.6, 2.6, mat("#d7dbe0", rough=.35, metal=.4), bevel=.3) and [kit.box(x, -.92, 6.3, 1.2, .05, .9, "glassdk", bevel=.01) for x in (-3, -1, 1, 3)] and kit.box(0, -.93, 5.8, 8.8, .05, .2, "star", bevel=0)), (0, .4, 5.1))
    item(k="run", s=n, a=rnd(px(0, .4, 5.1)), v=rnd(vec(1, 0)), K=[[0, -11.5], [2.4, 0, "out"], [5.4, 0], [7.8, 11.5, "in"], [9, 11.5]], T=9, o=3, c=clip(-5.2, 5.2, .4, 3, 11)); front(.4, "fg", .2)
def i_subway(): visit(pick(-5, 5, -4.7, -3.2, -.3, 2.3), -3.3, -.4, X=4.7, half=-4.5, h=4)
def i_drive(): visit(pick(-3.6, 1.2, -2.8, -.4, .1), -1.6, .05, catcher=(.055, -1.2, -1.6, 9, 4.4))
def i_safety(): visit(back=True, objs=pick(-5, 3, -3.2, -.2, .2), y=-1.6, z=.05, catcher=(.055, -1, -.9, 13, 4.4))
def i_services(): visit(back=True, objs=pick(-5.2, 3, -2.8, .3, .2), y=-1.2, z=.05, catcher=(.055, -.6, -1.2, 13, 4.4))
def i_spend(): visit(pick(-5, 3.4, -3.0, .1, .2), -1.4, .05, catcher=(.055, 0, -1.4, 14, 4.4))
def i_buy():
    for i, x in enumerate((-2.4, .2, 2.6)): hop(pick(x - 1.2, x + 1.2, -.7, 1.2, .2), (x, .2, 0), up=.8, o=-.2 * i)
def i_people():
    for i, (x, y) in enumerate([(-2.6, -2.2), (-1.2, -2.8), (0.2, -2.3), (1.6, -2.9), (3.0, -2.2), (-0.5, -3.8), (2.2, -3.9)]): hop(pick(x - .35, x + .35, y - .35, y + .35, .2), (x, y, 0), up=.5, o=-.13 * i, T=5)
def i_civic(): stroll(-4.0, 3)
def i_returns():
    for i, h in enumerate((1.4, 2.4, 2.0, 3.6, 4.8)):
        x = -3.2 + i * 1.6; n = part(f"b{i}", pick(x - .3, x + .3, -.2, 1, .3), (x, .4, 0)); a = [px(x + sx * .55, .4 + sy * .8, 0.1) for sx, sy in ((-1, -1), (1, -1), (1, 1))]
        c = [a[0], a[1], a[2], (a[2][0] + 1, -50), (a[0][0] - 1, -50)]
        item(k="run", s=n, a=rnd(px(x, .4, 0)), v=rnd(vec(0, 0, 1)), K=[[0, 0], [3.4, 0], [3.9, -h * .72, "io"], [5.2, 0, "back"]], T=5.6, o=round(-.14 * i, 2), c=[rnd(q) for q in c])
def i_pay():
    P = sorted(pick(-.4, .4, -.4, .4, .5, 4.0), key=lambda o: -bb(o)[5])[:2]
    for i, o in enumerate(P): hop([o], (0, 0, bb(o)[2]), up=1.15 - .5 * i, T=5, o=-.06 * i)
    front(-1.2, "fg", .1)
def coins_at(*L_):
    def f():
        for i, (x, y) in enumerate(L_): coin_top(x, y, k=2, T=6, o=-.25 * i)
    return f
def icon(name, fn, act, size=256):
    def go(out): start(name, size, size, fn, fn, icon_cam, -1.1); act(); save(out, samples=40, quality=86)
    return go
I2, I3 = icons2.ICONS, icons3.ICONS
ICONS = {k: icon(k, (I3 if k[1] == "_" else I2)[k], a) for k, a in dict(build=i_build, train=i_train, stadium=i_stadium, elevated=i_elevated, streetcar=i_streetcar, brt=i_brt, metra=i_metra, infill=i_infill, subway=i_subway,
    b_drive=i_drive, b_safety=i_safety, b_services=i_services, b_spend=i_spend, b_buy=i_buy, b_people=i_people, b_civic=i_civic, b_state=i_civic, p_cut=i_civic, p_returns=i_returns, p_pay=i_pay,
    b_property=coins_at((3.2, -1.6)), b_sales=coins_at((3.4, -3.0)), b_biz=coins_at((3.4, -2.6)), b_savings=coins_at((-2.8, .4), (0, -.2), (2.8, -.8)), p_bond=coins_at((2.6, 2.6)), p_extra=coins_at((-1.2, .6))).items()}

# ---------- the race for mayor: a ballot box at the top, and an icon for every issue, question and section ----------
import icons5 as M
def mayor():
    """A polling place: a big ballot box between two voting booths."""
    clay.slab(47, 25); clay.paved(0, 0, 46.4, 24.4); M.ballotbox(0, 1.4, 17, 9, 11)
    for s in (-1, 1):
        x, y = s * 16.6, 5.0; w = mat("#f4f6f8", rough=.5); c = mat("#41b6e6", rough=.7)
        for dx in (-4.1, 4.1): clay.box(x + dx, y, .13, .4, 5, 10.4, w, bevel=.06)
        clay.box(x, y + 2.4, .13, 8.2, .3, 10.4, w, bevel=.03); clay.box(x, y, 10.5, 8.9, 5.4, .45, w, bevel=.1)
        for j in range(8): clay.cyl(x - 3.5 + j, y - 2.4, 4.9, .55, 5.6, c, verts=16, bevel=.05)
        person(x + .2, y - 1.2, ["gold", "#7a5ea8"][s > 0], z=.13)
def slip(name, y, zs, make, up, T, o, drop):
    """Something dropped through a slot: it comes down, waits a moment and slides in."""
    n = part(name, new(make), (0, y, zs)); L_, R_ = px(-30, y, zs), px(30, y, zs)
    item(k="run", s=n, a=rnd(px(0, y, zs)), v=rnd(vec(0, 0, 1)), K=[[0, up], [T * .17, drop * .16, "out"], [T * .27, drop * .16], [T * .48, -drop, "io"], [T, -drop]], T=T, o=o, f=[up * .55, up], c=[rnd(L_), rnd(R_), (R_[0], -400), (L_[0], -400)], up=px(0, y, zs + up * .8 + drop)[1])
def a_mayor():
    slip("bal", 1.4, 11.68, lambda: M.ballot(0, 1.4, 11.68, 7.6, 8.6), 4.5, 4.4, 1.4, 9.4)
    walkers(-9.6, 23.2, 4, seed=2, z=.13); walkers(-6.6, 23.2, 3, seed=5, z=.13)
    E["items"].append(E["items"].pop(0))
def mayor_cam(fitted=None): return street_cam(fitted, target=(0, 0, 3), elev=23, azim=-66, sun=(48, -25))
TOPS["mayor"] = top("mayor", mayor, a_mayor, ps=2.3, cam=mayor_cam, size=(1240, 900))
GOLD = lambda: mat("#f0b323", rough=.35, metal=.4)
def race():
    """The same ballot box with stacks of coins where the booths were: money on its way into an election. The stacks aren't a chart."""
    clay.slab(47, 25); clay.paved(0, 0, 46.4, 24.4); M.ballotbox(0, 1.4, 17, 9, 11); g = GOLD(); rim = mat("#d99a12", rough=.5, metal=.3)
    for x, y, n in ((-19.2, 5.4, 9), (-13.6, 6.6, 6), (-17.0, .2, 4), (13.4, 6.4, 5), (18.9, 5.6, 8), (16.2, .4, 3)):
        for k in range(n): ox, oy = ((k * 37) % 9 - 4) * .035, ((k * 53) % 9 - 4) * .035; clay.cyl(x + ox, y + oy, .14 + k * .98, 2.45, .9, g, verts=48, bevel=.09); clay.cyl(x + ox, y + oy, .14 + k * .98 + .9, 1.9, .03, rim, verts=48, bevel=0)
def a_race():
    def c():
        g = GOLD(); L = [M.cyl(0, 0, 0, 3.9, .95, g, verts=64, bevel=.09), M.cyl(0, 0, .955, 3.05, .04, mat("#d99a12", rough=.5, metal=.3), verts=64, bevel=0), M.cyl(0, 0, -.04, 3.05, .04, mat("#d99a12", rough=.5, metal=.3), verts=64, bevel=0)]
        for o in L: z = o.location.z; o.rotation_euler = (math.pi / 2, 0, 0); o.location = (0, 1.4 + .5 - z, 11.68 + 3.95)
    slip("coin", 1.4, 11.68, c, 4.2, 3.8, 1.0, 8.6)
    for i, (x, y) in enumerate(((-19.2, 5.4), (18.9, 5.6))): coin_top(x, y, r=2.6, k=2, T=6, o=-.4 - 1.7 * i)
    walkers(-9.6, 23.2, 4, seed=2, z=.13); walkers(-6.6, 23.2, 3, seed=5, z=.13)
    E["items"].append(E["items"].pop(0))
TOPS["race"] = top("race", race, a_race, ps=2.3, cam=mayor_cam, size=(1240, 900))
SPK = (-14.4, -7.2, 0, 7.2, 14.4)
def debate():
    """A stage before a debate: speakers at lecterns, an audience and a TV camera. The people aren't anyone."""
    clay.slab(47, 25); clay.paved(0, 0, 46.4, 24.4); clay.box(0, 4.6, .13, 41, 12, 1.3, mat("#17365f", rough=.7), bevel=.12); clay.box(0, 10.1, 1.4, 41, .7, 12.2, mat("#2b5da0", rough=.75), bevel=.1)
    for k in range(18): clay.box(-19.3 + k * 2.27, 9.62, 1.4, 1.2, .5, 12.2, mat("#3a70b8", rough=.75), bevel=.2)
    clay.star(0, 9.2, 10.2, r=1.7, m="star", thick=.25); C = ["#7a5ea8", "gold", "#2e8f58", "#e07a3f", "#5f7d8c"]; r = random.Random(3)
    for x, c, k in zip(SPK, C, ("#e8c9a8", "#8d5b3e", "#f1d6ba", "#c99b77", "#a9764f")): person(x, 5.6, c, h=1.12, z=1.43, skin=k); M.lectern(x, 2.9, s=.8, z=1.43)
    for y, X in ((-5.2, (-17, -13.6, -10.2, -6.8, -3.4, 0, 3.4, 6.8, 10.2)), (-9.0, (-15.3, -11.9, -8.5, -5.1, -1.7, 1.7, 5.1, 8.5))):
        for x in X:
            w = mat("#f4f6f8", rough=.5); clay.box(x, y, .13, 1.9, 1.7, 1.1, w, bevel=.12); clay.box(x, y - .8, 1.1, 1.9, .25, 1.7, w, bevel=.1)
            if r.random() < .78: person(x, y, h=.92, z=.6)
    x, y = 18.6, -7.6; k = mat("#26313d", rough=.4)                                                     # the TV camera, on three legs, looking at the stage
    for a in (.5, 2.6, 4.7): clay.beam((x, y, 5.0), (x + 1.9 * math.cos(a), y + 1.9 * math.sin(a), .13), .16, "ink") if hasattr(clay, "beam") else M.cyl(x + .7 * math.cos(a), y + .7 * math.sin(a), .13, .14, 5, "ink", verts=10, bevel=0)
    clay.box(x, y, 5.0, 1.9, 3.4, 2.1, k, bevel=.2); o = M.cyl(x, y + 2.4, 6.05, .72, 1.6, k, verts=24, bevel=.06); o.rotation_euler = (math.pi / 2, 0, 0); clay.box(x, y - 1.0, 7.1, .5, 1.2, .5, "star", bevel=.1); person(x - 2.6, y - 1.6, "gold", z=.13)
def a_debate():
    w, d = mat("#fdfdfb", rough=.6), mat("#17365f", rough=.6)
    for i, (n, q) in enumerate(((1, 0), (3, 1), (0, 2))):
        x, z = SPK[n], 7.5
        def b():
            clay.box(x, 4.6, z, 5.2, .7, 3.0, w, bevel=.33); o = M.box(x - .9, 4.6, z - .45, 1.05, .6, 1.05, w, bevel=.05); o.rotation_euler = (0, math.radians(45), 0)
            for k in (-1, 0, 1): e = M.cyl(x + k * 1.3, 4.14, z + 1.5, .36, .2, d, verts=20, bevel=.02); e.rotation_euler = (math.pi / 2, 0, 0)
        nm = part(f"say{i}", new(b), (x, 4.6, z)); item(k="run", s=nm, a=rnd(px(x, 4.6, z)), v=rnd(vec(0, 0, 1)), K=[[0, -1.6], [.4, 0, "back"], [2.75, 0], [3.1, 1.2, "in"], [3.2, -1.6], [9.6, -1.6]], T=9.6, o=1.0 - 3.2 * q, f=[.35, 1.15])
TOPS["debate"] = top("debate", debate, a_debate, ps=2.3, cam=mayor_cam, size=(1240, 900))
# ---------- one subject a page (owner, Dec. 28, 2026): tools/art/tops2.py ----------
import tops2 as T2
def bubble(x, y, z, T=8.0, o=0, name="say"):
    """Somebody says something: a white bubble with three dots."""
    w, d = mat("#fdfdfb", rough=.6), mat("#17365f", rough=.6)
    def b():
        clay.box(x, y, z, 5.2, .7, 3.0, w, bevel=.33); q = M.box(x - .9, y, z - .45, 1.05, .6, 1.05, w, bevel=.05); q.rotation_euler = (0, math.radians(45), 0)
        for k in (-1, 0, 1): e = M.cyl(x + k * 1.3, y - .46, z + 1.5, .36, .2, d, verts=20, bevel=.02); e.rotation_euler = (math.pi / 2, 0, 0)
    item(k="run", s=part(name, new(b), (x, y, z)), a=rnd(px(x, y, z)), v=rnd(vec(0, 0, 1)), K=[[0, -1.6], [.4, 0, "back"], [T * .5, 0], [T * .5 + .4, 1.2, "in"], [T * .5 + .5, -1.6], [T, -1.6]], T=T, o=o, f=[.35, 1.15])
def n_news(): walkers(-9.2, 23.2, 5, seed=2, z=.13); hop(new(lambda: T2.sheet(18.0, -3.8, 2.62, 4.2, 3.0, h=.4)), (18.0, -3.8, 2.62), up=1.0, T=7)
def n_press(): bubble(12.6, .6, 6.6, T=7.5, o=1); walkers(-9.6, 23.2, 2, seed=1, z=.13)
def n_learn(): bubble(-18.0, 2.6, 6.6, T=8, o=1)
def n_about():
    n = part("pen", T2.put_pencil(-.4, -1.6), (-.4, -1.6, .42)); item(k="run", s=n, a=rnd(px(-.4, -1.6, .42)), v=rnd(vec(1, 0)), K=[[0, -15.2], [4.6, 0, "io"], [6.4, 0], [8.2, -15.2, "io"], [9, -15.2]], T=9, o=5.4, up=px(8, 4, 20)[1])
def n_grants():
    for x, y, o in ((14.4, 1.4, 0), (19.6, 3.4, -1.3)): coin_top(x, y, r=2.6, k=2, T=6, o=o)
    walkers(-9.6, 23.2, 3, seed=2, z=.13)
def n_ballot():
    """The pencil works down a column and leaves a mark at two of the three ovals."""
    X, T = -14.5, 11; A, B = T2.OV[0], T2.OV[2]
    for i, (x, y, t) in enumerate(((X, A, 1.7), (X, B, 5.4))):
        n = part(f"mk{i}", new(lambda: T2.mark(x, y)), (x, y, .5)); item(k="run", s=n, a=rnd(px(x, y, .5)), v=rnd(vec(0, 0, 1)), K=[[0, 3], [t, 3], [t + .02, 1.1], [t + .5, 0], [9.6, 0], [10.2, 2.4, "in"], [T, 3]], T=T, o=6.6, f=[.05, 1.2])
    n = part("pen", T2.put_pencil(X, A), (X, A, .42)); d = B - A; item(k="run", s=n, a=rnd(px(X, A, .42)), v=rnd(vec(0, 1)), K=[[0, 4], [1.2, 0, "io"], [2.4, 0], [4.6, d, "io"], [6.0, d], [8.2, 4, "io"], [T, 4]], T=T, o=6.6, up=px(X + 11, A + 5, 20)[1])
def n_legal(): walkers(-9.2, 23.2, 4, seed=3, z=.13)
def n_homes():
    n = part("load", new(lambda: T2.homes_load(-8, 3, 15.6)), (-8, 3, 15.6)); a, b = px(-60, 4.2, 26.7), px(60, 4.2, 26.7); item(k="run", s=n, a=rnd(px(-8, 3, 15.6)), v=rnd(vec(0, 0, 1)), K=[[0, 3.4], [3.6, 0, "io"], [6, 0], [9.4, 3.4, "io"], [11.4, 3.4]], T=11.4, o=0, c=[rnd(a), rnd(b), (b[0], b[1] + 900), (a[0], a[1] + 900)])
    walkers(-9.8, 23.2, 4, seed=2, z=.13)
def n_zoning():
    for f in range(4):
        z = .3 + f * 4.1; n = part(f"g{f}", new(lambda: T2.glass_floor(f)), (0, 2, z)); t = .8 + f * .8; item(k="run", s=n, a=rnd(px(0, 2, z)), v=rnd(vec(0, 0, 1)), K=[[0, 3], [t, 3], [t + .7, 0, "out"], [9.6, 0], [10.4, 3, "in"], [11, 3]], T=11, o=6, f=[.1, 2.6], up=px(0, 9.2, 21)[1])
    walkers(-10.4, 23.2, 4, seed=4, z=.13)
def n_affordable(): hop(new(lambda: T2.key(-19, -8.6, .14, .92)), (-19, -8.6, .14), up=1.6, T=6.5); walkers(-6.6, 23.2, 3, seed=2, z=.13)
def n_rents():
    n = part("p9", new(lambda: clay.person(-8.2, 4.0, "star", z=.63)), (-8.2, 4.0, .63)); item(k="run", s=n, a=rnd(px(-8.2, 4.0, .63)), v=rnd(vec(1, 0)), K=[[0, -5.4], [3.4, 2.4], [6, 2.4], [9.4, -5.4], [11, -5.4]], T=11, o=4, b=[1.9, 2.0]); walkers(-4.4, 23.2, 3, seed=5, z=.13)
def n_streets():
    X = 23.8; walkers(10.4, X, 3, seed=2, z=.2); lane(6.5, .09, X, [part("bk0", new(lambda: T2.bike(0, 6.5)), (0, 6.5, .09)), part("bk1", new(lambda: T2.bike(0, 6.5, col="navy", rider="#2e9d57")), (0, 6.5, .09))], 9, 3, pad=6)
    lane(1.9, .05, X, buspart(1.9), 12, 1, stop=6, dwell=3, pad=9, off=6); lane(-6.4, .05, X, carparts(-6.4, (2, 4, 1)), 8, 3); front(-6.4, "fgs", lo=.6)
def n_capital():
    lane(5.4, 6.4, 23.4, [part("jet", new(lambda: T2.plane(0, 5.4, 6.4)), (0, 5.4, 6.4), None)], 10, 1, stop=8, dwell=2.4, h=9, pad=12, near=9.4); front(5.4, "fgj", lo=1.2)
def t2(name, fn, act, ps=2.3, catch=-1.25, size=(1240, 900), extra=None): return top(name, T2.S[fn], act, ps=ps, cam=mayor_cam, catch=catch, size=size)
NEW = {"news": ("news", n_news), "press": ("press", n_press), "learn_head": ("learn", n_learn), "about": ("about", n_about), "grants": ("grants", n_grants), "legal": ("legal", n_legal), "ballot": ("ballot", n_ballot), "progress/homes": ("homes", n_homes), "progress/zoning": ("zoning", n_zoning),
       "progress/affordable": ("affordable", n_affordable), "progress/rents": ("rents", n_rents), "progress/streets": ("streets", n_streets), "progress/capital": ("capital", n_capital)}
TOPS.update({k: t2(k.split("/")[-1], f, a, ps=1.5 if f == "streets" else 2.3, catch=-8.4 if f == "capital" else -1.25) for k, (f, a) in NEW.items()})
def frames(sets, c, T, order=None, pre="q", samples=20):
    """Hand-made frames: each set is a list of objects, drawn one after another at the same spot."""
    N = []; q = px(*c); al = {o for S in sets for o in S}
    for i, S in enumerate(sets):
        if callable(S): S = S()
        im, b = shot(S, f"{pre}{i}", samples=samples); E["parts"][f"{pre}{i}"] = (im, q[0] - b[0], q[1] - b[1]); N.append(f"{pre}{i}")
    for o in al: o.hide_render = True
    item(k="spin", s=[N[i] for i in order] if order else N, a=rnd(q), T=T)
def pivot(O, c):
    e = bpy.data.objects.new("piv", None); bpy.context.scene.collection.objects.link(e); e.location = c; bpy.context.view_layer.update()
    for o in O: o.parent = e; o.matrix_parent_inverse = e.matrix_world.inverted()
    return e
def turn(jobs, show, c, T, poses, pre="q", order=None):
    """Frames of things turning in place: jobs = [(pivot, how many degrees per unit)], poses = the units."""
    N = []; q = px(*c)
    for i, u in enumerate(poses):
        for e, k in jobs: e.rotation_euler = (0, 0, math.radians(k * u))
        bpy.context.view_layer.update(); im, b = shot(show, f"{pre}{i}", samples=20); E["parts"][f"{pre}{i:02d}"] = (im, q[0] - b[0], q[1] - b[1]); N.append(f"{pre}{i:02d}")
    for o in show: o.hide_render = True
    item(k="spin", s=[N[i] for i in order] if order else N, a=rnd(q), T=T)
def i_mpolice():
    O = pick(-4.6, 4.6, -3, .7, .3); L_ = sorted([o for o in O if bb(o)[2] > 2.9], key=lambda o: bb(o)[1]); on = [o.data.materials[0] for o in L_]; off = [mat("#7d2733", rough=.4), mat("#3d6f8c", rough=.4)]
    L_[1].data.materials[0] = off[1]; visit(O, -1, .05, back=True, catcher=(.055, -.4, -1, 13, 4.6), pad=9.5, T=9)
    L_[1].data.materials[0] = on[1]; L_[0].data.materials[0] = off[0]; part("v2", O, (0, -1, .05), (.055, -.4, -1, 13, 4.6)); E["items"][-1].update(s=["v", "v2"], r=4)
def i_mcare():
    O = pick(-2, 2, 0, 1, 4.6); n = part("heart", O, (0, .3, 4.1)); item(k="beat", s=n, a=rnd(px(0, .3, 4.1)), T=1.5, z=.13); stroll(-3.6, 2, seed=1)
def i_mschool(): visit(pick(-2, 5.2, -4.4, -2.2, .3), -3.1, .1, half=-3.1, catcher=(.105, 2.2, -3.1, 11, 2.4), pad=8.5, T=9)
def i_mglobe():
    O = pick(-3, 3, -3, 3, 2.2, 6.2); R = [o for o in O if bb(o)[5] - bb(o)[2] > 5.1]; G = [o for o in O if o not in R]; turn([(pivot(G, (0, 0, 3.6)), 9)], O, (0, 0, 3.6), 11, range(40))
def i_mwater():
    for o in pick(.2, 3.5, -1.6, -1, .2, 3.6):
        if bb(o)[3] - bb(o)[0] < 1.1 and bb(o)[5] - bb(o)[2] < 1.1: o.hide_render = True
    w = mat("#6db7e8", rough=.08, spec=.7); S = []
    for f in range(8):
        def arc(f=f):
            for i in range(-1, 14):
                u = (i + f / 8) / 12
                if 0 <= u <= 1.0: kit.sphere(.35 + u * 2.9, -1.2 - .1 * u, 2.45 + 1.0 * u - 3.2 * u * u, (.3 + .2 * u) * (1.16 if i % 3 == 0 else .92), w, sub=3)
            kit.cyl(3.15, -1.35, .2, .5 + f * .14, .05, mat("#a9d5f2", rough=.1), verts=32, bevel=0)
        S.append(new(arc))
    frames(S, (0, 0, 0), .72)
def i_qshot():
    for o in list(bpy.context.scene.objects):
        if o.type == "MESH" and bb(o)[2] > 3.5 and abs((bb(o)[0] + bb(o)[3]) / 2) > 1.5: o.hide_render = True
    A = [new(lambda k=k: M.ring(k)) for k in range(3)]; tip = pick(-.3, .3, .3, .9, 7.6)
    frames([tip, A[0], A[0] + A[1], A[0] + A[1] + A[2], A[1] + A[2], A[2]], (0, .6, 6), 3.2, [0, 1, 2, 3, 4, 5, 0, 0, 0, 0, 0, 0, 0, 0]); [setattr(o, "hide_render", False) for o in tip]
def i_qcops(): hop(pick(-3, 3, -2, 3, 1.74), (0, .5, 1.75), up=1.3, T=5)
def i_qhead():
    for k, x in enumerate((-3.4, -1.7, 0, 1.7, 3.4)): hop(pick(x - .5, x + .5, -3.7, -2.7, .2), (x, -3.2, 0), up=.7, T=5, o=-.16 * k)
def i_qflats():
    for i, x in enumerate((-3.05, 0, 3.05)): hop(pick(x - 1.5, x + 1.5, -1.8, 3.5, .12), (x, .8, 0), up=.8, T=6, o=-.22 * i)
def i_mvs():
    for i, x in enumerate((-2.35, 2.35)): hop(pick(x - 1.6, x + 1.6, -2, .6, .11), (x, -.6, 0), up=.65, T=4, o=-2 * i)
def i_msplit():
    O = pick(-4, 4, -.6, .4, 3.4, 7.4); O = [o for o in O if bb(o)[5] - bb(o)[2] < 2]; O.sort(key=lambda o: bb(o)[2]); post = pick(-.3, .3, .3, .5, 3)
    P = [pivot([o], (0, .4, 0)) for o in O]; n = 10; turn([(P[0], 1), (P[1], -1)], O + post, (0, .4, 5), 5, [9 * math.sin(math.pi * (i / (n - 1) - .5)) for i in range(n)], order=[*range(n), *[n - 1] * 6, *range(n - 1, -1, -1), *[0] * 6])
def i_mfund():
    g = mat("#f0b323", rough=.35, metal=.35)
    def c(): o = M.cyl(0, 0, 5.7, 1.0, .32, g, verts=32, bevel=.03); o.rotation_euler = (math.pi / 2, 0, 0); o.location = (0, 0, 6.7)
    slip("coin", 0, 5.95, c, 2.4, 3.2, .6, 2.3); front(-2, "fgl", lo=5.3)
def i_mvote():
    for o in pick(-1.6, 1.6, -.3, .3, 4.5, 8):
        if bb(o)[4] - bb(o)[1] < .3 and bb(o)[5] > 5.32: o.hide_render = True
    slip("bal", 0, 5.3, lambda: M.ballot(0, 0, 5.3), 2, 4.2, 1.2, 3.8)
def i_mtv():
    for o in pick(-4, 4, .1, .34, 2.6, 7.2): o.hide_render = True
    frames([new(lambda k=k: M.screen(k)) for k in range(3)], (0, .3, 4), 7.5)
def i_mdoor():
    def who(): person(-.4, -2.6, "gold", h=1.75, z=.12); w = M.box(-.4 + .62, -2.75, 1.75, .62, .1, .8, mat("#fdfdfb", rough=.6), bevel=.03); w.rotation_euler = (0, 0, .3)
    hop(new(who), (-.4, -2.6, .12), up=.55, T=4); stroll(-4.1, 1, seed=3)
ICONS.update({k: icon(k, M.ICONS[k], a) for k, a in dict(m_tv=i_mtv, m_door=i_mdoor, m_police=i_mpolice, m_care=i_mcare, m_school=i_mschool, m_globe=i_mglobe, m_water=i_mwater, q_shot=i_qshot, q_cops=i_qcops, q_head=i_qhead, q_flats=i_qflats, m_vs=i_mvs, m_split=i_msplit, m_fund=i_mfund, m_vote=i_mvote).items()})

if __name__ == "__main__":
    what, out = sys.argv[1], sys.argv[2]; bad = 0
    for k in (BEARS if what == "bears" else TOPS if what == "tops" else LEARN if what == "learn" else CARDS if what == "cards" else ICONS if what == "icons" else what.split(",")):
        d = out if k in TOPS and "/" not in k else os.path.join(out, "icons") if k in ICONS else os.path.join(out, os.path.dirname(k))
        try: (TOPS.get(k) or BEARS.get(k) or ICONS[k])(d)
        except Exception as ex: import traceback; traceback.print_exc(); print("FAILED", k, ex, flush=True); bad = 1
    sys.exit(bad)
