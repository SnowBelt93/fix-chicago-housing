"""Detailed 3D models (glTF binary) of a plan's new buildings, for the Google photorealistic 3D test at /preview/photo/.
Input: one walkData() extract from the housing simulator (footprints, heights, homes, year built).
Output: preview/photo/b/<n>.glb + preview/photo/block.json. The shapes come from the plan; materials and window layouts are ours, not
copied or traced from any photo or map imagery.   Run: python3 tools/photo/build.py .walk_el.json
Model axes: x east, y north, z up (Google's 3D map doesn't turn glTF's y-up around: its own working samples are z-up at tilt 0), origin at the footprint's
center on the ground, meters. No normal maps and small textures, so a phone can load all of them."""
import json, math, struct, sys, os, random
import numpy as np, cv2
from shapely.geometry import Polygon, LineString, Point
from shapely.ops import unary_union
OUT = 'preview/photo'
# ---------------- textures (made here from noise and rules) ----------------
def noise(n, cells, rs):   # tileable value noise
    g = rs.rand(cells, cells).astype(np.float32); g = np.pad(g, 2, mode='wrap')
    k = n // cells; return cv2.resize(g, None, fx=k, fy=k, interpolation=cv2.INTER_CUBIC)[2*k:2*k+n, 2*k:2*k+n]
def nmap(h, s):
    dx = (np.roll(h, -1, 1) - np.roll(h, 1, 1)) * s; dy = (np.roll(h, -1, 0) - np.roll(h, 1, 0)) * s
    n = np.dstack([-dx, dy, np.ones_like(h)]); n /= np.linalg.norm(n, axis=2, keepdims=True); return ((n * .5 + .5) * 255).astype(np.uint8)
BR = {'red': ((150, 92, 76), (142, 134, 126)), 'dark': ((84, 80, 80), (72, 70, 70)), 'buff': ((178, 152, 118), (150, 140, 126)), 'brown': ((122, 92, 76), (118, 110, 100)), 'white': ((206, 202, 194), (190, 187, 180)), 'common': ((172, 144, 118), (160, 152, 140))}
def brick(name, n=512):   # 2.4 m square: 12 bricks by 36 courses, running bond
    rs = np.random.RandomState(sum(map(ord, name))); base, mort = BR[name]; W, H, S = 12, 36, 4; N = n * S // 2
    img = np.zeros((N, N, 3), np.float32); img[:] = mort; hgt = np.zeros((N, N), np.float32); bw, bh = N / W, N / H; m = N * .0042
    for r in range(H):
        off = (r % 2) * .5
        for c in range(-1, W + 1):
            t = rs.normal(0, 1); tone = 1 + .06 * np.random.RandomState((r * 97 + (c % W) * 31 + 7) % 99991).normal(); hue = np.random.RandomState((r * 53 + (c % W) * 17) % 99991).normal(0, 4, 3)
            x0, x1, y0, y1 = [int(round(v)) for v in ((c + off) * bw + m, (c + 1 + off) * bw - m, r * bh + m, (r + 1) * bh - m)]
            x0, x1 = max(0, x0), min(N, x1)
            if x1 <= x0: continue
            img[y0:y1, x0:x1] = np.clip(np.array(base) * tone + hue, 0, 255); hgt[y0:y1, x0:x1] = 1
    g = noise(N, 128, rs) * .5 + noise(N, 32, rs) * .3 + noise(N, 8, rs) * .2
    img *= (.92 + .16 * g)[..., None]; hgt = cv2.GaussianBlur(hgt, (0, 0), 1.2, borderType=cv2.BORDER_WRAP if False else cv2.BORDER_REFLECT) + .25 * noise(N, 128, rs)
    a = cv2.resize(np.clip(img, 0, 255).astype(np.uint8), (n, n), interpolation=cv2.INTER_AREA); return a, nmap(cv2.resize(hgt, (n, n), interpolation=cv2.INTER_AREA), 1.5)
