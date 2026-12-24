# Dec. 23, 2026: the drawn charts on Progress > Homes, and the map's words.
from i18n_re import P, Q
T = {
  'Each building is as tall as that year’s permits.': ('Cada edificio es tan alto como los permisos de ese año.', '每栋楼的高度代表当年获批的住房数。', 'Każdy budynek jest tak wysoki, jak liczba pozwoleń w danym roku.'),
  'Cancelled out by homes torn down': ('Anuladas por viviendas demolidas', '被拆除的住房抵消', 'Zniwelowane przez wyburzone mieszkania'),
  'Each street shows one year. A lot is 5% of its homes.': ('Cada calle es un año. Un lote es el 5% de sus viviendas.', '每条街代表一年，每块地代表当年住房的5%。', 'Każda ulica to jeden rok. Działka to 5% jego mieszkań.'),
  'A 2026 project of 5 or more homes': ('Un proyecto de 2026 con 5 viviendas o más', '2026年5套以上住房的项目', 'Projekt z 2026 r. z co najmniej 5 mieszkaniami'),
  'New homes in 2025 for every 1,000 residents, drawn one house each.': ('Viviendas nuevas en 2025 por cada 1,000 residentes, una casa por cada una.', '2025年每1,000名居民对应的新住房，一栋房子代表一套。', 'Nowe mieszkania w 2025 r. na 1000 mieszkańców, jeden domek to jedno mieszkanie.'),
  'Biggest projects this year': ('Los proyectos más grandes de este año', '今年最大的项目', 'Największe projekty w tym roku'),
  'Lake': ('Lago', '密歇根', 'Jezioro'), 'Michigan': ('Michigan', '湖', 'Michigan'),
}
R = [
  P('One window is 50 homes', 'Una ventana son #1 viviendas', '一扇窗代表#1套住房', 'Jedno okno to #1 mieszkań'), P('One window is 10 homes.', 'Una ventana son #1 viviendas.', '一扇窗代表#1套住房。', 'Jedno okno to #1 mieszkań.'),
  P('One house is 100 homes.', 'Una casa son #1 viviendas.', '一栋房子代表#1套住房。', 'Jeden domek to #1 mieszkań.'),
  P('From applying to approval, the middle case in 2026. Each page is a week.', 'De la solicitud a la aprobación, el caso intermedio en #1. Cada hoja es una semana.', '从申请到批准，#1年的中位情况。每页代表一周。', 'Od wniosku do zatwierdzenia, przypadek środkowy w #1 r. Każda kartka to tydzień.'),
]
