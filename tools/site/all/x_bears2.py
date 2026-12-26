"""Bears stadium, the Dec. 25, 2026 rebuild: five answers, game day, the new sites, and two transit tools (Fix my commute, Who gets a faster trip)."""
from i18n_re import P, Q, rows
T = rows('''
Map of the stadium sites | Mapa de los sitios para el estadio | 球场地点地图 | Mapa miejsc na stadion
Map marker | Marcador | 地图标记 | Znacznik na mapie
Map | Mapa | 地图 | Mapa
South lot | Lote sur | 南侧停车场 | Parking płd.
North end | Lado norte | 北端 | Strona północna
North end of Soldier Field | Lado norte de Soldier Field | Soldier Field 北端 | Północna strona Soldier Field
Hammond, Wolf Lake | Hammond, Wolf Lake | Hammond, Wolf Lake | Hammond, Wolf Lake
Satellite view | Vista satelital | 卫星视图 | Widok satelitarny
What matters to you | Qué te importa | 你看重什么 | Co jest dla Ciebie ważne
What matters most? Pick up to three. | ¿Qué importa más? Elige hasta tres. | 什么最重要？最多选三项。 | Co jest najważniejsze? Wybierz do trzech.
What matters most | Lo que más importa | 最看重的 | Co najważniejsze
What matters to you: | Lo que te importa: | 你看重的： | Co jest dla Ciebie ważne:
Traffic | Tráfico | 交通 | Ruch
All sites | Todos los sitios | 所有地点 | Wszystkie miejsca
The sites | Los sitios | 各地点 | Miejsca
Earlier sites | Sitios anteriores | 前面的地点 | Poprzednie miejsca
More sites | Más sitios | 更多地点 | Więcej miejsc
Stadium site | Sitio del estadio | 球场地点 | Miejsce na stadion
Votes, and what a stadium does for a city | Los votos, y qué hace un estadio por una ciudad | 投票，以及球场给城市带来什么 | Głosy i co stadion daje miastu
One vote per person a day. | Un voto por persona al día. | 每人每天一票。 | Jeden głos na osobę dziennie.
Show where people dropped their own pins | Mostrar dónde puso la gente sus marcadores | 显示大家放的标记 | Pokaż, gdzie ludzie postawili pinezki
Hide people's pins | Ocultar los marcadores | 隐藏大家的标记 | Ukryj pinezki
All the sites, side by side | Todos los sitios, lado a lado | 所有地点对比 | Wszystkie miejsca obok siebie
What does a stadium do for a city? | ¿Qué hace un estadio por una ciudad? | 球场给城市带来什么？ | Co stadion daje miastu?
How we measure, and sources | Cómo medimos, y fuentes | 衡量方法与来源 | Jak mierzymy i źródła
The one-word answers | Las respuestas de una palabra | 一词答案 | Jednowyrazowe odpowiedzi
are ours (assumptions). Trains: how many lines stop within a walk. Traffic: in the game-day run, the share of drivers whose route uses a jammed road (one with at least a quarter more cars than it can carry): under 20% is light, 75% or more is jammed. Parking today: spaces for 90% of the cars is enough, under 30% is almost none. Hotels within 5 miles: 60 or more is plenty, under 10 is few. Homes within half a mile: under 1,500 is few, 8,000 or more is many. | son nuestras (supuestos). Trenes: cuántas líneas paran a pie. Tráfico: en la simulación, la parte de conductores cuya ruta usa una vía saturada (con al menos un cuarto más de autos de los que puede llevar): menos del 20 % es ligero, 75 % o más es saturado. Estacionamiento hoy: espacios para el 90 % de los autos es suficiente, menos del 30 % es casi nada. Hoteles a 5 millas: 60 o más es mucho, menos de 10 es poco. Viviendas a media milla: menos de 1,500 es poco, 8,000 o más es mucho. | 由我们设定（假设）。火车：步行范围内停靠的线路数。交通：比赛日模拟中，路线经过拥堵道路（车流超过容量至少四分之一）的司机比例，低于20%为畅通，75%及以上为拥堵。目前停车：车位可容纳90%的车为充足，低于30%为几乎没有。5英里内酒店：60家以上为充足，少于10家为少。半英里内住房：少于1500套为少，8000套以上为多。 | są nasze (założenia). Pociągi: ile linii zatrzymuje się w zasięgu spaceru. Ruch: w symulacji udział kierowców, których trasa prowadzi zakorkowaną drogą (co najmniej o ćwierć więcej aut, niż mieści): poniżej 20% to lekki, 75% i więcej to korki. Parkingi dziś: miejsca dla 90% aut to dość, poniżej 30% to prawie nic. Hotele w promieniu 5 mil: 60 lub więcej to dużo, poniżej 10 to mało. Mieszkania w promieniu pół mili: poniżej 1500 to mało, 8000 lub więcej to dużo.
each answer you pick is scaled from the worst site to the best and averaged. Trains beyond a full stadium don’t earn more. Money isn’t scored: the public costs aren’t comparable yet. | cada respuesta que eliges se escala del peor sitio al mejor y se promedia. Trenes de más para un estadio lleno no suman. El dinero no se puntúa: los costos públicos aún no son comparables. | 你选的每项按最差到最好地点换算后取平均。火车运力超过满座不再加分。资金不计分：公共成本尚无法比较。 | każdą wybraną odpowiedź skalujemy od najgorszego do najlepszego miejsca i uśredniamy. Pociągi ponad pełny stadion nie dają więcej. Pieniędzy nie oceniamy: kosztów publicznych nie da się jeszcze porównać.
cars start from where people live, 5 to 18 km away (2020 Census blocks), and take the fastest route on expressways and main streets mapped in OpenStreetMap (the same streets the transit tool uses), at about 85 km/h on expressways and 35 km/h on main streets. Each road carries about 4,000 cars an hour each way on expressways and 1,100 on main streets (assumptions); as a road fills past that, trips on it slow down along the standard BPR curve (travel time × 1 + 0.15 × load⁴). Ramps aren't in the map data, so expressways join main streets at each exit OpenStreetMap marks, and short gaps in the mapped expressways (bridges, toll plazas) are closed (1,500 cars an hour, assumption). Side streets aren't in the map, so real traffic spreads out more. Fans aim to arrive 10 minutes to 2½ hours before kickoff and leave home early enough to make it, so everyone gets in; the question is how long the drive takes. Trains run on the real tracks at the game-day frequency above, and each one lets its fans off at the station to walk to the gates. The run starts when the first fans leave home and ends at kickoff, in about 15 seconds. Each dot in the stands is about 25 fans. | los autos salen de donde vive la gente, a entre 5 y 18 km (manzanas del Censo 2020), y toman la ruta más rápida por autopistas y calles principales de OpenStreetMap (las mismas de la herramienta de transporte), a unos 85 km/h en autopistas y 35 km/h en calles principales. Cada vía lleva por hora y sentido unos 4,000 autos en autopistas y 1,100 en calles principales (supuestos); cuando se llena más, los viajes se hacen más lentos según la curva BPR estándar (tiempo × 1 + 0.15 × carga⁴). Las rampas no están en los datos, así que las autopistas se unen a las calles en cada salida que marca OpenStreetMap, y se cierran los huecos cortos (puentes, peajes; 1,500 autos por hora, supuesto). Las calles laterales no están en el mapa, así que el tráfico real se reparte más. Los aficionados buscan llegar entre 10 minutos y 2½ horas antes del inicio y salen con tiempo, así que todos entran; la cuestión es cuánto tarda el viaje. Los trenes circulan por las vías reales con la frecuencia de día de partido y dejan a los aficionados en la estación para caminar a las puertas. La simulación empieza cuando salen los primeros y termina al inicio del partido, en unos 15 segundos. Cada punto en las gradas son unos 25 aficionados. | 汽车从居民住处出发，距离5至18公里（2020年普查街区），沿 OpenStreetMap 标出的高速和主干道（与交通工具相同）走最快路线，高速约85公里/小时，主干道约35公里/小时。每条路每小时单向约可通行4000辆（高速）和1100辆（主干道）（假设）；超过后按标准 BPR 曲线变慢（行驶时间 × 1 + 0.15 × 负荷⁴）。数据没有匝道，因此高速在 OpenStreetMap 标出的每个出口与主干道相连，高速上的短缺口（桥梁、收费站）已接上（每小时1500辆，假设）。地图不含小街，实际车流更分散。球迷计划在开球前10分钟至2个半小时到达并提前出门，因此人人都能入场；问题是路上要多久。火车按比赛日班次在真实轨道上运行，把球迷送到车站后步行入场。模拟从第一批球迷出门开始，到开球结束，约15秒。看台上每个点约代表25名球迷。 | auta ruszają stamtąd, gdzie mieszkają ludzie, 5–18 km dalej (obwody spisu 2020), i jadą najszybszą trasą autostradami i głównymi ulicami z OpenStreetMap (tymi samymi co w narzędziu transportowym), około 85 km/h i 35 km/h. Każda droga mieści na godzinę w jedną stronę około 4000 aut na autostradzie i 1100 na głównej ulicy (założenia); powyżej tego jazda zwalnia według krzywej BPR (czas × 1 + 0,15 × obciążenie⁴). W danych nie ma zjazdów, więc autostrady łączą się z ulicami przy każdym zjeździe zaznaczonym w OpenStreetMap, a krótkie luki (mosty, bramki) są zamknięte (1500 aut na godzinę, założenie). Bocznych ulic nie ma na mapie, więc prawdziwy ruch bardziej się rozkłada. Kibice chcą dotrzeć od 10 minut do 2,5 godziny przed meczem i wyjeżdżają odpowiednio wcześnie, więc wejdą wszyscy; pytanie, jak długo potrwa droga. Pociągi jeżdżą po prawdziwych torach z częstotliwością z dnia meczu i wysadzają kibiców na stacji. Symulacja zaczyna się, gdy wyruszają pierwsi, i kończy z początkiem meczu, po około 15 sekundach. Każda kropka na trybunach to około 25 kibiców.
One of the Bears’ two options | Una de las dos opciones de los Bears | 熊队两个选项之一 | Jedna z dwóch opcji Bears
A developer’s pitch | Propuesta de un desarrollador | 开发商提案 | Propozycja dewelopera
The Bears’ 2024 plan, shelved | El plan de los Bears de 2024, archivado | 熊队2024年方案，已搁置 | Plan Bears z 2024 r., odłożony
City concepts from 2022 | Conceptos de la ciudad de 2022 | 市政府2022年概念 | Koncepcje miasta z 2022 r.
An architect’s concept | Concepto de un arquitecto | 建筑师概念 | Koncepcja architekta
Anywhere in the region | En cualquier lugar de la región | 区域内任意地点 | Gdziekolwiek w regionie
Drop a stadium on the map and see how it does. | Pon un estadio en el mapa y mira cómo le va. | 在地图上放一座球场，看看效果。 | Postaw stadion na mapie i zobacz, jak wypadnie.
Drag the dome to move it | Arrastra el domo para moverlo | 拖动穹顶来移动 | Przeciągnij kopułę, by ją przesunąć
Your spot | Tu lugar | 你的位置 | Twoje miejsce
Drop a pin on the map first | Primero pon un marcador en el mapa | 请先在地图上放标记 | Najpierw postaw pinezkę na mapie
Jammed | Saturado | 拥堵 | Korki
Busy | Cargado | 繁忙 | Duży
Almost none | Casi nada | 几乎没有 | Prawie nic
Not enough | No alcanza | 不够 | Za mało
Enough | Suficiente | 充足 | Dość
Few | Pocos | 少 | Mało
Plenty | Muchos | 充足 | Dużo
Many | Muchos | 多 | Dużo
One line | Una línea | 一条线路 | Jedna linia
Two lines | Dos líneas | 两条线路 | Dwie linie
Three lines | Tres líneas | 三条线路 | Trzy linie
Four lines | Cuatro líneas | 四条线路 | Cztery linie
Five lines | Cinco líneas | 五条线路 | Pięć linii
Six lines | Seis líneas | 六条线路 | Sześć linii
Seven lines | Siete líneas | 七条线路 | Siedem linii
Best match | Mejor opción | 最匹配 | Najlepsze
Second | Segundo | 第二 | Drugie
Third | Tercero | 第三 | Trzecie
The site before this one | El sitio anterior | 上一个地点 | Poprzednie miejsce
The next site | El sitio siguiente | 下一个地点 | Następne miejsce
Close, back to all sites | Cerrar y volver a todos los sitios | 关闭，返回所有地点 | Zamknij, wróć do wszystkich miejsc
No L or commuter train stops within a 15-minute walk. | Ningún tren L ni de cercanías para a 15 minutos a pie. | 步行15分钟内没有 L 或通勤火车站。 | W zasięgu 15 minut pieszo nie ma stacji L ani kolei podmiejskiej.
More fans than the stadium holds | Más aficionados de los que caben | 超过球场容量的球迷 | Więcej kibiców, niż mieści stadion
Roads fill up, but | Las vías se llenan, pero | 道路会变满，但 | Drogi się zapełniają, ale
none gets far past full | ninguna se satura mucho | 没有一条严重超载 | żadna nie jest mocno przeciążona
There are | Hay | 有 | Jest
The plan | El plan | 方案 | Plan
Who pays | Quién paga | 谁出钱 | Kto płaci
Follow the decision | Sigue la decisión | 跟踪决定 | Śledź decyzję
Public money asked: | Dinero público solicitado: | 要求的公共资金： | Publiczne pieniądze:
Game-day taxes go to: | Los impuestos del día de partido van a: | 比赛日税收归： | Podatki z dni meczowych trafiają do:
Try another city’s stadium here | Prueba aquí el estadio de otra ciudad | 放上其他城市的球场看看 | Wypróbuj tu stadion innego miasta
Another stadium, at real size | Otro estadio, a tamaño real | 其他球场，真实大小 | Inny stadion w prawdziwej wielkości
Pick a stadium | Elige un estadio | 选择球场 | Wybierz stadion
Vote for this one | Votar por este | 投它一票 | Zagłosuj na to
You voted for it | Votaste por este | 你投了它 | Głos oddany
You voted for this one | Votaste por este | 你投了它 | Twój głos
Voted | Votado | 已投 | Oddano
Vote | Votar | 投票 | Głosuj
It’s on the lakefront, where projects tend to draw lawsuits. | Está a orillas del lago, donde los proyectos suelen acabar en demandas. | 位于湖滨，这里的项目常引来诉讼。 | Leży nad jeziorem, gdzie projekty często kończą się pozwami.
The Bears are still studying two Wolf Lake sites. Indiana's new stadium authority met for the first time Dec. 16. No decision date. | Los Bears siguen estudiando dos sitios en Wolf Lake. La nueva autoridad del estadio de Indiana se reunió por primera vez el 16 de diciembre. Sin fecha de decisión. | 熊队仍在研究 Wolf Lake 两处地点。印第安纳州新体育场管理局12月16日首次开会。决定日期未定。 | Bears wciąż badają dwa miejsca przy Wolf Lake. Nowy zarząd stadionu w Indianie zebrał się pierwszy raz 16 grudnia. Brak daty decyzji.
Illinois' new stadium law (signed Dec. 15, 2026) lets Chicago set up an authority that owns a stadium, so it would pay no property taxes. The Bears have said Arlington Park and Hammond are their two options. | La nueva ley de estadios de Illinois (firmada el 15 de diciembre de 2026) permite a Chicago crear una autoridad dueña del estadio, que no pagaría impuesto predial. Los Bears han dicho que sus dos opciones son Arlington Park y Hammond. | 伊利诺伊州新球场法（2026年12月15日签署）允许芝加哥设立拥有球场的管理局，因此不缴房产税。熊队表示两个选项是 Arlington Park 和 Hammond。 | Nowe prawo Illinois (podpisane 15 grudnia 2026 r.) pozwala Chicago powołać zarząd, który byłby właścicielem stadionu i nie płaciłby podatku od nieruchomości. Bears mówią, że ich dwie opcje to Arlington Park i Hammond.
It's public lakefront land, so it drew a lawsuit threat from Friends of the Parks (see below). | Es terreno público a orillas del lago, y Friends of the Parks amenazó con demandar (ver abajo). | 这是公共湖滨土地，Friends of the Parks 曾威胁起诉（见下文）。 | To publiczny teren nad jeziorem, więc Friends of the Parks grozili pozwem (zob. niżej).
In October 2026 the architects Skidmore, Owings & Merrill drew a domed stadium at the White Sox's ballpark, with homes and public space around it. The drawings carried the developer Sterling Bay's name; its chief executive said it isn't leading the deal. | En octubre de 2026 los arquitectos Skidmore, Owings & Merrill dibujaron un estadio con domo en el parque de los White Sox, con viviendas y espacio público alrededor. Los planos llevaban el nombre del desarrollador Sterling Bay; su director dijo que no encabeza el trato. | 2026年10月，Skidmore, Owings & Merrill 建筑事务所绘制了在白袜队球场建穹顶球场的方案，周围配住房和公共空间。图纸上有开发商 Sterling Bay 的名字，其首席执行官称并非由他们主导。 | W październiku 2026 r. architekci Skidmore, Owings & Merrill narysowali stadion z kopułą na terenie boiska White Sox, z mieszkaniami i przestrzenią publiczną. Na rysunkach była nazwa dewelopera Sterling Bay; jego szef powiedział, że nie prowadzi tej sprawy.
It only works if the White Sox move to the South Loop. That ballpark needs Amtrak to move a rail yard first. | Solo funciona si los White Sox se mudan al South Loop. Para eso Amtrak tendría que mover antes un patio ferroviario. | 前提是白袜队搬到 South Loop，而新球场需要 Amtrak 先迁走调车场。 | Zadziała tylko, jeśli White Sox przeniosą się do South Loop. Do tego Amtrak musi najpierw przenieść stację postojową.
No price or public share has been published. | No se ha publicado ni el precio ni la parte pública. | 尚未公布造价或公共出资比例。 | Nie podano ceny ani udziału publicznego.
The state owns Rate Field, so the state would have to agree. | El estado es dueño de Rate Field, así que tendría que aceptar. | Rate Field 归州政府所有，须经州政府同意。 | Rate Field należy do stanu, więc stan musiałby się zgodzić.
Landmark Development drew a 70,000-seat dome just north of Soldier Field, inside the old stadium's original footprint. Soldier Field would shrink to about 16,000 seats. | Landmark Development dibujó un domo de 70,000 asientos justo al norte de Soldier Field, dentro del trazado original del viejo estadio. Soldier Field se reduciría a unos 16,000 asientos. | Landmark Development 设计了7万座穹顶球场，位于 Soldier Field 北侧、旧球场原址范围内。Soldier Field 将缩至约1.6万座。 | Landmark Development narysował kopułę na 70 000 miejsc tuż na północ od Soldier Field, w pierwotnym obrysie starego stadionu. Soldier Field zmniejszyłby się do około 16 000 miejsc.
It goes with One Central, a 34-acre district and transit hub over the rail yards west of DuSable Lake Shore Drive. The developer says One Central doesn't depend on a team. | Va con One Central, un distrito de 34 acres con centro de transporte sobre las vías al oeste de DuSable Lake Shore Drive. El desarrollador dice que One Central no depende de un equipo. | 与 One Central 配套，即 DuSable Lake Shore Drive 以西铁路场上方34英亩的街区和交通枢纽。开发商称 One Central 不依赖球队。 | Łączy się z One Central, 34-akrową dzielnicą i węzłem transportowym nad torami na zachód od DuSable Lake Shore Drive. Deweloper mówi, że One Central nie zależy od drużyny.
Sales taxes from the site would repay about $1.95B of rail work | Los impuestos a las ventas del sitio pagarían unos $1,950 millones en obras ferroviarias | 用该地点的销售税偿还约19.5亿美元铁路工程 | Podatek od sprzedaży z tego terenu spłaciłby około 1,95 mld dol. prac kolejowych
The developer wants a new state incentive for building over rail yards. Sales taxes from the district would pay back the infrastructure. | El desarrollador quiere un nuevo incentivo estatal para construir sobre vías. Los impuestos a las ventas del distrito pagarían la infraestructura. | 开发商希望州政府为铁路场上盖开发提供新激励，并用该区销售税偿还基础设施费用。 | Deweloper chce nowej zachęty stanowej do budowy nad torami. Infrastrukturę spłaciłby podatek od sprzedaży z dzielnicy.
It's lakefront land, and Friends of the Parks has fought earlier stadium plans there. | Es terreno junto al lago, y Friends of the Parks ha combatido planes de estadio anteriores ahí. | 这是湖滨土地，Friends of the Parks 曾反对此前在此建球场。 | To teren nad jeziorem, a Friends of the Parks walczyli tu z wcześniejszymi planami stadionu.
The same run as game day: cars leave from where people live and take the fastest route on the mapped expressways and main streets, and roads slow down as they fill. A road counts as jammed when it has at least a quarter more cars than it can carry. Everyday traffic isn't in it, and side streets aren't in the map, so real traffic spreads out more. | La misma simulación del día de partido: los autos salen de donde vive la gente y toman la ruta más rápida por autopistas y calles principales, y las vías se hacen lentas al llenarse. Una vía cuenta como saturada cuando tiene al menos un cuarto más de autos de los que puede llevar. No incluye el tráfico diario ni las calles laterales, así que el real se reparte más. | 与比赛日模拟相同：汽车从居民住处出发，沿高速和主干道走最快路线，道路越满越慢。车流超过容量至少四分之一即算拥堵。不含日常交通，地图也没有小街，因此实际车流更分散。 | Ta sama symulacja co dzień meczu: auta ruszają stamtąd, gdzie mieszkają ludzie, najszybszą trasą autostradami i głównymi ulicami, a drogi zwalniają, gdy się zapełniają. Droga jest zakorkowana, gdy ma co najmniej o ćwierć więcej aut, niż mieści. Nie ma tu codziennego ruchu ani bocznych ulic, więc prawdziwy ruch bardziej się rozkłada.
The stands filling up | Las gradas llenándose | 看台逐渐坐满 | Zapełniające się trybuny
Kickoff | Inicio del partido | 开球 | Początek meczu
Finding the routes… | Buscando las rutas… | 正在计算路线… | Szukanie tras…
Close game day | Cerrar el día de partido | 关闭比赛日 | Zamknij dzień meczu
Try another site | Prueba otro sitio | 换个地点 | Wypróbuj inne miejsce
The full result | El resultado completo | 完整结果 | Pełny wynik
by train | en tren | 坐火车 | pociągiem
by car | en auto | 开车 | autem
By train | En tren | 坐火车 | Pociągiem
By car | En auto | 开车 | Autem
cars with no space | autos sin espacio | 辆车无处停 | aut bez miejsca
Back to the five answers | Volver a las cinco respuestas | 返回五项答案 | Wróć do pięciu odpowiedzi
Everyone got in, found a space and made kickoff. | Todos entraron, encontraron lugar y llegaron a tiempo. | 所有人都停好车、入了场，赶上开球。 | Wszyscy weszli, znaleźli miejsce i zdążyli na mecz.
Parking within a mile covered every car. | El estacionamiento a una milla alcanzó para todos los autos. | 一英里内的车位足够所有汽车。 | Parkingi w promieniu mili pomieściły wszystkie auta.
fans came by train. | aficionados llegaron en tren. | 名球迷坐火车来。 | kibiców przyjechało pociągiem.
found no space within a mile. Parking them would take about | no encontraron lugar a una milla. Estacionarlos ocuparía unos | 在一英里内找不到车位。停放它们约需 | nie znalazło miejsca w promieniu mili. Zaparkowanie ich zajęłoby około
. The average drive took | . El viaje promedio en auto tardó | 。平均车程为 | . Przeciętna jazda trwała
or more. Worst jam: | o más. Peor embotellamiento: | 以上。最堵的是： | lub więcej. Największy korek:
, with | , con | ，车流达 | :
the cars it can carry. | los autos que puede llevar. | （相对其容量）。 | aut, które mieści.
Tap a striped area: land big enough for a stadium | Toca un área rayada: terreno suficiente para un estadio | 点条纹区域：足够建球场的土地 | Dotknij obszaru w paski: tyle miejsca wystarczy na stadion
A stadium doesn’t fit here. | Aquí no cabe un estadio. | 这里放不下球场。 | Stadion tu się nie zmieści.
Lights | Luces | 灯光 | Światła
Fix my commute | Mejora mi viaje al trabajo | 改善我的通勤 | Popraw mój dojazd
Enter home and work. See which project would help you most. | Escribe tu casa y tu trabajo. Mira qué proyecto te ayudaría más. | 输入住处和工作地点，看哪个项目最有帮助。 | Podaj dom i pracę. Zobacz, który projekt pomoże najbardziej.
Who gets a faster trip | Quién viaja más rápido | 谁的出行更快 | Kto dojedzie szybciej
Light up the neighborhoods your plan helps | Ilumina los barrios que tu plan ayuda | 点亮你的方案惠及的社区 | Podświetl dzielnice, którym pomaga Twój plan
Which project would help you most? | ¿Qué proyecto te ayudaría más? | 哪个项目对你帮助最大？ | Który projekt pomoże Ci najbardziej?
Home: address or station | Casa: dirección o estación | 住处：地址或车站 | Dom: adres lub stacja
Work: address or station | Trabajo: dirección o estación | 工作地点：地址或车站 | Praca: adres lub stacja
Type an address or a station, or tap the map. Nothing you type is saved. | Escribe una dirección o estación, o toca el mapa. No guardamos nada de lo que escribes. | 输入地址或车站，或点地图。你输入的内容不会保存。 | Wpisz adres lub stację albo dotknij mapy. Niczego nie zapisujemy.
Your plan is empty. Draw a line or switch on a proposal, and this lights up the neighborhoods it helps. | Tu plan está vacío. Dibuja una línea o activa una propuesta, y aquí se iluminan los barrios que ayuda. | 你的方案是空的。画一条线或开启一个提案，这里就会点亮受益社区。 | Twój plan jest pusty. Narysuj linię lub włącz propozycję, a podświetlą się dzielnice, którym pomaga.
See the proposals | Ver las propuestas | 查看提案 | Zobacz propozycje
Draw a line | Dibujar una línea | 画一条线 | Narysuj linię
Switch off today's network and build your own | Apaga la red actual y crea la tuya | 关闭现有网络，从头建自己的 | Wyłącz dzisiejszą sieć i zbuduj własną
Cancel | Cancelar | 取消 | Anuluj
Draw a subway | Dibuja un metro | 画一条地铁 | Narysuj metro
Draw an elevated line | Dibuja una línea elevada | 画一条高架线 | Narysuj linię nadziemną
Draw a streetcar | Dibuja un tranvía | 画一条有轨电车线 | Narysuj tramwaj
Draw a bus rapid transit line | Dibuja una línea de autobús rápido | 画一条快速公交线 | Narysuj szybki autobus
Tap the map to place each station, in order. | Toca el mapa para poner cada estación, en orden. | 按顺序点地图放置每个车站。 | Dotykaj mapy, by stawiać kolejne stacje.
Tap an L or Metra station to connect to it. | Toca una estación del L o de Metra para conectar. | 点 L 或 Metra 车站即可相连。 | Dotknij stacji L lub Metra, by się połączyć.
Press Done when the line is finished. | Pulsa Listo cuando termines la línea. | 完成后按“完成”。 | Gdy skończysz, naciśnij Gotowe.
stations | estaciones | 车站 | stacje
miles | millas | 英里 | mile
Snap stations to streets and rail lines | Ajustar estaciones a calles y vías | 车站自动对齐街道和铁路 | Przyciągaj stacje do ulic i torów
Upgrade a Metra line | Mejora una línea de Metra | 升级一条 Metra 线 | Ulepsz linię Metra
Run trains all day in both directions, like a subway out to the suburbs. Pick a line. | Trenes todo el día en ambos sentidos, como un metro hasta los suburbios. Elige una línea. | 全天双向开行，像通往郊区的地铁。选一条线。 | Pociągi przez cały dzień w obu kierunkach, jak metro na przedmieścia. Wybierz linię.
Line name | Nombre de la línea | 线路名称 | Nazwa linii
Delete this line | Eliminar esta línea | 删除此线路 | Usuń tę linię
Metra and the South Shore Line | Metra y la South Shore Line | Metra 和 South Shore 线 | Metra i South Shore Line
People per square mile | Personas por milla cuadrada | 每平方英里人口 | Osób na milę kwadratową
Starting point | Punto de partida | 起点 | Punkt wyjścia
Map of Chicago's L, Metra and bus lines | Mapa de las líneas del L, Metra y autobús de Chicago | 芝加哥 L、Metra 和公交线路图 | Mapa linii L, Metra i autobusów w Chicago
Transit plan | Plan de transporte | 交通方案 | Plan transportu
Hide the panel | Ocultar el panel | 隐藏面板 | Ukryj panel
Expand the panel | Ampliar el panel | 展开面板 | Rozwiń panel
Shape Chicago home | Inicio de Shape Chicago | Shape Chicago 首页 | Strona główna Shape Chicago
by transit today, at midday | en transporte hoy, a mediodía | 目前中午乘公交所需 | transportem dziś, w południe
Walking is the fastest way | Caminar es lo más rápido | 步行最快 | Najszybciej pieszo
How you’d go | Cómo irías | 路线 | Jak dojedziesz
Your line | Tu línea | 你的线路 | Twoja linia
faster | más rápido | 更快 | szybciej
Take it out of my plan | Quitarlo de mi plan | 从我的方案移除 | Usuń z mojego planu
Add it to my plan | Agregarlo a mi plan | 加入我的方案 | Dodaj do mojego planu
One project would help | Un proyecto ayudaría | 有一个项目能帮上忙 | Pomógłby jeden projekt
So draw one that does. | Entonces dibuja uno que ayude. | 那就画一条有用的。 | Narysuj więc taki, który pomoże.
Draw a line for my commute | Dibujar una línea para mi viaje | 为我的通勤画一条线 | Narysuj linię dla mojego dojazdu
if every train and bus you use came twice as often. No new line needed. | si cada tren y autobús que usas pasara el doble de seguido. Sin línea nueva. | 如果你乘坐的每趟车班次加倍，无需新线路。 | gdyby każdy pociąg i autobus, z którego korzystasz, jeździł dwa razy częściej. Bez nowej linii.
Fastest route on an average weekday at midday. | La ruta más rápida en un día laboral promedio a mediodía. | 普通工作日中午的最快路线。 | Najszybsza trasa w zwykły dzień roboczy w południe.
How far can I get from home? | ¿Hasta dónde puedo llegar desde casa? | 从家出发能到多远？ | Jak daleko dojadę z domu?
Now add where you work. | Ahora agrega dónde trabajas. | 现在添加工作地点。 | Teraz dodaj miejsce pracy.
Now add home. | Ahora agrega tu casa. | 现在添加住处。 | Teraz dodaj dom.
Loading the transit network… | Cargando la red de transporte… | 正在加载交通网络… | Ładowanie sieci transportu…
Show it on the map | Mostrar en el mapa | 在地图上显示 | Pokaż na mapie
people live where it speeds up trips to work. Those trips get about | personas viven donde acelera los viajes al trabajo. Esos viajes se acortan unos | 人住在通勤变快的地方。这些行程平均快约 | osób mieszka tam, gdzie dojazdy przyspieszą. Skrócą się o około
faster. | . | 。 | .
15 min or more | 15 min o más | 15分钟以上 | 15 min lub więcej
Green is where at least 1 in 10 transit trips to a job gets 2 or more minutes faster. The darker the green, the more minutes those trips save. Trips the change doesn’t touch stay the same. | El verde marca donde al menos 1 de cada 10 viajes al trabajo se acorta 2 minutos o más. Cuanto más oscuro, más minutos. Los demás viajes no cambian. | 绿色表示至少十分之一的公交通勤快了2分钟以上。颜色越深，节省越多。未受影响的行程不变。 | Zielony to miejsca, gdzie co najmniej 1 na 10 dojazdów skraca się o 2 minuty lub więcej. Im ciemniejszy, tym więcej minut. Pozostałe przejazdy się nie zmieniają.
We compare today’s trip with the trip after the change, from each half-mile square nearby to the places people there are likely to work. It counts walking, waiting and riding on a weekday at midday. The people are residents from the 2020 Census, not riders. | Comparamos el viaje de hoy con el de después, desde cada cuadro de media milla hasta donde esa gente probablemente trabaja. Cuenta caminar, esperar y viajar un día laboral a mediodía. Las personas son residentes del Censo 2020, no pasajeros. | 我们比较变化前后从附近每个半英里方格到当地居民可能工作地点的行程，计入工作日中午的步行、等车和乘车。人数为2020年普查居民，不是乘客。 | Porównujemy przejazd dziś i po zmianie, z każdego półmilowego kwadratu do miejsc, gdzie tamtejsi ludzie zwykle pracują. Liczymy marsz, czekanie i jazdę w dzień roboczy w południe. To mieszkańcy ze spisu 2020, nie pasażerowie.
Almost nobody. The people nearby already have trips about this fast. | Casi nadie. La gente cercana ya viaja más o menos así de rápido. | 几乎没有。附近居民的行程本来就差不多快。 | Prawie nikt. Ludzie w pobliżu już jeżdżą mniej więcej tak szybko.
''')
PC = [('no train', 'sin tren', '没有火车', 'brak pociągu'), ('few trains', 'pocos trenes', '火车少', 'mało pociągów'), ('some trains', 'algunos trenes', '有一些火车', 'trochę pociągów'), ('good trains', 'buenos trenes', '火车便利', 'dobre pociągi'), ('light traffic', 'tráfico ligero', '交通畅通', 'lekki ruch'), ('jammed roads', 'vías saturadas', '道路拥堵', 'zakorkowane drogi'),
  ('enough parking', 'estacionamiento suficiente', '停车充足', 'dość parkingów'), ('almost no parking today', 'casi sin estacionamiento hoy', '目前几乎没有停车位', 'dziś prawie bez parkingów'), ('plenty of hotels', 'muchos hoteles', '酒店充足', 'dużo hoteli'), ('few hotels', 'pocos hoteles', '酒店少', 'mało hoteli'), ('few neighbors', 'pocos vecinos', '邻居少', 'niewielu sąsiadów'), ('a lot of neighbors', 'muchos vecinos', '邻居多', 'wielu sąsiadów')]
