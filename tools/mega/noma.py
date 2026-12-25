"""NOMA, PDs 1552 (south) and 1553 (north). Ground floors from the two adopted site plans (Council Journal, Oct. 26, 2022); tower heights and spots from the massing pictures shown to the
Plan Commission Oct. 20, 2022 (ODA, via Chicago YIMBY and Urbanize): 620 ft, 270 ft (A), 326 ft (B), 487 ft (C). The plans give no tower floor plans, so widths are set by homes: 1,110, 337, 317, 505."""
from fit import fit, rect, FT
import json
S = fit([((830, 650), (-87.645841, 41.891211)), ((830, 1287), (-87.645826, 41.890106)), ((217, 1287), (-87.645826 - 613 * .192 / 82870, 41.890106 - .000015)), ((217, 650), (-87.645841 - 613 * .192 / 82870, 41.891211 - .000015))])
N = fit([((407, 1145), (-87.645841, 41.891211)), ((1019, 1138), (-87.644384, 41.891225)), ((1016, 533), (-87.644422, 41.892277)), ((407, 537), (-87.645856, 41.892276))])
B = [
 dict(n='North B base', ph=1, st=8, use='mix', p=N([(725, 583), (955, 583), (955, 918), (932, 920), (932, 978), (867, 978), (867, 1080), (760, 1080), (760, 925), (725, 918)])), dict(n='North B', ph=1, st=620 * FT, use='res', p=N(rect(798, 588, 952, 770))),
 dict(n='North B shoulder', ph=1, st=26, use='res', p=N(rect(798, 770, 952, 840))),
 dict(n='South A base', ph=2, st=5, use='mix', p=S([(246, 1108), (388, 968), (525, 1118), (525, 1232), (246, 1232)])), dict(n='South A', ph=2, st=270 * FT, use='res', p=S(rect(280, 1132, 522, 1230))),
 dict(n='South B base', ph=3, st=6, use='mix', p=S([(638, 715), (770, 715), (770, 948), (748, 948), (704, 992), (545, 994), (452, 930), (480, 895), (640, 895)])), dict(n='South B', ph=3, st=326 * FT, use='res', p=S(rect(641, 742, 768, 892))),
 dict(n='South B pavilion', ph=3, st=4, use='mix', p=S([(672, 1062), (700, 1030), (770, 1028), (770, 1188), (672, 1108)])),
 dict(n='South C base', ph=4, st=6, use='mix', p=S([(897, 970), (993, 880), (1068, 962), (1148, 962), (1148, 1092), (897, 1092)])), dict(n='South C', ph=4, st=487 * FT, use='res', p=S(rect(900, 968, 1070, 1090))),
]
json.dump(B, open('noma.json', 'w'))
