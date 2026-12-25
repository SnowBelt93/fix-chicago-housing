#!/usr/bin/env python3
"""Four more big plans for Progress > Big projects, placed from their published descriptions (no traced plan image, so spots are approximate).

Halsted Pointe     PD 1522. Onni/SCB, Nov. 2026 (Chicago YIMBY Nov. 15, Urbanize Nov. 17): A northwest corner, 46 stories; B along the river to the east, 44 (north)
                   and 51 (south) on an eight-story podium; C at the south end, 46 (west) and 44 (east) on an eight-story podium; D a 13-story hotel south of A.
Halsted Landing    PD 1399. Onni/Goettsch, 2024 (Urbanize June 21, 2024): 56 stories + 11-story wing on Halsted at the river; 44 stories + 9-story commercial building at
                   Chicago and Halsted; 51 (west) and 57 (east) along Chicago Avenue at the river; four-story podiums.
River District     PD 1426, bulk table of Jan. 23, 2025: A casino (no homes) along the river, B 2,300 homes west of Jefferson, C 499 on Erie, D 2,000 at Grand; 650 ft limit.
                   No towers are designed yet, so ours are plain shapes holding those homes at 1,026 sq ft each.
NOMA               PDs 1552 and 1553: 620 ft with 1,110 homes on Desplaines; 487, 326 and 270 ft with 505, 317 and 337 homes south of Grand (Sun-Times, Oct. 20, 2022).
Writes more.json: {name: {lon, lat, bld: [[x1, y1, ... metres from lon/lat], stories, use (0 homes, 1 no homes), phase], pd: [numbers]}}. Origin for all four: -87.6458, 41.8955."""
import json, math, os
O = (-87.6458, 41.8955); r = lambda x0, y0, x1, y1: [x0, y0, x1, y0, x1, y1, x0, y1]
def turn(cx, cy, l, w, u=(.371, -.928)):      # a box l long along u, w wide
    v = (-u[1], u[0]); return [round(q, 1) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1)) for q in (cx + u[0] * l / 2 * a + v[0] * w / 2 * b, cy + u[1] * l / 2 * a + v[1] * w / 2 * b)]
on = lambda s: (-58 + .371 * s, 410 - .928 * s)
M = {
 'Halsted Pointe': dict(pd=[1522], bld=[[r(-152, 420, -104, 484), 5, 0, 1], [r(-146, 432, -118, 474), 46, 0, 1],
    [turn(*on(0), 118, 40), 8, 0, 2], [turn(*on(-36), 36, 25), 44, 0, 2], [turn(*on(36), 38, 26), 51, 0, 2],
    [r(-112, 312, -10, 344), 8, 0, 3], [r(-106, 316, -68, 341), 46, 0, 3], [r(-48, 316, -14, 341), 44, 0, 3], [r(-152, 352, -124, 392), 13, 1, 4]]),
 'Halsted Landing': dict(pd=[1399], bld=[[r(-146, 186, -62, 236), 4, 0, 1], [r(-146, 186, -122, 236), 11, 0, 1], [r(-96, 196, -66, 227), 56, 0, 1],
    [r(-146, 119, -62, 166), 4, 0, 2], [r(-146, 119, -124, 166), 9, 1, 2], [r(-98, 125, -67, 157), 44, 0, 2],
    [r(-24, 120, 92, 170), 4, 0, 3], [r(-18, 128, 14, 160), 51, 0, 3], [r(55, 128, 88, 160), 57, 0, 3]]),
 'River District': dict(pd=[1426], bld=[[r(-20, -120, 96, 88), 4, 1, 0], [r(-10, -112, 60, 20), 8, 1, 0], [r(92, -216, 124, -176), 34, 1, 4]]
    + [[r(-144, a, -44, b), 4, 0, 1 + i] for i, (a, b) in enumerate([(46, 94), (-30, 22), (-108, -56), (-212, -160)])]
    + [[r(*q), s, 0, 1 + i] for i, (q, s) in enumerate([((-138, 54, -108, 86), 36), ((-82, -22, -51, 14), 39), ((-138, -100, -108, -66), 33), ((-82, -204, -51, -168), 37), ((-138, -204, -108, -168), 31)])]
    + [[r(84, -314, 130, -268), 5, 0, 3], [r(92, -308, 120, -278), 40, 0, 3]]
    + [[r(128, -460, 198, -362), 5, 0, 4], [r(214, -458, 276, -384), 5, 0, 4], [r(134, -454, 164, -424), 34, 0, 4], [r(164, -398, 194, -368), 39, 0, 4], [r(220, -452, 250, -424), 32, 0, 4], [r(242, -418, 270, -390), 37, 0, 4]]),
 'NOMA': dict(pd=[1552, 1553], bld=[[r(62, -464, 110, -374), 7, 0, 1], [r(68, -424, 104, -384), 58, 0, 1],
    [[4, -560, 54, -560, 54, -543, 40, -540, 12, -506, 4, -506], 5, 0, 2], [r(6, -556, 34, -528), 45, 0, 2],
    [[-34, -554, -24, -560, -9, -560, -9, -484, -42, -484, -42, -520, -72, -520], 6, 0, 3], [r(-40, -546, -12, -512), 30, 0, 3],
    [[-110, -594, -46, -594, -98, -549, -110, -562], 5, 0, 4], [r(-106, -592, -78, -564), 24, 0, 4]]),
}
for m in M.values(): m['lon'], m['lat'] = O
if __name__ == '__main__':
    a = lambda b: abs(sum(b[i] * b[(i + 3) % len(b)] - b[(i + 2) % len(b)] * b[i + 1] for i in range(0, len(b), 2))) / 2
    for n, m in M.items(): print(n, 'home floor area', round(sum(a(b[0]) * b[1] for b in m['bld'] if b[2] == 0) / 95.3), 'homes at 1,026 sq ft (towers count from the ground, podiums twice where they overlap)')
    json.dump(M, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'more.json'), 'w'), separators=(',', ':'))
