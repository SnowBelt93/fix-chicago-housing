# Dec. 23, 2026: Learn as an L ride, ward postcards, the big projects at one scale.
from i18n_re import P, Q
T = {
  'Learn, stop by stop': ('Aprende, parada por parada', '一站一站地学', 'Ucz się, stacja po stacji'), 'Housing Line': ('Línea de Vivienda', '住房线', 'Linia Mieszkaniowa'), 'Transit Line': ('Línea de Transporte', '交通线', 'Linia Transportowa'),
  'Thirteen questions about how Chicago works. Guess at one and its stop lights up.': ('Trece preguntas sobre cómo funciona Chicago. Adivina una y su parada se enciende.', '十三个关于芝加哥如何运作的问题。猜一题，该站就会亮起。', 'Trzynaście pytań o to, jak działa Chicago. Odpowiedz na jedno, a jego stacja się zapali.'),
  'All 13 stops done. End of the line.': ('Las 13 paradas listas. Fin de la línea.', '13站全部完成。终点站到了。', 'Wszystkie 13 stacji zaliczone. Koniec trasy.'), 'Get off here and do something': ('Baja aquí y haz algo', '在这里下车，做点什么', 'Wysiądź tu i zrób coś'),
  'Greetings from': ('Saludos desde', '来自', 'Pozdrowienia z'), 'Whole city': ('Toda la ciudad', '整个城市', 'Całe miasto'), 'Dear neighbor,': ('Querido vecino:', '亲爱的邻居：', 'Drogi sąsiedzie,'), 'Dear Chicago,': ('Querida Chicago:', '亲爱的芝加哥：', 'Drogie Chicago,'),
  'affordable homes on the city\'s list': ('viviendas asequibles en la lista de la ciudad', '套可负担住房（市政府名单）', 'dostępnych cenowo mieszkań na liście miasta'), 'zoning changes this term allowed more homes': ('cambios de zona de este período permitieron más viviendas', '项本届分区变更允许更多住房', 'zmian stref w tej kadencji pozwoliło na więcej mieszkań'), 'for street projects this year': ('para obras en las calles este año', '用于今年的街道项目', 'na projekty uliczne w tym roku'),
  'Which ward is home?': ('¿Cuál es tu distrito?', '您住在哪个选区？', 'Który okręg to Twój dom?'), 'Pick it from the list above': ('Elígelo en la lista de arriba', '在上方列表中选择', 'Wybierz go z listy powyżej'), 'or tap it on the map': ('o tócalo en el mapa', '或在地图上点选', 'albo dotknij go na mapie'), 'Ward website': ('Sitio web del distrito', '选区网站', 'Strona okręgu'),
  'Tap a ward to get its postcard.': ('Toca un distrito para ver su postal.', '点选一个选区，查看它的明信片。', 'Dotknij okręgu, aby zobaczyć jego pocztówkę.'), 'Share this postcard': ('Compartir esta postal', '分享这张明信片', 'Udostępnij tę pocztówkę'), 'All 50 postcards': ('Las 50 postales', '全部50张明信片', 'Wszystkie 50 pocztówek'), 'New homes': ('Viviendas nuevas', '新住房', 'Nowe mieszkania'), 'Affordable homes': ('Viviendas asequibles', '可负担住房', 'Dostępne cenowo'), 'Zoning changes': ('Cambios de zona', '分区变更', 'Zmiany stref'),
  'Compare them in a table': ('Compararlos en una tabla', '用表格比较', 'Porównaj w tabeli'), 'Share picture': ('Compartir imagen', '分享图片', 'Udostępnij obraz'), 'Save picture': ('Guardar imagen', '保存图片', 'Zapisz obraz'), 'Copy link': ('Copiar enlace', '复制链接', 'Kopiuj link'),
  'Each dot is a building permitted since 2023. Bigger dots have more homes.': ('Cada punto es un edificio permitido desde 2023. Los más grandes tienen más viviendas.', '每个点代表2023年以来获批的一栋楼，点越大住房越多。', 'Każda kropka to budynek z pozwoleniem od 2023 r. Większe mają więcej mieszkań.'),
  'Since this Council took office in May 2023.': ('Desde que este Concejo asumió en mayo de 2023.', '自本届市议会2023年5月就任以来。', 'Odkąd ta Rada objęła urząd w maju 2023 r.'),
  'Learn how Chicago works': ('Aprende cómo funciona Chicago', '了解芝加哥如何运作', 'Dowiedz się, jak działa Chicago'), 'Get involved': ('Participa', '参与进来', 'Włącz się'),
  'Tap a ward to open it.': ('Toca un distrito para abrirlo.', '点选一个选区即可打开。', 'Dotknij okręgu, aby go otworzyć.'),
  'for scale': ('para comparar', '比例参照', 'dla skali'), '¼ mile · every model at the same scale': ('¼ de milla · todas las maquetas a la misma escala', '¼英里 · 所有模型同一比例', '¼ mili · wszystkie modele w tej samej skali'),
}
R = [
  P('Follow Ward 27', 'Seguir el Distrito #1', '关注第#1选区', 'Obserwuj Okręg #1'), P('Following Ward 27', 'Siguiendo el Distrito #1', '已关注第#1选区', 'Obserwujesz Okręg #1'),
  P('2 of 13 stops done.', '#1 de #2 paradas listas.', '已完成#1站，共#2站。', '#1 z #2 stacji zaliczone.'), P('#1 of 50', 'n.º #1 de #2', '#2个中第#1', 'nr #1 z #2'), P('of 60', 'de #1', '共#1项', 'z #1'), P('39 projects', '#1 proyectos', '#1个项目', '#1 projektów'),
  P('homes permitted since 2023', 'viviendas permitidas desde #1', '套自#1年起获批住房', 'mieszkań z pozwoleniem od #1'),
]
