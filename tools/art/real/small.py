"""Smaller close-ups for phones: shape/art/home/zoom-*.webp -> zoom-*-s.webp, 1,440 px wide. Run after put.py brings in new close-ups.  python3 tools/art/real/small.py"""
import glob, os
from PIL import Image
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'shape', 'art', 'home', '')
for f in glob.glob(D + 'zoom-*.webp'):
    if f.endswith('-s.webp'): continue
    im = Image.open(f); w = min(1440, im.width); im.resize((w, round(im.height * w / im.width)), Image.LANCZOS).save(f[:-5] + '-s.webp', quality=70, method=6)
