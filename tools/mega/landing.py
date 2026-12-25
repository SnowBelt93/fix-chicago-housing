"""Halsted Landing, PD 1399 as proposed. Master plan by Goettsch Partners for Onni (Chicago YIMBY, May-June 2024), the same plan as the ordinance the Zoning Committee
passed July 15, 2025 (Council Journal, July 16, 2025, 'Action Deferred'): 600, 500, 650 and 550 ft towers on four-story podiums, an 11-story wing and a 150 ft commercial tower."""
from fit import similar, rect, FT
import json, math
D = 111319.49; kx = D * .7444; W = [(82, 25), (125, 25), (330, 30), (520, 62), (760, 92), (950, 110), (1130, 190), (1290, 330), (1385, 480), (1410, 560), (1422, 727), (150, 727), (105, 680)]
px = abs(sum(W[i][0] * W[i - 1][1] - W[i - 1][0] * W[i][1] for i in range(len(W)))) / 2; s = math.sqrt(309277 * .092903 / px)   # metres a pixel, from the net site area in the ordinance
SW = (-87.647745 + 10.06 / kx, 41.896399 + 10.06 / D); t = math.radians(1.2); g = lambda dx: (SW[0] + dx * s * math.cos(t) / kx, SW[1] + dx * s * math.sin(t) / D)   # lot corner: 33 ft off both centre lines
f = similar([((107, 727), g(0)), ((1422, 727), g(1315)), ((760, 727), g(653))])
B = [
 dict(n='1 podium', ph=1, st=5, use='mix', p=[(104, 107), (298, 107), (298, 132), (568, 132), (568, 318), (250, 322), (250, 290), (104, 290)]), dict(n='T-1B', ph=1, st=11, use='res', p=rect(362, 136, 566, 240)),
 dict(n='T-1B commercial', ph=2, st=150 * FT, use='office', p=rect(108, 112, 205, 288)), dict(n='T-1A', ph=1, st=600 * FT, use='res', p=rect(572, 168, 750, 318)),
 dict(n='2 podium', ph=2, st=5, use='mix', p=[(126, 416), (602, 416), (602, 600), (562, 600), (562, 711), (155, 711), (126, 680)]), dict(n='T-2A', ph=2, st=500 * FT, use='res', p=rect(494, 418, 600, 600)),
 dict(n='T-2A south', ph=2, st=475 * FT, use='res', p=rect(410, 602, 560, 709)),
 dict(n='3 podium', ph=3, st=5, use='mix', p=[(720, 458), (944, 458), (944, 478), (1173, 478), (1173, 602), (1322, 602), (1352, 711), (735, 711), (720, 640)]),
 dict(n='T-3B', ph=3, st=550 * FT, use='res', p=rect(760, 420, 940, 568)), dict(n='T-3A', ph=3, st=650 * FT, use='res', p=rect(1175, 604, 1320, 709)), dict(n='T-3A shoulder', ph=3, st=600 * FT, use='res', p=rect(1104, 604, 1175, 709)),
]
for b in B: b['p'] = f(b['p'])
json.dump(B, open('landing.json', 'w'))
