"""Floor area by group against what each plan allows: python3 check2.py pointe landing river noma ..."""
import json, sys, runpy
from fit import area, HOME
from collections import defaultdict
for m in sys.argv[1:]:
    print('==', m); runpy.run_path(m + '.py'); g = defaultdict(lambda: [0, 0]); B = json.load(open(m + '.json'))
    for i, b in enumerate(B):
        a = area(b['p']); base = max((c['st'] for c in B if c is not b and c['st'] < b['st'] and c.get('ph') == b.get('ph') and 'base' in c['n'] + 'podium' * ('podium' in c['n']) and area(c['p']) > a * .95), default=0)
        fl = a * b['st']; k = b['n'].split('-')[0].split()[0] if m in ('river',) else str(b['ph']); g[k][0] += fl; print(f"  {b['n']:22s} {a:7.0f} m2 {b['st']:5.1f} st {fl / .092903:10,.0f} sf")
    for k, v in g.items(): print('  group', k, f'{v[0] / .092903:12,.0f} sf', round(v[0] / HOME), 'homes')
