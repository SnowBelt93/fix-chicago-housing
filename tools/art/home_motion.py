"""Home page motion samples in clay.
    python3.11 tools/art/home_motion.py <city|housing|transit|budget|pensions|bears|still_<look>> <outdir> <frames> <w> <h> <samples>
city: one small Chicago with the L, a crane, boats and traffic moving (loops). The other five act out a fix once.
still_day / still_snow / still_night / still_snownight: the same city by season and hour. Writes spots.json (where things are)."""
import sys, os, math, random, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bpy
from mathutils import Vector
from clay import *
from bpy_extras.object_utils import world_to_camera_view

ease = lambda t: (lambda u: 1 - (1 - u) ** 3)(max(0.0, min(1.0, t)))
smooth = lambda t: (lambda u: u * u * (3 - 2 * u))(max(0.0, min(1.0, t)))
def bounce(t):
    t = max(0.0, min(1.0, t))
    if t < .62: return (t / .62) ** 2
    u = (t - .62) / .38; return 1 - 0.09 * math.sin(math.pi * u)

def group(fn, at=(0, 0, 0)):
    """Everything fn builds hangs from one empty at `at`, so it can be moved, turned or scaled as a piece."""
    before = set(bpy.data.objects); fn(); new = [o for o in bpy.data.objects if o not in before]
    e = bpy.data.objects.new("grp", None); bpy.context.scene.collection.objects.link(e); e.location = at
    for o in new:
        if o.parent is None: o.parent = e; o.matrix_parent_inverse.identity(); o.location = o.location - Vector(at)
    return e
def hide(e, on):
    for o in [e] + list(e.children_recursive): o.hide_render = on

# ---------- pieces ----------
def city_hall(x, y0, W=17.0, D=12.0):
    st = mat("#e6dfd0", rough=0.75); cy = y0 + D / 2
    box(x, cy, 0, W + 2.4, D + 2.4, 0.8, st, bevel=0.06); box(x, cy, 0.8, W, D, 3.4, st, bevel=0.05)
    box(x, cy, 4.2, W - 1.4, D - 1.4, 9.4, mat("#d8d0bf", rough=0.8), bevel=0.04)
    n = 7
    for k in range(n):
        cx = x - W / 2 + 0.9 + k * (W - 1.8) / (n - 1); cyl(cx, y0 + 0.75, 4.2, 0.52, 9.4, st, verts=18, bevel=0.03)
        if k < n - 1:
            for f in range(3): pane(cx + (W - 1.8) / (n - 1) / 2, y0 + 0.68, 5.0 + f * 3.0, 1.1, 1.9)
            box(cx + (W - 1.8) / (n - 1) / 2, y0 - 0.02, 0.9, 1.2, 0.06, 2.5, "glassdk", bevel=0.01)
    for k in range(5):
        yy = y0 + 0.9 + k * (D - 1.8) / 4; cyl(x + W / 2 - 0.75, yy, 4.2, 0.52, 9.4, st, verts=18, bevel=0.03)
        if k < 4:
            for f in range(3): pane(x + W / 2 - 0.68, yy + (D - 1.8) / 8, 5.0 + f * 3.0, 1.1, 1.9, face="+x")
    box(x, cy, 13.6, W + 0.6, D + 0.6, 1.0, st, bevel=0.06); box(x, cy, 14.6, W - 0.6, D - 0.6, 2.0, st, bevel=0.05)
    box(x, cy, 16.6, W, D, 0.5, st, bevel=0.05); box(x, cy, 16.7, W - 1.4, D - 1.4, 0.5, mat("#a9c59a", rough=0.95), bevel=0.05)
    cyl(x, cy, 17.0, 0.12, 6.0, "steel", verts=8, bevel=0); fl = [(0, "white"), (0.55, "flag"), (0.95, "white"), (1.35, "flag"), (1.75, "white")]
    for z, c in fl: box(x + 1.6, cy, 20.2 + z, 3.0, 0.08, 0.56, c, bevel=0)
    return 17.0

