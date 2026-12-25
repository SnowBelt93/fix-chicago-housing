"""Packs the pictures from tools/art/projects.py for the page:  python3 tools/art/projects_put.py <dir>
Writes progress/models/<name>-today.webp and <name>-plan.webp from the full pictures, <name>-parts.webp (every planned building by itself on one sheet, plus what stands in front of them) and
<name>-site.webp (today's buildings on the site cleared) from the 'parts' run, and models.json:
  w, h, mile (a quarter mile in pixels), site (there is a cleared picture), f (what stands in front: sheet x y w h, picture x y),
  b = the buildings back to front: [sheet x, y, w, h, picture x, y, how far it rises, its base's place in this list or -1, phase, outline where it meets the ground or its base]"""
import glob, json, os, sys
import cv2, numpy as np
from PIL import Image
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); O = os.path.join(R, 'progress', 'models'); os.makedirs(O, exist_ok=True); D = {}
x_ = np.arange(256) / 255; LUT = np.clip(255 * np.clip((x_ - .02) / .905, 0, 1) ** .97, 0, 255).astype(np.uint8)
def clean(f):                                                                                         # brighter, and the odd black speck (two faces in one plane) filled from its surroundings
    a = cv2.imread(f, cv2.IMREAD_UNCHANGED); al = a[:, :, 3] if a.shape[2] == 4 else None; a = a[:, :, :3].copy(); m = (a.max(axis=2) < 48).astype(np.uint8)
    if al is not None: m &= (al > 200).astype(np.uint8)
    if m.any(): a = cv2.inpaint(a, cv2.dilate(m, np.ones((5, 5), np.uint8)), 4, cv2.INPAINT_TELEA)
    a = cv2.LUT(a, LUT)[:, :, ::-1]
    if al is None: return Image.fromarray(a)
    a = a.copy(); q = al > 250; a[al < 8] = a[q].mean(axis=0) if q.any() else 200; return Image.fromarray(np.dstack([a, al]))          # no dark rim where the building ends
if os.path.exists(os.path.join(O, 'models.json')): D = json.load(open(os.path.join(O, 'models.json')))
for f in sorted(glob.glob(os.path.join(sys.argv[1], '*.json'))):
    n = os.path.basename(f)[:-5]; J = json.load(open(f)); D.setdefault(n, {}).update(w=J['w'], h=J['h'], mile=J['mile'])
    for k in ('today', 'plan'): clean(f[:-5] + f'-{k}.png').save(os.path.join(O, f'{n}-{k}.webp'), quality=80, method=6)
for f in sorted(glob.glob(os.path.join(sys.argv[1], '*', 'parts.json'))):
    d = os.path.dirname(f); n = os.path.basename(d); J = json.load(open(f)); S = [clean(os.path.join(d, f"{j['f']}.png")) for j in J]
    a, b = (cv2.imread(os.path.join(d, k + '.png'), 0).astype(int) for k in ('solo', 'seen')); fr = np.clip((a - b) * 255 // max(1, a.max()), 0, 255).astype(np.uint8); fr[fr < 24] = 0; ys, xs = np.nonzero(fr > 40); front = None
    if len(xs) > 60: x0, x1, y0, y1 = xs.min(), xs.max() + 1, ys.min(), ys.max() + 1; c = fr[y0:y1, x0:x1]; front = (Image.fromarray(np.dstack([np.zeros((*c.shape, 3), np.uint8), c])), int(x0), int(y0)); S.append(front[0])
    order = sorted(range(len(S)), key=lambda i: -S[i].height); W = max(700, max(s.width for s in S) + 2); at = {}; x = y = row = 0                 # tallest first, in rows
    for i in order:
        if x + S[i].width > W: x, y, row = 0, y + row + 2, 0
        at[i] = (x, y); x += S[i].width + 2; row = max(row, S[i].height)
    sheet = Image.new('RGBA', (W, y + row), (125, 171, 224, 0))
    for i, s in enumerate(S): sheet.paste(s, at[i])
    sheet.save(os.path.join(O, n + '-parts.webp'), quality=82, method=6, alpha_quality=90)
    ix = {j['f']: i for i, j in enumerate(J)}; D[n].update(b=[[*at[i], *S[i].size, j['x'], j['y'], j['h'], ix.get(j['on'], -1), j['ph'], j['g']] for i, j in enumerate(J)]); D[n].pop('f', None); D[n].pop('site', None)
    if front: D[n]['f'] = [*at[len(J)], *front[0].size, front[1], front[2]]
    if os.path.exists(os.path.join(d, 'cleared.png')): D[n]['site'] = 1; clean(os.path.join(d, 'cleared.png')).save(os.path.join(O, n + '-site.webp'), quality=78, method=6)
json.dump(D, open(os.path.join(O, 'models.json'), 'w'), separators=(',', ':'))
print({k: len(v['b']) for k, v in D.items()}, sum(os.path.getsize(p) for p in glob.glob(O + '/*.webp')) // 1024, 'KB', [k for k, v in D.items() if 'f' in v], [k for k, v in D.items() if 'site' in v])
