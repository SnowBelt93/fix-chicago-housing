"""Design details made from Chicago itself (Kyle, Dec. 23, 2026: "design details and not extra text").
    python3 tools/site/plat.py
Writes shape/art/plat/<place>.svg: the real streets of ten places, drawn thin, for the space behind page tops (picked per page in
shape.js "Street lines"); and shape/art/row.svg: a row of Chicago building types that stands on the footer."""
import os, struct, math
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'); O = os.path.join(R, 'shape', 'art', 'plat'); os.makedirs(O, exist_ok=True)
b = open(os.path.join(R, 'b', 'streets.wasm'), 'rb').read(); n, v, lon0, lat0 = struct.unpack_from('<IIdd', b, 0); o = 24
cls = b[o:o + n]; o += n; o += (-o) % 4; st = struct.unpack_from(f'<{n + 1}I', b, o); o += 4 * (n + 1); xy = struct.unpack_from(f'<{2 * v}h', b, o)
KX, KY = 111319.49 * math.cos(math.radians(lat0)), 111319.49
P = {'westtown': (-87.672, 41.9035), 'sixcorners': (-87.669, 41.9395), 'river': (-87.638, 41.8860), 'bridgeport': (-87.655, 41.8420), 'logan': (-87.707, 41.9285), 'uptown': (-87.658, 41.9690),
     'hydepark': (-87.592, 41.7950), 'beverly': (-87.672, 41.7180), 'norwood': (-87.800, 41.9860), 'pullman': (-87.610, 41.6930)}