def stadium(x, y, r=11.0):
    k = r / 15
    cyl(x, y, 0, r, 7.5 * k, mat("#e9edf1", rough=0.55), verts=64, bevel=0.1); cyl(x, y, 7.2 * k, r * 1.04, 1.1 * k, mat("navy", rough=0.45), verts=64, bevel=0.08)
    for i in range(36):
        a = i / 36 * 2 * math.pi; box(x + 1.01 * r * math.cos(a), y + 1.01 * r * math.sin(a), 0, 0.45, 0.45, 7.2 * k, mat("#c9d1da", rough=0.5), bevel=0.03, rot=a)
    sphere(x, y, 8.0 * k, r * 0.96, mat("#f6f8fa", rough=0.25, spec=0.6), sub=4, sz=0.33)

def tube(x, y, H=11.0, r=1.9):
    cyl(x, y, 0, r + 0.5, 0.5, mat("navy", rough=0.5), verts=32, bevel=0.08)
    for a in range(4): cyl(x + r * math.cos(a * math.pi / 2 + .6), y + r * math.sin(a * math.pi / 2 + .6), 0.5, 0.08, H, "steel", verts=8, bevel=0)
    cyl(x, y, 0.5, r - 0.05, H, mat("#cfe6f3", rough=0.1, alpha=0.16, spec=0.6), verts=32, bevel=0)
    cyl(x, y, 0.5 + H, r + 0.2, 0.35, mat("steel", rough=0.5), verts=32, bevel=0.06)
def ring(x, y, z, r=2.0, m="flag"):
    bpy.ops.mesh.primitive_torus_add(location=(x, y, z), major_radius=r, minor_radius=0.13); o = bpy.context.object; o.data.materials.append(mat(m, rough=0.4, emit=0.3)); return o

def boat(x, y, col="white"):
    prism([(x - 2.4, y - 0.8), (x + 1.4, y - 0.9), (x + 3.0, y), (x + 1.4, y + 0.9), (x - 2.4, y + 0.8)], 0.0, 0.8, mat(col, rough=0.4), bevel=0.08)
    cyl(x + 0.1, y, 0.8, 0.07, 6.2, "steel", verts=6, bevel=0)
    for pts, c in (([(0.0, 1.4), (-2.3, 1.4), (0.0, 6.6)], "#ffffff"), ([(0.3, 1.4), (2.6, 1.2), (0.3, 5.6)], "star" if col == "white" else "flag")):
        me = bpy.data.meshes.new("sail"); vs = [(x + px + 0.1, y + s, pz) for s in (-0.03, 0.03) for px, pz in pts]
        me.from_pydata(vs, [], [(0, 1, 2), (5, 4, 3), (0, 3, 4, 1), (1, 4, 5, 2), (2, 5, 3, 0)]); me.update()
        o = bpy.data.objects.new("sail", me); bpy.context.scene.collection.objects.link(o); o.data.materials.append(mat(c, rough=0.7))