for e, s, z, p in PC: T[e] = (s, z, p); T[e[0].upper() + e[1:]] = (s[0].upper() + s[1:], z, p[0].upper() + p[1:])
ONE = '(' + '|'.join(e[0].upper() + e[1:] + '|' + e for e, *_ in PC) + ')'; LST = '(' + ONE[1:-1] + ')'
def lst(n): return ', '.join([ONE] * (n - 1)) + ' and ' + ONE if n > 1 else ONE
R = []
def out(n, k, sep, last, dot):      # pieces k+1..k+n joined
    x = [f'[[${k + i + 1}]]' for i in range(n)]; return (sep.join(x[:-1]) + last + x[-1] if n > 1 else x[0]) + dot
for a in range(1, 6):
    R.append(['^' + lst(a) + r'\.$', out(a, 0, ', ', ' y ', '.'), out(a, 0, '，', '，', '。'), out(a, 0, ', ', ' i ', '.')])
    R.append(['^' + lst(a) + r'\. Everything else falls in the middle\.$', out(a, 0, ', ', ' y ', '.') + ' Lo demás, intermedio.', out(a, 0, '，', '，', '。') + '其余居中。', out(a, 0, ', ', ' i ', '.') + ' Reszta pośrodku.'])
    for b in range(1, 6 - a + 1): R.append(['^' + lst(a) + ', but ' + lst(b) + r'\.$', out(a, 0, ', ', ' y ', '') + ', pero ' + out(b, a, ', ', ' y ', '.'), out(a, 0, '，', '，', '') + '，但' + out(b, a, '，', '，', '。'), out(a, 0, ', ', ' i ', '') + ', ale ' + out(b, a, ', ', ' i ', '.')])
