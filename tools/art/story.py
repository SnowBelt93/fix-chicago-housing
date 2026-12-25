"""Clay pictures for Shape Chicago's own stories, and Learn's card pictures (one clear object each, so no two look alike).
    python3.11 tools/art/story.py <name|flats|cards|a,b> <outdir> [samples]
flats: the same block four times (tf_before, tf_house, tf_empty, tf_more), one camera, only the middle lot changes."""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bpy
from clay import *
import learn2 as L
from learn2 import hardhat, cone, truck

# ---------- the two-flats block ----------
def block(site):
    W, D = 43, 40; f = street_base(W, D)
    flats(-16.2, f, floors=2, wall="#c9a27a", D=13, porch=True); flats(-8.1, f, floors=3, wall="#d8d0bd", D=14, porch=True, flip=True)
    cottage(8.1, f + .6, col="#8fa9b8", D=10); bungalow(16.2, f + .4, D=12)
    y = -D / 2 + 7.0
    for x in (-19, -11.5, 4.6, 12.4, 19.2): tree(x, y, .85)
    for x in (-4.0, 11.0): lamp(x, y - .4)
    for x, c in ((-15, "#5f7d8c"), (-7.5, "#c9ced3"), (9.5, "#2b5da0")): car(x, -D / 2 + 4.4, c)
    for x in (-16.2, -8.1): garage(x, D / 2 - 6.2, w=5.4, d=5.4, door="+y")
    crowd(-18, -6, -D / 2 + 8.4, -D / 2 + 9.8, 3, seed=4); crowd(7, 18, -D / 2 + 8.4, -D / 2 + 9.8, 2, seed=8)
    site(f, D)
def two_flat(f, D): flats(0, f, floors=2, wall="#a65a42", trim="#ece4d2", D=14, porch=True); garage(0, D / 2 - 6.2, w=5.4, d=5.4, door="+y"); person(1.9, f - 2.4, "gold")
def big_house(f, D):
    W, d, H = 7.0, 19.0, 9.2; cy = f + d / 2; w, k = mat("#f4f2ec", rough=.6), mat("#2f343b", rough=.5)
    box(0, cy, 0, W, d, .7, mat("#8b8f94", rough=.8), bevel=.04); box(0, cy, .7, W, d, H, mat("#8d6a58", rough=.8), bevel=.05)
    box(0, f + .3, .7, W + .1, .7, H, w, bevel=.04); box(0, cy, .7 + H, W + .3, d + .2, .45, k, bevel=.04)
    box(-1.5, f - .1, 1.5, 3.1, .12, 7.6, k, bevel=.03)
    for z in (1.7, 4.4, 6.9): box(-1.5, f - .17, z, 2.7, .06, 2.0, mat("#9fc7e2", rough=.1, spec=.6), bevel=.01)
    for z in (4.6, 7.1): pane(1.9, f - .06, z, 1.2, 1.7)
    box(1.9, f - .12, .75, 1.3, .1, 2.6, mat("#a5713f", rough=.5), bevel=.02); box(1.9, f - .8, 3.5, 2.2, 1.5, .16, k, bevel=.03)
    for j in range(3): box(1.9, f - .4 - j * .36, .55 - j * .18, 1.9, .4, .2, w, bevel=.01)
    for c in range(5):
        for z in (1.8, 4.6, 7.2): pane(W / 2 + .01, f + 2 + c * 3.4, z, 1.0, 1.6, face="+x")
    box(0, f + 12.5, .7 + H + .45, 4.6, 5, 2.2, w, bevel=.05)                                     # roof-deck room
    for sx in (-3.3, 3.3): box(sx, f + 5, .7 + H + .45, .08, 8, .9, mat("#9fc7e2", rough=.1, alpha=.55), bevel=0)
    garage(0, D / 2 - 5.6, w=6.2, d=6.2, col="#8d6a58", door="+y"); shrub(-2.6, f - 1.2); shrub(-1.5, f - 1.3, .8); car(1.2, -D / 2 + 4.4, "#1f2227")
