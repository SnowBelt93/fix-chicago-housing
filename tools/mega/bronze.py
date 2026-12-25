"""Bronzeville Lakefront, PD 1509. Blocks from the Planned Development Sub-Area Map and each block's floor area, homes and height limit from its bulk table (July 21, 2021). The plan sets no building
shapes, so each block gets a base of up to six stories and one or two towers on it, sized to hold that floor area under that limit; the ARC Innovation Center follows its published 178 ft bar.
Prairie Shores (3.A) and the Singer Pavilion (1.C) stay; 1.A and 2.A are parks."""
from fit import fit, FT
import json, math
from shapely.geometry import Polygon, box
from shapely import affinity
f = fit([((479, 1451), (-87.617299, 41.838422)), ((479, 1101), (-87.6173895, 41.8420695)), ((479, 752), (-87.6174815, 41.8456905)), ((757, 1451), (-87.613486, 41.838473)), ((912, 1451), (-87.61132, 41.838519))])
M = 1.157                            # metres a pixel
T = {  # block: phase, corners, floor area (sq ft), height limit (ft), towers, holds homes
 '1.D': (2, [(776, 1190), (830, 1173), (849, 1249), (800, 1240), (786, 1246)], 551899, 350, 1), '1.E': (2, [(753, 1093), (803, 1073), (828, 1152), (771, 1172)], 624735, 350, 1), '1.F': (2, [(709, 1207), (762, 1190), (778, 1243), (757, 1282), (732, 1290)], 587604, 350, 1),
 '1.G': (2, [(679, 1108), (728, 1093), (748, 1172), (700, 1188)], 624733, 350, 1), '1.H': (1, [(622, 1229), (700, 1205), (722, 1325), (622, 1356)], 936957, 350, 2), '1.I': (1, [(673, 1362), (727, 1343), (748, 1415), (700, 1432), (673, 1437)], 412756, 350, 1),
 '2.B': (3, [(701, 903), (742, 892), (772, 992), (723, 1007)], 830513, 450, 1), '2.C': (3, [(628, 927), (674, 914), (700, 1010), (658, 1023)], 830519, 450, 1), '2.D': (3, [(582, 769), (700, 769), (714, 786), (730, 850), (621, 885)], 604123, 450, 1), '2.E': (3, [(517, 769), (558, 769), (577, 835), (517, 835)], 456849, 190, 0),
 '3.B': (4, [(622, 1374), (667, 1362), (667, 1437), (622, 1437)], 445424, 350, 1), '3.C': (4, [(622, 1112), (655, 1112), (680, 1192), (622, 1192)], 321725, 350, 1),
}
B = [dict(n='ARC Innovation Center', ph=1, st=178 * FT, use='office', p=f([(752, 1343), (868, 1310), (875, 1334), (759, 1367)]))]
for k, (ph, q, sf, lim, n) in T.items():
    P = Polygon(q); need = sf * .092903 / M ** 2; base = P.buffer(-4, join_style=2); lots = 6 if need / base.area > 6 else max(3, need / base.area)
    if n == 0 or need <= base.area * lots * 1.02: B.append(dict(n=k, ph=ph, st=min(lim * FT, need / base.area), use='res', p=f(list(base.exterior.coords)[:-1]))); continue
    e = list(P.minimum_rotated_rectangle.exterior.coords); s = max(((math.dist(e[i], e[i + 1]), i) for i in range(2)))[1]; ang = math.degrees(math.atan2(e[s + 1][1] - e[s][1], e[s + 1][0] - e[s][0]))
    if k == '2.D': base = base.buffer(-10, join_style=2); lots = 4                     # 2.D's allowance is small for its size: a low base with open land around it
    room = base.buffer(-1.5, join_style=2); top = lim * FT * .97; a = max(.0, (need - base.area * lots) / (top - lots) / n); w = 26.0 if a < 1100 else 30.0; a = max(a, 640); st = min(top, lots + (need - base.area * lots) / a / n)
    c = affinity.rotate(room, -ang, origin=P.centroid); x0, y0, x1, y1 = c.bounds; got = []
    for j in range(n):                                                                  # towers sit at the ends of the long side, inside the base
        best = None
        for wd in (w, w + 6, w - 5, w - 9):
            L = a / wd
            for sx in ([x0 + i * 2 for i in range(int((x1 - x0) / 2))] if j == 0 else [x1 - i * 2 for i in range(int((x1 - x0) / 2))]):
                for sy in [y0 + i * 2 for i in range(int((y1 - y0) / 2))]:
                    r = box(sx, sy, sx + (L if j == 0 else -L), sy + wd) if j == 0 else box(sx - L, sy, sx, sy + wd)
                    if c.buffer(.6).contains(r) and not any(r.distance(o) < 16 for o in got): best = r; break
                if best: break
            if best: break
        if best: got.append(best)
    if not got: got = [c.intersection(affinity.scale(c, .72, .72))]; st = min(top, lots + (need - base.area * lots) / got[0].area)
    B.append(dict(n=k + ' base', ph=ph, st=lots, use='mix', p=f(list(base.exterior.coords)[:-1])))
    for j, r in enumerate(got): B.append(dict(n=f'{k} tower {j + 1}', ph=ph, st=st, use='res', p=f(list(affinity.rotate(r, ang, origin=P.centroid).exterior.coords)[:-1])))
json.dump(B, open('bronze.json', 'w'))
