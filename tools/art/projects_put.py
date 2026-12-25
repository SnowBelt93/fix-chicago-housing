"""Packs the pictures from tools/art/projects.py for the page:  python3 tools/art/projects_put.py <dir>
Writes progress/models/<name>-today.webp, <name>-plan.webp and models.json (sizes, a quarter mile in pixels, and each planned building's outline, height and roof color, nearest first)."""
import glob, json, os, sys
import cv2, numpy as np
from PIL import Image
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); O = os.path.join(R, 'progress', 'models'); os.makedirs(O, exist_ok=True); D = {}
def clean(f):                                                                                         # brighter, and the odd black speck (two faces in one plane) filled from its surroundings
    a = cv2.imread(f); a = a[:, :, :3]; m = (a.max(axis=2) < 48).astype(np.uint8)
    if m.any(): a = cv2.inpaint(a, cv2.dilate(m, np.ones((5, 5), np.uint8)), 4, cv2.INPAINT_TELEA)
    x = np.arange(256) / 255; a = cv2.LUT(a, np.clip(255 * np.clip((x - .02) / .905, 0, 1) ** .97, 0, 255).astype(np.uint8)); return Image.fromarray(a[:, :, ::-1])
if os.path.exists(os.path.join(O, 'models.json')): D = json.load(open(os.path.join(O, 'models.json')))
for f in sorted(glob.glob(os.path.join(sys.argv[1], '*.json'))):
    n = os.path.basename(f)[:-5]; J = json.load(open(f)); im = clean(f[:-5] + '-plan.png'); B = []
    for P, h, u, ph in J['b']:
        cx, cy = sum(P[::2]) / (len(P) // 2), sum(P[1::2]) / (len(P) // 2) - h; q = im.getpixel((min(im.width - 1, max(0, int(cx))), min(im.height - 1, max(0, int(cy))))) if 0 <= cx < im.width and 0 <= cy < im.height else (170, 200, 235)
        if u == 0 and not (q[2] > q[0] + 20): q = (163, 194, 230)                        # something stands in front of this roof
        B.append([P, h, '#%02x%02x%02x' % q, max(P[1::2])])
    B.sort(key=lambda b: -b[3]); D[n] = dict(w=J['w'], h=J['h'], mile=J['mile'], b=[b[:3] for b in B])
    for k in ('today', 'plan'): clean(f[:-5] + f'-{k}.png').save(os.path.join(O, f'{n}-{k}.webp'), quality=80, method=6)
json.dump(D, open(os.path.join(O, 'models.json'), 'w'), separators=(',', ':'))
print({k: len(v['b']) for k, v in D.items()}, sum(os.path.getsize(p) for p in glob.glob(O + '/*.webp')) // 1024, 'KB')