del T['No train']; T.update({'Answer: Light': ('Ligero', '畅通', 'Lekki'), 'Answer: Some': ('Algunos', '一些', 'Trochę')})
T['In the middle on everything.'] = ('Intermedio en todo.', '各项居中。', 'Pośrodku pod każdym względem.')
CH = 'Chicago\'s plan is due to the Bears by Jan. 19, 2027, and the city hasn\'t said which sites are in it.'
for e, s, z, p in (("The Bears haven't shown interest in this one.", 'Los Bears no han mostrado interés en este.', '熊队未对此地表示兴趣。', 'Bears nie wykazali nim zainteresowania.'), ('This plan was shelved in 2025.', 'Este plan se archivó en 2025.', '该方案2025年搁置。', 'Ten plan odłożono w 2025 r.'), ('The lease here runs through 2033.', 'El contrato aquí dura hasta 2033.', '此处租约至2033年。', 'Umowa najmu trwa tu do 2033 r.'),
    ('The Bears have called this site too narrow.', 'Los Bears han dicho que este sitio es demasiado angosto.', '熊队曾称此地太窄。', 'Bears uznali to miejsce za zbyt wąskie.'), ('This one also needs the White Sox to leave.', 'Este además necesita que se vayan los White Sox.', '此方案还需白袜队搬走。', 'Tu dodatkowo musieliby odejść White Sox.'), ('This one was pitched Nov. 30.', 'Este se propuso el 30 de noviembre.', '此方案11月30日提出。', 'Zaproponowano je 30 listopada.')):
    T[CH + ' ' + e] = ('Chicago debe entregar su plan a los Bears antes del 19 de enero de 2027, y la ciudad no ha dicho qué sitios incluye. ' + s, '芝加哥须在2027年1月19日前向熊队提交方案，市政府未说明包含哪些地点。' + z, 'Chicago ma przekazać Bears plan do 19 stycznia 2027 r.; miasto nie podało, które miejsca obejmuje. ' + p)