def empty(f, D):
    r = random.Random(5); box(0, (f + D / 2 - 5) / 2 + 2, .1, 6.6, D / 2 - 4 - f, .03, mat("#a8a77a", rough=1), bevel=.02)
    for _ in range(46):
        x, y, s = r.uniform(-3.1, 3.1), r.uniform(f - 1, D / 2 - 3), r.uniform(.35, .8); cyl(x, y, .1, .16 * s, 1.1 * s, mat(r.choice(["#8a9a58", "#9aa765", "#b3a869"]), rough=1), verts=6, bevel=0, r2=.02)
    box(.3, f + 5, .1, 4.8, 8.5, .05, mat("#b8ab90", rough=1), bevel=.03)
    for x, y in ((-1, f + 3), (1.4, f + 7), (.4, f + 9)): box(x, y, .12, .7, .4, .22, mat("#a65a42", rough=.9), bevel=.02, rot=r.random() * 3)
    fence(-3.4, f - 1.6, 3.4, f - 1.6, h=1.3, col="steel")
def more(f, D):
    midrise(0, f - .2, W=7.0, floors=4, D=20, shop=False, panel="#dfe3e6", seed=8); paved(0, D / 2 - 5.4, 6.8, 7.0, col="alley")
    for k, c in enumerate(("#c9ced3", "#2b5da0")): L.rot_car(-1.7 + k * 3.4, D / 2 - 5.6, c)
    mailboxes(-2.0, f - 1.8, 4); person(1.8, f - 2.4, "navy"); person(3.0, f - 3.0, "star")
SITE = dict(tf_more=more, tf_before=two_flat, tf_house=big_house, tf_empty=empty)               # the tallest first: it sets the camera

# ---------- Learn: one object a card ----------
def grass(w, d): slab(w, d); box(0, 0, 0, w - .6, d - .6, .08, mat(GRASS, rough=.95), bevel=.05)
def c_shortage(): grass(24, 20); frame_up(-2.5, -6, 13, 11, 5, done=2); crane(7.5, 4, 0, 22, 13, ang=math.radians(200), m=mat("star", rough=.45)); hardhat(6, -7); hardhat(8, -5.5, "#e07a3f"); cone(4.6, -8)
def c_rents():
    grass(34, 17)
    flats(-12.5, -5, floors=2, wall="#a65a42", D=10); coins(-5.4, -1, 13, r=2.4)
    for k, w in enumerate(("#d8d0bd", "#c9a27a", "#8fa9b8")): flats(3 + k * 0 + k * 6.6 - 1.2, -5 + 1.5, floors=2, wall=w, D=9, W=6.0)
    coins(6.5, -6.2, 3, r=2.0)
def c_zoning(): L.lot_rt4()
def c_illegal():
    grass(20, 22); flats(0, -7, floors=3, wall="#e0463a", trim="#f3a79f", D=13, brick_side="#d63f34")
    for x in (-6, -3, 0, 3, 6): cone(x, -9.4)
def c_prerogative():
    box(0, 0, -1, 24, 17, 1, mat("#b98a5e", rough=.6), bevel=.4); g = mat("#8a5a36", rough=.45)
    box(-6, 1, 0, 6.4, 6.4, .9, g, bevel=.3); o = cyl(0, 0, 0, 1.7, 5.4, g, verts=32, bevel=.25); o.rotation_euler = (0, math.pi / 2, 0); o.location = (-6, 1, 3.0)
    for dx in (-1.6, 1.6):
        b = cyl(0, 0, 0, 1.8, .45, mat("gold", rough=.35), verts=32, bevel=.08); b.rotation_euler = (0, math.pi / 2, 0); b.location = (-6 + dx, 1, 3.0)
    h = cyl(0, 0, 0, .5, 9, g, verts=20, bevel=.15); h.rotation_euler = (math.radians(74), 0, math.radians(20)); h.location = (-7.4, -3.4, 2.1)
    flats(6.4, -3, floors=3, W=6, D=9)