# ---------- the city ----------
SPOTS = {}
def city():
    slab(100, 74); LX = 31
    box((LX + 50) / 2 - 0.2, 0, 0.0, 50 - LX - 0.4, 73.4, 0.12, mat("#8fc3de", rough=0.15, spec=0.7), bevel=0.05)                 # lake
    box(LX - 1.5, 0, 0, 3.0, 73.4, 0.3, mat("#efe5cc", rough=0.95), bevel=0.05)                                                   # beach
    box(-9.6, 0, 0, 78.8, 73.4, 0.08, mat(GRASS, rough=0.95), bevel=0.04)
    for y, d in ((-32.6, 6.2), (9.2, 5.6)):
        box(-9.6, y, 0.03, 78.8, d, 0.1, mat(ASPHALT, rough=0.9), bevel=0.02)
        for k in range(15): box(-46.5 + k * 5.2, y, 0.13, 2.2, 0.16, 0.02, "white", bevel=0)
    box(-9.6, -28.2, 0.03, 78.8, 2.4, 0.18, mat("curb", rough=0.85), bevel=0.03); box(-9.6, 13.1, 0.03, 78.8, 2.0, 0.18, mat("curb", rough=0.85), bevel=0.03)
    y0 = -24.5
    bungalow(-43, y0); flats(-34.5, y0, floors=2, wall="#a65a42"); flats(-26.8, y0, floors=3); sixflat(-15.5, y0)
    frame_up(1.5, y0, 13, 12, 5, done=3, col="#d7dadd"); SPOTS["housing"] = (1.5, y0 + 4, 12)
    midrise(19.5, y0, W=14, floors=3, D=12, seed=4)
    for x in (-47.5, -38.6, -30.6, -22.6, -6.8, 10.4, 27.6): tree(x, -27.0, 0.85)
    el_track([(-49, 1.0), (27, 1.0)], z=7.0); el_station(-15, 1.0, z=7.0, L=26); SPOTS["transit"] = (-13, 1, 9)
    for k in range(9): tree(-45 + k * 8.6, -5.2, 0.7)
    city_hall(-1, 17); SPOTS["budget"] = (-1, 20, 9)
    for k in range(4): tube(13.5 + (k % 2) * 5.2, 18.0 + (k // 2) * 5.4); 
    for k, n in enumerate((6, 5, 7, 4)): coins(13.5 + (k % 2) * 5.2, 18.0 + (k // 2) * 5.4, n, r=1.55, z=0.55)
    for k in range(4): ring(13.5 + (k % 2) * 5.2, 18.0 + (k // 2) * 5.4, 10.2)
    SPOTS["pensions"] = (16, 20.5, 6)
    box(-33, 24.5, 0.04, 31, 23.4, 0.08, mat("#dfe3e7", rough=0.85), bevel=0.02); stadium(-36, 25.5, 10.2); SPOTS["bears"] = (-35, 25, 4)
    for r in range(4):
        for c in range(2): car(-22.8 + c * 5.2, 16.5 + r * 3.2, random.choice(["#5f7d8c", "#c9ced3", "navy", "#8f3b34", "gold"]), z=0.1)
    glass_tower(-13, 27, W=9, D=8, floors=9, podium=1); glass_tower(23, 27.5, W=8, D=7, floors=7, podium=1, glass="#8fb0c8")
    for x, y in ((-20.5, 33), (8.5, 32), (8.5, 16.5), (27.6, 16), (27.6, 8), (27.6, -6), (27.6, -15), (-48, 15)): tree(x, y, 0.9)
    crowd(28.2, 30.6, -30, 30, 10, h=1.25, seed=4, z=0.3); crowd(-46, 24, -28.9, -27.6, 12, h=1.25, seed=3, z=0.2); crowd(-8, 7, 14.0, 15.4, 8, h=1.25, seed=6, z=0.2)
    # movers
    M = {}
    M["train"] = group(lambda: ltrain(0, 1.0, 7.9, cars=2, stripe="star"))
    M["crane"] = group(lambda: (box(9.6, -13, 0, 0.1, 0.1, 0.1, "steel"), crane_top(9.6, -13, 25)), at=(9.6, -13, 0))
    box(9.6, -13, 0, 1.2, 1.2, 25, mat("star", rough=0.45), bevel=0.04)
    M["boats"] = [group(lambda: boat(39, -20), at=(39, -20, 0)), group(lambda: boat(44, 6, "navy"), at=(44, 6, 0)), group(lambda: boat(38, 24), at=(38, 24, 0))]
    M["cars"] = [(group(lambda c=c, y=y, f=f: car(0, y, c, z=0.12, flip=f), at=(0, y, 0)), y, f, o) for c, y, f, o in
                 (("#d7a13b", -34.0, False, .1), ("#2b5da0", -34.0, False, .62), ("#c9ced3", -31.1, True, .3), ("#8f3b34", 7.8, False, .45), ("#5f7d8c", 10.6, True, .8), ("#6b8f71", 10.6, True, .2))]
    M["bus"] = group(lambda: bus(0, -31.1, z=0.12, flip=True), at=(0, -31.1, 0))
    return M
def crane_top(x, y, h, jib=17):
    m = mat("star", rough=0.45); box(x + (jib - 6) / 2, y, h, jib + 6, 0.9, 0.9, m, bevel=0.04); box(x - 4.6, y, h + 0.9, 2.4, 1.6, 1.3, mat("grey", rough=0.7), bevel=0.05)
    box(x, y, h + 0.9, 1.0, 1.0, 2.4, m, bevel=0.04); cyl(x + jib - 4, y, h - 7, 0.06, 7, "ink", verts=6, bevel=0); box(x + jib - 4, y, h - 9.4, 3.4, 2.6, 2.4, mat("#d7dadd", rough=0.6), bevel=0.05)
    pane(x + jib - 4, y - 1.31, h - 8.9, 1.2, 1.4)
def city_pose(M, t):
    """t 0..1, loops. The train runs out, waits at the station, and comes back."""
    c = 0.5 - 0.5 * math.cos(2 * math.pi * t); M["train"].location = (-41 + 44 * smooth(c), 0, 0)
    M["crane"].rotation_euler = (0, 0, math.radians(150 + 38 * math.sin(2 * math.pi * t)))
    for k, b in enumerate(M["boats"]):
        a = 2 * math.pi * (t + k * .33); b.location = ((39, 44, 38)[k] + 1.4 * math.sin(a), (-20, 6, 24)[k] + 2.6 * math.cos(a), 0.1); b.rotation_euler = (0.05 * math.sin(2 * a), 0.05 * math.cos(2 * a), 1.2 + 0.3 * math.cos(a))
    def drive(e, y, flip, o):
        u = (t + o) % 1; x = -47 + 72 * (1 - u if flip else u); s = min(1, 14 * u, 14 * (1 - u)); e.location = (x, y, 0); e.scale = (max(s, .001),) * 3
    for e, y, f, o in M["cars"]: drive(e, y, f, o)
    drive(M["bus"], -31.1, True, .72)
CAM = dict(target=(0, 0, 5), elev=39, azim=-60)

def looks(name):
    """Season and hour, applied to the finished scene."""
    snow, night = "snow" in name, "night" in name
    for m in bpy.data.materials:
        if not m.use_nodes: continue
        nt = m.node_tree; b = nt.nodes.get("Principled BSDF")
        if not b: continue
        if snow and not any(k in m.name for k in ("8fc3de", "c3c8c6", "gold", "star_", "navy", "glass")):
            g = nt.nodes.new("ShaderNodeNewGeometry"); s = nt.nodes.new("ShaderNodeSeparateXYZ"); r = nt.nodes.new("ShaderNodeMapRange"); mx = nt.nodes.new("ShaderNodeMix"); mx.data_type = "RGBA"
            r.inputs[1].default_value, r.inputs[2].default_value = 0.35, 0.7
            nt.links.new(g.outputs["Normal"], s.inputs[0]); nt.links.new(s.outputs["Z"], r.inputs[0]); nt.links.new(r.outputs[0], mx.inputs["Factor"])
            col = [i for i in mx.inputs if i.type == "RGBA"]; col[0].default_value = b.inputs["Base Color"].default_value; col[1].default_value = (.88, .91, .95, 1)
            nt.links.new([o for o in mx.outputs if o.type == "RGBA"][0], b.inputs["Base Color"])
        if night and m.name.startswith("star_"): b.inputs["Emission Color"].default_value = hexrgb("#e4002b"); b.inputs["Emission Strength"].default_value = 0.55
        if night and ("glass" in m.name or "9fc7e2" in m.name):
            oi = nt.nodes.new("ShaderNodeObjectInfo"); r = nt.nodes.new("ShaderNodeMath"); r.operation = "GREATER_THAN"; r.inputs[1].default_value = 0.42; mu = nt.nodes.new("ShaderNodeMath"); mu.operation = "MULTIPLY"; mu.inputs[1].default_value = 2.6
            nt.links.new(oi.outputs["Random"], r.inputs[0]); nt.links.new(r.outputs[0], mu.inputs[0]); nt.links.new(mu.outputs[0], b.inputs["Emission Strength"]); b.inputs["Emission Color"].default_value = hexrgb("#ffc870")
    if night:
        L = bpy.data.objects["sun"].data; L.energy = 0.55; L.color = (.55, .68, 1); w = bpy.context.scene.world.node_tree.nodes["Background"]; w.inputs[0].default_value = hexrgb("#5b78b0"); w.inputs[1].default_value = 0.35

# ---------- five fixes, acted out ----------
def lotland(w=44, d=28):
    slab(w, d); f = -d / 2
    box(0, f + 2.8, 0, w - .5, 5, 0.05, mat(ASPHALT, rough=0.9), bevel=0.02); box(0, f + 6.6, 0, w - .5, 2.4, 0.16, mat("curb", rough=0.85), bevel=0.03)
    box(0, (f + 7.9 + d / 2 - .3) / 2, 0, w - .5, d / 2 - .3 - f - 7.9, 0.08, mat(GRASS, rough=0.95), bevel=0.04)
    return f + 10
def floor_mod(x, y0, k, W=13.0, D=12.0, FH=3.0):
    z = k * FH; cy = y0 + D / 2; box(x, cy, z, W, D, FH, mat("#d7dadd" if k else "#4a4f57", rough=0.6), bevel=0.05)
    n = 5; ac = ["#2f86c9", "#f0a43a", "#f2c53d", "#41b6e6"]
    for c in range(n):
        cx = x - W / 2 + W * (c + .5) / n
        if k: pane(cx, y0 - .01, z + .7, .62 if c % 2 else 1.2, 1.7); box(cx + 1.0, y0 - .04, z + .7, .3, .06, 1.7, mat(ac[(c + k) % 4], rough=.5), bevel=.01)
        else: box(cx, y0 - .04, .35, W / n - .5, .06, 2.0, mat("#9fc7e2", rough=.1, spec=.6), bevel=.01); box(cx, y0 - .5, 2.5, W / n - .3, 1, .14, mat(ac[c % 4], rough=.6), bevel=.03)
    for c in range(3): pane(x + W / 2 + .01, y0 + 2 + c * 3.8, z + .7, .9, 1.7, face="+x")
def housing():
    y0 = lotland(); flats(-14.5, y0, floors=2, wall="#a65a42", D=11); bungalow(14.5, y0, D=10)
    for x in (-19.5, -8.6, 8.6, 19.5): tree(x, y0 - 2.6, .8)
    F = [group(lambda k=k: floor_mod(0, y0, k)) for k in range(7)]
    roof = group(lambda: (box(0, y0 + 6, 21, 13.3, 12.3, .5, mat("#eef0f1", rough=.6), bevel=.04), box(-2, y0 + 7, 21.5, 3, 3, 1.8, mat("#b9bcbf", rough=.7), bevel=.05)))
    top = group(lambda: star(0, y0 + 6, 25.6, 1.5), at=(0, y0 + 6, 25.6))
    def pose(t):
        for k, e in enumerate(F + [roof]):
            u = (t - k * .105) / .16; hide(e, u <= 0); e.location = (0, 0, 13 * (1 - bounce(u)))
        u = ease((t - .86) / .14); top.scale = (max(u, .001),) * 3; hide(top, u <= 0); top.rotation_euler = (0, 0, 2.4 * (1 - u))
    return pose, dict(target=(0, 0, 11), elev=24, azim=-60)
def transit():
    slab(76, 34); box(0, -13, 0, 75.5, 6, .05, mat(ASPHALT, rough=.9), bevel=.02); box(0, 3.3, 0, 75.5, 26.4, .08, mat(GRASS, rough=.95), bevel=.04)
    for x, k in ((-31, 0), (-23, 1), (-14, 0), (-5, 2), (4, 0), (13, 1), (22, 0), (31, 2)):
        [lambda: flats(x, 3.5, floors=3, D=9), lambda: flats(x, 3.5, floors=2, wall="#a65a42", D=9), lambda: bungalow(x, 3.5, D=9)][k]()
    m = mat("#41b6e6", rough=.45); n = 12; S = []
    def seg(i):
        x = -34.7 + i * 6.3; box(x, -5, 7, 6.35, 5.2, .9, m, bevel=.05)
        for s in (-2.4, 2.4): box(x, -5 + s, 7.9, 6.35, .25, .7, m, bevel=.02)
        for s in (-2.1, 2.1): box(x, -5 + s, 0, .5, .5, 7, mat("#e9edf1", rough=.6), bevel=.03)
    S = [group(lambda i=i: seg(i)) for i in range(n)]
    st = group(lambda: el_station(2, -5, z=7.0, L=22, col="navy")); tr = group(lambda: ltrain(0, -5, 7.9, cars=2, stripe="flag"))
    cars(-34, 34, -14.2, seed=3)
    def pose(t):
        for i, e in enumerate(S):
            u = (t - i * .036) / .13; hide(e, u <= 0); e.location = (0, 0, -8.5 * (1 - ease(u)))
        u = (t - .42) / .14; hide(st, u <= 0); st.location = (0, 0, 12 * (1 - bounce(u)))
        u = (t - .56) / .44; hide(tr, u <= 0); tr.location = (-30 + 25 * ease(u), 0, 0); s = max(.001, min(1, u * 8)); tr.scale = (1, 1, 1)
    return pose, dict(target=(0, 0, 5), elev=25, azim=-66)
def budget():
    slab(50, 26); box(0, 0, 0, 49.5, 25.5, .08, mat("curb", rough=.9), bevel=.04)
    cyl(0, 0, 0, 2.4, 1.0, "steel", verts=32, bevel=.1); cyl(0, 0, 1, .8, 17, "steel", verts=24, bevel=.05); cyl(0, -0, 17.3, 1.1, 1.4, "star", verts=24, bevel=.1)
    beam = group(lambda: box(0, 0, 18, 32, 1.0, .9, mat("navy", rough=.45), bevel=.08), at=(0, 0, 18.4)); R = 15
    def pan(): cyl(0, 0, 0, 5.4, .5, mat("#e3e6ea", rough=.4, metal=.2), verts=40, bevel=.12, r2=5.9); [cyl(5.0 * math.cos(a), 5.0 * math.sin(a), .5, .05, .1, "steel", verts=6, bevel=0) for a in (0, 2.1, 4.2)]; cyl(0, 3.4, .5, .09, 8.6, "steel", verts=8, bevel=0); box(0, 1.6, 9.0, .18, 3.8, .18, "steel", bevel=0)
    L = group(lambda: (pan(), flats(-1.7, -3.4, floors=2, wall="#a65a42", D=5.5), tree(3.3, -1.6, .8, z=.5), bus(0.2, -4.0, z=.5, L=6.0)))
    P = group(pan); piles = [(-2.4, -1.2, 9), (1.0, -1.8, 12), (-.6, 1.4, 7), (2.8, .8, 6)]
    C = []
    for x, y, n in piles:
        for k in range(n): C.append((group(lambda: cyl(0, 0, 0, 1.45, .46, mat("gold", rough=.35, metal=.55), verts=28, bevel=.05)), x, y, k))
    C.sort(key=lambda c: c[3])
    N = len(C)
    def pose(t):
        lvl = smooth(min(1, t / .86)); wob = math.sin(t * 9) * .012 * (1 - t); a = math.radians(13) * (1 - lvl) + wob; beam.rotation_euler = (0, -a, 0) if False else (0, a * -1, 0)
        zl, zr = 18.4 - R * math.sin(a) - 9.3, 18.4 + R * math.sin(a) - 9.3
        L.location = (-R * math.cos(a), 0, zl); P.location = (R * math.cos(a), 0, zr)
        for i, (e, x, y, k) in enumerate(C):
            u = (t - .78 * i / N) / .14; hide(e, u <= 0); e.location = (R * math.cos(a) + x, y, zr + .5 + k * .5 + 9 * (1 - bounce(u)))
    return pose, dict(target=(0, 0, 10), elev=20, azim=-90)
def pensions():
    slab(52, 24); box(0, 0, 0, 51.5, 23.5, .08, mat("curb", rough=.9), bevel=.04)
    for k, x in enumerate((-22, -14.5, 14.5, 22)): pass
    flats(-20, 1.5, floors=3, D=8); flats(-12, 1.5, floors=2, wall="#a65a42", D=8); sixflat(0, 1.5, D=8); flats(12, 1.5, floors=3, wall="#c9a78c", D=8); flats(20, 1.5, floors=2, D=8)
    X = (-16, -5.4, 5.4, 16); start = (6, 5, 7, 4); full = 23; C = []; rings = []
    for j, x in enumerate(X):
        tube(x, -5, H=13.4, r=2.6); rings.append(ring(x, -5, 12.1, r=2.75))
        for k in range(full): C.append((group(lambda: cyl(0, 0, 0, 2.2, .45, mat("gold", rough=.35, metal=.55), verts=32, bevel=.05)), x, k, j))
    def pose(t):
        for e, x, k, j in C:
            if k < start[j]: e.location = (x, -5, .55 + k * .5); continue
            u = (t - .04 * j - .72 * (k - start[j]) / (full - start[j])) / .12; hide(e, u <= 0); e.location = (x, -5, .55 + k * .5 + 5 * (1 - bounce(u)))
        s = 1 + .12 * math.sin(math.pi * max(0, min(1, (t - .88) / .12)))
        for r in rings: r.scale = (s, s, s)
    return pose, dict(target=(0, 0, 6.5), elev=23, azim=-68)
def bears():
    slab(66, 46); box(0, 0, 0, 65.5, 45.5, .08, mat(GRASS, rough=.95), bevel=.04)
    el_track([(-32, 18), (32, 18)], z=.4); tr = group(lambda: ltrain(0, 18, 1.3, cars=2, stripe="flag"))
    pad = group(lambda: box(-8, -2, .05, 32, 30, .08, mat("#dfe3e7", rough=.85), bevel=.02), at=(-8, -2, 0)); lot = group(lambda: box(20, -6, .05, 20, 26, .08, mat("#a9b0b6", rough=.9), bevel=.02), at=(20, -6, 0))
    S = group(lambda: stadium(-8, -2, 13.0), at=(-8, -2, 0)); cc = ["#e6e8eb", "#2f3a46", "#b9c0c8", "#7a8794", "#c8102e", "#41b6e6"]
    K = [(group(lambda c=c, r=r: car(13.6 + c * 6.2, -16.6 + r * 3.4, cc[(r * 3 + c) % 6], z=.12), at=(13.6 + c * 6.2, -16.6 + r * 3.4, 0)), r + c * .5) for r in range(7) for c in range(3)]
    for x, y in ((-29, -18), (-29, 6), (-27, -7), (7, 12), (28, 11), (-15, 12)): tree(x, y, 1.0)
    P = group(lambda: star(-8, -2, 21, 2.3), at=(-8, -2, 21))
    def pose(t):
        u = ease(t / .14); pad.scale = (max(u, .001), max(u, .001), 1); u = ease((t - .1) / .14); lot.scale = (1, max(u, .001), 1); hide(lot, u <= 0)
        u = (t - .12) / .34; hide(S, u <= 0); z = 34 * (1 - (min(1, max(0, u)) ** 2)); q = max(0, min(1, (t - .46) / .16)); sq = .16 * math.sin(math.pi * q) * (1 - q); S.location = (-8, -2, z); S.scale = (1 + sq * .5, 1 + sq * .5, 1 - sq)
        for e, o in K: u = ease((t - .5 - o * .035) / .1); hide(e, u <= 0); e.scale = (max(u, .001),) * 3
        tr.location = (-34 + 28 * ease((t - .4) / .6), 0, 0); u = ease((t - .82) / .18); hide(P, u <= 0); P.scale = (max(u, .001),) * 3; P.rotation_euler = (0, 0, 2.6 * (1 - u))
    return pose, dict(target=(0, 0, 5), elev=32, azim=-60)

if __name__ == "__main__":
    name, out, n, w, h, sm = sys.argv[1], sys.argv[2], *(int(a) for a in sys.argv[3:7]); only = [int(a) for a in sys.argv[7].split(",")] if len(sys.argv) > 7 else None
    os.makedirs(out, exist_ok=True); reset(); random.seed(7); sc = bpy.context.scene
    still = name.startswith("still"); loop = name == "city" or still
    if loop: M = city(); pose = lambda t: city_pose(M, t); cam = CAM
    else: pose, cam = globals()[name]()
    c = rig(60, sun=(46, -28), sun_e=3.3, world="#eef3f8", world_e=0.6, **cam); pose(1.0 if not loop else 0.3); bpy.context.view_layer.update(); fit(c, w / h, margin=1.17 if name == "budget" else 1.04)
    shadow_catcher(z=-1.26); sc.render.use_persistent_data = True; sc.cycles.seed = 3
    if loop:
        bpy.context.view_layer.update(); json.dump({k: [round(v, 4) for v in (lambda p: (p.x, 1 - p.y))(world_to_camera_view(sc, c, Vector(p)))] for k, p in SPOTS.items()}, open(os.path.join(out, "spots.json"), "w"))
    if still: n = 1
    look = next((l for l in ("snownight", "snow", "night") if name.endswith(l) or out.endswith(l)), None)     # f_snow/, f_night/ ... render any scene in that look
    if look: looks(look)
    sc.render.engine = "CYCLES"; sc.cycles.denoising_prefilter = "FAST"; sc.cycles.denoising_quality = "FAST"
    for i in range(n):
        if only and i not in only: continue
        pose(.37 if still else i / n if loop else i / (n - 1)); sc.render.resolution_x = w
        cap = os.path.abspath(os.path.join(out, f"{name}_{i:02d}.png"))
        if os.path.exists(cap): continue                                    # a stopped run picks up where it left off
        render(os.path.abspath(os.path.join(out, f"{name}_{i:02d}.png")), w, h, samples=sm)
