"""Every project over the street grid and today's buildings: python3 tools/mega/check.py out.png (reads meta.json, after build.py)."""
import json, math, os, sys, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, '..'); from geo import streets; from prep_mega import read_area
meta = json.load(open('../../meta.json')); M = meta['megaSites']; D = 111319.49; fig, axs = plt.subplots(2, 5, figsize=(45, 20))
for ax, (n, S) in zip(axs.flat, M.items()):
    kx = D * math.cos(math.radians(S['lat'])); X = [v for b in S['bld'] for v in b[0][::2]]; Y = [v for b in S['bld'] for v in b[0][1::2]]; x0, x1, y0, y1 = min(X) - 60, max(X) + 60, min(Y) - 60, max(Y) + 60
    for A in meta['areas']:
        if math.hypot((A['lon'] - S['lon']) * kx, (A['lat'] - S['lat']) * D) > 4500: continue
        R = read_area(A['num']); ka = D * math.cos(math.radians(R['lat0'])); L = set(S['land'].get(str(A['num']), []))
        for i in range(R['N']):
            v = R['q'][R['starts'][i]:R['starts'][i + 1]]
            if not len(v): continue
            px = (R['lon0'] + v[:, 0] / ka - S['lon']) * kx; py = (R['lat0'] + v[:, 1] / D - S['lat']) * D
            if px.max() > x0 and px.min() < x1 and py.max() > y0 and py.min() < y1: ax.fill(px, py, color='#f3c9c0' if i in L else '#ddd', lw=0)
    for k, g in streets(S['lon'] + x0 / kx, S['lat'] + y0 / D, S['lon'] + x1 / kx, S['lat'] + y1 / D).items():
        for l in (g.geoms if hasattr(g, 'geoms') else [g]): a, b = l.xy; ax.plot([(q - S['lon']) * kx for q in a], [(q - S['lat']) * D for q in b], color='#888', lw=1.2)
    for b in sorted(S['bld'], key=lambda b: b[1]):
        p = b[0]; ax.fill(p[::2], p[1::2], facecolor=plt.cm.viridis_r(min(1, b[1] / 60)), edgecolor='k', lw=.6, alpha=.85); ax.text(sum(p[::2]) / (len(p) / 2), sum(p[1::2]) / (len(p) / 2), f'{b[1]:.0f}', fontsize=9, ha='center')
    ax.set_xlim(x0, x1); ax.set_ylim(y0, y1); ax.set_aspect(1); ax.set_title(n, fontsize=18); ax.axis('off')
plt.tight_layout(); plt.savefig(sys.argv[1] if len(sys.argv) > 1 else 'check.png', dpi=45)
