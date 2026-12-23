"""Main streets and L stations for the zoomed-in ward map on /wards/ (from meta.json). Run by hand if either changes:
    python3 tools/wards/around.py"""
import json, os, re
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')
m = json.load(open(os.path.join(R, 'meta.json')))
fix = lambda n: re.sub(r'^(\d+)([A-Z][a-z])$', lambda k: k[1] + k[2].lower(), n)          # "103Rd" -> "103rd"
q = lambda p: [round(p[0], 4), round(p[1], 4)]
out = {'streets': [[fix(c['name']), [[q(p) for p in path] for path in c['paths']]] for c in m['corridors']],
       'stations': [q(s) if isinstance(s, list) else [round(s.get('lon', s.get('lng')), 4), round(s['lat'], 4)] for s in m['stations']]}
json.dump(out, open(os.path.join(R, 'wards', 'data', 'around.json'), 'w'), separators=(',', ':'))
print(len(out['streets']), 'streets', len(out['stations']), 'stations')
