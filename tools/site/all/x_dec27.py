# Dec. 27, 2026: the two-flats story refreshes itself every Monday, so its sentences can change with the numbers.
from i18n_re import P
_A = [('Four in ten are empty.', 'Cuatro de cada diez están vacíos.', '四成空置', 'Cztery na dziesięć są puste.'), ('41% are empty.', 'El #4 está vacío.', '#4空置', '#4 jest pustych.')]
_B = [('One in three holds a single house.', 'Uno de cada tres tiene una sola casa.', '三分之一只有一栋住宅', 'Na co trzeciej stoi jeden dom.'), ('33% hold a single house.', 'El #N tiene una sola casa.', '#N只有一栋住宅', 'Na #N stoi jeden dom.')]
R = []
for i, a in enumerate(_A):
    for j, b in enumerate(_B):
        n = '#5' if i else '#4'; b = [x.replace('#N', n) for x in b]
        R.append(P(f'From 2013 to 2022, Chicago tore down 3,265 two-, three- and four-flats. We checked what stands on every lot now. {a[0]} {b[0]}',
                   f'De #1 a #2, Chicago demolió #3 edificios de dos, tres y cuatro viviendas. Revisamos qué hay ahora en cada lote. {a[1]} {b[1]}',
                   f'#1年至#2年，芝加哥拆除了#3栋两户、三户和四户楼。我们核查了每块地的现状：{a[2]}，{b[2]}。',
                   f'W latach #1–#2 Chicago wyburzyło #3 budynków z dwoma, trzema i czterema mieszkaniami. Sprawdziliśmy, co dziś stoi na każdej działce. {a[3]} {b[3]}'))
R += [P('Red is the stadium, gray is its 54 parking lots, at real size (OpenStreetMap).', 'En rojo, el estadio; en gris, sus #1 estacionamientos, a tamaño real (OpenStreetMap).', '红色为体育场，灰色为其#1个停车场，按实际大小显示（OpenStreetMap）。', 'Na czerwono stadion, na szaro jego parkingi (#1), w rzeczywistej wielkości (OpenStreetMap).'),
      P('188 of 206 are empty lots. 2 became one house, and 1 got as many homes back.', '#1 de #2 son lotes vacíos. #3 pasaron a ser una sola casa y #4 recuperaron igual número de viviendas.', '#2块地中有#1块空置。#3块变成单栋住宅，#4块恢复了同样多的住房。', 'Puste działki: #1 z #2. Jednym domem stało się #3, a tyle samo mieszkań odzyskało #4.')]
T = {
  'The answers shown first were worked out from today’s map files': ('Las respuestas que se ven primero se calcularon con los archivos de mapa de hoy', '最先显示的答案由当前地图文件计算得出', 'Odpowiedzi widoczne na początku policzono z dzisiejszych plików mapy'),
  'Measuring your spot…': ('Midiendo tu lugar…', '正在测量您选的地点…', 'Mierzymy Twoje miejsce…'),
  'Couldn’t load the map data. Try again.': ('No se pudieron cargar los datos del mapa. Inténtalo de nuevo.', '地图数据加载失败，请重试。', 'Nie udało się wczytać danych mapy. Spróbuj ponownie.'),
  'When a page breaks.': ('Cuando una página falla.', '页面出错时。', 'Gdy strona się zepsuje.'),
  'If something on a page fails, your browser sends us a short note so we can fix it: the page, what went wrong in our code, and the kind of browser (for example “Safari on iPhone”). It never includes anything you typed, an address you looked up or a plan. Notes are deleted after 60 days.': ('Si algo falla en una página, tu navegador nos envía una nota breve para que podamos arreglarlo: la página, qué falló en nuestro código y el tipo de navegador (por ejemplo, “Safari en iPhone”). Nunca incluye nada que hayas escrito, ni una dirección que buscaste, ni un plan. Las notas se borran a los 60 días.', '如果页面上有内容出错，您的浏览器会向我们发送一条简短说明，方便我们修复：哪个页面、我们的代码哪里出错，以及浏览器类型（例如“iPhone 上的 Safari”）。其中绝不包含您输入的内容、查询过的地址或方案。说明会在 60 天后删除。', 'Jeśli coś na stronie nie zadziała, przeglądarka wyśle nam krótką notatkę, żebyśmy mogli to naprawić: jaka to strona, co zawiodło w naszym kodzie i jaka to przeglądarka (na przykład „Safari na iPhonie”). Nigdy nie ma w niej niczego, co wpisujesz, szukanego adresu ani planu. Notatki usuwamy po 60 dniach.'),
}