def c_aro(): grass(24, 18); midrise(0, -6, W=17, floors=5, D=11, aff=.3, seed=7); crowd(-8, 8, -8.4, -7.4, 6)
def c_deal():
    grass(26, 16)
    for k, (n, c) in enumerate(((5, "gold"), (9, "navy"), (14, "gold"))): coins(-9.4 + k * 5.8, -3.4, n, col=c, r=2.6)
    midrise(9.6, 0, W=6.0, floors=4, D=7, shop=False, aff=.4, seed=3)
def c_mega():
    grass(34, 26)
    for x, y, f_, g in ((-10, 1, 8, "#6f93b5"), (-1, 4, 12, "#7fa6c9"), (9, 0, 6, "#5f86aa")): glass_tower(x, y, W=7, D=7, floors=f_, glass=g)
    for x, y in ((-12, -8), (-7, -9), (-2, -7), (3, -9), (8, -7), (13, -9)): tree(x, y, 1.1)
    crowd(-12, 12, -11.4, -10.2, 8)
def c_history(): grass(26, 18); cottage(-7, -4, col="#c98a5a", D=9); tree(-1.4, -5, 1.1); glass_tower(6.5, -4, W=8.5, D=9, floors=6)
def c_modes(): slab(30, 14); box(0, 0, 0, 29.4, 13.4, .06, mat("curb", rough=.9)); el_track([(-15, 0), (15, 0)], z=6.0) if "el_track" in globals() else L.el_track([(-15, 0), (15, 0)], z=6.0); lcar(0, 0, 6.9); car(-6, -4.6, "#c9ced3"); car(3, -4.6, "#2b5da0")
def c_funding(): slab(34, 14); box(0, 0, 0, 33.4, 13.4, .08, mat(GRASS, rough=.95)); track(-16.5, 16.5, 0); lcar(8.4, 0, .5); coins(-3, 0, 7, r=2.4, z=.5); coins(-9.4, 0, 11, r=2.4, z=.5); coins(-14, -3.8, 3, r=1.8, col="navy")
def c_nita():
    slab(48, 20); box(0, 0, 0, 47.4, 19.4, .06, mat("curb", rough=.9))
    track(-23.5, 23.5, 6); commuter(-8, 6, .5, cars=1); track(-23.5, 23.5, 1); ltrain(-7, 1, .5, cars=2); box(0, -5.4, .04, 47, 5.4, .04, mat(ASPHALT, rough=.9)); bus(-9, -5.2); bus(8, -5.2, stripe="star")
def c_riders(): slab(38, 17); box(0, 0, 0, 37.4, 16.4, .08, mat("curb", rough=.9)); el_station(-3, 1, z=3.2, L=24); crowd(-12, 12, -6, -3.6, 26, seed=9)
def c_shops_q(): c_shops(False)                                                               # before the reader guesses: both shops look the same
def c_shops(shut=True):
    # two of the same building: one shop papered over with cars going by, one open with people at the door
    W, D = 50, 27; f = street_base(W, D, yards=False, alley=False); y = -D / 2 + 7.0; paper = mat("#cdb892", rough=.95)
    midrise(-12.2, f, W=19, floors=4, D=12, seed=5, **(dict(accent=("#8b939c",)) if shut else {})); midrise(12.2, f, W=19, floors=4, D=12, seed=5, col2=None)
    for c in range(4 if shut else 0):
        cx = -12.2 - 9.5 + 19 * (c + .5) / 4; box(cx, f - .09, .35, 19 / 4 - .9, .06, 2.9, paper, bevel=.01)
        if c in (0, 2): box(cx + .4, f - .14, 1.7, 1.3, .04, .8, mat("#ffffff", rough=.8), bevel=.01, rot=0)
    for k, x in enumerate((5.6, 9.2, 15.6, 19.0)):                                               # cafe tables, chairs and a sidewalk sign
        cyl(x, f - 1.9, .14, .5, .75, mat("#f4f5f6", rough=.5), verts=20); person(x - .75, f - 2.0, ["star", "gold", "navy", "#2e9d57"][k]); person(x + .75, f - 1.8, ["#e07a3f", "navy", "gold", "star"][k])
    crowd(3.6, 21, y - .1, y + 1.2, 13, seed=6)
    for x in (-21, -3, 3.4, 21.6): lamp(x, y - .5)
    for x in (-15.5, 12.4): tree(x, y - .2, .9)
    for i, (x, c) in enumerate(((-22, "#5f7d8c"), (-16.4, "#c9ced3"), (-11, "#2b5da0"), (-5.4, "#1f2227"), (0.4, "#c8354a"))): car(x, -D / 2 + 3.2, c)
    for x, c in ((-19, "#d8d0bd"), (-12.6, "#8a97a6"), (-7, "#a65a42")): car(x, -D / 2 + 1.0, c, flip=True)
