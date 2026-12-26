"""Puts the elections board's early voting sites and vote centers on the map, from their street addresses (the lot tool's address index). Used by page.py; nothing here is guessed: a site whose address isn't in the index, or lands outside its ward, is printed.
The hours are written once here and only shown while the board's page still says the same thing."""
import json, os, re
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); J = lambda *a: json.load(open(os.path.join(ROOT, *a)))
ABBR = dict(AVENUE='AVE', AV='AVE', STREET='ST', BOULEVARD='BLVD', BV='BLVD', ROAD='RD', PLACE='PL', DRIVE='DR', PARKWAY='PKWY', HIGHWAY='HWY', HW='HWY', NORTH='N', SOUTH='S', EAST='E', WEST='W')
norm = lambda s: ' '.join(ABBR.get(w, w) for w in re.sub(r'\b(\d+)(ST|ND|RD|TH)\b', r'\1', re.sub(r'[.,#]', ' ', s.upper())).split())
def finder():
    names = {norm(s): s for s, _ in J('lot', 'data', 'streets.json')}; shard, tile = {}, {}
    def at(addr):
        n, st = re.match(r'(\d+)\s+(.*)', addr).groups(); st = norm(st); s = names.get(st) or next((v for k, v in names.items() if k.rsplit(' ', 1)[0] == st.rsplit(' ', 1)[0]), None)
        if not s: return None
        k = re.sub(r'[^A-Z0-9]', '', re.sub(r'^[NSEW] ', '', s))[:2] or '_'
        if k not in shard: shard[k] = J('lot', 'data', 'a', k + '.json')
        n = int(n); r = min(shard[k][s], key=lambda r: abs(r[0] - n) + (.5 if (r[0] - n) % 2 else 0)); t = (r[1], r[2])
        if t not in tile: tile[t] = J('lot', 'data', 't', f'{t[0]}_{t[1]}.json')
        p = tile[t]['p'][r[3]]; return round(t[0] / 100 - 88 + p[1] / 1e6, 5), round(t[1] / 100 + 41 + p[2] / 1e6, 5), abs(r[0] - n)
    return at
def inside(lon, lat, polys):
    c = False
    for poly in polys:
        for ring in (poly if isinstance(poly[0][0], (list, tuple)) else [poly]):
            for (x1, y1), (x2, y2) in zip(ring, ring[1:] + ring[:1]):
                if (y1 > lat) != (y2 > lat) and lon < (x2 - x1) * (lat - y1) / (y2 - y1) + x1: c = not c
    return c
SAME = ['January 21, 2027', '137 S. State St.', '69 W. Washington St. - 6th Floor', 'February 8 - February 22, 2027', 'Monday through Friday - 9:00 a.m. to 6:00 p.m.', 'Saturday - 9:00 a.m. to 5:00 p.m.', 'Sunday - 10:00 a.m to 4:00 p.m.', 'Election Day, February 23, 2027', '6:00 a.m. to 7:00 p.m.']
def sites(quiet=False):
    V = J('tools', 'raw', 'mayor', 'votes.json'); at = finder(); W = {w['ward']: w['polys'] for w in J('wards.json')}; out = []; txt = ' | '.join(V['text'])
    for w, n, a, lang in V['sites']:
        p = at(a); w = int(w)
        if not p: print('CHECK: no spot for', n, a); continue
        near = lambda: any(inside(p[0] + dx * .006, p[1] + dy * .0045, W[w]) for dx in (-1, 0, 1) for dy in (-1, 0, 1))      # a site can sit just across the street from its ward
        if not quiet and (p[2] > 100 or w <= 50 and not near()): print('CHECK: look at', w, n, a, p)
        lang = re.sub(r'Hindi/Gujarati/Urdu|Hindi/Urdu', lambda m: ', '.join(m[0].split('/')), re.sub(r'Chinese \([^)]*\)', 'Chinese', lang)).replace(' and ', ', ').replace(',,', ',')
        out.append([w if w <= 50 else 0, n if w <= 50 else 'Downtown voting site', a, p[0], p[1], [x.strip() for x in lang.split(',') if x.strip()]])
    miss = [s for s in SAME if s not in txt]
    if miss: print('CHECK: the board changed its dates or hours, so the page stops printing them:', miss)
    return dict(date=V['date'], url=V['url'], s=out, same=not miss)
if __name__ == '__main__': R = sites(); print(len(R['s']), 'sites', R['same']); [print(x) for x in R['s'][:4] + R['s'][-3:]]
