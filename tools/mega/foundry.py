"""Foundry Park, PD 1439 as amended Feb. 18, 2026. Outlines from its site plan; who stands where from the city sheet (D.1-D.4, E.1-E.6) with stories and feet from Urbanize (Jan. 2026)
and the developers' site (Chicago YIMBY, Dec. 5, 2026: the tower is now 41 stories). Subareas C and F give stories only, so their towers cover part of the outline, near the floor area the zoning allows."""
from fit import fit, rect, FT
f = fit([((764, 31), (-87.663146, 41.919866)), ((762.5, 556), (-87.66308, 41.917067)), ((1185, 556), (-87.660026, 41.917114)), ((506, 40), (-87.66503, 41.919843))])
# page pixels on the 1512-px-wide copy of the PD site plan (Chicago YIMBY, Jan 2026, image Foundry-Park-20.jpg)
B = [
 # D, phase one, the triangle: hotel 11 stories 156 ft; 2030 Kingsbury 13, 170 ft; lofts 8, 116 ft; One Foundry Park 41, 520 ft
 dict(n="D.4 base", ph=1, st=4, use="mix", p=[(940,530),(940,500),(1015,420),(1122,530)]), dict(n="D.4 One Foundry Park", ph=1, st=520*FT, use="res", p=rect(962,455,1012,505)),
 dict(n="D.2 2030 Kingsbury", ph=1, st=170*FT, use="res", p=[(877,335),(902,317),(1000,402),(967,427)]),
 dict(n="D.3 lofts", ph=1, st=116*FT, use="res", p=[(787,372),(830,372),(830,490),(917,490),(917,530),(787,530)]),
 dict(n="D.1 hotel base", ph=1, st=4, use="hotel", p=[(787,188),(797,188),(885,282),(845,315),(812,347),(787,347)]), dict(n="D.1 hotel", ph=1, st=156*FT, use="hotel", p=[(789,200),(798,192),(850,247),(850,282),(789,282)]),
 # C, west of Southport: 12, 20 and 25 stories, taller to the south (300 ft limit)
 dict(n="C.1", ph=3, st=12, use="res", p=rect(677,47,737,182)),
 dict(n="C.2 base", ph=2, st=4, use="mix", p=rect(677,212,737,325)), dict(n="C.2", ph=2, st=20, use="res", p=rect(679,214,735,276)),
 dict(n="C.3 base", ph=2, st=4, use="mix", p=rect(675,390,737,530)), dict(n="C.3", ph=2, st=25, use="res", p=rect(677,462,735,528)),
 # A and B: 28 townhomes around a court, 19 houses on the river
 dict(n="A townhomes north", ph=3, st=4, use="res", p=rect(564,52,662,75)), dict(n="A townhomes east", ph=3, st=4, use="res", p=rect(637,87,662,150)),
 dict(n="A townhomes south", ph=3, st=4, use="res", p=rect(605,162,662,182)), dict(n="A townhomes west", ph=3, st=4, use="res", p=[(555,80),(577,77),(608,162),(595,170)]),
 dict(n="B river houses", ph=3, st=4, use="res", p=[(463,95),(495,78),(612,330),(585,352)]),
 # E, south of Cortland: 30, 7, 24 (10 Foundry Park), 21 (20 Foundry Park), a 5-story office and 9 stories
 dict(n="E.1", ph=2, st=30, use="res", p=rect(690,587,732,702)), dict(n="E.2", ph=2, st=7, use="res", p=rect(787,582,897,622)),
 dict(n="E.3 base", ph=3, st=3, use="mix", p=[(787,657),(885,657),(910,650),(912,680),(830,722),(800,732),(787,700)]), dict(n="E.3 10 Foundry Park", ph=3, st=24, use="res", p=[(815,692),(895,649),(910,657),(910,677),(830,722)]),
 dict(n="E.4 20 Foundry Park", ph=3, st=21, use="res", p=[(952,617),(1045,584),(1075,589),(1075,617),(962,649)]),
 dict(n="E.5 offices", ph=3, st=5, use="office", p=[(1092,582),(1177,582),(1180,592),(1117,649),(1092,622)]), dict(n="E.6", ph=3, st=9, use="res", p=[(1130,677),(1205,612),(1235,644),(1160,729)]),
 # F, across the river: 35 stories with 500 homes, 12 stories of offices
 dict(n="F.1 base", ph=2, st=5, use="mix", p=[(387,687),(397,647),(480,640),(507,712),(445,729),(440,747),(402,742)]), dict(n="F.1", ph=2, st=35, use="res", p=[(404,662),(462,652),(476,704),(416,718)]),
 dict(n="F.2 base", ph=3, st=5, use="office", p=[(405,827),(542,762),(585,857),(447,922)]), dict(n="F.2 offices", ph=3, st=12, use="office", p=[(411,829),(541,767),(564,818),(434,880)]),
]
for b in B: b["p"] = f(b["p"])
import json; json.dump(B, open("foundry.json", "w"))
