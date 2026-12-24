"""The base under and over every ward map: lake, river, expressways, L lines. Run by hand if the roads or L data change.
   Reads transit/data/geo.json (OpenStreetMap), transit/data/net.json (CTA) and meta.json (lake). Same projection as wardmap() in build.py."""
import json, math, os
CSS = '''
/* ward maps: a real map under the shading */
.pg .mp{width:min(430px,46%) !important}.pg .lists{flex-basis:320px}.pg .lmap{width:100%;height:auto;display:block}.pg :is(.wmap,.lmap){border-radius:12px;background:#e7ebe6}.pg .wmap .ws path{stroke:#fff;stroke-width:.6}.pg .wmap image,.pg :is(.wmap,.lmap) .nm,.pg .wmap .dt{pointer-events:none}
.pg :is(.wmap,.lmap) .nm text{font:600 6.6px var(--sc-font);fill:#1a1d21;stroke:#fff;stroke-width:2;stroke-opacity:.85;paint-order:stroke;stroke-linejoin:round;text-anchor:middle}.pg :is(.wmap,.lmap) .nm .lk_{fill:#35719a;stroke:#bfdcec;font-weight:500;font-size:8px}
.pg .wmap .dt circle{fill:#ffcf5c;stroke:#1a1d21;stroke-width:.5}
.pg .big5{grid-column:1/-1}
@media (max-width:640px){ .pg .mp{width:100% !important}.pg .lists{flex-basis:100%}.pg .big5 .hb > div{grid-template-columns:minmax(0,170px) minmax(0,1fr) auto !important} }
.emb.pg .mp{width:min(380px,100%) !important}
.pg .plist{flex:1 1 380px;min-width:0}.pg .pnum{display:inline-flex;align-items:center;justify-content:center;width:22px;height:22px;border-radius:50%;background:#1a1d21;color:#fff;font:700 12.5px/1 var(--sc-font);margin-right:9px;flex:none}
'''
if __name__ == '__main__':
    ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); J = lambda p: json.load(open(os.path.join(ROOT, p)))
    W = 300; LON0, LON1, LAT0, LAT1 = -87.945, -87.52, 41.64, 42.03; K = math.cos(math.radians(41.85)); SC = W / ((LON1 - LON0) * K); H = round((LAT1 - LAT0) * SC)
    P = lambda lon, lat: ((lon - LON0) * K * SC, (LAT1 - lat) * SC)
    N, G, M = J('transit/data/net.json'), J('transit/data/geo.json'), J('meta.json'); (la0, lo0), KX, KY = N['origin'], N['kx'], N['ky']
    def simp(p, tol):
        if len(p) < 3: return p
        (x0, y0), (x1, y1) = p[0], p[-1]; L = math.hypot(x1 - x0, y1 - y0) or 1e-9; best, bi = 0, 0
        for i in range(1, len(p) - 1):
            d = abs((x1 - x0) * (y0 - p[i][1]) - (x0 - p[i][0]) * (y1 - y0)) / L if L > 1e-6 else math.hypot(p[i][0] - x0, p[i][1] - y0)
            if d > best: best, bi = d, i
        return [p[0], p[-1]] if best < tol else simp(p[:bi + 1], tol)[:-1] + simp(p[bi:], tol)
    def join(lines):          # stitch pieces that share an end, so the file stays small and dashes run on
        lines = [l for l in lines if len(l) > 1]; key = lambda q: (round(q[0], 1), round(q[1], 1)); ends = {}
        out = []
        for l in lines:
            a, b = key(l[0]), key(l[-1])
            if a in ends and ends[a] is not None and key(ends[a][-1]) == a: m = ends.pop(a); m.extend(l[1:]); ends[b] = m
            elif b in ends and key(ends[b][0]) == b: m = ends.pop(b); m[:0] = l[:-1]; ends[a] = m
            else: m = list(l); out.append(m); ends[a] = m; ends[b] = m
        return out
    inb = lambda p: any(-4 < x < W + 4 and -4 < y < H + 4 for x, y in p)
    def path(lines, tol=.35): return ''.join('M' + ' '.join(f'{x:.1f},{y:.1f}' for x, y in simp(l, tol)) for l in join([l for l in lines if inb(l)]))
    geo = lambda k, want: [[P(lo0 + a[i] / KX, la0 + a[i + 1] / KY) for i in range(0, len(a), 2)] for n, a in G[k] if want(n)]
    road = path(geo('motorway', lambda n: any(t in n for t in ('I 90', 'I 94', 'I 55', 'I 57', 'I 290', 'I 190')) and 'I 294' not in n), .5)
    river = path(geo('water', lambda n: 'Chicago River' in n or 'Calumet River' in n or 'Sanitary' in n or 'North Shore Channel' in n or n == 'Lake Calumet'), .4)
    lake = ''.join('M' + ' '.join(f'{x:.1f},{y:.1f}' for x, y in simp([P(*q[:2]) for q in r], .25)) + 'Z' for r in M['lake'])
    L = {l['id']: path([[P(*q[:2]) if q[0] < 0 else P(q[1], q[0]) for q in p] for p in l['paths']], .3) for l in N['lLines']}
    svg = lambda b: f'<svg xmlns="http://www.w3.org/2000/svg" width="{W*4}" height="{H*4}" viewBox="0 0 {W} {H}" fill="none" stroke-linecap="round" stroke-linejoin="round">{b}</svg>'
    O = os.path.join(ROOT, 'shape', 'map'); os.makedirs(O, exist_ok=True)
    open(os.path.join(O, 'under.svg'), 'w').write(svg(f'<path d="M0 0H{W}V{H}H0Z" fill="#e7ebe6"/><path d="{road}" stroke="#fff" stroke-width="1.6"/><path d="{lake}" fill="#bfdcec"/>'))
    open(os.path.join(O, 'over.svg'), 'w').write(svg(f'<path d="{river}" stroke="#8fc3de" stroke-width="1.7"/><path d="{road}" stroke="#fff" stroke-width="1.5" opacity=".85"/><path d="{road}" stroke="#7a8694" stroke-width=".45"/>' + ''.join(f'<path d="{d}" stroke="#1a1d21" stroke-width=".55" stroke-dasharray="1.8 1.1" stroke-linecap="butt" opacity=".75"/>' for d in dict.fromkeys(L.values()))))
    print(W, H, {f: os.path.getsize(os.path.join(O, f)) for f in os.listdir(O)}, {k: len(v) for k, v in L.items()})
