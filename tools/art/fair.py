"""World's Fair, the headline face (owner's pick, Jan. 1, 2027): Josefin Sans Bold (OFL), round 1930s letters for the 1933 fair,
which is one of the four stars on Chicago's flag. The dot on every i and j is that star. Nothing else in the letters changes,
except a tighter apostrophe.
   python3 tools/art/fair.py <folder holding fontsource-variable-josefin-sans>    writes shape/fonts/fair*.woff2"""
import math, os, sys
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.pens.recordingPen import DecomposingRecordingPen
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')
def star(cx, cy, R, k=6 / 14): return [(cx + R * (1 if i % 2 == 0 else k) * math.cos(math.radians(90 - 30 * i)), cy + R * (1 if i % 2 == 0 else k) * math.sin(math.radians(90 - 30 * i))) for i in range(12)]
def build(src, part, out, scale=1.62, name='Shape Fair'):
    f = TTFont(f'{src}/fontsource-variable-josefin-sans/files/josefin-sans-{part}-wght-normal.woff2'); f = instancer.instantiateVariableFont(f, {'wght': 700}); gs = f.getGlyphSet(); cm = f.getBestCmap(); n = 0
    for g in f.getGlyphOrder():
        if g not in ('i', 'j', 'iogonek', 'i.ss01', 'uni0456', 'fi', 'f_i') and cm.get(0x69) != g and cm.get(0x6a) != g and cm.get(0x12f) != g: continue
        r = DecomposingRecordingPen(gs); gs[g].draw(r); C = []; c = []
        for o, a in r.value:
            c.append((o, a))
            if o == 'closePath': C.append(c); c = []
        pts = lambda c: [p for o, a in c for p in a if p]; box = lambda c: (min(p[0] for p in pts(c)), min(p[1] for p in pts(c)), max(p[0] for p in pts(c)), max(p[1] for p in pts(c)))
        D = [c for c in C if abs((box(c)[2] - box(c)[0]) - (box(c)[3] - box(c)[1])) < 30 and box(c)[1] > f['OS/2'].sxHeight * .95]
        if not D: continue
        p = TTGlyphPen(None); w = f['hmtx'][g][0]
        for c in C:
            if c in D:
                b = box(c); R = (b[2] - b[0]) / 2 * scale; P = [(round(x), round(y)) for x, y in star((b[0] + b[2]) / 2, (b[1] + b[3]) / 2 + R * .10, R)]; p.moveTo(P[0]); [p.lineTo(q) for q in P[1:]]; p.closePath(); n += 1
            else: [getattr(p, o)(*a) for o, a in c]
        f['glyf'][g] = p.glyph(); f['hmtx'][g] = (w, f['glyf'][g].xMin if hasattr(f['glyf'][g], 'xMin') else 0)
    for t in ('fvar', 'gvar', 'HVAR', 'MVAR', 'STAT', 'avar', 'DSIG', 'fpgm', 'prep', 'cvt ', 'gasp', 'meta'):
        if t in f: del f[t]
    for r in f['name'].names:
        if r.nameID in (1, 3, 4, 16): r.string = name
        if r.nameID == 6: r.string = name.replace(' ', '')
    f['OS/2'].usWeightClass = 700; f.flavor = 'woff2'; f.save(out); print(part, n, 'stars', os.path.getsize(out) // 1024, 'KB', f['head'].unitsPerEm, f['hhea'].ascent, f['hhea'].descent, f['hhea'].lineGap, f['OS/2'].sxHeight, f['OS/2'].sCapHeight)
if __name__ == '__main__':
    for p, o in (('latin', 'fair'), ('latin-ext', 'fair-ext')): build(sys.argv[1], p, f'{ROOT}/shape/fonts/{o}.woff2')
