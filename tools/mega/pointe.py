"""Halsted Pointe, PD 1522. Site + ground floor plan and massing sections, SCB for Onni, Nov. 2026 (Chicago YIMBY Nov. 15, Urbanize Nov. 17): B1 44 floors, 515 ft;
B2 51, 590 ft; C1 44-45, 515 ft; C2 46, 535 ft; hotel 13, 176 ft; podiums about 90 ft. A is going up: 46 stories, 501 ft 10 in (city minor change, Jan. 2024)."""
from fit import similar, rect, FT
import json
D = 111319.49; kx = D * .7443                      # property line: 33 ft east of Halsted's centre line, 616.84 ft along it, 387.07 ft along the north side (city sheet, Apr. 18, 2024)
NW = (-87.647913 + 10.06 / kx, 41.899948); SW = (-87.647830 + 10.06 / kx, NW[1] - 616.84 * .3048 / D); NE = (NW[0] + 387.07 * .3048 / kx, 41.899972)
f = similar([((90, 5), NW), ((90, 1382), SW), ((954, 5), NE)])
B = [
 dict(n='A podium', ph=1, st=5, use='res', p=rect(118, 118, 388, 655)), dict(n='A tower', ph=1, st=501.8 * FT, use='res', p=rect(124, 124, 382, 372)),
 dict(n='B podium', ph=2, st=90 * FT, use='mix', p=[(558, 605), (605, 565), (800, 500), (790, 435), (895, 398), (965, 440), (955, 640), (935, 660), (780, 660), (690, 695), (650, 700), (635, 672), (580, 672)]),
 dict(n='B1 tower', ph=2, st=515 * FT, use='res', p=[(560, 134), (772, 52), (846, 250), (836, 305), (757, 345), (733, 290), (630, 326)]),
 dict(n='B2 tower', ph=2, st=590 * FT, use='res', p=[(558, 602), (606, 564), (800, 499), (925, 480), (932, 640), (800, 660), (690, 693), (655, 698), (640, 674), (582, 674)]),
 dict(n='C podium', ph=3, st=90 * FT, use='mix', p=[(537, 988), (590, 968), (700, 940), (738, 1110), (790, 1094), (840, 1245), (752, 1284), (568, 1277), (558, 1260), (572, 1125)]),
 dict(n='C1 tower', ph=3, st=515 * FT, use='res', p=[(902, 945), (1098, 880), (1180, 1095), (915, 1185), (875, 1062), (930, 1040)]),
 dict(n='C2 tower', ph=3, st=535 * FT, use='res', p=[(545, 880), (645, 850), (738, 1112), (722, 1274), (572, 1274), (572, 1120)]),
 dict(n='hotel', ph=4, st=176 * FT, use='hotel', p=rect(116, 838, 243, 1050)), dict(n='hotel base', ph=4, st=3, use='hotel', p=[(116, 1050), (243, 1050), (243, 1002), (303, 1002), (303, 1272), (116, 1272)]),
]
for b in B: b['p'] = f(b['p'])
json.dump(B, open('pointe.json', 'w'))