def c_podiums():
    # fourteen identical podiums in two rows on a stage: nobody first, nobody bigger
    W, D = 46, 22; box(0, 0, 0, W, D, 1.1, mat("#e9e2d3", rough=.8), bevel=.15); box(0, D / 2 - 1.2, 1.1, W - 1, .9, 13, mat("#2b5da0", rough=.75), bevel=.1)
    for k in range(11): box(-20.5 + k * 4.1, D / 2 - 1.75, 1.1, 1.9, .5, 13, mat("#3568ad", rough=.75), bevel=.2)
    for i in range(3): box(0, -D / 2 - .9 - i * 1.5, 0, 14, 1.6, .8 - i * .27, mat("#ded5c3", rough=.8), bevel=.05)
    wood, top, ink = mat("#a5713f", rough=.55), mat("#c08a52", rough=.5), mat("#1f2227", rough=.5)
    for r, (y, n) in enumerate(((4.2, 7), (-4.6, 7))):
        for k in range(n):
            x = (k - 3) * 5.9 + (0 if r else 0); box(x, y, 1.1, 2.5, 1.7, 3.3, wood, bevel=.08); box(x, y - .1, 4.4, 3.1, 2.3, .3, top, bevel=.06)
            star(x, y - .92, 3.0, r=.72, m="star", thick=.16); cyl(x, y + .3, 4.7, .06, 1.3, ink, verts=10); sphere(x, y + .3, 6.1, .2, ink, sub=2)
CARDS = {k[2:]: v for k, v in list(globals().items()) if k.startswith("c_")}

def build(name, out, samples):
    reset(); random.seed(1); L.PS[0] = PS[0] = 1.45
    if name in SITE:
        block(SITE[name]); w, h = 1600, 860
        rig(60, target=(0, 0, 3), elev=30, azim=-66, sun=(48, -30), sun_e=3.3, world="#eef3f8", world_e=.62); cam = bpy.context.scene.camera
        if "c" not in CAM: CAM["c"] = fit(cam, w / h, margin=1.03)
        cam.data.ortho_scale, cam.data.shift_x, cam.data.shift_y = CAM["c"]
    else:
        CARDS[name](); w, h = (1600, 860) if name in ("shops", "shops_q", "podiums") else (900, 620)
        rig(60, target=(0, 0, 3), elev=27 if not name in ("shops", "shops_q", "podiums") else 24, azim=-58 if not name in ("shops", "shops_q", "podiums") else -72, sun=(48, -25), sun_e=3.3, world="#eef3f8", world_e=.62); fit(bpy.context.scene.camera, w / h, margin=1.04)
    shadow_catcher(z=-1.25); render(os.path.abspath(out), w, h, samples=samples)
CAM = {}
if __name__ == "__main__":
    n, d = sys.argv[1:3]; s = int(sys.argv[3]) if len(sys.argv) > 3 else 44; os.makedirs(d, exist_ok=True)
    N = list(SITE) if n == "flats" else list(CARDS) if n == "cards" else n.split(",")
    if any(k in SITE for k in N) and N[0] != "tf_more": block_first = True; reset(); random.seed(1); block(more); rig(60, target=(0, 0, 3), elev=30, azim=-66); CAM["c"] = fit(bpy.context.scene.camera, 1600 / 860, margin=1.03)
    for k in N:
        try: build(k, f"{d}/{k}.png", s); print("ok", k, flush=True)
        except Exception as e: import traceback; print("FAIL", k); traceback.print_exc()
