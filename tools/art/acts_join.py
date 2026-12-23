"""Join tools/art/acts.py frames into one picture that plays once: python3 tools/art/acts_join.py <framedir> <name> <out dir>
Writes <name>.webp (plays once) and <name>_still.webp (its first frame, what shows before it plays)."""
import sys, glob, os
from PIL import Image, ImageChops, ImageFilter
d, name, out = sys.argv[1:4]; F = [Image.open(f).convert('RGBA') for f in sorted(glob.glob(f'{d}/{name}_*.png'))]
for f in F: f.putalpha(f.getchannel('A').point(lambda a: max(0, round((a - 26) * 255 / 229))))     # drop the faint haze around the shadow, which showed as a box
box = None
for f in F: b = f.getchannel('A').point(lambda a: 255 if a > 3 else 0).getbbox(); box = b if box is None else (min(box[0], b[0]), min(box[1], b[1]), max(box[2], b[2]), max(box[3], b[3]))
F = [f.crop(box) for f in F]; W = 640; F = [f.resize((W, round(f.size[1] * W / f.size[0])), Image.LANCZOS) for f in F]     # twice the size it shows at
# keep pixels that barely change exactly the same from frame to frame, so the render's grain doesn't shimmer and the file stays small
prev = F[0]; O = [prev]
for f in F[1:]:
    m = ImageChops.difference(f, prev); r, g, b, a = m.split(); mx = ImageChops.lighter(ImageChops.lighter(r, g), ImageChops.lighter(b, a)).point(lambda v: 255 if v > 14 else 0).filter(ImageFilter.BoxBlur(2)).point(lambda v: 255 if v > 55 else 0).filter(ImageFilter.MaxFilter(5))     # drop lone specks, keep real movement
    prev = Image.composite(f, prev, mx); O.append(prev)
os.makedirs(out, exist_ok=True); D = [90] * (len(O) - 1) + [4000]
O[0].save(f'{out}/{name}.webp', save_all=True, append_images=O[1:], duration=D, loop=1, quality=68, method=3, kmin=998, kmax=999); O[0].save(f'{out}/{name}_still.webp', quality=88, method=6)
print(O[0].size, os.path.getsize(f'{out}/{name}.webp') // 1024, 'KB', os.path.getsize(f'{out}/{name}_still.webp') // 1024, 'KB')
