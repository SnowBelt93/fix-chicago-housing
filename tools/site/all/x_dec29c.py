"""Dec. 29, 2026: the two-flats table by neighborhood."""
from i18n_re import rows, P
T = rows("""
Every neighborhood in a table | Todos los barrios en una tabla | 所有社区一览表 | Wszystkie dzielnice w tabeli
Torn down | Demolidos | 已拆除 | Wyburzone
Empty | Vacío | 空地 | Puste
One house | Una casa | 一栋独立屋 | Jeden dom
Same or more homes | Igual o más viviendas | 住房数相同或更多 | Tyle samo mieszkań lub więcej
Other | Otro | 其他 | Inne
""")
R = [P('Small flats torn down from 2013 to 2022, and what stands on the lots now.', 'Edificios pequeños demolidos de #1 a #2 y qué hay hoy en esos lotes.', '#1年至#2年拆除的小型公寓楼，以及这些地块如今的情况。', 'Małe budynki wyburzone w latach #1–#2 i co stoi dziś na tych działkach.')]
