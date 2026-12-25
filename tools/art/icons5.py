"""Clay icons for the race for mayor's issues that the older sets don't cover. Same tile, light and framing as icons2.py. No text, no real badges.
    python3.11 tools/art/icons5.py <name|all|a,b> <outdir> [size]"""
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bpy
from kit import *
from icons import tile, lawn, walk, pitched, T
from learn import person
import icons2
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
    for a, e, s in ((-95, 22, 1.15), (-60, 38, .85), (-120, -8, .8), (-52, -14, 1.05), (-30, 12, .8), (-150, 25, 1.0), (-85, -38, .7), (10, 10, 1.0), (-80, 5, .55)):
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

ICONS = {k: v for k, v in list(globals().items()) if k.startswith("m_")}
if __name__ == "__main__":
    name, d = sys.argv[1], sys.argv[2]; size = int(sys.argv[3]) if len(sys.argv) > 3 else 256; os.makedirs(d, exist_ok=True); icons2.ICONS = ICONS
    for n in (ICONS if name == "all" else name.split(",")):
        try: icons2.render_icon(n, os.path.join(d, n + ".png"), size); print("ok", n, flush=True)
        except Exception: import traceback; print("FAIL", n); traceback.print_exc()
