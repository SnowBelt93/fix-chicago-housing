"""Clay buildings for "Build your block" (/block/), exported as small glTF files for three.js.
    python3.11 tools/art/blockkit.py block/kit
Same buildings as the Learn and Progress art (clay.py), without bevels. Front wall on y = 0 facing -y, centered on x; meters; Z up."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bpy, clay
from clay import *

def coach():
    garage(0, 0, w=6.4, d=6.6, col="#d9cdb8")
    box(0, 0.1, 2.75, 6.4, 6.4, 2.9, mat("#a65a42", rough=0.85)); hip(0, 0.1, 5.65, 7.0, 7.0, 1.5, mat("#5f5b57", rough=0.9))
    for dx in (-1.6, 0, 1.6): pane(dx, -3.12, 3.5, 0.9, 1.4)
    for k in range(9): box(3.6, 2.6 - k * 0.55, 0, 0.9, 0.5, 2.75 - k * 0.3, mat("#9c7b5c", rough=0.9))

def garden():
    lawn(0, 9, 7.0, 18); paved(0, 9, 1.2, 18)
    for sx in (-2.3, 2.3):
        for k in range(4): box(sx, 3 + k * 4, 0.1, 1.6, 2.8, 0.45, mat("#9c7b5c", rough=0.9)); [shrub(sx + r, 2.2 + k * 4 + q, 0.8) for r in (-0.4, 0.4) for q in (0, 1.4)]
    tree(-2.4, 17, 1.0, seed=3); tree(2.4, 0.6, 0.9, seed=5); person(0.4, 7, "#41b6e6")

M = {"bungalow": lambda: bungalow(0, 0, brick="#b0654a"), "flats2": lambda: flats(0, 0, floors=2, wall="#c98d62", trim="#efe9dc"),
     "flats3": lambda: flats(0, 0, floors=3, porch=True), "sixflat": lambda: sixflat(0, 0), "midrise": lambda: midrise(0, 0, floors=4),
     "tower": lambda: glass_tower(0, 0, floors=16), "coach": coach, "garden": garden, "tree": lambda: tree(0, 0, 1.0, seed=4),
     "car": lambda: car(0, 0, col="#e9ecef")}

def join():
    by = {}
    for o in list(bpy.context.scene.objects):
        if o.type != "MESH": continue
        o.modifiers.clear(); by.setdefault(o.active_material.name if o.active_material else "x", []).append(o)
    for k, L in by.items():
        bpy.ops.object.select_all(action="DESELECT")
        for o in L: o.data = o.data.copy() if o.data.users > 1 else o.data; o.select_set(True)
        bpy.context.view_layer.objects.active = L[0]
        if len(L) > 1: bpy.ops.object.join()
        bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)

out = os.path.abspath(sys.argv[1]); os.makedirs(out, exist_ok=True)
for k, f in M.items():
    reset(); f(); join()
    for o in bpy.context.scene.objects: o.select_set(o.type == "MESH")
    p = f"{out}/{k}.glb"
    bpy.ops.export_scene.gltf(filepath=p, export_format="GLB", use_selection=True, export_yup=False, export_apply=True, export_lights=False, export_cameras=False, export_texcoords=False)
    n = sum(len(o.data.polygons) for o in bpy.context.scene.objects if o.type == "MESH")
    print("MODEL", k, n, "faces", os.path.getsize(p) // 1024, "KB", len([o for o in bpy.context.scene.objects if o.type == "MESH"]), "materials")
