"""Clay pictures that act out one thing, once (Kyle, Dec. 23, 2026).
    python3.11 tools/art/acts.py homes <outdir> [frames] [width]
homes: the crane swings a new floor over the building and sets it down. The last frame is the page's still picture.
Join the frames with tools/art/acts_join.py (one crop for all of them, plays once)."""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bpy
from clay import *
import learn2
from learn2 import street_base, garage, hardhat, street_life

def smooth(t): t = max(0, min(1, t)); return t * t * t * (t * (6 * t - 15) + 10)
def group(fn, at=(0, 0, 0)):
    """Whatever fn draws hangs on one empty, so a frame only has to move that."""
    before = set(bpy.data.objects); fn(); e = bpy.data.objects.new("grp", None); bpy.context.scene.collection.objects.link(e); e.location = at
    for o in set(bpy.data.objects) - before - {e}:
        if o.parent is None: o.parent = e
    return e

def homes():
    by = street_base(88, 34); f = -17; FH, W, D = 3.2, 13, 12; X, Y = 4, by + D / 2; CX, CY, H = 12, by + 9, 27
    midrise(-28, by, W=18, floors=5, D=13, seed=31); flats(-12, by, floors=3, D=12, wall="#cfc6b2")
    frame_up(X, by, W, D, 3, done=2); sixflat(23, by, D=12, wall="#c99a6a"); garage(23, by + 16.5, w=7, col="#d9cfbe"); cottage(37, by)
    hardhat(2, by - 1.4); street_life(88, f, seed=21, skip=((0, 10),)); crowd(-30, 30, f + 8.4, f + 10.2, 7, seed=21)
    red = mat("star", rough=0.45)
    box(CX, CY, 0, 1.2, 1.2, H, red, bevel=0.04)                       # the mast; its arm is a group, so it can turn
    for k in range(int(H / 2.4)): box(CX, CY, k * 2.4 + 1.2, 1.3, 1.3, 0.12, "white", bevel=0)
    def arm():
        box(3.2, 0, 0, 21.4, 0.9, 0.9, red, bevel=0.04); box(-6.1, 0, 0.9, 2.4, 1.6, 1.3, mat("grey", rough=0.7), bevel=0.05); box(0, 0, 0.9, 1.0, 1.0, 2.4, red, bevel=0.04)
    jib = group(arm, (CX, CY, H))
    conc = mat("#c2c0b8", rough=0.9)
    def floor():                                                       # columns and the slab they carry
        nx, ny = 2, 2
        for i in range(nx + 1):
            for j in range(ny + 1): box(-W / 2 + 0.3 + i * (W - 0.6) / nx, -D / 2 + 0.3 + j * (D - 0.6) / ny, 0.28, 0.4, 0.4, FH - 0.28, conc, bevel=0.02)
        box(0, 0, FH, W, D, 0.28, conc, bevel=0.03)
        for s in (-1, 1): box(0, s * (D / 2 - .05), 1.2, W, 0.04, 0.05, mat("#e07a3f", rough=0.6), bevel=0); box(s * (W / 2 - .05), 0, 1.2, 0.04, D, 0.05, mat("#e07a3f", rough=0.6), bevel=0)
    slab = group(floor)
    def slings():
        for sx in (-1, 1):
            for sy in (-1, 1):
                a, b = Vector((sx * 4.6, sy * 4.2, 0)), Vector((0, 0, 3.4)); d = b - a; o = cyl(0, 0, 0, 0.07, d.length, "ink", verts=6, bevel=0); o = o or bpy.context.object
                o.location = (a + b) / 2; o.rotation_euler = d.to_track_quat("Z", "Y").to_euler()
        box(0, 0, 3.3, 0.9, 0.9, 0.7, mat("gold", rough=0.4), bevel=0.05)
    sl = group(slings)
    cable = group(lambda: cyl(0, 0, 0, 0.07, 1, "ink", verts=6, bevel=0))
    R, A1 = math.hypot(X - CX, Y - CY), math.atan2(Y - CY, X - CX) % (2 * math.pi); A0 = A1 + math.radians(98); Z = 3 * FH
    def pose(t):
        a = A0 + (A1 - A0) * smooth(t / .46); drop = smooth((t - .44) / .34); up = smooth((t - .82) / .18)
        jib.rotation_euler = (0, 0, a); x, y = CX + R * math.cos(a), CY + R * math.sin(a); z = Z + 4.6 * (1 - drop)
        slab.location = (x, y, z); sl.location = (x, y, z + FH + .28 + 4.2 * up); sl.scale = (1 - .75 * up, 1 - .75 * up, 1)
        top = z + FH + .28 + 4.2 * up + 4.0; cable.location = (x, y, top); cable.scale = (1, 1, max(.05, H - top))
    return pose

ACTS = {"homes": homes}
if __name__ == "__main__":
    name, out = sys.argv[1], sys.argv[2]; n = int(sys.argv[3]) if len(sys.argv) > 3 else 42; w = int(sys.argv[4]) if len(sys.argv) > 4 else 900; only = [int(i) for i in sys.argv[5].split(",")] if len(sys.argv) > 5 else range(n)
    os.makedirs(out, exist_ok=True); h = int(w * .47); reset(); random.seed(1); PS[0] = 1.45
    pose = ACTS[name]()
    rig(60, target=(0, 0, 2), elev=25, azim=-73, sun=(46, -28), sun_e=3.3, world="#eef3f8", world_e=0.62)
    pose(.45); bpy.context.view_layer.update(); fit(bpy.context.scene.camera, w / h, margin=1.04); shadow_catcher(z=-1.25)
    bpy.context.scene.render.use_persistent_data = True; bpy.context.scene.cycles.seed = 3
    for i in only: pose(i / (n - 1)); render(os.path.abspath(os.path.join(out, f"{name}_{i:03d}.png")), w, h, samples=26)
