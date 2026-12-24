"""Fixes known mistakes in the source data before anything is built from it. tools/progress/build.py runs this first, every day.
   1. New homes by ward: a permit carries the ward it had that day, and wards were redrawn in May 2023, so early-2023 permits were
      credited to old wards. Homes are counted again by where each building stands on today's ward map.
   2. The city's affordable list repeats a few buildings (same place, same number of homes). Each is kept once.
   Safe to run twice."""
import json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
REAL_PAIRS = {(41.853013, -87.628232),      # Hilliard Homes, phases one and two: two real buildings of 151 homes at one address
              (41.886876, -87.624685)}      # Millie on Michigan and Imprint Lofts: two buildings of 7, one of them mapped to the wrong place by the city
P = lambda n: os.path.join(ROOT, 'tracker', n + '.json')
def inside(x, y, r):
    c = False; j = len(r) - 1
    for i in range(len(r)):
        (a, b), (p, q) = r[i], r[j]
        if (b > y) != (q > y) and x < (p - a) * (y - b) / (q - b) + a: c = not c
        j = i
    return c
def wards():
    """Which ward a point is in, from the city's 2023 ward map (root wards.json). Matches the ward on 99.96% of 4,841 permits issued since the new map."""
    S = {}
    for w in json.load(open(os.path.join(ROOT, 'wards.json'))): S.setdefault(int(w['ward']), []).extend(w['polys'])
    B = {w: (min(x for p in ps for x, _ in p[0]), min(y for p in ps for _, y in p[0]), max(x for p in ps for x, _ in p[0]), max(y for p in ps for _, y in p[0])) for w, ps in S.items()}
    def at(x, y):
        for w, ps in S.items():
            a, b, c, d = B[w]
            if a <= x <= c and b <= y <= d and any(sum(inside(x, y, r) for r in p) % 2 for p in ps): return w
    def far(x, y): return min((((a - x) ** 2 * .555 + (b - y) ** 2) ** .5 * 111.3, w) for w, ps in S.items() for p in ps for a, b in p[0])   # km to the nearest corner, and whose
    f = lambda x, y: at(x, y) or far(x, y)[1]          # a point just off the edge (a pier, a lakefront lot) goes to the closest ward
    f.inside, f.far = at, far
    return f
def run():
    at = wards(); T = json.load(open(P('data'))); y0 = T['ytd']['year'] - 3; N = {w['ward']: [0, 0, 0] for w in T['wards']}
    for x, y, h, yr, *_ in T['points']:
        if yr >= y0: n = N[at(x, y)]; n[0] += h; n[1] += 1; n[2] += h >= 5
    ch = 0
    for w in T['wards']:
        a = N[w['ward']]; ch += [w['homes'], w['projects'], w['big']] != a; w['homes'], w['projects'], w['big'] = a
    if ch: json.dump(T, open(P('data'), 'w'), ensure_ascii=False, separators=(',', ':'))
    wp = os.path.join(ROOT, 'wards', 'data', 'wards.json'); D = json.load(open(wp)); m = {w['ward']: w for w in T['wards']}; k = 0   # the ward pages keep their own copy
    for w in D['wards']:
        if w.get('permits') and w['permits'] != m[w['w']]: w['permits'] = dict(m[w['w']]); k += 1
    if k: json.dump(D, open(wp, 'w'), ensure_ascii=False, separators=(',', ':'))
    A = json.load(open(P('affordable'))); seen, rows = set(), []
    for r in A['rows']:
        k = (r[2], r[3], r[0])
        if k in seen and k[:2] not in REAL_PAIRS and r[2] and r[0]: continue
        seen.add(k); rows.append(r)
    d = len(A['rows']) - len(rows)
    w = {k: 0 for k in range(1, 51)}
    for h, _, la, lo in rows: w[at(lo, la)] += h
    w = {str(k): v for k, v in w.items()}
    if d or A.get('wards') != w: A['wards'] = w; A['repeats'] = A.get('repeats', 0) + d; A['rows'] = rows; json.dump(A, open(P('affordable'), 'w'), ensure_ascii=False, separators=(',', ':'))
    return ch, d
if __name__ == '__main__': print('wards recounted: %d, repeats dropped: %d' % run())
