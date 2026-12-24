"""Drawings for the Progress pages, made from the same numbers as the plain charts they replace. Plain Python, no Pillow (runs in the daily job)."""
import math
INK, RED, MUTE = '#1a1d21', '#b4152d', '#5a6069'
R = lambda x, y, w, h, c, r=0: f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}"{f" rx={chr(34)}{r}{chr(34)}" if r else ""} fill="{c}"/>'
def T(x, y, t, s=13, c=INK, a='middle', w=600, halo=None):
    h = f' stroke="{halo}" stroke-width="{s * .32:.1f}" stroke-linejoin="round" paint-order="stroke"' if halo else ''
    return f'<text x="{x:.1f}" y="{y:.1f}" font-size="{s}" font-weight="{w}" text-anchor="{a}" fill="{c}"{h}>{t}</text>'
# face, shade, trim: brick, buff brick, greystone, terra cotta, dark brick, glass
MAT = [('#b0573f', '#8f4331', '#e6d3b6'), ('#d3b077', '#b18f59', '#f3e6c8'), ('#a3a69f', '#85887f', '#dcddd6'), ('#8d4637', '#70352a', '#dcc3a0'), ('#c98a5b', '#a66d43', '#f0dcc0'), ('#6f94b4', '#547793', '#cfe0ec')]
LIT, OFF = '#ffeab0', '#2f3238'
def roof(k, x, y, w, sc=1):
    """What sits on top: a water tank, a stair house, a cornice with finials, a mast. Returns the drawing and how tall it is."""
    if k == 0:                                                              # water tank
        t = w * .3; X = x + w * .56; h = 21 * sc
        legs = ''.join(R(X + i * (t - 1.2 * sc), y - 8 * sc, 1.2 * sc, 8 * sc, '#5b6470') for i in (0, .5, 1))
        return legs + R(X - 1 * sc, y - 18 * sc, t + 2 * sc, 10.5 * sc, '#a9743f') + R(X - 1 * sc, y - 14.5 * sc, t + 2 * sc, .8 * sc, '#6f4a26') + f'<path d="M{X - 2 * sc:.1f} {y - 18 * sc:.1f}L{X + t / 2:.1f} {y - h - 2 * sc:.1f}L{X + t + 2 * sc:.1f} {y - 18 * sc:.1f}Z" fill="#59636f"/>', h + 2 * sc
    if k == 1: return R(x + w * .16, y - 8 * sc, w * .3, 8 * sc, '#8d949d') + R(x + w * .14, y - 9.5 * sc, w * .34, 2 * sc, '#6b737d') + R(x + w * .62, y - 5 * sc, w * .2, 5 * sc, '#b3b9c0'), 10 * sc
    if k == 2: return ''.join(R(x + w * f - 1.6 * sc, y - 6 * sc, 3.2 * sc, 6 * sc, '#dcddd6') for f in (.03, .5, .97)) + R(x + w * .3, y - 4 * sc, w * .4, 4 * sc, '#c5c7bf'), 6 * sc
    if k == 3: return R(x + w * .28, y - 9 * sc, w * .44, 9 * sc, '#547793') + R(x + w * .5 - .8 * sc, y - 25 * sc, 1.6 * sc, 16 * sc, '#5b6470') + R(x + w * .5 - 3 * sc, y - 19 * sc, 6 * sc, 1 * sc, '#5b6470'), 25 * sc
    return R(x + w * .7, y - 11 * sc, w * .12, 11 * sc, '#8f4331') + R(x + w * .68, y - 12.5 * sc, w * .16, 2 * sc, '#e6d3b6'), 12 * sc