W, H, S = 1600, 420, 2.1                                     # px, px, meters per px
for name, (lo, la) in P.items():
    cx, cy = (lo - lon0) * KX, (la - lat0) * KY; D = {1: [], 2: [], 3: []}
    for i in range(n):
        q = [((2 * xy[2 * k] - cx) / S + W / 2, H / 2 - (2 * xy[2 * k + 1] - cy) / S) for k in range(st[i], st[i + 1])]
        run = []
        for a, c in zip(q, q[1:]):
            ok = max(a[0], c[0]) > -20 and min(a[0], c[0]) < W + 20 and max(a[1], c[1]) > -20 and min(a[1], c[1]) < H + 20
            if ok: run = run or [a]; run.append(c)
            if (not ok or c is q[-1]) and len(run) > 1: D[{1: 1, 2: 2, 3: 2}.get(cls[i], 3)].append(run); run = []
    path = lambda L: ''.join('M' + 'L'.join(f'{x:.0f} {y:.0f}' for x, y in r) for r in L)
    open(os.path.join(O, name + '.svg'), 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" fill="none" stroke="#dce3eb" stroke-linecap="round" stroke-linejoin="round"><path stroke-width="1.6" d="{path(D[3])}"/><path stroke-width="4" d="{path(D[2])}"/><path stroke-width="8" d="{path(D[1])}"/></svg>')

# the footer row: Chicago building types, left to right, in two flat blues
A, B_, C = '#cddaea', '#b9cadf', '#f3f6fa'; s = []; G = 120
r = lambda x, y, w, h, f=A: s.append(f'<path fill="{f}" d="M{x:g} {y:g}h{w:g}v{h:g}h{-w:g}z"/>')
p = lambda d, f=A: s.append(f'<path fill="{f}" d="{d}"/>')
def win(x, y, w, h, nx, ny, ww, wh, f=C):
    s.append(f'<path fill="{f}" d="' + ''.join(f'M{x + (w - ww) * i / max(1, nx - 1):g} {y + (h - wh) * j / max(1, ny - 1):g}h{ww}v{wh}h-{ww}z' for i in range(nx) for j in range(ny)) + '"/>')
def bungalow(x): p(f'M{x} 92l22-16 22 16z', B_); p(f'M{x + 15} 82l7-9 7 9z', A); r(x + 3, 92, 38, 28); win(x + 7, 98, 19, 12, 4, 1, 3.4, 12); r(x + 31, 98, 6, 22, B_)
def flat(x, f=3, g=False): h = f * 18 + 8; r(x, G - h, 26, h); r(x - 1, G - h - 3, 28, 4, B_); g and p(f'M{x + 8} {G - h - 3}l5-7 5 7z', B_); [r(x + 3, G - h + 5 + k * 18, 13, 11, C) for k in range(f)]; [r(x + 9, G - h + 5 + k * 18, 1.4, 11, A) for k in range(f)]; [r(x + 19, G - h + 5 + k * 18, 4, 11 if k < f - 1 else 21, C if k < f - 1 else B_) for k in range(f)]
def six(x): r(x, 58, 48, 62); r(x - 1, 55, 50, 4, B_); [win(x + 4 + 26 * k, 64, 14, 48, 2, 3, 5, 10) for k in (0, 1)]; r(x + 21, 60, 6, 44, B_); r(x + 21, 108, 6, 12, C)
def court(x): r(x, 60, 26, 60); r(x + 26, 66, 34, 54, B_); r(x + 60, 60, 26, 60); [win(x + 4 + 60 * k, 66, 18, 46, 3, 4, 4, 7) for k in (0, 1)]; win(x + 31, 70, 24, 34, 3, 3, 4, 7); r(x + 40, 108, 6, 12, C)
def corner(x): r(x, 66, 40, 54); p(f'M{x + 26} 66v-10l7-14 7 14v10z', B_); r(x + 26, 66, 14, 30, B_); win(x + 4, 71, 18, 19, 3, 2, 4, 7); win(x + 29, 71, 8, 19, 2, 2, 3, 7); r(x + 3, 99, 34, 15, C); r(x + 1, 96, 38, 4, B_)
def tank(x): r(x, 74, 44, 46); win(x + 4, 80, 36, 32, 5, 3, 4, 7); [r(x + 14 + 5 * k, 58, 1.2, 16, B_) for k in range(4)]; r(x + 12, 40, 19, 19, B_); p(f'M{x + 11} 40l10.500-8 10.500 8z', A)
def steeple(x): r(x, 78, 40, 42); p(f'M{x} 78l20-14 20 14z', B_); r(x + 28, 54, 14, 66, B_); p(f'M{x + 27} 54l8-36 8 36z', A); s.append(f'<circle cx="{x + 13}" cy="88" r="5" fill="{C}"/>'); r(x + 32, 62, 6, 10, C); r(x + 9, 102, 8, 18, C)
def marina(x):
    for k in (0, 32): r(x + k + 9, 14, 8, 6, B_); r(x + k, 20, 26, 72); [r(x + k - 1.500, 22 + 5 * j, 29, 1.6, B_) for j in range(14)]; r(x + k + 6, 92, 14, 14, B_)
    r(x - 6, 104, 70, 16); win(x - 2, 108, 62, 6, 9, 1, 4, 6)
def x_tower(x): p(f'M{x + 7} 16h22l7 104h-36z'); s.append(f'<path fill="none" stroke="{B_}" stroke-width="2" d="' + ''.join(f'M{x + 7 - 1.5 * k:g} {16 + 21 * k}L{x + 29 + 1.5 * (k + 1):g} {37 + 21 * k}M{x + 29 + 1.5 * k:g} {16 + 21 * k}L{x + 7 - 1.5 * (k + 1):g} {37 + 21 * k}' for k in range(5)) + '"/>'); r(x + 11, 2, 1.6, 14, B_); r(x + 23, 2, 1.6, 14, B_)
def tubes(x): r(x + 14, 8, 13, 112); r(x, 52, 14, 68); r(x + 27, 34, 14, 86); r(x + 7, 30, 7, 90, B_); r(x + 17, 0, 1.4, 8, B_); r(x + 23, 0, 1.4, 8, B_); [r(x + (0 if y > 52 else 7 if y > 30 else 14), y, 41 if y > 52 else 34 if y > 34 else 13, 2.4, C) for y in (24, 46, 76)]
def deco(x): r(x + 8, 34, 20, 86); r(x, 60, 36, 60); r(x + 13, 22, 10, 12, B_); p(f'M{x + 13} 22l5-12 5 12z', A); s.append(f'<path stroke="{C}" stroke-width="1.8" d="' + ''.join(f'M{x + 4 + 4.6 * k:g} {66 if k in (0, 1, 6) else 40}V114' for k in range(7)) + '"/>')
def setback(x): r(x, 40, 34, 80); r(x + 4, 26, 26, 14, B_); r(x + 9, 16, 16, 10); win(x + 4, 46, 26, 66, 5, 8, 3, 5)
def tree(x, h=16): s.append(f'<circle cx="{x}" cy="{G - h}" r="{h * .52:g}" fill="{B_}"/>'); r(x - .8, G - h, 1.6, h, B_)
def crane(x): r(x, 24, 3, 96, B_); r(x - 14, 24, 62, 2.6, B_); r(x - 14, 26, 8, 6, B_); p(f'M{x} 24l1.500-9 1.500 9z', B_); r(x + 38, 26, .9, 26, B_); r(x + 33, 52, 11, 5, A); r(x + 14, 74, 34, 46); [r(x + 12, 74 + 12 * k, 38, 2, B_) for k in range(4)]; win(x + 18, 78, 26, 36, 4, 3, 4, 8)
def train(x0, x1): r(x0, 88, x1 - x0, 3.4, B_); [r(k, 91, 2.4, 29, B_) for k in range(x0 + 6, x1 - 4, 26)]
def cars(x, k=3):
    for i in range(k): s.append(f'<rect x="{x + 41 * i}" y="73" width="39" height="13.5" rx="2.4" fill="#8fa9c9"/>'); win(x + 41 * i + 4, 76, 31, 5, 5, 1, 4.6, 5); 
    r(x, 82.5, 41 * k - 2, 1.4, '#e9c9cf')
x = 10; bungalow(x); tree(64); flat(76, 2); flat(106, 3, True); tree(142, 20); court(154); tree(250); corner(262); six(312); bungalow(370); tree(424, 18); steeple(436); flat(490, 3); flat(520, 3, True)
crane(566); tank(626); setback(682); deco(724); marina(776); tubes(852); x_tower(904); setback(950); deco(994); tank(1040); train(1090, 1300); six(1306); tree(1368, 20); flat(1380, 3); flat(1410, 2, True); tree(1448); bungalow(1456)
open(os.path.join(R, 'shape', 'art', 'row.svg'), 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1510 120">{"".join(s)}</svg>')
s = []; cars(1); open(os.path.join(R, 'shape', 'art', 'row-train.svg'), 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 72 124 15">{"".join(s)}</svg>')
