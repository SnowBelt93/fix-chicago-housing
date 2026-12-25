"""Where each zoning change of this Council term is, for the ward page's map -> wards/data/zpts.json:
{"since", "p": [[lon, lat, ward, 1 more homes | 0 same | -1 fewer | null unknown, "address", "date"], ...], "missing": n}.
Reads wards/data/wards.json and the lot tool's address index (lot/data). Runs at the end of tools/wards/build.py."""
import json, os, re
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SINCE = '2023-05-15'; SH, TL = {}, {}
SFX = {'AVENUE': 'AVE', 'STREET': 'ST', 'BOULEVARD': 'BLVD', 'ROAD': 'RD', 'DRIVE': 'DR', 'PLACE': 'PL', 'PARKWAY': 'PKWY', 'COURT': 'CT', 'TERRACE': 'TER', 'LANE': 'LN', 'HIGHWAY': 'HWY'}
TAIL = r' (AVE|ST|BLVD|RD|DR|PL|PKWY|CT|TER|LN|HWY|WAY)$'
def load(kind, name, C):
    if name not in C:
        p = os.path.join(ROOT, 'lot', 'data', kind, name + '.json'); C[name] = json.load(open(p)) if os.path.exists(p) else {}
    return C[name]
def spot(a):
    m = re.match(r'(\d{1,5})[A-Z]?(?:\s*-\s*\d{1,5}[A-Z]?)?(?:\s*(?:,|and|&|/)\s*\d{1,5}[A-Z]?(?:-\d{1,5})?)*\s+([NSEW]\.?\s+[A-Za-z0-9 .\']+?)(?:\s*[-–,;/]|\s+and\b|\s*$)', a)
    if not m: return None
    n = int(m[1]); w = re.sub(r'[^A-Z0-9 ]', ' ', m[2].upper()).split()
    if w[-1] in SFX: w[-1] = SFX[w[-1]]
    st = ' '.join(w); d = load('a', re.sub(r'[^A-Z0-9]', '', re.sub(r'^[NSEW] ', '', st))[:2] or '_', SH); L = d.get(st)
    if not L:
        c = [k for k in d if re.sub(TAIL, '', k) == re.sub(TAIL, '', st)]
        if len(c) != 1: return None
        L = d[c[0]]
    b = min(L, key=lambda r: abs(r[0] - n) + (50 if (r[0] - n) % 2 else 0))
    if abs(b[0] - n) > 150: return None
    p = load('t', f'{b[1]}_{b[2]}', TL).get('p', [])
    return (round(b[1] / 100 - 88 + p[b[3]][1] / 1e6, 5), round(b[2] / 100 + 41 + p[b[3]][2] / 1e6, 5)) if b[3] < len(p) else None
if __name__ == '__main__':
    out, miss = [], 0
    for w in json.load(open(os.path.join(ROOT, 'wards/data/wards.json')))['wards']:
        for z in w['z']:
            if z['d'] < SINCE: continue
            q = spot(z['a']); h = None if z['hf'] is None or z['ht'] is None else (z['ht'] > z['hf']) - (z['ht'] < z['hf'])
            if q: out.append([*q, w['w'], h, z['a'][:60], z['d']])
            else: miss += 1
    json.dump({'since': SINCE, 'p': out, 'missing': miss}, open(os.path.join(ROOT, 'wards/data/zpts.json'), 'w'), separators=(',', ':'))
    print('zoning points', len(out), 'not placed', miss)
