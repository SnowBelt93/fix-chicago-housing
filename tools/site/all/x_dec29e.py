"""Dec. 29, 2026: the shorter pages, and the key on every map."""
from i18n_re import rows, P, Q
T = rows("""
Expressway | Autopista | 高速公路 | Autostrada
Expressways | Autopistas | 高速公路 | Autostrady
L line | Línea del L | 轻轨L线路 | Linia L
L lines, in their own colors | Líneas del L, en sus colores | 轻轨L各线路，用各自的颜色 | Linie L w swoich kolorach
River | Río | 河流 | Rzeka
Station | Estación | 车站 | Stacja
Station, | Estación, | 车站， | Stacja,
L station | Estación del L | 轻轨L车站 | Stacja L
L stations | Estaciones del L | 轻轨L车站 | Stacje L
L stations today | Estaciones del L hoy | 现有轻轨L车站 | Dzisiejsze stacje L
Metra station | Estación de Metra | Metra车站 | Stacja Metry
Map key | Leyenda del mapa | 图例 | Legenda mapy
Two or three side by side, or all 14 on one issue | Dos o tres lado a lado, o los 14 sobre un tema | 两三位并排对比，或看14位对同一议题的说法 | Dwoje lub troje obok siebie albo cała czternastka w jednej sprawie
Your ballot, and where to vote | Tu boleta y dónde votar | 你的选票和投票地点 | Twoja karta i gdzie głosować
What’s on your ballot | Qué hay en tu boleta | 你的选票上有什么 | Co jest na Twojej karcie
Early voting starts Jan. 21 downtown | La votación anticipada empieza el 21 ene. en el centro | 提前投票1月21日在市中心开始 | Wczesne głosowanie rusza 21 stycznia w śródmieściu
So does the police contract. | También el contrato de la policía. | 警察合同也是。 | Umowa z policją także.
Add your address to see who’s running | Pon tu dirección para ver quién se postula | 输入地址，看看谁在参选 | Podaj adres, by zobaczyć, kto startuje
One person is running. | Se postula una sola persona. | 只有一人参选。 | Startuje jedna osoba.
Map of the places to vote early | Mapa de los lugares de votación anticipada | 提前投票点地图 | Mapa miejsc wczesnego głosowania
A place to vote early | Lugar de votación anticipada | 提前投票点 | Miejsce wczesnego głosowania
The three nearest you | Los tres más cercanos a ti | 离你最近的三个 | Trzy najbliżej Ciebie
Voting places, dates and hours come from the | Los lugares, fechas y horarios vienen de la | 投票地点、日期和时间来自 | Miejsca, daty i godziny podaje
elections board | junta electoral | 选举委员会 | komisja wyborcza
Small apartment buildings and coach houses statewide. It dies if it doesn’t pass. | Edificios pequeños de apartamentos y casas de patio en todo el estado. Si no se aprueba, muere. | 全州允许小型公寓楼和后院小屋。通不过就作废。 | Małe budynki i domki na tyłach działek w całym stanie. Bez głosowania przepada.
Chicago’s stadium plan is due. | Vence el plazo del plan de Chicago para el estadio. | 芝加哥的球场方案到期提交。 | Mija termin na plan stadionu w Chicago.
Mayor, all 50 City Council seats and three questions. | Alcalde, los 50 puestos del Concejo y tres preguntas. | 市长、市议会全部50席和三个公投问题。 | Burmistrz, wszystkie 50 miejsc w Radzie i trzy pytania.
Two plans, both waiting for a Council vote. | Dos planes, ambos esperan el voto del Concejo. | 两套方案，都在等市议会表决。 | Dwa plany, oba czekają na głos Rady.
A five-year deal with Lyft, back in committee. | Un acuerdo de cinco años con Lyft, de vuelta en comité. | 与Lyft的五年协议，退回委员会。 | Pięcioletnia umowa z Lyftem, znów w komisji.
About 600 apartments by the lake. | Unos 600 apartamentos junto al lago. | 湖边约600套公寓。 | Około 600 mieszkań nad jeziorem.
Approved: $5.04 billion, and no fare increase in 2027. | Aprobado: 5,040 millones de dólares y sin alza de tarifas en 2027. | 已通过：50.4亿美元，2027年票价不涨。 | Przyjęty: 5,04 mld dolarów, bez podwyżki cen biletów w 2027 r.
The 2027 budget passed 27–23 on Dec. 29, without the Mayor’s tax on big employers or a higher lease tax. | El presupuesto 2027 se aprobó 27 a 23 el 29 de diciembre, sin el impuesto del alcalde a las grandes empresas ni un impuesto de arrendamiento más alto. | 2027年预算于12月29日以27比23通过，没有市长提出的大雇主税，租赁税也没有提高。 | Budżet na 2027 r. przeszedł 29 grudnia stosunkiem 27–23, bez podatku burmistrza od dużych pracodawców i bez wyższego podatku od najmu.
final vote | voto final | 最终表决 | ostateczne głosowanie
Up to 16.25% | Hasta 16.25% | 最高16.25% | Do 16,25%
All trips, about $98.1 million | Todos los viajes, unos $98.1 millones | 所有行程，约9810万美元 | Wszystkie przejazdy, ok. 98,1 mln dolarów
Airport and McCormick Place trips only, about $23.5 million | Solo viajes a aeropuertos y McCormick Place, unos $23.5 millones | 仅机场和McCormick Place行程，约2350万美元 | Tylko przejazdy na lotniska i do McCormick Place, ok. 23,5 mln dolarów
More on tickets, short-term rentals, cigarettes and nicotine pouches | Más en boletos, alquileres cortos, cigarrillos y bolsas de nicotina | 演出门票、短租、香烟和尼古丁袋加税 | Więcej od biletów, najmu krótkoterminowego, papierosów i saszetek nikotynowych
We last checked the afternoon of Dec. 29. | Lo revisamos por última vez la tarde del 29 de diciembre. | 我们最后一次核对是12月29日下午。 | Ostatnio sprawdzaliśmy po południu 29 grudnia.
The vote was 27–23 on the taxes and the spending, and 26–24 on the ordinance that carries them out. | El voto fue 27 a 23 sobre los impuestos y el gasto, y 26 a 24 sobre la ordenanza que los pone en marcha. | 税收和支出的表决为27比23，执行条例为26比24。 | Podatki i wydatki przeszły 27–23, a wykonująca je uchwała 26–24.
The Mayor’s budget office says more than $60 million of it may not come in. | La oficina de presupuesto del alcalde dice que más de $60 millones podrían no llegar. | 市长的预算办公室称，其中超过6000万美元可能收不到。 | Biuro budżetowe burmistrza twierdzi, że ponad 60 mln dolarów może nie wpłynąć.
The Mayor’s column is his Dec. 24 plan. | La columna del alcalde es su plan del 24 de diciembre. | 市长一栏是他12月24日的方案。 | Kolumna burmistrza to jego plan z 24 grudnia.
His lease tax increase would have raised about $75.7 million a year; he first asked for 20%. | Su alza al impuesto de arrendamiento habría recaudado unos $75.7 millones al año; primero pidió 20%. | 他提出的租赁税上调每年可收约7570万美元；他最初要求20%。 | Jego podwyżka podatku od najmu dałaby ok. 75,7 mln dolarów rocznie; początkowo chciał 20%.
What passed takes the amusement tax from 9% to 10% for two years, adds 2 points on short-term rentals, takes cigarettes from $1.18 to $2 a pack and adds $1.75 a can on nicotine pouches. | Lo aprobado sube el impuesto a espectáculos de 9% a 10% por dos años, suma 2 puntos a los alquileres cortos, lleva los cigarrillos de $1.18 a $2 por cajetilla y agrega $1.75 por lata de bolsas de nicotina. | 通过的预算把娱乐税从9%升到10%，为期两年；短租加2个百分点；香烟税从每包1.18美元升到2美元；尼古丁袋每罐加1.75美元。 | Przyjęty budżet podnosi podatek od rozrywki z 9% do 10% na dwa lata, dodaje 2 punkty do najmu krótkoterminowego, zwiększa podatek od papierosów z 1,18 do 2 dolarów za paczkę i dodaje 1,75 dolara za puszkę saszetek nikotynowych.
Uber and Lyft trips to or from the airports and McCormick Place go from $5 to $7. | Los viajes en Uber y Lyft hacia o desde los aeropuertos y McCormick Place pasan de $5 a $7. | 往返机场和McCormick Place的Uber、Lyft附加费从5美元升到7美元。 | Opłata za przejazdy Uberem i Lyftem na lotniska i do McCormick Place oraz z powrotem rośnie z 5 do 7 dolarów.
A big project, numbered as in the list | Un proyecto grande, con el número de la lista | 大型项目，编号与列表一致 | Duży projekt, numer jak na liście
Track being built or rebuilt | Vía en construcción o reconstrucción | 正在新建或重建的轨道 | Tory w budowie lub przebudowie
Not open yet | Aún no abre | 尚未开通 | Jeszcze nieczynne
5.5 miles and four new stations from 95th to 130th. | 5.5 millas y cuatro estaciones nuevas de la 95 a la 130. | 从95街到130街，5.5英里，四座新站。 | 5,5 mili i cztery nowe stacje od 95. do 130. ulicy.
Broke ground Apr. 24, 2026. | La obra empezó el 24 de abril de 2026. | 2026年4月24日动工。 | Budowę rozpoczęto 24 kwietnia 2026 r.
By mid-December, 117 of 207 foundations and 55 of 180 columns were done. | A mediados de diciembre estaban listos 117 de 207 cimientos y 55 de 180 columnas. | 到12月中旬，207个基础完成117个，180根立柱完成55根。 | Do połowy grudnia ukończono 117 z 207 fundamentów i 55 ze 180 słupów.
Budget: $445 million on its building permit. | Presupuesto: $445 millones según su permiso de construcción. | 预算：建筑许可上为4.45亿美元。 | Budżet: 445 mln dolarów według pozwolenia na budowę.
The Loop station closed Jan. 5, 2026 and has been torn down. | La estación del Loop cerró el 5 de enero de 2026 y ya fue demolida. | 这座卢普区车站2026年1月5日关闭，现已拆除。 | Stację w Loop zamknięto 5 stycznia 2026 r. i rozebrano.
The city’s transportation department is building a new, fully accessible one. | El departamento de transporte de la ciudad construye una nueva, totalmente accesible. | 市交通局正在建一座全新的无障碍车站。 | Miejski wydział transportu buduje nową, w pełni dostępną.
Racine’s second entrance, at Loomis, reopened Oct. 5, 2026, and the station is accessible. | La segunda entrada de Racine, en Loomis, reabrió el 5 de octubre de 2026 y la estación es accesible. | Racine站位于Loomis的第二入口2026年10月5日重新开放，车站已无障碍。 | Drugie wejście stacji Racine, przy Loomis, otwarto ponownie 5 października 2026 r.; stacja jest dostępna.
Work was 80% complete in June, with power substations at Morgan and Hermitage still to finish. | En junio la obra iba al 80%; faltan las subestaciones de Morgan y Hermitage. | 6月时工程完成80%，Morgan和Hermitage的变电站尚未完工。 | W czerwcu prace były gotowe w 80%; do ukończenia zostały podstacje Morgan i Hermitage.
Final sign-off by April 2027 | Visto bueno final antes de abril de 2027 | 2027年4月前最终验收 | Ostateczny odbiór do kwietnia 2027 r.
More through 2027 | Más durante 2027 | 2027年陆续增加 | Kolejne w ciągu 2027 r.
252 cars delivered and accepted by June. | 252 vagones entregados y aceptados hasta junio. | 截至6月已交付并验收252节车厢。 | Do czerwca dostarczono i odebrano 252 wagony.
The regional agency expects nearly 100 more in service during 2027. | La agencia regional espera casi 100 más en servicio durante 2027. | 区域交通机构预计2027年再投入近100节。 | Agencja regionalna spodziewa się prawie 100 kolejnych w 2027 r.
California starts late 2027 | California empieza a fines de 2027 | California站2027年底动工 | California rusza pod koniec 2027 r.
Austin (Green Line) reopened fully accessible in Aug. 2026. | Austin (línea verde) reabrió totalmente accesible en agosto de 2026. | Austin站（绿线）2026年8月以全无障碍形式重新开放。 | Austin (zielona linia) otwarto ponownie w sierpniu 2026 r., w pełni dostępną.
California (Blue) has a contract for up to $39.9 million, with work to start in late 2027. | California (línea azul) tiene un contrato de hasta $39.9 millones; la obra empieza a fines de 2027. | California站（蓝线）已签最高3990万美元的合同，2027年底动工。 | California (niebieska) ma umowę do 39,9 mln dolarów; prace ruszą pod koniec 2027 r.
Irving Park and Belmont (Blue) are in design. | Irving Park y Belmont (línea azul) están en diseño. | Irving Park站和Belmont站（蓝线）处于设计阶段。 | Irving Park i Belmont (niebieska) są w fazie projektu.
Budget: $25.6 million to $88.7 million each. | Presupuesto: de $25.6 a $88.7 millones cada una. | 预算：每站2560万至8870万美元。 | Budżet: od 25,6 do 88,7 mln dolarów na stację.
People killed or seriously hurt, last 12 months | Personas muertas o heridas de gravedad, últimos 12 meses | 过去12个月死亡或重伤人数 | Zabici lub ciężko ranni, ostatnie 12 miesięcy
A crash that seriously hurt someone | Un choque con heridos graves | 造成重伤的车祸 | Wypadek z ciężko rannym
A crash that killed someone | Un choque con muertos | 造成死亡的车祸 | Wypadek śmiertelny
Exact spot, where a number had to move | Punto exacto, si el número tuvo que moverse | 编号移位时的准确位置 | Dokładne miejsce, gdy numer trzeba było przesunąć
New homes for every 1,000 already there, last 12 months | Viviendas nuevas por cada 1,000 existentes, últimos 12 meses | 过去12个月每1000套现有住房的新增数 | Nowe mieszkania na 1000 istniejących, ostatnie 12 miesięcy
A building permitted that year | Edificio autorizado ese año | 当年获批的建筑 | Budynek z pozwoleniem z tego roku
Permitted in an earlier year | Autorizado en un año anterior | 更早年份获批 | Pozwolenie z wcześniejszego roku
Bigger dot, more homes | Punto más grande, más viviendas | 点越大，住房越多 | Większa kropka, więcej mieszkań
Homes the zoning allows on empty lots | Viviendas que la zonificación permite en lotes vacíos | 分区规则允许在空地上建的住房 | Mieszkania dozwolone na pustych działkach
Affordable homes on the city’s list | Viviendas asequibles en la lista de la ciudad | 市府名单上的可负担住房 | Mieszkania dostępne cenowo na liście miasta
Share of this year’s street money committed | Parte del dinero para calles de este año ya comprometida | 今年街道资金已确定用途的比例 | Część tegorocznych pieniędzy na ulice już przydzielona
Tap a ZIP code. Labels are the last three digits. | Toca un código postal. Las etiquetas son los últimos tres dígitos. | 点一个邮编。标签是后三位数字。 | Dotknij kodu pocztowego. Etykiety to trzy ostatnie cyfry.
Two-bedroom rent, fiscal 2027 | Renta de dos recámaras, año fiscal 2027 | 两卧室租金，2027财年 | Czynsz za dwie sypialnie, rok budżetowy 2027
The ZIP code you picked | El código postal que elegiste | 你选的邮编 | Wybrany kod pocztowy
A bill that hasn’t passed both chambers by January starts over. Tap one for what it does. | Un proyecto que no pase por ambas cámaras antes de enero empieza de cero. Toca uno para ver qué hace. | 1月前未获两院通过的法案要从头再来。点开可看内容。 | Projekt, który do stycznia nie przejdzie przez obie izby, zaczyna od nowa. Dotknij, by zobaczyć, co robi.
Read it at the legislature’s site › | Léelo en el sitio de la legislatura › | 在州议会网站阅读 › | Przeczytaj na stronie legislatury ›
The stadium law: a public authority can own a stadium | La ley del estadio: una autoridad pública puede ser dueña de un estadio | 球场法：公共机构可以拥有球场 | Ustawa stadionowa: stadion może należeć do instytucji publicznej
The 2025 transit law: one agency, new money | La ley de transporte de 2025: una agencia, dinero nuevo | 2025年公交法：一个机构，新资金 | Ustawa o transporcie z 2025 r.: jedna agencja, nowe pieniądze
Tenants get a first chance to buy their building | Los inquilinos tienen la primera opción de comprar su edificio | 租客可优先购买所住楼房 | Najemcy mają pierwszeństwo zakupu budynku
Appeals when a town turns down supportive housing | Apelaciones cuando un municipio rechaza vivienda con apoyo | 城镇拒绝支持性住房时可申诉 | Odwołania, gdy gmina odrzuca mieszkania wspierane
Mayors get a vote on zoning changes | Los alcaldes votan en cambios de zonificación | 镇长可对分区变更投票 | Burmistrzowie głosują nad zmianami planu
A fee on rents over $1,200 at bigger landlords | Una cuota a rentas de más de $1,200 de grandes arrendadores | 对大房东超过1200美元的租金收费 | Opłata od czynszów powyżej 1200 dolarów u większych właścicieli
Towns may not ban coach houses | Los municipios no pueden prohibir las casas de patio | 城镇不得禁止后院小屋 | Gminy nie mogą zakazać domków na tyłach działek
Two- to four-flats on bigger lots | Edificios de dos a cuatro viviendas en lotes grandes | 较大地块可建二至四户楼 | Domy na dwa do czterech mieszkań na większych działkach
The BUILD Act: small apartment buildings on house lots | La BUILD Act: edificios pequeños en lotes de casas | BUILD法案：独栋地块可建小公寓楼 | Ustawa BUILD: małe budynki na działkach domowych
Shops allowed by right near transit | Tiendas permitidas por derecho cerca del transporte | 公交附近可直接开店 | Sklepy dozwolone z mocy prawa przy transporcie
Coach houses wherever houses are allowed | Casas de patio donde se permitan casas | 凡可建独栋处都可建后院小屋 | Domki na tyłach wszędzie, gdzie wolno budować domy
Houses on lots as small as 2,500 sq ft | Casas en lotes desde 2,500 pies cuadrados | 小至2500平方英尺的地块可建住宅 | Domy na działkach od 2500 stóp kw.
Less required parking, and none for small homes | Menos estacionamiento obligatorio, y ninguno para casas pequeñas | 减少强制车位，小户型不要求 | Mniej wymaganych miejsc parkingowych, a dla małych domów żadnych
Towns must adopt 5 of 14 housing strategies | Los municipios deben adoptar 5 de 14 estrategias de vivienda | 城镇须采用14项住房策略中的5项 | Gminy muszą przyjąć 5 z 14 strategii mieszkaniowych
zoning changes allowed more homes | cambios de zonificación permitieron más viviendas | 项分区变更允许更多住房 | zmian planu pozwoliło na więcej mieszkań
for streets this year | para calles este año | 今年用于街道 | na ulice w tym roku
Final votes | Votos finales | 最终表决 | Głosowania ostateczne
Every rezoning | Todos los cambios de zonificación | 所有分区变更 | Każda zmiana planu
Affordable housing and city land | Vivienda asequible y terrenos de la ciudad | 可负担住房和市有土地 | Mieszkania dostępne cenowo i grunty miejskie
City spending | Gasto de la ciudad | 市政支出 | Wydatki miasta
Tax breaks and borrowing | Exenciones fiscales y deuda | 税收优惠和借款 | Ulgi podatkowe i pożyczki
Street safety and parking | Seguridad vial y estacionamiento | 街道安全和停车 | Bezpieczeństwo ulic i parkowanie
Add every meeting to your own calendar. | Agrega todas las reuniones a tu calendario. | 把每场会议加到你的日历。 | Dodaj każde posiedzenie do swojego kalendarza.
Call | Llamar | 致电 | Zadzwoń
Change ward | Cambiar de distrito | 更换选区 | Zmień okręg
A building permitted since 2023 | Edificio autorizado desde 2023 | 2023年以来获批的建筑 | Budynek z pozwoleniem od 2023 r.
A building on the city’s affordable list | Edificio en la lista asequible de la ciudad | 市府可负担住房名单上的建筑 | Budynek z miejskiej listy mieszkań dostępnych cenowo
Bigger dot, more affordable homes | Punto más grande, más viviendas asequibles | 点越大，可负担住房越多 | Większa kropka, więcej mieszkań dostępnych cenowo
No new buildings permitted here since 2023 | Sin edificios nuevos autorizados aquí desde 2023 | 2023年以来此处没有获批新建筑 | Od 2023 r. nie wydano tu pozwoleń na nowe budynki
The city’s list has no affordable buildings here | La lista de la ciudad no tiene edificios asequibles aquí | 市府名单上此处没有可负担住房建筑 | Na liście miasta nie ma tu budynków dostępnych cenowo
No zoning changes passed here this term | No se aprobaron cambios de zonificación aquí en este período | 本届任期此处没有通过分区变更 | W tej kadencji nie przyjęto tu zmian planu
More homes allowed | Más viviendas permitidas | 允许更多住房 | Dozwolono więcej mieszkań
Same number | El mismo número | 数量不变 | Tyle samo
Ward boundary | Límite del distrito | 选区边界 | Granica okręgu
Housing, transit and City Hall, from local newsrooms. | Vivienda, transporte y el Ayuntamiento, según medios locales. | 本地媒体的住房、公交和市政新闻。 | Mieszkania, transport i Ratusz w lokalnych redakcjach.
Where these stories come from | De dónde vienen estas noticias | 这些新闻来自哪里 | Skąd pochodzą te artykuły
Filter: on | Filtro: activo | 筛选：已开启 | Filtr: włączony
What passed | Qué se aprobó | 通过了什么 | Co przyjęto
This lot | Este lote | 这块地 | Ta działka
The spot you picked | El punto que elegiste | 你选的位置 | Wybrane miejsce
Edge of the lot | Borde del lote | 地块边界 | Granica działki
Building there now | Edificio actual | 现有建筑 | Obecny budynek
Biggest building allowed | El edificio más grande permitido | 允许的最大建筑 | Największy dozwolony budynek
Other buildings | Otros edificios | 其他建筑 | Inne budynki
Tallest allowed | Altura máxima en pisos | 最高层数 | Najwyżej tyle pięter
No special rules found. | No encontramos reglas especiales. | 未发现特殊规定。 | Nie znaleźliśmy szczególnych zasad.
What we checked | Qué revisamos | 我们查了什么 | Co sprawdziliśmy
See another example | Ver otro ejemplo | 看另一个例子 | Zobacz inny przykład
Chicago Landmarks and landmark districts, the city’s historic survey, the National Register, FEMA flood zones, federal Opportunity Zones and Special Service Areas. | Monumentos y distritos históricos de Chicago, el inventario histórico de la ciudad, el Registro Nacional, las zonas de inundación de FEMA, las Zonas de Oportunidad federales y las Áreas de Servicio Especial. | 芝加哥地标和地标区、市府历史建筑普查、国家史迹名录、FEMA洪水区、联邦机会区和特别服务区。 | Zabytki i dzielnice zabytkowe Chicago, miejski spis budynków historycznych, Krajowy Rejestr, strefy powodziowe FEMA, federalne Opportunity Zones i Special Service Areas.
It’s a quick check of public maps, not a title search. Easements, deed limits and pending landmark nominations aren’t in it. | Es una revisión rápida de mapas públicos, no un estudio de título. No incluye servidumbres, límites de escritura ni nominaciones históricas pendientes. | 这是对公开地图的快速查询，不是产权调查。不包括地役权、契约限制和待定的地标提名。 | To szybkie sprawdzenie publicznych map, nie badanie tytułu własności. Nie obejmuje służebności, ograniczeń w aktach ani trwających nominacji do rejestru zabytków.
This site has its own custom plan. | Este sitio tiene su propio plan. | 这块地有专门的规划。 | Ta działka ma własny plan.
The City Council approved | El Concejo Municipal aprobó | 市议会已批准 | Rada Miasta uchwaliła
for it, and that ordinance sets what can be built. | para él, y esa ordenanza define qué se puede construir. | ，该条例规定了能建什么。 | dla niej; ta uchwała określa, co można zbudować.
Look it up | Búscalo | 查看 | Sprawdź
No homes allowed. | No se permiten viviendas. | 不允许建住房。 | Mieszkania niedozwolone.
Building any would take a zoning change. | Construirlas requeriría un cambio de zonificación. | 要建须先变更分区。 | Wymagałoby to zmiany planu.
That’s estimated from the floor area allowed. | Es una estimación según la superficie permitida. | 这是按允许的建筑面积估算的。 | To szacunek z dozwolonej powierzchni.
Homes go above a ground-floor shop. | Las viviendas van sobre un local en la planta baja. | 住房须在底层商铺之上。 | Mieszkania nad sklepem na parterze.
This building couldn’t be built today. | Este edificio no se podría construir hoy. | 这栋楼如今不能建。 | Dziś tego budynku nie wolno by zbudować.
This building probably couldn’t be built today. Its lot size is an estimate. | Este edificio probablemente no se podría construir hoy. El tamaño del lote es una estimación. | 这栋楼如今很可能不能建。地块面积为估算。 | Dziś tego budynku pewnie nie wolno by zbudować. Wielkość działki to szacunek.
This building couldn’t be built today. A two-flat can still be allowed here if most of the block already has them. | Este edificio no se podría construir hoy. Un edificio de dos viviendas aún puede permitirse si la mayoría de la cuadra ya los tiene. | 这栋楼如今不能建。若街区大多已是两户楼，仍可能获准建两户楼。 | Dziś tego budynku nie wolno by zbudować. Dom na dwa mieszkania może być jednak dozwolony, jeśli większość kwartału już takie ma.
Today’s rules leave room for one more. | Las reglas actuales permiten una más. | 现行规则还可再建一套。 | Dzisiejsze przepisy pozwalają na jedno więcej.
The building fits today’s rules. | El edificio cumple las reglas actuales. | 该建筑符合现行规则。 | Budynek jest zgodny z dzisiejszymi przepisami.
Answer a few questions to see the programs you may qualify for. | Responde unas preguntas para ver los programas para los que podrías calificar. | 回答几个问题，查看您可能符合条件的项目。 | Odpowiedz na kilka pytań, aby zobaczyć programy, do których możesz się kwalifikować.
Real programs never charge a fee to apply. | Los programas reales nunca cobran por solicitar. | 真正的项目从不收申请费。 | Prawdziwe programy nigdy nie pobierają opłat za wniosek.
How this works | Cómo funciona | 使用说明 | Jak to działa
Each program shows when we last read its page. If someone calls about a grant you didn’t apply for, hang up and call 311. Something wrong or missing? | Cada programa muestra cuándo leímos su página por última vez. Si alguien te llama por una ayuda que no pediste, cuelga y llama al 311. ¿Algo está mal o falta? | 每个项目都标明我们上次查看其网页的时间。若有人来电谈你没申请过的补助，请挂断并拨打311。有错误或遗漏？ | Przy każdym programie podajemy, kiedy ostatnio czytaliśmy jego stronę. Jeśli ktoś dzwoni w sprawie dotacji, o którą nie wnioskowano, rozłącz się i zadzwoń pod 311. Coś się nie zgadza?
Write to us | Escríbenos | 联系我们 | Napisz do nas
, which tells us the page you were on. For anything else, email | , que nos dice en qué página estabas. Para lo demás, escribe a | ，这样我们知道你在哪个页面。其他事项请发邮件至 | , dzięki czemu wiemy, na jakiej stronie byłeś. W innych sprawach pisz na
Our charts are free to use with credit. See | Nuestras gráficas son de uso libre con crédito. Ve a | 图表注明出处即可免费使用。见 | Z naszych wykresów można korzystać za podaniem źródła. Zobacz
How people were getting around adds up to everyone hurt in each crash | Cómo se movían las personas suma a todos los heridos de cada choque | 各出行方式人数相加等于每起车祸的伤亡总数 | Suma według sposobu poruszania się zgadza się z liczbą poszkodowanych
How Shape Chicago handles your information. | Cómo trata Shape Chicago tu información. | Shape Chicago 如何处理您的信息。 | Jak Shape Chicago postępuje z Twoimi danymi.
Summary | Resumen | 摘要 | Podsumowanie
Sharing adds your plan to Plans people made, where others can endorse it. You can delete it later from this browser. | Al compartir, tu plan se añade a Planes de la gente, donde otros pueden apoyarlo. Puedes borrarlo después desde este navegador. | 分享后，您的方案会加入“大家做的方案”，其他人可以支持它。之后可在此浏览器中删除。 | Udostępniony plan trafia do „Planów innych”, gdzie można go poprzeć. Możesz go później usunąć z tej przeglądarki.
Shape Chicago is free to use. If it has been useful to you, you can contribute to its running costs. | Shape Chicago es gratuito. Si te ha sido útil, puedes contribuir a sus gastos de funcionamiento. | Shape Chicago 可免费使用。如果它对您有帮助，您可以资助其运营费用。 | Shape Chicago jest bezpłatne. Jeśli Ci się przydało, możesz wesprzeć koszty jego utrzymania.
Please leave out names and contact details. | Por favor, no incluyas nombres ni datos de contacto. | 请勿填写姓名或联系方式。 | Prosimy nie podawać nazwisk ani danych kontaktowych.
Answer a few questions and see which city, county and state programs you likely fit. | Responde unas preguntas y mira para qué programas de la ciudad, el condado y el estado podrías calificar. | 回答几个问题，查看您可能符合哪些市、县和州项目。 | Odpowiedz na kilka pytań i sprawdź, do których programów miasta, hrabstwa i stanu możesz się kwalifikować.
Type an address or a station, or tap the map. | Escribe una dirección o estación, o toca el mapa. | 输入地址或车站，或点击地图。 | Wpisz adres lub stację albo dotknij mapy.
Shape Chicago has no user accounts, advertising networks or cookies. | Shape Chicago no tiene cuentas de usuario, redes publicitarias ni cookies. | Shape Chicago 不设用户账户，不使用广告网络，也不使用 Cookie。 | Shape Chicago nie ma kont użytkowników, sieci reklamowych ani plików cookie.
Plans you save are stored in your own browser. | Los planes que guardas se almacenan en tu propio navegador. | 您保存的方案存储在您自己的浏览器中。 | Zapisane plany są przechowywane w Twojej przeglądarce.
When you finish or share a plan, we store its choices and totals, along with a name if you enter one. | Cuando terminas o compartes un plan, guardamos sus opciones y totales, junto con un nombre si lo escribes. | 您完成或分享方案时，我们会保存其中的选择和总数；如果您填写了名字，也会一并保存。 | Gdy kończysz lub udostępniasz plan, zapisujemy jego wybory i sumy oraz nazwę, jeśli ją podasz.
Address lookups in Zoning and rules search the city’s public records. We do not store the address. | Las búsquedas de direcciones en Zonificación y reglas consultan los registros públicos de la ciudad. No guardamos la dirección. | 在“分区和规定”中查询地址时，会检索市政府的公开记录。我们不保存该地址。 | Wyszukiwanie adresu w sekcji „Strefowanie i przepisy” korzysta z publicznych rejestrów miasta. Nie zapisujemy adresu.
We count page visits, not individual visitors, and we do not sell or share data. | Contamos visitas a las páginas, no visitantes individuales, y no vendemos ni compartimos datos. | 我们只统计页面访问量，不统计个人访客，也不出售或共享数据。 | Liczymy odwiedziny stron, a nie poszczególnych użytkowników, i nie sprzedajemy ani nie udostępniamy danych.
Full privacy policy | Política de privacidad completa | 完整隐私政策 | Pełna polityka prywatności
The terms that apply when you use Shape Chicago. | Los términos que se aplican al usar Shape Chicago. | 使用 Shape Chicago 时适用的条款。 | Warunki obowiązujące podczas korzystania z Shape Chicago.
All results are estimates, not legal, financial or zoning advice. Confirm with the city or a licensed professional before you build, buy or apply. | Todos los resultados son estimaciones, no asesoría legal, financiera ni de zonificación. Confirma con la ciudad o con un profesional autorizado antes de construir, comprar o solicitar. | 所有结果均为估算，不构成法律、财务或分区建议。建造、购买或申请前，请向市政府或持证专业人士确认。 | Wszystkie wyniki są szacunkami, a nie poradą prawną, finansową ani planistyczną. Przed budową, zakupem lub złożeniem wniosku potwierdź je w urzędzie miasta lub u uprawnionego specjalisty.
Shape Chicago is independent. It is not affiliated with the City of Chicago, the CTA, Metra or the Chicago Bears. | Shape Chicago es independiente. No está afiliado a la Ciudad de Chicago, la CTA, Metra ni los Chicago Bears. | Shape Chicago 是独立网站，与芝加哥市政府、CTA、Metra 及芝加哥熊队均无隶属关系。 | Shape Chicago jest niezależne. Nie jest powiązane z miastem Chicago, CTA, Metrą ani Chicago Bears.
Plans you share are public. Do not include anyone’s personal details. | Los planes que compartes son públicos. No incluyas datos personales de nadie. | 您分享的方案是公开的。请勿包含任何人的个人信息。 | Udostępnione plany są publiczne. Nie podawaj niczyich danych osobowych.
Charts are free to use with credit. | Las gráficas son de uso libre si se cita la fuente. | 图表注明出处即可免费使用。 | Z wykresów można korzystać bezpłatnie, podając źródło.
The site is provided as is and may contain errors. By using it, you agree to the full terms below. | El sitio se ofrece tal cual y puede contener errores. Al usarlo, aceptas los términos completos que aparecen abajo. | 本网站按现状提供，可能存在错误。使用本网站即表示您同意以下完整条款。 | Strona jest udostępniana w stanie, w jakim jest, i może zawierać błędy. Korzystając z niej, akceptujesz pełne warunki poniżej.
Full terms of use | Términos de uso completos | 完整使用条款 | Pełne warunki użytkowania
Where each stadium would stand | Dónde estaría cada estadio | 每座球场的位置 | Gdzie stanąłby każdy stadion
South Shore Line | South Shore Line | South Shore Line铁路 | South Shore Line
Metra and the South Shore Line | Metra y la South Shore Line | Metra和South Shore Line铁路 | Metra i South Shore Line
Next tab | Pasos | 步骤 | Kroki
Exempt from property tax (public, church, school…) | Exento de impuesto predial (público, iglesia, escuela…) | 免房产税（公共、教会、学校等） | Zwolnione z podatku (publiczne, kościół, szkoła…)
Early voting is open downtown | La votación anticipada está abierta en el centro | 市中心提前投票已开放 | Wczesne głosowanie trwa w śródmieściu
Early voting is open in every ward | La votación anticipada está abierta en todos los distritos | 各选区提前投票已开放 | Wczesne głosowanie trwa w każdym okręgu
Polls are open today, 6 a.m. to 7 p.m. | Las urnas abren hoy de 6 a. m. a 7 p. m. | 今天投票，早6点至晚7点 | Lokale są dziś otwarte od 6 do 19
The runoff, if there is one, is April 6 | La segunda vuelta, si la hay, es el 6 de abril | 如有决选，日期为4月6日 | Ewentualna druga tura: 6 kwietnia
Compare them, then vote | Compáralos y vota | 先对比，再投票 | Porównaj i zagłosuj
The claims about stadiums: | Lo que se dice de los estadios: | 关于球场的说法： | Twierdzenia o stadionach:
¾ mile from the stadium | A ¾ de milla del estadio | 距球场¾英里 | ¾ mili od stadionu
1 mile from the stadium | A 1 milla del estadio | 距球场1英里 | 1 mila od stadionu
5 miles from the stadium | A 5 millas del estadio | 距球场5英里 | 5 mil od stadionu
½ mile from the stadium | A ½ milla del estadio | 距球场½英里 | ½ mili od stadionu
Parking lots. Bigger dots hold more cars | Estacionamientos. Los puntos grandes tienen más cupo | 停车场。点越大，车位越多 | Parkingi. Większe kropki mieszczą więcej aut
Blocks with homes. Bigger dots have more | Cuadras con viviendas. Los puntos grandes tienen más | 有住房的街区。点越大，住房越多 | Kwartały z mieszkaniami. Większe kropki mają ich więcej
Train stations | Estaciones de tren | 火车站 | Stacje kolejowe
Where more people dropped pins | Donde más personas pusieron pines | 更多人放图钉的地方 | Gdzie więcej osób wbiło pinezki
Fans on trains | Aficionados en tren | 乘火车的球迷 | Kibice w pociągach
Fans in cars | Aficionados en auto | 开车的球迷 | Kibice w samochodach
Game-day trains | Trenes del día del partido | 比赛日列车 | Pociągi w dniu meczu
Game-day traffic | Tráfico del día del partido | 比赛日交通 | Ruch w dniu meczu
Moving | Fluye | 畅通 | Płynny
Busy | Cargado | 繁忙 | Duży
Full | Lleno | 饱和 | Pełny
Far over full | Muy saturado | 严重超载 | Mocno przeciążony
A stadium today, at the same scale | Un estadio actual, a la misma escala | 现有球场，同一比例 | Dzisiejszy stadion w tej samej skali
Buildings under the stadium | Edificios bajo el estadio | 球场占用的建筑 | Budynki pod stadionem
Land big enough for a stadium | Terreno suficiente para un estadio | 足够建球场的土地 | Teren wystarczający na stadion
Each dot is a new building | Cada punto es un edificio nuevo | 每个点是一栋新建筑 | Każda kropka to nowy budynek
The year each building went up | El año en que se construyó cada edificio | 每栋建筑的建成年份 | Rok budowy każdego budynku
Year unknown | Año desconocido | 年份不详 | Rok nieznany
Old photo. Tap to see it | Foto antigua. Toca para verla | 老照片，点击查看 | Stare zdjęcie. Dotknij, by zobaczyć
The shop | El local | 店铺 | Sklep
Cars, in proportion | Autos, en proporción | 汽车，按比例 | Samochody, proporcjonalnie
People, in proportion | Personas, en proporción | 行人，按比例 | Ludzie, proporcjonalnie
Pick a neighborhood to see its addresses. | Elige un barrio para ver sus direcciones. | 选择社区查看地址。 | Wybierz dzielnicę, by zobaczyć adresy.
Each dot is one approval | Cada punto es una aprobación | 每个点是一次批准 | Każda kropka to jedna zgoda
Each circle is one approval. Bigger circle, more homes | Cada círculo es una aprobación. Más grande, más viviendas | 每个圆是一次批准。圆越大，住房越多 | Każde koło to jedna zgoda. Większe koło, więcej mieszkań
Neighborhoods in the text | Barrios del texto | 文中提到的社区 | Dzielnice z tekstu
Each dot is a building torn down. Its color is what’s there now. | Cada punto es un edificio demolido. El color muestra qué hay ahora. | 每个点是一栋被拆的建筑，颜色表示现状。 | Każda kropka to wyburzony budynek. Kolor pokazuje, co jest tam teraz.
Buildings standing today | Edificios en pie hoy | 现存建筑 | Budynki stojące dziś
The lot you tapped | El lote que tocaste | 你点的地块 | Wskazana działka
Your plan | Tu plan | 你的方案 | Twój plan
A line you added | Una línea que agregaste | 你添加的线路 | Dodana linia
A bus lane | Un carril de autobús | 公交专用道 | Buspas
Its stops | Sus paradas | 停靠站 | Przystanki
A 10-minute walk around each stop | A 10 minutos a pie de cada parada | 每站步行10分钟范围 | 10 minut pieszo od przystanku
Trips here get 2 to 15 minutes faster | Los viajes aquí son de 2 a 15 minutos más rápidos | 这里的行程快2到15分钟 | Przejazdy stąd szybsze o 2 do 15 minut
Trips here get slower | Los viajes aquí son más lentos | 这里的行程变慢 | Przejazdy stąd wolniejsze
Places you can reach today | Lugares a los que llegas hoy | 今天能到达的地方 | Miejsca osiągalne dziś
Only with your plan | Solo con tu plan | 仅有你的方案时 | Tylko z Twoim planem
The project that saves you the most time | El proyecto que te ahorra más tiempo | 最省时间的项目 | Projekt, który oszczędza najwięcej czasu
Stations. Bigger ones have more than one line | Estaciones. Las grandes tienen más de una línea | 车站。较大的有多条线路 | Stacje. Większe mają więcej niż jedną linię
Bus routes | Rutas de autobús | 公交线路 | Trasy autobusów
1,000 to 50,000 or more people a square mile | De 1,000 a 50,000 o más personas por milla cuadrada | 每平方英里1000至50000人以上 | Od 1000 do ponad 50 000 osób na milę kw.
1,000 to 50,000 or more jobs a square mile | De 1,000 a 50,000 o más empleos por milla cuadrada | 每平方英里1000至50000个以上工作岗位 | Od 1000 do ponad 50 000 miejsc pracy na milę kw.
Buildings today | Edificios actuales | 现有建筑 | Dzisiejsze budynki
New buildings | Edificios nuevos | 新建筑 | Nowe budynki
Tinted ground: zoned for that height | Suelo con color: zonificado para esa altura | 着色地面：已划定该高度 | Barwne tło: plan na taką wysokość
Offices turned into homes | Oficinas convertidas en viviendas | 办公楼改住房 | Biura zamienione na mieszkania
New two-flat on a vacant lot | Edificio nuevo de dos viviendas en un lote vacío | 空地上新建的两户楼 | Nowy dom na dwa mieszkania na pustej działce
New two-flat on a city-owned lot | Edificio nuevo de dos viviendas en un lote de la ciudad | 市有地上新建的两户楼 | Nowy dom na dwa mieszkania na działce miejskiej
Big project. Tap for its plan | Proyecto grande. Toca para ver su plan | 大型项目，点击看规划 | Duży projekt. Dotknij, by zobaczyć plan
Its buildings | Sus edificios | 该项目的建筑 | Jego budynki
Couldn’t be built today | Hoy no se podría construir | 如今不能建 | Dziś nie wolno by zbudować
Show buildings that couldn’t be built today | Mostrar edificios que hoy no se podrían construir | 显示如今不能建的建筑 | Pokaż budynki, których dziś nie wolno by zbudować
Ward has zoned its share | El distrito ya zonificó su parte | 选区已完成其份额 | Okręg zaplanował swoją część
Ward hasn’t yet | El distrito aún no | 选区尚未完成 | Okręg jeszcze nie
On the maps: what each neighborhood, main street and station is zoned for | En los mapas: la zonificación de cada barrio, avenida y estación | 地图上：各社区、主街和车站的分区 | Na mapach: plan dla każdej dzielnicy, głównej ulicy i stacji
L station, nothing new | Estación del L, sin cambios | 轻轨L车站，无变化 | Stacja L, bez zmian
Stations with new zoning around them | Estaciones con zonificación nueva alrededor | 周边有新分区的车站 | Stacje z nowym planem wokół
Main streets with new zoning | Avenidas con zonificación nueva | 有新分区的主街 | Główne ulice z nowym planem
""")
R = [
 Q('The next one is {}', 'El próximo es el {1}', '下一场是{1}', 'Następna: {1}'),
 Q('Unions with city workers have given {} so far. Contracts with 30 city trade unions run out June 30.', 'Los sindicatos con trabajadores de la ciudad han dado {1} hasta ahora. Los contratos con 30 sindicatos de oficios vencen el 30 de junio.', '有市府员工的工会迄今已捐{1}。市府与30个行业工会的合同6月30日到期。', 'Związki zrzeszające pracowników miasta dały dotąd {1}. Umowy z 30 związkami branżowymi kończą się 30 czerwca.'),
 P('See all 61 givers that deal with City Hall', 'Ver los #1 donantes que tratan con el Ayuntamiento', '查看与市政厅有往来的全部#1个捐款方', 'Zobacz wszystkich #1 darczyńców powiązanych z Ratuszem'),
 P('Pick 1 of 14', 'Elige #1 de #2', '#2选#1', 'Wybierz #1 z #2'),
 P('3 on your ballot', '#1 en tu boleta', '你的选票上有#1个', '#1 na Twojej karcie'),
 P('3, and maybe 2 more', '#1, y quizá #2 más', '#1个，可能还有#2个', '#1, a może jeszcze #2'),
 P('3 for the whole city', '#1 para toda la ciudad', '全市共#1个', '#1 dla całego miasta'),
 Q(', last read {}. Distances are straight lines.', ', leído por última vez el {1}. Las distancias son en línea recta.', '，上次查看于{1}。距离为直线距离。', ', ostatnio czytane {1}. Odległości w linii prostej.'),
 P('Meet the 14 running for mayor ›', 'Conoce a los #1 que compiten por la alcaldía ›', '认识#1位市长候选人 ›', 'Poznaj #1 kandydatów na burmistrza ›'),
 P('See the other 9', 'Ver las otras #1', '查看其余#1项', 'Zobacz pozostałe #1'),
 Q('Rides: federal monthly count through {}, checked every morning · yearly totals through 2025 · projects checked {}', 'Viajes: conteo federal mensual hasta {1}, revisado cada mañana · totales anuales hasta 2025 · proyectos revisados el {2}', '乘次：联邦月度统计至{1}，每天早上核对 · 年度总数至2025年 · 项目核对于{2}', 'Przejazdy: federalne dane miesięczne do {1}, sprawdzane co rano · sumy roczne do 2025 r. · projekty sprawdzono {2}'),
 P('CTA, Metra and Pace together, in millions. Against 2019, CTA is back to 70%, Pace buses to 67% and Metra to 62%.', 'CTA, Metra y Pace juntos, en millones. Frente a 2019, la CTA está al #2, los autobuses Pace al #3 y Metra al #4.', 'CTA、Metra和Pace合计，单位百万。与2019年相比，CTA恢复到#2，Pace公交#3，Metra #4。', 'CTA, Metra i Pace razem, w milionach. Względem 2019 r. CTA wróciło do #2, autobusy Pace do #3, a Metra do #4.'),
 Q('Budget: {}.', 'Presupuesto: {1}.', '预算：{1}。', 'Budżet: {1}.'),
 P('All together, serious injuries are down 28% since 2019. These are counts, so more people riding would raise them too.', 'En total, los heridos graves bajaron #1 desde #2. Son conteos, así que más ciclistas también los suben.', '总体上，重伤人数自#2年以来下降#1。这是计数，骑行人数增加也会推高它。', 'Łącznie ciężkich obrażeń jest o #1 mniej niż w #2 r. To liczby bezwzględne, więc rosną też, gdy jeździ więcej osób.'),
 P('All together, serious injuries are up 28% since 2019. These are counts, so more people riding would raise them too.', 'En total, los heridos graves subieron #1 desde #2. Son conteos, así que más ciclistas también los suben.', '总体上，重伤人数自#2年以来上升#1。这是计数，骑行人数增加也会推高它。', 'Łącznie ciężkich obrażeń jest o #1 więcej niż w #2 r. To liczby bezwzględne, więc rosną też, gdy jeździ więcej osób.'),
 Q('Nearest: {}, {#} miles', 'Más cercano: {1}, a {2} millas', '最近：{1}，{2}英里', 'Najbliżej: {1}, {2} mil'),
 P('8 to 2,580. Each shade is 10 wards', 'De #1 a #2. Cada tono son #3 distritos', '#1至#2。每种深浅为#3个选区', 'Od #1 do #2. Każdy odcień to #3 okręgów'),
 P('8 to 2,580', 'De #1 a #2', '#1至#2', 'Od #1 do #2'),
 P('0% to 45% of plans', 'De #1 a #2 de los planes', '#1至#2的方案', 'Od #1 do #2 planów'),
 P('460 of 1,153', '#1 de #2', '#2中的#1', '#1 z #2'),
 Q('An example. Ward {#} · {}', 'Un ejemplo. Distrito {1} · {2}', '示例。第{1}选区 · {2}', 'Przykład. Okręg {1} · {2}'),
 P('1 home allowed. 3 there now.', '#1 vivienda permitida. Hoy hay #2.', '允许#1套住房。现有#2套。', 'Dozwolone mieszkania: #1. Obecnie: #2.'),
 P('14 homes allowed. 3 there now.', '#1 viviendas permitidas. Hoy hay #2.', '允许#1套住房。现有#2套。', 'Dozwolone mieszkania: #1. Obecnie: #2.'),
 P('1 home allowed. None there now.', '#1 vivienda permitida. Hoy no hay ninguna.', '允许#1套住房。现无住房。', 'Dozwolone mieszkania: #1. Obecnie brak.'),
 P('14 homes allowed. None there now.', '#1 viviendas permitidas. Hoy no hay ninguna.', '允许#1套住房。现无住房。', 'Dozwolone mieszkania: #1. Obecnie brak.'),
 P('1 home allowed.', '#1 vivienda permitida.', '允许#1套住房。', 'Dozwolone mieszkania: #1.'),
 P('14 homes allowed.', '#1 viviendas permitidas.', '允许#1套住房。', 'Dozwolone mieszkania: #1.'),
 P('About 372 homes allowed. 3 there now.', 'Unas #1 viviendas permitidas. Hoy hay #2.', '约允许#1套住房。现有#2套。', 'Dozwolone mieszkania: ok. #1. Obecnie: #2.'),
 P('About 372 homes allowed. None there now.', 'Unas #1 viviendas permitidas. Hoy no hay ninguna.', '约允许#1套住房。现无住房。', 'Dozwolone mieszkania: ok. #1. Obecnie brak.'),
 P('About 372 homes allowed.', 'Unas #1 viviendas permitidas.', '约允许#1套住房。', 'Dozwolone mieszkania: ok. #1.'),
 Q('{#} home allowed on a standard lot.{}', '{1} vivienda permitida en un lote estándar.{2}', '标准地块允许{1}套住房。{2}', 'Dozwolone mieszkania na typowej działce: {1}.{2}'),
 Q('{#} homes allowed on a standard lot.{}', '{1} viviendas permitidas en un lote estándar.{2}', '标准地块允许{1}套住房。{2}', 'Dozwolone mieszkania na typowej działce: {1}.{2}'),
 P('Today’s rules leave room for 3 more.', 'Las reglas actuales permiten #1 más.', '现行规则还可再建#1套。', 'Dzisiejsze przepisy pozwalają na #1 więcej.'),
 P('We don’t have this lot’s real size, so for a building this tall that’s only a guess.', 'No tenemos el tamaño real del lote, así que para un edificio tan alto es solo una suposición.', '我们没有这块地的实际面积，对这么高的楼只能是猜测。', 'Nie mamy rzeczywistej wielkości działki, więc przy tak wysokim budynku to tylko przypuszczenie.'),
 P('We don’t have this lot’s size, so this is for 3,125 sq ft.', 'No tenemos el tamaño de este lote, así que esto es para #1 pies cuadrados.', '我们没有这块地的面积，此为按#1平方英尺计算。', 'Nie mamy wielkości tej działki, więc liczymy dla #1 stóp kw.'),
 P('The rule here is one home for every 1,000 sq ft of lot.', 'La regla aquí es una vivienda por cada #1 pies cuadrados de lote.', '这里的规则是每#1平方英尺土地一套住房。', 'Zasada: jedno mieszkanie na każde #1 stóp kw. działki.'),
 P('2 stories', '#1 pisos', '#1层', '#1 kondygnacje'),
 P('1 story', '#1 piso', '#1层', '#1 kondygnacja'),
 Q('{}, City Hall, Council Chamber', '{1}, Ayuntamiento, sala del Concejo', '{1}，市政厅，议事厅', '{1}, Ratusz, sala obrad'),
 Q('{}, City Hall, Room {}', '{1}, Ayuntamiento, sala {2}', '{1}，市政厅{2}室', '{1}, Ratusz, pokój {2}'),
 Q('Monday, {}', 'Lunes, {1}', '周一，{1}', 'Poniedziałek, {1}'),
 Q('Tuesday, {}', 'Martes, {1}', '周二，{1}', 'Wtorek, {1}'),
 Q('Wednesday, {}', 'Miércoles, {1}', '周三，{1}', 'Środa, {1}'),
 Q('Thursday, {}', 'Jueves, {1}', '周四，{1}', 'Czwartek, {1}'),
 Q('Friday, {}', 'Viernes, {1}', '周五，{1}', 'Piątek, {1}'),
 P('One vote per person a day. 26 votes so far.', 'Un voto por persona al día. #1 votos hasta ahora.', '每人每天一票。迄今共#1票。', 'Jeden głos na osobę dziennie. Dotąd głosów: #1.'),
 P('One vote per person a day. 1 vote so far.', 'Un voto por persona al día. #1 voto hasta ahora.', '每人每天一票。迄今共#1票。', 'Jeden głos na osobę dziennie. Dotąd głosów: #1.'),
 Q('From the public feeds of {}. We check them through the day, and stories stay for about six weeks. They’re picked by keywords, so a few misses get through.', 'De los canales públicos de {1}. Los revisamos durante el día y las noticias quedan unas seis semanas. Se eligen por palabras clave, así que se cuelan algunas que no van.', '来自{1}的公开订阅源。我们全天检查，新闻保留约六周。按关键词挑选，难免有几条不相关。', 'Z publicznych kanałów: {1}. Sprawdzamy je w ciągu dnia, a artykuły zostają około sześciu tygodni. Wybieramy je po słowach kluczowych, więc zdarzają się pomyłki.'),
]
