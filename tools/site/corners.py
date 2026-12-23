"""Puts a corner of the city across the top of each reading page, except Progress and the permit tracker (Kyle, Dec. 23, 2026: he doesn't like the moving city there; they keep their clay art). Run from the repo root after tools/progress/build.py; safe to run again. build.py runs it by itself, so the daily jobs keep the pictures."""
import re,pathlib
ROOT=pathlib.Path(__file__).resolve().parents[2]
V={'about':'sky','press':'news','privacy':'pier','terms':'pier','support':'pier','learn':'museum','news':'news','plans':'homes','community':'west','wards':'hall','grants':'coast','advertise':'pier'}
Y={'wells':' data-y=".06"','hall':' data-y=".12"','south':' data-y=".3"'}                       # which part shows when the band is short
for k,v in V.items():
    p=ROOT/k/'index.html'
    if not p.exists(): continue
    s=p.read_text(); s=re.sub(r'<div class="sc-corner".*?</div>\n(<script[^>]*></script>)*\n?','',s,flags=re.S); i=s.index('<main')
    s=s[:i]+f'<div class="sc-corner" data-v="{v}"{Y.get(v,"")} aria-hidden="true"><img alt=""><canvas></canvas></div>\n<script src="/shape/when.js"></script><script src="/shape/live.js"></script><script src="/shape/corner.js"></script>\n'+s[i:]; p.write_text(s)
print(len(V),'pages')