def tree(x, y, s): return R(x - .8 * s, y - 7 * s, 1.6 * s, 7 * s, '#7d5a3c') + f'<circle cx="{x:.1f}" cy="{y - 10 * s:.1f}" r="{5 * s:.1f}" fill="#7fb07a"/><circle cx="{x - 1.8 * s:.1f}" cy="{y - 11.6 * s:.1f}" r="{2.6 * s:.1f}" fill="#97c391"/>'
def person(x, y, c, s): return R(x - 1.3 * s, y - 6 * s, 2.6 * s, 4 * s, c, .8) + R(x - 1.1 * s, y - 2.4 * s, 2.2 * s, 2.4 * s, '#2f3238') + f'<circle cx="{x:.1f}" cy="{y - 7.2 * s:.1f}" r="{1.3 * s:.1f}" fill="#6b4a36"/>'
def years(ys, vals, gone, close, hold, fmt, aria, sofar='so far'):
    """One building a year, exactly as tall as the homes permitted. Every window is PER homes; dark ones were cancelled out by teardowns."""
    def scene(W, bw, cols, per, ph, top, fs, yl, nl, cl, hl, cls):
        n = len(ys); gap = (W - n * bw) / n; s = ph / close; base = top + ph; H = base + 36 * (fs / 13); o = ''; big = bw > 40; sc = 1 if big else .55
        o += f'<defs><linearGradient id="sky{cls}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#cfe3ef"/><stop offset="1" stop-color="#eef5f7"/></linearGradient></defs>' + f'<rect width="{W}" height="{base:.1f}" fill="url(#sky{cls})"/>'
        seed = 7
        x = -6                                                               # the city behind, pale
        while x < W:
            seed = seed * 16807 % 2147483647; w = (18 + seed % 30) * (1 if big else .6); h = (30 + seed // 40 % 74) * (1 if big else .75); o += R(x, base - h, w, h, '#c3d6e4'); x += w + (seed % 9)
        yc, yh = base - close * s, base - hold * s
        for yy, c in ((yc, RED), (yh, '#66717d')): o += f'<path d="M0 {yy:.1f}H{W}" stroke="{c}" stroke-width="1.3" stroke-dasharray="5 4"/>'
        o += R(0, base, W, H - base, '#d9d5cb') + R(0, base + 9 * (fs / 13), W, 2, '#bfb9ab') + R(0, base + 11 * (fs / 13), W, H - base, '#f1f3f5')
        for i, (y, v, g) in enumerate(zip(ys, vals, gone)):
            x = gap / 2 + i * (bw + gap); h = v * s; yt = base - h; face, shade, trim = MAT[i % len(MAT)]; now = i == n - 1; m = bw * .07
            if now: face, shade, trim = '#c9cdd1', '#a7adb4', '#e8eaec'
            rk = [2, 0, 1, 3, 1, 0, 3, 2, 4, 1][i % 10]; o += '<g class="up">'
            if now:                                                          # still going up: a crane, and a bare top floor
                cx = x + bw * .72; ct = yt - 27 * sc; o += R(cx - 1.3 * sc, ct, 2.6 * sc, base - ct, '#e4002b') + R(cx - bw * .62, ct, bw * 1.02, 2.4 * sc, '#e4002b') + R(cx + bw * .28, ct, bw * .12, 7 * sc, '#8a9099') + f'<path d="M{cx:.1f} {ct - 9 * sc:.1f}L{cx - bw * .6:.1f} {ct:.1f}M{cx:.1f} {ct - 9 * sc:.1f}L{cx + bw * .36:.1f} {ct:.1f}" stroke="#e4002b" stroke-width="{.8 * sc}"/>' + R(cx - bw * .46, ct, .8 * sc, 13 * sc, '#3d434b') + R(cx - bw * .46 - 5 * sc, ct + 13 * sc, 10 * sc, 3 * sc, '#c98a5b'); rh = 0
            else: r_, rh = roof(rk, x, yt, bw, sc); o += r_
            o += R(x, yt, bw, h, face) + R(x + bw * .9, yt, bw * .1, h, shade)
            if not now: o += R(x - 1.6 * sc, yt - 1.2 * sc, bw + 3.2 * sc, 3.6 * sc, trim)
            sf = 9 * sc; k = round(v / per); d = round(g / per); rows = math.ceil(k / cols); py = (h - sf - 5 * sc) / rows; px = (bw * .9 - 2 * m) / cols; ww, wh = px * .62, py * .62; lit = dark = ''
            for j in range(k):
                rr, cc = divmod(j, cols); left = k - rr * cols; off = (cols - left) / 2 * px if left < cols else 0
                q = f'M{x + m + off + cc * px + px * .19:.1f} {base - sf - (rr + 1) * py + py * .2:.1f}h{ww:.1f}v{wh:.1f}h-{ww:.1f}z'
                if j >= k - d: dark += q
                else: lit += q
            o += f'<path d="{lit}" fill="{LIT}"/><path d="{dark}" fill="{OFF}"/>'
            if now: o += ''.join(R(x - 3 * sc, yt + f_ * h, bw + 6 * sc, 1 * sc, '#c98a5b') for f_ in (.0, .25, .5, .75)) + ''.join(R(x + f_ * (bw + 4 * sc) - 3 * sc, yt, 1 * sc, h, '#a66d43') for f_ in (0, .5, 1))
            o += R(x, base - sf, bw, sf, shade) + ''.join(R(x + bw * (.06 + .24 * j), base - sf + 2.4 * sc, bw * .17, sf - 2.4 * sc, '#d8ecf5' if j != 2 else '#3d2a22') for j in range(4)) + R(x + bw * .03, base - sf - .6 * sc, bw * .94, 2.2 * sc, ['#e4002b', '#2b5da0', '#2f7d4f', '#e0a526'][i % 4])
            o += '</g>' + T(x + bw / 2, (ct - 12 * sc if now else yt - rh) - 5 * sc - 1, nl(v), fs, INK, w=700, halo='#dceaf2') + T(x + bw / 2, base + 26 * (fs / 13), yl(y), fs, MUTE)
            if i and i % (2 if big else 3) == 1: o += tree(x - gap / 2, base + 5 * sc, 1.15 * sc)
            if big and i and i % 3 == 0: o += person(x - gap * .3, base + 8, ['#2b5da0', '#e4002b', '#2f7d4f'][i % 3 - 1], 1.15)
        o += T(W - 8, yc - 6, cl, fs * .95, RED, 'end', halo='#d6e7f1') + T(W - 8, yh - 6, hl, fs * .95, '#4a545f', 'end', halo='#dfebf2')
        return f'<svg class="{cls}" viewBox="0 0 {W} {H:.0f}" aria-hidden="true" font-family="Instrument Sans, system-ui, sans-serif">{o}</svg>'
    a = scene(1088, 78, 10, 50, 232, 58, 13.5, lambda y: f'{y}' + (f' {sofar}' if y == ys[-1] else ''), fmt, f'{fmt(close)} a year closes the gap by 2041', f'{fmt(hold)} keeps it from growing', 'wd')
    b = scene(358, 26, 5, 100, 196, 44, 10.5, lambda y: f'’{y % 100:02d}', lambda v: f'{v / 1000:.1f}k', f'{fmt(close)} closes the gap', f'{fmt(hold)} holds it', 'nr')
    return f'<div class="yb" role="img" aria-label="{aria}">{a}{b}</div>'
def winkey(per_wide, per_narrow, sofar):
    w = lambda c: f'<i class="wnk" style="background:{c}"></i>'
    return f'<div class="key yk"><span class="wd">{w(LIT)}One window is {per_wide} homes</span><span class="nr">{w(LIT)}One window is {per_narrow} homes</span><span>{w(OFF)}Cancelled out by homes torn down</span></div>'
# ---- a street of 20 lots for each year: finished, going up, or an empty lot
def _flat(face, shade, trim): return R(3, 6, 18, 20, face) + R(18, 6, 3, 20, shade) + R(2, 4.4, 20, 2.6, trim) + ''.join(R(x, y, 3.2, 3.8, LIT) for y in (9, 15) for x in (5, 9.6, 14)) + R(5, 21, 3.2, 3, LIT) + R(10, 20.4, 4, 5.6, '#3d2a22') + R(9, 25, 6, 1.4, trim)
DEFS = '<defs>' + ''.join(f'<g id="lt{i}">{_flat(*MAT[i])}</g>' for i in range(5)) + (
    '<g id="ltu">' + ''.join(R(x, 9, 1.3, 17, '#b98a56') for x in (4, 9.2, 14.4, 19.4)) + ''.join(R(3, y, 18.5, 1.3, '#b98a56') for y in (9, 14.6, 20.2)) + R(3, 25, 18.5, 1.2, '#c9cdd1') + R(16.4, 1, 1.1, 8, '#e4002b') + R(7, 1, 13, 1.1, '#e4002b') + R(8.6, 2, .6, 4.4, '#3d434b') + '</g>'
    '<g id="ltx">' + R(1, 25, 22, 1.2, '#b9b29f') + ''.join(R(x, 18, .9, 7.4, '#9aa1a9') for x in (2, 7, 12, 17, 21.6)) + R(2, 19, 20, .8, '#9aa1a9') + R(2, 22.4, 20, .8, '#9aa1a9') + '<path d="M9 25l-1.4-3.6M9 25l.4-4.4M9 25l2-3M15.6 25l-1.2-3M15.6 25l1.4-3.8" stroke="#86a56d" stroke-width=".9"/></g></defs>')
def lots(parts, first=False):
    """parts = shares (finished, under way, expired); 20 lots, 5 percent each, rounded so they add up to 20."""
    raw = [20 * p / sum(parts) for p in parts]; n = [int(r) for r in raw]
    for i in sorted(range(len(raw)), key=lambda i: n[i] - raw[i])[:20 - sum(n)]: n[i] += 1
    ids = [f'lt{(j * 7) % 5}' for j in range(n[0])] + ['ltu'] * n[1] + ['ltx'] * n[2]
    return f'<svg class="lots" viewBox="0 0 480 28" aria-hidden="true">{DEFS if first else ""}<path d="M0 26.8H480" stroke="#c9c4b8" stroke-width="1.6"/>' + ''.join(f'<use href="#{k}" x="{j * 24}"/>' for j, k in enumerate(ids)) + '</svg>'
def lotkey(names): return '<div class="key">' + ''.join(f'<span><svg class="lotk" viewBox="0 0 24 28" aria-hidden="true"><use href="#{k}"/></svg>{t}</span>' for k, t in zip(('lt0', 'ltu', 'ltx'), names)) + '</div>'
# ---- a row of single buildings, one window for every PER homes
def row(items, per=10, cols=5):
    """items = (homes, line under it, second line). Every building is drawn at one window size, so more homes means a taller building."""
    mx = max(math.ceil(round(v / per) / cols) for v, *_ in items); H = mx * 10 + 44; o = ''
    for i, (v, a, b) in enumerate(items):
        k = max(1, round(v / per)); rows = math.ceil(k / cols); h = rows * 10 + 14; face, shade, trim = MAT[[5, 0, 2, 1, 3][i % 5]]; y = H - 4 - h; x = 14; w = 62
        r_, _ = roof([3, 0, 1, 2, 4][i % 5], x, y, w, .8); g = r_ + R(x, y, w, h, face) + R(x + w - 6, y, 6, h, shade) + R(x - 1.5, y - 1, w + 3, 2.8, trim)
        for j in range(k):
            rr, cc = divmod(j, cols); left = k - rr * cols; off = (cols - left) / 2 * 10.4 if left < cols else 0; g += R(x + 4 + off + cc * 10.4, H - 4 - 9 - (rr + 1) * 10 + 2, 6, 6.2, LIT)
        g += R(x, H - 13, w, 9, shade) + ''.join(R(x + 3 + q * 15, H - 11, 11, 7, '#d8ecf5' if q != 1 else '#3d2a22') for q in range(4)) + R(x + 1, H - 13.4, w - 2, 2, ['#2b5da0', '#e4002b', '#2f7d4f'][i % 3]) + R(0, H - 4, 90, 1.6, '#c9c4b8') + tree(84, H - 4, .9)
        o += f'<div><svg viewBox="0 0 90 {H}" aria-hidden="true"><g class="up">{g}</g></svg><b>{v}</b><span>{a}<br>{b}</span></div>'
    return f'<div class="brow">{o}</div>'
# ---- bars made of the thing they count; css draws the pictures (.ub.hs = houses, .ub.cal = calendar weeks)
def unitbars(rows, kind, w, me=None):
    """rows = (label, units, text). One picture per unit, the last one cut off where the number stops."""
    m = max(r[1] for r in rows)
    return f'<div class="hb ub {kind}">' + ''.join(f'<div{" class=me" if n == me else ""} style="grid-template-columns: minmax(0, {w}px) minmax(0, 1fr) auto;"><span>{n}</span><div class="tr"><i style="width: {100 * v / m:.2f}%; background-size: {100 / v:.3f}% 100%;"></i></div><b>{t}</b></div>' for n, v, t in rows) + '</div>'
CSS = '''
/* drawings (tools/progress/draw.py) */
.pg .yb{border-radius:12px;overflow:hidden;margin-top:4px}.pg .yb svg{display:block;width:100%;height:auto}.pg .nr{display:none !important}
.pg .yk{margin-top:12px}.pg .yk .wnk{width:9px !important;height:13px !important;border-radius:1px !important;box-shadow:0 0 0 2.5px #b0573f;margin:0 5px 0 3px}
.pg .lots{display:block;width:100%;height:auto;overflow:visible}.pg .lotk{width:22px;height:25px;margin-right:3px;vertical-align:-6px}
.pg .fin.str{gap:12px}.pg .fin.str > div{align-items:end}.pg .fin.str .y,.pg .fin.str .v{padding-bottom:3px}
.pg .ub{gap:7px !important}.pg .ub .tr{height:24px !important;background:none !important;border-bottom:1.5px solid #d5cfc2;border-radius:0 !important}.pg .ub .tr i{border-radius:0 !important;background-color:transparent !important;background-repeat:repeat-x;background-position:0 100%}
.pg .ub.hs .tr i{background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 34 24' preserveAspectRatio='none'%3E%3Cpath d='M2 11L17 2l15 9z' fill='%2359636f'/%3E%3Cpath d='M23 3h3v5h-3z' fill='%238f4331'/%3E%3Cpath d='M4 11h26v13H4z' fill='%23b0573f'/%3E%3Cpath d='M4 11h26v1.6H4z' fill='%23e6d3b6'/%3E%3Cpath d='M7 15h6v5H7zM21 15h6v5h-6z' fill='%23ffeab0'/%3E%3Cpath d='M15 15h4v9h-4z' fill='%233d2a22'/%3E%3C/svg%3E")}
.pg .ub.hs .me .tr i{background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 34 24' preserveAspectRatio='none'%3E%3Cpath d='M2 11L17 2l15 9z' fill='%231f4678'/%3E%3Cpath d='M23 3h3v5h-3z' fill='%231f4678'/%3E%3Cpath d='M4 11h26v13H4z' fill='%232b5da0'/%3E%3Cpath d='M4 11h26v1.6H4z' fill='%23cfe0ec'/%3E%3Cpath d='M7 15h6v5H7zM21 15h6v5h-6z' fill='%23ffeab0'/%3E%3Cpath d='M15 15h4v9h-4z' fill='%231a1d21'/%3E%3C/svg%3E")}
.pg .ub.cal .tr{height:28px !important;border-bottom:0}.pg .ub.cal .tr i{background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 26 28' preserveAspectRatio='none'%3E%3Cpath d='M2 5h22v22H2z' fill='%23fff' stroke='%23aab4bf'/%3E%3Cpath d='M2 5h22v6H2z' fill='%23e4002b'/%3E%3Cpath d='M7 2h2v5H7zM17 2h2v5h-2z' fill='%233d434b'/%3E%3Cpath d='M5 14h16M5 18h16M5 22h11' stroke='%23b9c4ce' stroke-width='2' stroke-dasharray='2.4 2.1'/%3E%3C/svg%3E")}
.pg .ub b{padding-bottom:2px;align-self:end}.pg .ub > div > span{align-self:end;padding-bottom:3px}.pg .ub.cal b,.pg .ub.cal > div > span{align-self:center;padding:0}
/* one building each */
.pg .big5{grid-column:1/-1}
.pg .brow{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:10px;margin-top:10px}.pg .brow > div{display:flex;flex-direction:column;gap:1px;min-width:0}.pg .brow svg{width:100%;max-width:110px;height:auto;margin-bottom:6px}.pg .brow b{font-size:16px}.pg .brow span{font-size:12.5px;line-height:17px;color:var(--sc-ink2)}
@media (max-width:640px){ .pg .brow{grid-template-columns:repeat(3,minmax(0,1fr))}.pg .brow > div:nth-child(n+4){display:none} }
/* ward maps: a real map under the shading */
.pg .mp{width:min(430px,46%) !important}.pg .lists{flex-basis:320px}.pg .wmap{border-radius:12px;background:#e7ebe6}.pg .wmap .ws path{stroke:#fff;stroke-width:.6}.pg .wmap image,.pg .wmap .nm,.pg .wmap .dt{pointer-events:none}
.pg .wmap .nm text{font:600 6.6px var(--sc-font);fill:#1a1d21;stroke:#fff;stroke-width:2;stroke-opacity:.85;paint-order:stroke;stroke-linejoin:round;text-anchor:middle}.pg .wmap .nm .lk_{fill:#35719a;stroke:#bfdcec;font-weight:500;font-size:8px}
.pg .wmap .dt circle{fill:#ffcf5c;stroke:#1a1d21;stroke-width:.5}
.pg .facts > div:has(img){display:grid;grid-template-columns:64px minmax(0,1fr);gap:2px 10px;align-items:center}.pg .facts img{width:72px;height:72px;grid-row:1/3;margin:-6px 0 -6px -10px}.pg .facts > div:has(img) b{align-self:end}.pg .facts > div:has(img) span{align-self:start}
.pg .hb + .sub{margin-top:10px}
@media (max-width:640px){ .pg .mp{width:100% !important}
  .pg .ub.cal > div{grid-template-columns:1fr auto !important;gap:3px 10px !important}.pg .ub.cal .tr{grid-column:1/-1;grid-row:2}.pg .ub.cal .tr{height:14px !important}
  .pg .fin.str > div{grid-template-columns:1fr auto !important;gap:2px 10px}.pg .fin.str .lots{grid-column:1/-1;grid-row:2}.pg .facts:has(img){grid-template-columns:minmax(0,1fr)}
  .pg .wd{display:none !important}.pg svg.nr{display:block !important}.pg span.nr{display:inline-flex !important}.pg .ub .tr{height:19px !important}.pg .lists{flex-basis:100%} }
.emb.pg .mp{width:min(380px,100%) !important}
'''