def plain(rgb, amp, n=256, seed=1, lines=0):
    rs = np.random.RandomState(seed); g = noise(n, 64, rs) * .4 + noise(n, 16, rs) * .35 + noise(n, 4, rs) * .25; im = np.ones((n, n, 3), np.float32) * np.array(rgb) * (1 - amp / 2 + amp * g)[..., None]
    if lines:
        for i in range(lines): im[i * n // lines:i * n // lines + 2] *= .72; im[:, i * n // lines:i * n // lines + 1] *= .85
    return np.clip(im, 0, 255).astype(np.uint8)
def glass():   # 4 x 4 windows: the room behind (blinds, curtains, ceilings, a few lamps) under a soft reflection of sky and street
    n = 1024; c = n // 4; im = np.zeros((n, n, 3), np.float32); rs = np.random.RandomState(5)
    for i in range(16):
        y, x = (i // 4) * c, (i % 4) * c; yy, xx = np.mgrid[0:c, 0:c] / c
        room = np.array([58, 60, 62], np.float32) * (.75 + .6 * rs.rand()); t = np.ones((c, c, 3), np.float32) * room; t *= (1.25 - .7 * yy)[..., None]
        k = i % 8
        if k in (0, 5): d = .25 + .4 * rs.rand(); bl = yy < d; t[bl] = np.array([186, 183, 174]) * (.86 + .1 * (np.floor(yy[bl] * 46) % 2))[:, None]
        if k in (2, 6): cu = (xx < .17 + .05 * np.sin(yy * 3)) | (xx > .84); t[cu] = np.array([158, 150, 138]) * (.7 + .35 * np.abs(np.sin(xx[cu] * 95)))[:, None]
        if k == 3: cx = .3 + .4 * rs.rand(); t += np.exp(-((xx - cx) ** 2 + (yy - .3) ** 2) / .012)[..., None] * np.array([190, 142, 80])
        if k == 7: sh = (yy > .55) & (np.abs(xx - .5) < .3); t[sh] *= .5; sh = (yy > .62) & (yy < .66); t[sh] += 26
        sky = np.array([150, 176, 204]) * (1.02 - .55 * yy)[..., None]; ro = np.clip((yy - .52 - .1 * np.sin(xx * 5 + i) - .06 * np.sin(xx * 17 + 2 * i)) * 14, 0, 1)[..., None]; refl = sky * (1 - ro) + np.array([74, 72, 68]) * ro
        im[y:y + c, x:x + c] = t * .62 + refl * (.46 + .14 * rs.rand())
    return np.clip(im, 0, 255).astype(np.uint8)
def shop():   # 4 storefronts in one strip: lit interiors
    n = 1024; h = 512; c = n // 4; im = np.zeros((h, n, 3), np.float32); rs = np.random.RandomState(9)
    for i in range(4):
        yy, xx = np.mgrid[0:h, 0:c]; yy = yy / h; xx = xx / c; t = np.array([[92, 80, 62], [70, 74, 78], [104, 84, 58], [62, 66, 62]][i], np.float32) * (1.25 - .75 * yy)[..., None]
        for _ in range(9):
            a, b, w, q = rs.rand() * .9, .35 + rs.rand() * .5, .05 + rs.rand() * .18, .05 + rs.rand() * .3; m = (xx > a) & (xx < a + w) & (yy > b) & (yy < b + q); t[m] = np.array([[120, 96, 70], [90, 92, 92], [150, 140, 122], [70, 62, 56], [128, 104, 92]][rs.randint(5)]) * (.6 + .5 * rs.rand())
        for k in range(4): t += np.exp(-((xx - (k + .5) / 4) ** 2 / .0016 + (yy - .13) ** 2 / .0009))[..., None] * np.array([200, 165, 115])
        t[yy > .93] *= .5; sky = np.array([128, 146, 164]) * (1 - .8 * yy)[..., None]; im[:, i * c:(i + 1) * c] = t * .74 + sky * .24
    return np.clip(im, 0, 255).astype(np.uint8)
def rail():   # steel balcony railing with see-through gaps, 1 m wide by 1.07 m tall
    n = 128; a = np.zeros((n, n, 4), np.uint8); a[..., :3] = (34, 35, 37); a[:9, :, 3] = 255; a[-12:-5, :, 3] = 255
    for i in range(8): a[:, i * 16 + 6:i * 16 + 10, 3] = 255
    return a
def png(a): return cv2.imencode('.png', cv2.cvtColor(a, cv2.COLOR_RGBA2BGRA if a.shape[2] == 4 else cv2.COLOR_RGB2BGR))[1].tobytes()
def jpg(a, q=84): return cv2.imencode('.jpg', cv2.cvtColor(a, cv2.COLOR_RGB2BGR), [cv2.IMWRITE_JPEG_QUALITY, q])[1].tobytes()
TEX = {'glass': (jpg(cv2.resize(glass(), (512, 512), interpolation=cv2.INTER_AREA), 80), 'image/jpeg'), 'shop': (jpg(cv2.resize(shop(), (512, 256), interpolation=cv2.INTER_AREA), 80), 'image/jpeg'), 'rail': (png(rail()), 'image/png'),
       'stone': (jpg(plain((186, 180, 168), .22, seed=2)), 'image/jpeg'), 'panel': (jpg(plain((74, 78, 82), .12, seed=3, lines=4)), 'image/jpeg'), 'panelw': (jpg(plain((150, 118, 84), .3, seed=8, lines=8)), 'image/jpeg'), 'roof': (jpg(plain((176, 174, 168), .34, seed=4)), 'image/jpeg'), 'deck': (jpg(plain((138, 112, 86), .3, seed=6, lines=8)), 'image/jpeg')}
for k in BR: a, b = brick(k); TEX['b_' + k] = (jpg(cv2.resize(a, (256, 256), interpolation=cv2.INTER_AREA), 82), 'image/jpeg')
MAT = {'glass': dict(t='glass', r=.12), 'shop': dict(t='shop', r=.12), 'rail': dict(t='rail', r=.6, a='MASK', d=1), 'stone': dict(t='stone', r=.85), 'panel': dict(t='panel', r=.5), 'panelw': dict(t='panelw', r=.7), 'roof': dict(t='roof', r=.95), 'deck': dict(t='deck', r=.85),
       'metal': dict(c=(.028, .030, .033), r=.45), 'white': dict(c=(.62, .62, .60), r=.6), 'unit': dict(c=(.42, .43, .43), r=.55), 'green': dict(c=(.045, .085, .025), r=.95)}
for k in BR: MAT['b_' + k] = dict(t='b_' + k, n='n_' + k, r=.92)
# ---------------- mesh ----------------
class M:
    def __init__(s): s.v = {}
    def quad(s, m, p, uv):   # p: 4 points (east, north, up), counterclockwise from outside
        p = np.array(p, float); n = np.cross(p[1] - p[0], p[3] - p[0]); L = np.linalg.norm(n)
        if L < 1e-9: return
        s.v.setdefault(m, []).append((p, n / L, np.array(uv, float)))
class Wall:   # a flat wall: a = meters along, z = up, d = meters out from the wall
    def __init__(s, mesh, P, Q):
        s.m = mesh; s.P = np.array(P, float); q = np.array(Q, float) - s.P; s.L = float(np.hypot(*q)); s.t = q / s.L; s.n = np.array([s.t[1], -s.t[0]])
    def pt(s, a, z, d=0): e = s.P + s.t * a + s.n * d; return (e[0], e[1], z)
    def rect(s, mat, a0, a1, z0, z1, d=0, uv=None):
        if a1 - a0 < .004 or z1 - z0 < .004: return
        k = 2.4 if mat.startswith('b_') else 2.; uv = uv or [(a0 / k, -z0 / k), (a1 / k, -z0 / k), (a1 / k, -z1 / k), (a0 / k, -z1 / k)]
        s.m.quad(mat, [s.pt(a0, z0, d), s.pt(a1, z0, d), s.pt(a1, z1, d), s.pt(a0, z1, d)], uv)
    def box(s, mat, a0, a1, z0, z1, d0, d1, back=False):
        k = 2.; s.rect(mat, a0, a1, z0, z1, d1); U = lambda w, h: [(0, 0), (w / k, 0), (w / k, -h / k), (0, -h / k)]
        for A, B in ((a1, 1), (a0, 0)):
            q = [s.pt(A, z0, d1), s.pt(A, z0, d0), s.pt(A, z1, d0), s.pt(A, z1, d1)]; s.m.quad(mat, q if B else [q[1], q[0], q[3], q[2]], U(abs(d1 - d0), z1 - z0))
        s.m.quad(mat, [s.pt(a0, z1, d1), s.pt(a1, z1, d1), s.pt(a1, z1, d0), s.pt(a0, z1, d0)], U(a1 - a0, abs(d1 - d0)))
        s.m.quad(mat, [s.pt(a0, z0, d0), s.pt(a1, z0, d0), s.pt(a1, z0, d1), s.pt(a0, z0, d1)], U(a1 - a0, abs(d1 - d0)))
    def reveal(s, mat, a0, a1, z0, z1, d):   # the four sides of a hole that goes in by d
        k = 2.4; q = lambda p, w, h: s.m.quad(mat, p, [(0, 0), (w / k, 0), (w / k, -h / k), (0, -h / k)]); H = z1 - z0; W = a1 - a0
        q([s.pt(a0, z0, 0), s.pt(a0, z0, -d), s.pt(a0, z1, -d), s.pt(a0, z1, 0)], d, H); q([s.pt(a1, z0, -d), s.pt(a1, z0, 0), s.pt(a1, z1, 0), s.pt(a1, z1, -d)], d, H)
        q([s.pt(a0, z1, -d), s.pt(a1, z1, -d), s.pt(a1, z1, 0), s.pt(a0, z1, 0)], W, d); q([s.pt(a0, z0, 0), s.pt(a1, z0, 0), s.pt(a1, z0, -d), s.pt(a0, z0, -d)], W, d)
def glasspane(w, R, a0, a1, z0, z1, d, cols=2, trans=.0, fr=.055, mat='metal'):
    i = R.randrange(16); u, v = (i % 4) / 4, (i // 4) / 4; e = .004; w.rect('glass', a0, a1, z0, z1, d, [(u + e, v + .25 - e), (u + .25 - e, v + .25 - e), (u + .25 - e, v + e), (u + e, v + e)])
    D = d + .05
    for A in (a0, a1 - fr): w.rect(mat, A, A + fr, z0, z1, D)
    for Z in (z0, z1 - fr): w.rect(mat, a0, a1, Z, Z + fr, D)
    for c in range(1, cols): A = a0 + (a1 - a0) * c / cols; w.rect(mat, A - fr / 2, A + fr / 2, z0, z1, D)
    if trans: w.rect(mat, a0, a1, z0 + (z1 - z0) * trans - fr / 2, z0 + (z1 - z0) * trans + fr / 2, D)
def window(w, R, skin, A0, A1, Z0, Z1, a0, a1, z0, z1, d=.16, **k):   # a wall panel A0..A1 x Z0..Z1 with one window in it
    w.rect(skin, A0, a0, Z0, Z1); w.rect(skin, a1, A1, Z0, Z1); w.rect(skin, a0, a1, Z0, z0); w.rect(skin, a0, a1, z1, Z1); w.reveal(skin, a0, a1, z0, z1, d); glasspane(w, R, a0, a1, z0, z1, -d, **k)
def balcony(w, a0, a1, z, dep=1.5):
    w.box('metal', a0, a1, z - .2, z, 0, dep); w.m.quad('deck', [w.pt(a0, z + .005, dep), w.pt(a1, z + .005, dep), w.pt(a1, z + .005, 0), w.pt(a0, z + .005, 0)], [(0, 0), ((a1 - a0) / 2, 0), ((a1 - a0) / 2, dep / 2), (0, dep / 2)])
    w.rect('rail', a0, a1, z, z + 1.07, dep - .02, [(0, 1), (a1 - a0, 1), (a1 - a0, 0), (0, 0)])
    for A in (a0 + .02, a1 - .02): w.m.quad('rail', [w.pt(A, z, dep), w.pt(A, z, 0), w.pt(A, z + 1.07, 0), w.pt(A, z + 1.07, dep)], [(0, 1), (dep, 1), (dep, 0), (0, 0)])
    w.box('metal', a0 - .02, a1 + .02, z + 1.04, z + 1.09, dep - .05, dep + .01)
def facade(w, R, S, H, floors, g, street):
    """one wall. S: the building's look; g: ground floor height; street: 1 = faces the street, 0 = side or back, -1 = against a neighbor"""
    fh = (H - g) / max(1, floors - 1); skin = S['skin'] if street == 1 or S['wrap'] else S['side']; L = w.L; fl = [g + i * fh for i in range(floors - 1)]
    if L < 2.2 or street == -1:
        if street == -1 and L > 9:   # near the lot line: a few windows only
            n = max(1, int(L // 8)); bw = L / n; w.rect(skin, 0, L, 0, g)
            for z in fl:
                for i in range(n): c = (i + .5) * bw; window(w, R, skin, i * bw, (i + 1) * bw, z, z + fh, c - .55, c + .55, z + .9, z + 2.35, cols=1, trans=.5)
        else: w.rect(skin, 0, L, 0, H)
        return
    n = max(1, round(L / S['bay'])); bw = L / n; mid = lambda i: (i + .5) * bw
    # ---- ground floor
    if street == 1 and S['shop']:
        door = R.randrange(n)
        for i in range(n):
            a0, a1 = i * bw, (i + 1) * bw; p = .34; o0, o1, z1 = a0 + p, a1 - p, g - .85; w.rect(S['base'], a0, o0, 0, g); w.rect(S['base'], o1, a1, 0, g); w.rect(S['base'], o0, o1, z1, g); w.reveal(S['base'], o0, o1, 0, z1, .3)
            k = R.randrange(4) / 4; w.rect('shop', o0, o1, .45, z1, -.3, [(k + .002, .98), (k + .248, .98), (k + .248, .02), (k + .002, .02)]); w.rect('metal', o0, o1, 0, .45, -.27)
            for c in range(4): A = o0 + (o1 - o0) * c / 3; w.box('metal', max(o0, A - .035), min(o1, A + .035), 0, z1, -.3, -.22)
            w.box('metal', o0, o1, z1 - .62, z1 - .55, -.3, -.22); w.box('metal', o0 - .05, o1 + .05, z1 - .02, z1 + .1, 0, 1.0 if i != door else 1.5)
        w.box('stone', 0, L, g - .12, g + .16, 0, .1)
    else:
        e = n // 2 if street == 1 else -1
        for i in range(n):
            a0, a1 = i * bw, (i + 1) * bw; c = mid(i); hw = min(S['ww'], bw - .9) / 2
            if i == e: w.rect(skin, a0, c - .95, 0, g); w.rect(skin, c + .95, a1, 0, g); w.rect(skin, c - .95, c + .95, 2.75, g); w.reveal('stone', c - .95, c + .95, 0, 2.75, .7); glasspane(w, R, c - .95, c + .95, 0, 2.75, -.7, cols=2, trans=.8); w.box('metal', c - 1.3, c + 1.3, 2.85, 2.97, 0, 1.1)
            else: window(w, R, skin, a0, a1, 0, g, c - hw, c + hw, .95, min(g - .4, 2.75), cols=2)
        w.box('stone', 0, L, 0, .55, 0, .05)
        if street == 1: w.box('stone', 0, L, g - .1, g + .1, 0, .07)
    # ---- upper floors
    bal = set()
    if street == 1 and floors >= 4 and n >= 3: bal = {1, n - 2} if n < 7 else {i for i in range(1, n, 3)}
    elif street == 0 and floors >= 3: bal = ({n // 2} if n < 5 else {1, n - 2}) if S['sidebal'] else set()
    for i in range(n):
        a0, a1, c = i * bw, (i + 1) * bw, mid(i); B = i in bal
        if S['kind'] == 'loft' and street == 1:   # brick piers the full height, dark panels between floors
            p = .42; o0, o1 = a0 + p, a1 - p; top = H - .55; d = .32; w.rect(skin, a0, o0, g, H); w.rect(skin, o1, a1, g, H); w.rect(skin, o0, o1, top, H); w.reveal(skin, o0, o1, g, top, d)
            for z in fl:
                zt = min(z + fh, top); sp = .62; w.rect(S['span'], o0, o1, z, z + sp, -d + .06); w.box('metal', o0, o1, z + sp - .05, z + sp + .02, -d, -d + .16)
                if B: w.rect('metal', o0, o1, z, z + sp, -d + .062); glasspane(w, R, o0, o1, z + .02, zt, -d + .07, cols=3); balcony(w, o0 + .05, o1 - .05, z + .03)
                else: glasspane(w, R, o0, o1, z + sp, zt, -d, cols=3 if o1 - o0 > 2.8 else 2, trans=.74)
        else:
            for z in fl:
                zt = z + fh; hw = min(S['ww'], bw - .8) / 2
                if B: window(w, R, skin, a0, a1, z, zt, c - min(1.35, bw / 2 - .3), c + min(1.35, bw / 2 - .3), z + .03, z + 2.45, d=.14, cols=2); balcony(w, max(a0 + .15, c - 1.7), min(a1 - .15, c + 1.7), z + .03)
                else:
                    zs, zh = z + .72, min(zt - .3, z + 2.55); window(w, R, skin, a0, a1, z, zt, c - hw, c + hw, zs, zh, cols=2 if hw < 1.1 else 3, trans=0 if S['kind'] == 'punch' else .3); w.box('stone', c - hw - .08, c + hw + .08, zs - .13, zs, 0, .06)
                    if S['kind'] == 'flat': w.box('stone', c - hw - .1, c + hw + .1, zh, zh + .2, 0, .025)
def building(nb, streets, others, idx):
    R = random.Random(nb['id'] * 31 + idx); P = Polygon(nb['p']); P = P if P.exterior.is_ccw else Polygon(list(P.exterior.coords)[::-1]); C = P.centroid; pts = [(x - C.x, y - C.y) for x, y in P.exterior.coords[:-1]]; H = nb['h']; floors = max(2, round(H / 3.5)); m = M()
    big = floors >= 6; kind = R.choice(['loft', 'loft', 'punch']) if big else ('punch' if floors == 5 else 'flat')
    skin = ['b_red', 'b_dark', 'b_buff', 'b_brown', 'b_white', 'b_red', 'b_dark'][idx % 7]; S = dict(kind=kind, skin=skin, side=skin if skin in ('b_dark', 'b_white') else 'b_common', wrap=big, base=R.choice(['stone', skin, 'b_dark']), span=R.choice(['panel', 'panel', 'panelw']), bay=4.3 if kind == 'loft' else 3.5, ww=2.5 if kind == 'punch' else 1.7, shop=nb.get('shop') and floors >= 4, sidebal=False)
    g = 4.4 if S['shop'] else 3.3; walls = [Wall(m, pts[i], pts[(i + 1) % len(pts)]) for i in range(len(pts))]
    def score(w):   # how far, straight out from the wall, is a street
        q = w.P + w.t * w.L / 2 + np.array([C.x, C.y]); ray = LineString([q, q + w.n * 45]); return min([Point(q).distance(ray.intersection(s)) for s, _ in streets if ray.intersects(s)] or [99])
    sc = [score(w) for w in walls]; best = min(sc); fr = walls[sc.index(best)]; far = min(walls, key=lambda w: float(w.n @ fr.n))   # balconies: the street and the back
    for w, d in zip(walls, sc):
        q = w.P + w.t * w.L / 2 + np.array([C.x, C.y]); ray = LineString([q + w.n * .1, q + w.n * 3.2]); tight = any(ray.intersects(o) for o in others)
        S['sidebal'] = d > best + 6 and w is far
        facade(w, R, S, H, floors, g, 1 if d <= best + 6 and d < 40 else -1 if tight else 0)
        par = 1.05; w.rect(S['skin'], 0, w.L, H, H + par); w.box('stone' if kind != 'loft' else 'metal', -.08, w.L + .08, H + par, H + par + .1, -.38, .1)
        inn = Wall(m, w.pt(w.L, 0, -.3)[:2], w.pt(0, 0, -.3)[:2]); inn.rect('b_common', 0, inn.L, H, H + par)
        if kind == 'flat' and d <= best + 6: w.box('stone', -.05, w.L + .05, H - .35, H - .05, 0, .28)
    # ---- roof
    RP = Polygon(pts); 
    if len(pts) == 4: m.quad('roof', [(x, y, H + .02) for x, y in pts], [(x / 6, y / 6) for x, y in pts])
    else:
        from shapely.ops import triangulate
        for t in triangulate(RP):
            if RP.contains(t.representative_point()): q = list(t.exterior.coords)[:3]; q = q if t.exterior.is_ccw else q[::-1]; m.quad('roof', [(x, y, H + .02) for x, y in q + [q[2]]], [(x / 6, y / 6) for x, y in q + [q[2]]])
    lw = max(walls, key=lambda w: w.L); T, N = lw.t, lw.n
    def rbox(mat, cx, cy, hx, hy, z0, z1, rot=True):
        c = np.array([cx, cy]); cs = [c + T * a * hx + N * b * hy for a, b in ((-1, -1), (-1, 1), (1, 1), (1, -1))]; cs = cs if Polygon(cs).exterior.is_ccw else cs[::-1]
        if not RP.buffer(-.5).contains(Polygon(cs)): return False
        for i in range(4): Wall(m, cs[i], cs[(i + 1) % 4]).rect(mat, 0, float(np.hypot(*(cs[(i + 1) % 4] - cs[i]))), z0, z1)
        m.quad('roof' if mat in ('panel', 'b_common') else mat, [(x, y, z1) for x, y in cs], [(x / 6, y / 6) for x, y in cs]); return True
    rbox('panel' if big else 'b_common', 0, 0, 3.4 if big else 1.6, 2.4 if big else 1.4, H, H + (3.6 if big else 2.6))
    for i in range(14 if big else 4):
        a = (i // 2 - (3 if big else 1)) * 1.7; b = (3.6 + (i % 2) * 1.6) if big else 2.6 + (i % 2) * 1.4; rbox('unit', T[0] * a + N[0] * b, T[1] * a + N[1] * b, .45, .45, H + .15, H + 1.05)
    if big:   # a roof deck with planters
        for s in (1, -1):
            c = T * s * (lw.L * .32)
            if rbox('deck', c[0], c[1], lw.L * .1, 3., H + .05, H + .2): [rbox('green', *(c + T * k * lw.L * .1 * .9 + N * 2.7 * j), .5, .3, H + .2, H + .95) for k in (-1, 0, 1) for j in (1, -1)]; break
    return m, C, dict(kind=kind, skin=skin, floors=floors, face=round(math.degrees(math.atan2(-fr.n[0], -fr.n[1])) % 360), mid=[C.x + float((fr.P + fr.t * fr.L / 2)[0]), C.y + float((fr.P + fr.t * fr.L / 2)[1])], w=round(fr.L, 1))
ZUP = True
def glb(m, png_=False):
    J = dict(asset=dict(version='2.0', generator='Shape Chicago'), scene=0, scenes=[dict(nodes=[0])], nodes=[dict(mesh=0, name='building')], meshes=[dict(name='building', primitives=[])], materials=[], textures=[], images=[], samplers=[dict(magFilter=9729, minFilter=9987, wrapS=10497, wrapT=10497)], accessors=[], bufferViews=[], buffers=[]); B = bytearray(); tx = {}
    def view(b, target=None):
        while len(B) % 4: B.append(0)
        v = dict(buffer=0, byteOffset=len(B), byteLength=len(b)); B.extend(b); 
        if target: v['target'] = target
        J['bufferViews'].append(v); return len(J['bufferViews']) - 1
    def tex(k):
        if k not in tx: b, t = TEX[k]; b, t = (cv2.imencode('.png', cv2.imdecode(np.frombuffer(b, np.uint8), cv2.IMREAD_UNCHANGED))[1].tobytes(), 'image/png') if png_ else (b, t); J['images'].append(dict(bufferView=view(b), mimeType=t)); J['textures'].append(dict(source=len(J['images']) - 1, sampler=0)); tx[k] = len(J['textures']) - 1
        return tx[k]
    tri = 0
    for k, qs in m.v.items():
        d = MAT[k]; pbr = dict(metallicFactor=0, roughnessFactor=d['r'])
        if 't' in d: pbr['baseColorTexture'] = dict(index=tex(d['t']))
        else: pbr['baseColorFactor'] = [*d['c'], 1]
        mt = dict(name=k, pbrMetallicRoughness=pbr)
        if 'a' in d: mt.update(alphaMode='MASK', alphaCutoff=.45)
        mt['doubleSided'] = True
        J['materials'].append(mt); n = len(qs); p = np.concatenate([q[0] for q in qs]); p = (p if ZUP else np.stack([p[:, 0], p[:, 2], -p[:, 1]], 1)).astype('<f4'); nn = np.repeat(np.array([q[1] for q in qs]), 4, 0); nn = (nn if ZUP else np.stack([nn[:, 0], nn[:, 2], -nn[:, 1]], 1)).astype('<f4'); uv = np.concatenate([q[2] for q in qs]).astype('<f4')
        ix = (np.arange(n)[:, None] * 4 + np.array([0, 1, 2, 0, 2, 3])).ravel(); big = n * 4 > 65535; ix = ix.astype('<u4' if big else '<u2'); A = J['accessors']; o = len(A); tri += n * 2
        A += [dict(bufferView=view(p.tobytes(), 34962), componentType=5126, count=len(p), type='VEC3', min=p.min(0).tolist(), max=p.max(0).tolist()), dict(bufferView=view(nn.tobytes(), 34962), componentType=5126, count=len(p), type='VEC3'), dict(bufferView=view(uv.tobytes(), 34962), componentType=5126, count=len(p), type='VEC2'), dict(bufferView=view(ix.tobytes(), 34963), componentType=5125 if big else 5123, count=len(ix), type='SCALAR')]
        J['meshes'][0]['primitives'].append(dict(attributes=dict(POSITION=o, NORMAL=o + 1, TEXCOORD_0=o + 2), indices=o + 3, material=len(J['materials']) - 1))
    while len(B) % 4: B.append(0)
    J['buffers'] = [dict(byteLength=len(B))]; j = json.dumps(J, separators=(',', ':')).encode(); j += b' ' * (-len(j) % 4)
    return struct.pack('<III', 0x46546C67, 2, 28 + len(j) + len(B)) + struct.pack('<II', len(j), 0x4E4F534A) + j + struct.pack('<II', len(B), 0x004E4942) + bytes(B), tri
if __name__ == '__main__':
    D = json.load(open(sys.argv[1])); kx = 111319.49 * math.cos(math.radians(D['lat'])); ky = 111319.49; LL = lambda x, y: [round(D['lon'] + x / kx, 7), round(D['lat'] + y / ky, 7)]
    streets = [(LineString(s['p']), s['c']) for s in D['streets'] if len(s['p']) > 1]; keep = [Polygon(b['p']).buffer(0) for b in D['b'] if 'off' not in b]; news = [Polygon(n['p']).buffer(0) for n in D['nw']]; out = []
    for f in os.listdir(OUT + '/b'): os.remove(OUT + '/b/' + f)
    old = [(Polygon(b['p']).buffer(0), b['off'], b.get('u') or 0) for b in D['b'] if 'off' in b]
    for i, nb in enumerate(D['nw']):
        m, C, info = building(nb, streets, [k for k in keep if k.distance(news[i]) < 5] + [o for j, o in enumerate(news) if j != i and o.distance(news[i]) < 5], i); b, tri = glb(m); open(f'{OUT}/b/{i}.glb', 'wb').write(b)
        clear = unary_union([news[i].buffer(1.2, join_style=2)] + [p.buffer(1.2, join_style=2) for p, y, u in old if y == nb['on'] and p.distance(news[i]) < 14]).buffer(2).buffer(-2).difference(unary_union([k.buffer(.6) for k in keep if k.distance(news[i]) < 40] or [Polygon()]))
        gs = [q for q in (clear.geoms if hasattr(clear, 'geoms') else [clear]) if q.area > 25]; o = dict(i=i, at=LL(C.x, C.y), h=round(nb['h'], 1), y=2026 + nb['on'], homes=nb.get('homes', 0), was=nb.get('was', 0), name=nb['name'], core=[LL(*q) for q in max([news[i].buffer(-1.1, join_style=2)], key=lambda g: g.area).exterior.coords[:-1]], face=info['face'], front=LL(*info['mid']), w=info['w'], p=[LL(*q) for q in nb['p']], clear=[[LL(*q) for q in g.simplify(.4).exterior.coords[:-1]] for g in gs]); out.append(o); print(i, info, f"{len(b)//1024} KB", tri, 'tris', nb['name'], round(nb['h']), 'm,', o['homes'], 'homes', o['y'], len(gs), 'clear')
    ZUP = True; m, *_ = building(D['nw'][3], streets, [], 3); open(OUT + '/b/c2.glb', 'wb').write(glb(m)[0]); open(OUT + '/b/c3.glb', 'wb').write(glb(m, True)[0])
    flat = M(); flat.v = {k: v for k, v in [('white', [q for qs in m.v.values() for q in qs])]}; open(OUT + '/b/c1.glb', 'wb').write(glb(flat)[0]); ZUP = False; open(OUT + '/b/c4.glb', 'wb').write(glb(m)[0])
    json.dump(dict(place='Milwaukee, North and Damen, Wicker Park', center=[D['lon'], D['lat']], new=out), open(OUT + '/block.json', 'w'), separators=(',', ':'))
