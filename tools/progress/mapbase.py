"""The base under and over every ward map: lake, river, expressways, L lines. Run by hand if the roads or L data change.
   Reads transit/data/geo.json (OpenStreetMap), transit/data/net.json (CTA) and meta.json (lake). Same projection as wardmap() in build.py."""
import json, math, os
CSS = '''
/* ward maps: a real map under the shading */
.pg .mp{width:min(430px,46%) !important}.pg .lists{flex-basis:320px}.pg .lmap{width:100%;height:auto;display:block}@media (prefers-reduced-motion:reduce){.pg .tr_{display:none}}.pg :is(.wmap,.lmap){border-radius:12px;background:#e7ebe6}.pg .wmap .ws path{stroke:#fff;stroke-width:.6}.pg .wmap image,.pg :is(.wmap,.lmap) .nm,.pg .wmap .dt{pointer-events:none}
.pg :is(.wmap,.lmap) .nm text{font:600 6.6px var(--sc-font);fill:#1a1d21;stroke:#fff;stroke-width:2;stroke-opacity:.85;paint-order:stroke;stroke-linejoin:round;text-anchor:middle}.pg :is(.wmap,.lmap) .nm .lk_{fill:#35719a;stroke:#bfdcec;font-weight:500;font-size:8px}
.pg .wmap .dt circle{fill:#ffcf5c;stroke:#1a1d21;stroke-width:.5}
.pg .big5{grid-column:1/-1}
@media (max-width:640px){ .pg .mp{width:100% !important}.pg .lists{flex-basis:100%}.pg .big5 .hb > div{grid-template-columns:minmax(0,170px) minmax(0,1fr) auto !important} }
.emb.pg .mp{width:min(380px,100%) !important}
.pg .plist{flex:1 1 380px;min-width:0}.pg .pnum{display:inline-flex;align-items:center;justify-content:center;width:22px;height:22px;border-radius:50%;background:#1a1d21;color:#fff;font:700 12.5px/1 var(--sc-font);margin-right:9px;flex:none}
'''
MORE_CSS = '''
/* crash dots, the ZIP map, a decision's timeline */
.pg .wmap .dt path{fill:none;stroke-linecap:round;pointer-events:none}.pg .wmap .dt .s0{stroke:#1a1d21;stroke-width:2.1}.pg .wmap .dt .s1{stroke:#fff;stroke-width:1.5}.pg .wmap .dt .k0{stroke:#fff;stroke-width:5}.pg .wmap .dt .k1{stroke:#1a1d21;stroke-width:3.8}
.pg .zmr{display:grid;grid-template-columns:min(430px,46%) minmax(0,1fr);gap:20px 36px;align-items:start;margin-top:14px}.pg .zr{display:flex;flex-direction:column;gap:24px;min-width:0}.pg .zr h3{margin:0 0 10px}.pg .zm{display:flex;flex-direction:column;gap:10px;min-width:0}
.pg .zmap .ws path{stroke:#fff;stroke-width:.8;stroke-linejoin:round;cursor:pointer;outline:none}.pg .zmap .ws path.on,.pg .zmap .ws path:focus-visible{stroke:#1a1d21;stroke-width:2.2}.pg .zmap .zn text{font:600 6.4px var(--sc-font);text-anchor:middle;pointer-events:none}@media (max-width:640px){.pg .zmap .zn text{font-size:7.6px}}
.pg .lists .rmf{grid-column:1/-1;grid-template-columns:repeat(2,minmax(0,1fr))}.pg .dw{display:flex;flex-direction:column;gap:22px}.pg .dwh{display:grid;grid-template-columns:auto minmax(0,1fr) auto;gap:18px;align-items:start;text-decoration:none;color:inherit !important}.pg .dwh .tx{display:flex;flex-direction:column;gap:5px}.pg .dwh .tx b{font-size:20px;letter-spacing:-.015em;line-height:1.25;color:var(--sc-ink)}.pg .dwh .tx span{font-size:15px;line-height:1.5;color:var(--sc-ink2)}.pg .dwh .go{font-size:14px;font-weight:600;color:var(--sc-navy);white-space:nowrap;padding-top:4px}.pg .dwh:hover .tx b{text-decoration:underline}
.pg .dwh .dt{display:flex;flex-direction:column;align-items:center;width:52px;border:1px solid var(--sc-line);border-radius:10px;overflow:hidden;background:#fff}.pg .dwh .dt span{background:#e4002b;color:#fff;font:600 11px/1 var(--sc-font);width:100%;text-align:center;padding:5px 0}.pg .dwh .dt b{font-size:22px;line-height:32px}
.pg .tl{list-style:none;margin:0;padding:0;display:grid;grid-auto-flow:column;grid-auto-columns:minmax(0,1fr)}.pg .tl li{position:relative;padding:24px 16px 0 0;font-size:13.5px;line-height:1.4;color:var(--sc-ink2);display:flex;flex-direction:column;gap:3px;align-items:flex-start}.pg .tl li b{color:var(--sc-ink);font-size:14px}
.pg .tl li::before{content:"";position:absolute;left:0;right:0;top:6px;height:4px;background:#c6d4dd}.pg .tl li.past::before{background:var(--sc-navy)}.pg .tl li:last-child::before{right:auto;width:16px}.pg .tl li::after{content:"";position:absolute;left:0;top:0;width:16px;height:16px;border-radius:50%;box-sizing:border-box;background:#fff;border:3px solid #9fb2c0}.pg .tl li.past::after{background:var(--sc-navy);border-color:var(--sc-navy)}.pg .tl li.next::after{border-color:#e4002b;box-shadow:0 0 0 4px #fbd9df}
.pg .dm{display:grid;grid-template-columns:auto minmax(0,1fr);gap:6px 16px;align-content:start;padding:18px 20px}.pg .dm .dt{grid-row:1/3;align-self:start;display:flex;flex-direction:column;align-items:center;width:52px;border:1px solid var(--sc-line);border-radius:10px;overflow:hidden;background:#fff}.pg .dm .dt span{background:#e4002b;color:#fff;font:600 11px/1 var(--sc-font);width:100%;text-align:center;padding:5px 0}.pg .dm .dt b{font-size:21px;line-height:32px}
.pg .dm.nd{grid-template-columns:minmax(0,1fr)}.pg .dm .tx{display:flex;flex-direction:column;gap:5px}.pg .dm .tx b{font-size:17.5px;line-height:1.25;letter-spacing:-.012em}.pg .dm .tx span{font-size:14.5px;line-height:1.45;color:var(--sc-ink2)}.pg .dm .go{grid-column:2;justify-self:start;padding:0}
.pg .mtg{list-style:none;margin:0;padding:0}.pg .mtg li{display:grid;grid-template-columns:72px 84px minmax(0,1fr) minmax(0,1.2fr);gap:12px;padding:10px 0;border-top:1px solid var(--sc-line);font-size:14.5px;align-items:baseline}.pg .mtg li:first-child{border-top:0}.pg .mtg li span{color:var(--sc-ink2)}.pg .mtl{display:flex;flex-wrap:wrap;gap:8px 22px}@media (max-width:640px){.pg .mtg li{grid-template-columns:76px minmax(0,1fr);gap:2px 12px}.pg .mtg li > :nth-child(2){grid-column:1;grid-row:2;font-size:13px;white-space:nowrap}.pg .mtg li > :nth-child(3){grid-column:2;grid-row:1}.pg .mtg li > :nth-child(4){grid-column:2;grid-row:2;font-size:13.5px}}
.pg .tl em{font:600 12px/1 var(--sc-font);color:#fff;background:#c40025;border-radius:99px;padding:5px 10px;margin-top:4px}
@media (max-width:760px){ .pg .zmr{grid-template-columns:minmax(0,1fr)}.pg .dwh{grid-template-columns:auto minmax(0,1fr)}.pg .dwh .go{grid-column:2;padding:0}
  .pg .tl{grid-auto-flow:row;grid-auto-columns:auto}.pg .tl li{padding:0 0 18px 30px}.pg .tl li:last-child{padding-bottom:0}.pg .tl li::before{left:6px;right:auto;top:0;bottom:0;width:4px;height:auto}.pg .tl li:last-child::before{width:4px;bottom:auto;height:8px}.pg .tl li::after{top:2px} }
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
