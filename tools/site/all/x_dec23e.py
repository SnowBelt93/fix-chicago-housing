# Dec. 23, 2026: the data checks on About, the project map on Transit, the dots on the affordable map.
from i18n_re import P, Q
T = {
  'Checked every morning': ('Revisado cada mañana', '每天早上核对', 'Sprawdzane każdego ranka'),
  "Before new data is published, an automated check recalculates it, compares it with other sources and looks for values that cannot be correct. If a file fails, the site keeps the previous day’s version.": ('Antes de mostrar datos nuevos, un programa los suma de otra manera, los compara con otras fuentes y busca algo imposible. Si un archivo falla, el sitio conserva el de ayer.', '在显示新数据之前，程序会用另一种方法重新计算，与其他来源对比，并查找不可能的数值。如果某个文件未通过，网站会保留昨天的数据。', 'Zanim nowe dane się pojawią, program sumuje je drugi raz inaczej, porównuje z innymi źródłami i szuka rzeczy niemożliwych. Jeśli plik nie przejdzie, strona zostawia wczorajszy.'),
  'Every check': ('Todas las revisiones', '所有核对项目', 'Wszystkie kontrole'), 'Passed': ('Pasó', '通过', 'OK'), 'Look': ('Revisar', '待查', 'Sprawdź'),
  'Homes torn down': ('Viviendas demolidas', '被拆除的住房', 'Wyburzone mieszkania'), 'Springfield bills': ('Proyectos de ley en Springfield', '斯普林菲尔德法案', 'Ustawy w Springfield'), 'What the pages show': ('Lo que muestran las páginas', '页面显示的内容', 'Co pokazują strony'), 'Affordable homes': ('Viviendas asequibles', '可负担住房', 'Dostępne mieszkania'), 'City budget': ('Presupuesto municipal', '市预算', 'Budżet miasta'),
  'Numbers on the map match the list. Rail cars and the fare system aren’t in one place, so they have no marker.': ('Los números del mapa coinciden con la lista. Los trenes y el sistema de tarifas no están en un solo lugar, así que no tienen marcador.', '地图上的数字与列表对应。列车和票务系统不在某一个地点，所以没有标记。', 'Numery na mapie odpowiadają liście. Wagony i system opłat nie są w jednym miejscu, więc nie mają znacznika.'),
  'One building on the list; bigger dots have more homes': ('Un edificio de la lista; los puntos grandes tienen más viviendas', '名单上的一栋楼；点越大住房越多', 'Jeden budynek z listy; większe kropki to więcej mieszkań'),
  'Each building is counted in the ward it stands in today.': ('Cada edificio se cuenta en el distrito donde está hoy.', '每栋楼都计入它目前所在的选区。', 'Każdy budynek liczymy w okręgu, w którym dziś stoi.'),
}
R = [P('65 of 66 checks passed on Dec. 23, 2026', '#1 de #2 revisiones pasaron el @3', '@3：#2项核对中#1项通过', '#1 z #2 kontroli OK, @3')]