TAG = '(One of the Bears’ two options|A developer’s pitch|The Bears’ 2024 plan, shelved|City concepts from 2022|An architect’s concept)'
R += [
  ['^' + TAG + r' · (.+)$', '[[$1]] · $2', '[[$1]] · $2', '[[$1]] · $2'],
  [r'^could ride in before kickoff\. The closest stop is (.+), ([\d.]+) miles away\.$', 'podrían llegar en tren antes del partido. La parada más cercana es $1, a $2 millas.', '可在开球前坐火车到达。最近的车站是 $1，距离$2英里。', 'mogłoby dojechać przed meczem. Najbliższa stacja to $1, $2 mili stąd.'],
  Q('{#} fans', '{1} aficionados', '{1}名球迷', '{1} kibiców'), [r'^(\d+) in 10 drivers$', '$1 de cada 10 conductores', '每10名司机中有$1名', '$1 na 10 kierowców'], ['^About$', 'Unos', '约', 'Około'], ['^every driver$', 'todos los conductores', '所有司机', 'każdy kierowca'],
  [r'^would hit a jammed road\. The worst is (.+)\.$', 'pasarían por una vía saturada. La peor es $1.', '会遇到拥堵道路。最堵的是 $1。', 'trafiłoby na korek. Najgorzej jest na $1.'], [r'^would hit a jammed road\.$', 'pasarían por una vía saturada.', '会遇到拥堵道路。', 'trafiłoby na korek.'],
  Q('{#} spaces', '{1} espacios', '{1}个车位', '{1} miejsc'), Q('within a mile today, for {#} cars. A new stadium would add its own.', 'a una milla hoy, para {1} autos. Un estadio nuevo sumaría los suyos.', '在一英里内，需停{1}辆车。新球场会自建车位。', 'w promieniu mili, na {1} aut. Nowy stadion dodałby własne.'),
  [r'^within five miles, none within one\.$', 'a cinco millas, ninguno a una.', '在五英里内，一英里内没有。', 'w promieniu pięciu mil, żadnego w promieniu jednej.'], Q('within five miles, {#} within one.', 'a cinco millas, {1} a una.', '在五英里内，其中{1}家在一英里内。', 'w promieniu pięciu mil, {1} w promieniu jednej.'),
  [r'^within half a mile would live with game days\.$', 'a media milla convivirían con los días de partido.', '在半英里内，比赛日会受影响。', 'w promieniu pół mili żyłoby z dniami meczów.'], Q('{#} homes', '{1} viviendas', '{1}套住房', '{1} mieszkań'),
  [r'^Checked (.+)\.$', 'Revisado el [[$1]].', '[[$1]]核实。', 'Sprawdzone [[$1]].'], [r'^(\d+):(\d\d) to kickoff$', '$1:$2 para el inicio', '距开球$1:$2', '$1:$2 do meczu'],
  [r'^Three at most, so we dropped (.+)$', 'Tres como máximo, así que quitamos [[$1]]', '最多三项，已去掉[[$1]]', 'Najwyżej trzy, więc usunęliśmy: [[$1]]'],
  Q('Most fans parked or took the train, but {#} cars had nowhere to go.', 'Casi todos se estacionaron o fueron en tren, pero {1} autos no tuvieron dónde.', '多数球迷停了车或坐了火车，但有{1}辆车无处可停。', 'Większość zaparkowała lub przyjechała pociągiem, ale {1} aut nie miało gdzie stanąć.'),
  Q('{#} fans took the train, but {#} cars had nowhere to park.', '{1} aficionados fueron en tren, pero {2} autos no tuvieron dónde estacionarse.', '{1}名球迷坐了火车，但有{2}辆车无处停放。', '{1} kibiców pojechało pociągiem, ale {2} aut nie miało gdzie zaparkować.'),
  Q('With no train to take, {#} cars had nowhere to park.', 'Sin tren, {1} autos no tuvieron dónde estacionarse.', '没有火车可坐，{1}辆车无处停放。', 'Bez pociągu {1} aut nie miało gdzie zaparkować.'),
  [r'^Everyone found a space, but (.+) backed up\.$', 'Todos encontraron lugar, pero $1 se saturó.', '人人找到车位，但 $1 堵了。', 'Każdy znalazł miejsce, ale $1 się zakorkowała.'],
  Q('{#} cars', '{1} autos', '{1}辆车', '{1} aut'), Q('{#} acres', '{1} acres', '{1}英亩', '{1} akrów'), [r'^(\d+)% of$', 'el $1 % de', '$1%', '$1%'], [r'^([\d.]+) times$', '$1 veces', '$1倍', '$1 razy tyle'],
  [r'^(\d+) hr (\d+) min$', '$1 h $2 min', '$1小时$2分钟', '$1 godz. $2 min'], [r'^\((.+) on empty roads\), and one fan in ten needed$', ' ([[$1]] con vías vacías), y uno de cada diez necesitó', '（空路时[[$1]]），十分之一的球迷需要', ' ([[$1]] przy pustych drogach), a co dziesiąty kibic potrzebował'],
  [r'^, about what it takes on empty roads\. Worst jam:$', ', casi lo mismo que con vías vacías. Peor embotellamiento:', '，与空路时相近。最堵的是：', ', mniej więcej jak przy pustych drogach. Największy korek:'], [r'^, about what it takes on empty roads\.$', ', casi lo mismo que con vías vacías.', '，与空路时相近。', ', mniej więcej jak przy pustych drogach.'],
  [r'^, about what it takes on empty roads\. The roads coped: the busiest, (.+), ran at (\d+)% of what it can carry\.$', ', casi lo mismo que con vías vacías. Las vías aguantaron: la más cargada, $1, llegó al $2 % de su capacidad.', '，与空路时相近。道路扛住了：最忙的 $1 达到容量的$2%。', ', mniej więcej jak przy pustych drogach. Drogi dały radę: najruchliwsza, $1, doszła do $2% przepustowości.'],
  [r'^or more\. The roads coped: the busiest, (.+), ran at (\d+)% of what it can carry\.$', 'o más. Las vías aguantaron: la más cargada, $1, llegó al $2 % de su capacidad.', '以上。道路扛住了：最忙的 $1 达到容量的$2%。', 'lub więcej. Drogi dały radę: najruchliwsza, $1, doszła do $2% przepustowości.'],
  Q('{#}% of {#} votes picked it too.', 'El {1} % de {2} votos también lo eligió.', '{2}票中有{1}%也选了它。', '{1}% z {2} głosów też na nie.'),
  Q('{#} projects would help', '{1} proyectos ayudarían', '{1}个项目能帮上忙', 'Pomogłyby projekty: {1}'), Q('Trying {#} projects on your trip…', 'Probando {1} proyectos en tu viaje…', '正在用{1}个项目测试你的行程…', 'Sprawdzamy {1} projektów na Twojej trasie…'),
  [r'^The other (\d+) we tried help less or not at all\.$', 'Los otros $1 que probamos ayudan menos o nada.', '我们试过的其余$1个帮助更小或没有帮助。', 'Pozostałe $1 pomaga mniej lub wcale.'], [r'^The other (\d+) we tried don’t make this trip faster\.$', 'Los otros $1 que probamos no aceleran este viaje.', '我们试过的其余$1个不能让此行程更快。', 'Pozostałe $1 nie skraca tej trasy.'],
  Q('None of the {#} studied projects helps this trip', 'Ninguno de los {1} proyectos estudiados ayuda a este viaje', '{1}个研究过的项目都帮不上这趟行程', 'Żaden z {1} badanych projektów nie pomaga na tej trasie'),
  [r'^([\dhrmin ]+?) faster$', '[[$1]] más rápido', '快[[$1]]', '[[$1]] szybciej'], [r'^([\dhrmin ]+?) instead of ([\dhrmin ]+?)\.$', '[[$1]] en vez de [[$2]].', '[[$1]]，原为[[$2]]。', '[[$1]] zamiast [[$2]].'],
  Q('For another {#} people some trips get slower, because it replaces their bus.', 'Para otras {1} personas algunos viajes se hacen más lentos, porque reemplaza su autobús.', '另有{1}人的部分行程变慢，因为它取代了他们的公交。', 'Dla kolejnych {1} osób część przejazdów się wydłuży, bo linia zastąpi ich autobus.'),
  Q('Almost nobody. Some trips get slower for {#} people, because it replaces their bus.', 'Casi nadie. Algunos viajes se hacen más lentos para {1} personas, porque reemplaza su autobús.', '几乎没有。{1}人的部分行程变慢，因为它取代了他们的公交。', 'Prawie nikt. Dla {1} osób część przejazdów się wydłuży, bo linia zastąpi ich autobus.'),
  [r'^Suburbs by (.+) station$', 'Suburbios junto a la estación $1', '$1 站附近郊区', 'Przedmieścia przy stacji $1'], ['^Checking each neighborhood…$', 'Revisando cada barrio…', '正在检查各社区…', 'Sprawdzanie każdej dzielnicy…'],
]
