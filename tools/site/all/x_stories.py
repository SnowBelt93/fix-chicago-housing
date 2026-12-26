"""Stories (/stories/, /stories/shops/, /stories/approved/, the pictures on /stories/two-flats/) and the home page's new parts."""
from i18n_re import P, Q, rows
T = rows('''
Questions we answered ourselves, from the city’s own records. | Preguntas que respondimos nosotros mismos, con los registros de la ciudad. | 我们用市政府记录自己解答的问题。 | Pytania, na które odpowiedzieliśmy sami, na podstawie miejskich danych.
Fourteen people are running. We sorted their money by who gave it, then checked who also deals with City Hall. | Hay catorce candidatos. Ordenamos su dinero por quién lo dio y luego revisamos quién trata también con el Ayuntamiento. | 14人参选。我们按捐款方整理其资金，再核查谁同时与市政厅有往来。 | Startuje czternaście osób. Podzieliliśmy ich pieniądze według darczyńców i sprawdziliśmy, kto ma też sprawy z ratuszem.
Follow the money | Sigue el dinero | 追踪资金 | Prześledź pieniądze
Why is the shop downstairs empty? | ¿Por qué está vacío el local de abajo? | 楼下的店铺为什么空着？ | Dlaczego lokal na dole stoi pusty?
Why is the shop downstairs empty? · Shape Chicago | ¿Por qué está vacío el local de abajo? · Shape Chicago | 楼下的店铺为什么空着？ · Shape Chicago | Dlaczego lokal na dole stoi pusty? · Shape Chicago
We checked 350 new apartment buildings with a shop on the ground floor. 78 have no business today, and more traffic doesn’t help. | Revisamos 350 edificios nuevos de apartamentos con local en la planta baja. 78 no tienen negocio hoy, y más tráfico no ayuda. | 我们查了350栋底层带店铺的新公寓楼。78栋如今没有商家，车流多也没用。 | Sprawdziliśmy 350 nowych budynków mieszkalnych z lokalem na parterze. W 78 nie ma dziś żadnej firmy, a większy ruch nie pomaga.
Which building would you pick? | ¿Qué edificio elegirías? | 你会选哪栋楼？ | Który budynek byś wybrał?
398 housing plans got a yes. What happened next? | 398 planes de vivienda recibieron un sí. ¿Qué pasó después? | 398个住房方案获批。后来呢？ | 398 planów mieszkaniowych dostało zgodę. Co było dalej?
We followed every one from the City Council’s vote to the building site. 111 have nothing to show for it. | Seguimos cada uno desde el voto del Concejo Municipal hasta la obra. 111 no tienen nada que mostrar. | 我们从市议会表决一路跟到工地。111个毫无动静。 | Prześledziliśmy każdy od głosowania Rady Miasta po plac budowy. W 111 przypadkach nic nie powstało.
Follow them down the page | Síguelos por la página | 往下看它们的去向 | Prześledź je w dół strony
3,265 small apartment buildings came down in ten years. We checked what stands on every lot now. | En diez años se demolieron 3,265 edificios pequeños de apartamentos. Revisamos qué hay hoy en cada lote. | 十年拆了3265栋小公寓楼。我们查了每块地现在的样子。 | W dziesięć lat wyburzono 3265 małych kamienic. Sprawdziliśmy, co dziś stoi na każdej działce.
A two-flat between its neighbors on a Chicago block | Un two-flat entre sus vecinos en una cuadra de Chicago | 芝加哥街区里夹在邻楼之间的两层公寓楼 | Two-flat między sąsiednimi domami na chicagowskiej ulicy
The same block with an empty lot where the two-flat stood | La misma cuadra con un lote vacío donde estaba el two-flat | 同一街区，原来的两层公寓楼处成了空地 | Ta sama ulica z pustą działką w miejscu two-flatu
The same block with one large new house where the two-flat stood | La misma cuadra con una casa nueva y grande donde estaba el two-flat | 同一街区，原处建起一栋大独栋 | Ta sama ulica z jednym dużym nowym domem w miejscu two-flatu
The same block with a new apartment building where the two-flat stood | La misma cuadra con un edificio nuevo de apartamentos donde estaba el two-flat | 同一街区，原处建起新公寓楼 | Ta sama ulica z nowym budynkiem mieszkalnym w miejscu two-flatu
What replaced them | Qué los reemplazó | 取而代之的是什么 | Co je zastąpiło
See each outcome | Ver cada resultado | 查看各种结果 | Zobacz każdy wynik
Map of every two- to four-flat torn down since 2013. Pick a neighborhood from the list to read its numbers. | Mapa de cada edificio de dos a cuatro viviendas demolido desde 2013. Elige un barrio de la lista para leer sus cifras. | 2013年以来拆除的每栋二至四户楼地图。从列表选社区查看数字。 | Mapa wszystkich budynków z 2–4 mieszkaniami wyburzonych od 2013 r. Wybierz dzielnicę z listy, by zobaczyć liczby.
Play the years | Reproducir los años | 播放各年 | Odtwórz lata
Hundreds of Chicago’s new apartment buildings came with a shop on the ground floor. We checked 350 of them. 78 have no business today. | Cientos de edificios nuevos de Chicago se hicieron con un local en la planta baja. Revisamos 350. 78 no tienen negocio hoy. | 芝加哥有数百栋新公寓楼底层带店铺。我们查了350栋，78栋如今没有商家。 | Setki nowych budynków w Chicago mają lokal na parterze. Sprawdziliśmy 350. W 78 nie ma dziś żadnej firmy.
Two identical apartment buildings with ground-floor shops. Cars pass one. People walk by the other. | Dos edificios idénticos con locales en la planta baja. Por uno pasan autos. Por el otro camina gente. | 两栋相同的底商公寓楼。一栋前车来车往，另一栋前人来人往。 | Dwa jednakowe budynki z lokalami na parterze. Obok jednego jeżdżą auta, obok drugiego chodzą ludzie.
You’re opening a shop. Which building do you want? | Vas a abrir una tienda. ¿Qué edificio quieres? | 你要开店，选哪栋楼？ | Otwierasz sklep. Który budynek wybierasz?
The one on the busy street | El de la calle con mucho tráfico | 车流大的街上那栋 | Ten przy ruchliwej ulicy
More cars go by every day | Pasan más autos cada día | 每天经过的车更多 | Codziennie mija go więcej aut
The one with people around | El que tiene gente alrededor | 周围人多的那栋 | Ten, wokół którego są ludzie
More neighbors and workers nearby | Más vecinos y trabajadores cerca | 附近居民和上班族更多 | Więcej sąsiadów i pracujących w pobliżu
Good pick. People beat cars. | Buena elección. La gente vale más que los autos. | 选得好。人比车重要。 | Dobry wybór. Ludzie wygrywają z autami.
That’s what most of us would guess. | Es lo que casi todos pensaríamos. | 大多数人都会这么猜。 | Tak pomyślałaby większość z nas.
With the most people nearby, 10% of the shops are empty. On the busiest streets, 34% are. | Donde hay más gente cerca, el 10 % de los locales está vacío. En las calles con más tráfico, el 34 %. | 附近人最多的店铺空置10%；车流最大的街上空置34%。 | Tam, gdzie w pobliżu jest najwięcej ludzi, pustych jest 10% lokali. Przy najruchliwszych ulicach 34%.
Traffic doesn’t fill a shop | El tráfico no llena un local | 车流填不满店铺 | Ruch aut nie zapełnia lokalu
We put all 350 shops into four equal groups, from the quietest streets to the busiest. The busiest have the most empty ones. | Dividimos los 350 locales en cuatro grupos iguales, de las calles más tranquilas a las de más tráfico. Las de más tráfico tienen más locales vacíos. | 我们把350家店铺平均分成四组，从最安静的街到最繁忙的街。最繁忙的空铺最多。 | Podzieliliśmy 350 lokali na cztery równe grupy, od najspokojniejszych ulic po najruchliwsze. Przy najruchliwszych jest najwięcej pustych.
No business today | Sin negocio hoy | 如今没有商家 | Dziś bez firmy
Business open | Negocio abierto | 正在营业 | Działa firma
Every shop as a dot, in four groups by traffic. The share with no business is under each group. | Cada local es un punto, en cuatro grupos por tráfico. Debajo de cada grupo está la proporción sin negocio. | 每家店铺一个点，按车流分四组。各组下方是无商家的比例。 | Każdy lokal to kropka, w czterech grupach według ruchu. Pod grupą podano udział bez firmy.
Fewest cars | Menos autos | 车最少 | Najmniej aut
Most cars | Más autos | 车最多 | Najwięcej aut
cars a day | autos al día | 辆车/天 | aut dziennie
neighbors within a 5-minute walk | vecinos a 5 minutos a pie | 名居民在步行5分钟内 | sąsiadów w odległości 5 minut pieszo
We found no business license here since the building went up in 2022. | No encontramos ninguna licencia comercial aquí desde que se construyó el edificio en 2022. | 自2022年建成以来，这里没有查到营业执照。 | Od wybudowania w 2022 r. nie znaleźliśmy tu żadnej licencji.
Western and Carmen | Western y Carmen | Western 与 Carmen 路口 | Western i Carmen
People nearby do | La gente cercana sí | 附近的人才行 | Zapełniają go ludzie z okolicy
Now the same shops, grouped by how many people live, work or catch a train or bus close by. The empty ones pile up where there are few. It’s a pattern, not proof: rent and size matter too. | Ahora los mismos locales, según cuánta gente vive, trabaja o toma el tren o autobús cerca. Los vacíos se acumulan donde hay poca. Es un patrón, no una prueba: también importan la renta y el tamaño. | 还是这些店铺，改按附近居住、工作和乘车的人数分组。人少的地方空铺集中。这是规律，不是证明：租金和面积也有影响。 | Te same lokale według tego, ile osób mieszka, pracuje lub wsiada do pociągu czy autobusu w pobliżu. Puste skupiają się tam, gdzie ludzi jest mało. To prawidłowość, nie dowód: liczą się też czynsz i metraż.
The same shops in four groups by people nearby. The share with no business is under each group. | Los mismos locales en cuatro grupos por gente cercana. Debajo está la proporción sin negocio. | 同样的店铺按附近人数分四组。各组下方是无商家的比例。 | Te same lokale w czterech grupach według liczby ludzi w pobliżu. Pod grupą podano udział bez firmy.
Fewest people | Menos gente | 人最少 | Najmniej ludzi
Most people | Más gente | 人最多 | Najwięcej ludzi
Broadway near Belmont | Broadway cerca de Belmont | Belmont 附近的 Broadway | Broadway przy Belmont
A quarter of the cars, nearly three times the neighbors. A restaurant took the space. | Una cuarta parte de los autos, casi el triple de vecinos. Un restaurante ocupó el local. | 车流只有四分之一，居民近三倍。一家餐馆租下了这里。 | Ćwierć aut, prawie trzy razy więcej sąsiadów. Lokal zajęła restauracja.
So why do we keep building them? | ¿Entonces por qué los seguimos construyendo? | 那为什么还在继续建？ | Czemu więc wciąż je budujemy?
Mostly because the zoning says so. Here is what the rules call for at the 350 addresses today. | Sobre todo porque lo dice la zonificación. Esto piden hoy las reglas en las 350 direcciones. | 主要是分区规定要求。以下是这350个地址目前的要求。 | Głównie dlatego, że tak każą przepisy. Oto, czego wymagają dziś pod tymi 350 adresami.
need a shop, or a special exception | exigen un local o una excepción especial | 必须有店铺，或需特别许可 | wymaga lokalu albo specjalnego wyjątku
follow rules written for that one project | siguen reglas escritas para ese proyecto | 遵循为该项目单独制定的规定 | podlega zasadom napisanym dla tego projektu
allow homes on the ground floor | permiten viviendas en la planta baja | 允许底层住宅 | dopuszcza mieszkania na parterze
The rule is loosening. Since 2025, owners can ask to turn an empty shop into a home | La regla se está flexibilizando. Desde 2025, los dueños pueden pedir convertir un local vacío en vivienda | 规定正在放宽。2025年起，业主可申请把空铺改为住宅， | Przepis się luzuje. Od 2025 r. właściciele mogą wnioskować o zamianę pustego lokalu na mieszkanie
without a public hearing | sin audiencia pública | 无需公开听证 | bez publicznego wysłuchania
. In October, the Metropolitan Planning Council said the shop | . En octubre, el Metropolitan Planning Council dijo que el local | 。10月，Metropolitan Planning Council 表示店铺 | . W październiku Metropolitan Planning Council uznała, że lokal
should be optional near transit | debería ser opcional cerca del transporte | 在公交附近应可选建 | powinien być opcjonalny przy transporcie
How’s your neighborhood doing? | ¿Cómo va tu barrio? | 你的社区怎么样？ | Jak wypada Twoja dzielnica?
None today | Ninguno hoy | 如今没有 | Dziś brak
Never had one | Nunca tuvo | 从未有过 | Nigdy nie było
The one we checked has a business. | El que revisamos tiene un negocio. | 我们查的这一家有商家。 | W sprawdzonym lokalu działa firma.
A business is open | Hay un negocio abierto | 有商家营业 | Działa tu firma
Had a business, none today | Tuvo un negocio, hoy no | 曾有商家，如今没有 | Była firma, dziś brak
We found no business, ever | No encontramos ningún negocio, nunca | 从未查到商家 | Nigdy nie znaleźliśmy tu firmy
No traffic count | Sin conteo de tráfico | 无车流统计 | Brak pomiaru ruchu
See what your block requires | Mira qué exige tu cuadra | 看看你的街区有何要求 | Zobacz, czego wymaga Twoja ulica
Map of the buildings. The list beside it says the same. | Mapa de los edificios. La lista de al lado dice lo mismo. | 楼房地图。旁边的列表内容相同。 | Mapa budynków. Lista obok podaje to samo.
Next story | Siguiente reportaje | 下一篇 | Następny reportaż
398 yes votes. Where are the homes? | 398 votos a favor. ¿Dónde están las viviendas? | 398次赞成表决。房子在哪？ | 398 zgód. Gdzie są mieszkania?
Shops with no business, by cars and by people | Locales sin negocio, por autos y por gente | 无商家店铺，按车流和人数 | Lokale bez firmy, według aut i ludzi
No business | Sin negocio | 无商家 | Bez firmy
Cars: quietest quarter | Autos: el cuarto más tranquilo | 车流：最安静的四分之一 | Auta: najspokojniejsza ćwiartka
Cars: second | Autos: segundo | 车流：第二组 | Auta: druga
Cars: third | Autos: tercero | 车流：第三组 | Auta: trzecia
Cars: busiest quarter | Autos: el cuarto con más tráfico | 车流：最繁忙的四分之一 | Auta: najruchliwsza ćwiartka
People: fewest | Gente: menos | 人数：最少 | Ludzie: najmniej
People: second | Gente: segundo | 人数：第二组 | Ludzie: druga grupa
People: third | Gente: tercero | 人数：第三组 | Ludzie: trzecia grupa
People: most | Gente: más | 人数：最多 | Ludzie: najwięcej
By neighborhood | Por barrio | 按社区 | Według dzielnicy
Every building | Todos los edificios | 每栋楼 | Każdy budynek
The buildings. | Los edificios. | 楼房。 | Budynki.
New-construction permits from 2014 through 2023 that name both homes and a shop, store, restaurant or commercial space, for buildings the city lists as finished. We checked them against Cook County’s 2022 building outlines and left out one that was never built. | Permisos de obra nueva de 2014 a 2023 que mencionan viviendas y un local, tienda, restaurante o espacio comercial, en edificios que la ciudad da por terminados. Los comparamos con los contornos de edificios de 2022 del condado de Cook y quitamos uno que nunca se construyó. | 2014至2023年同时注明住房和店铺、餐馆或商业空间的新建许可，且市政府列为已完工。我们与库克县2022年建筑轮廓核对，剔除了一栋从未建成的。 | Pozwolenia na nowe budynki z lat 2014–2023 wymieniające mieszkania oraz sklep, restaurację lub lokal, dla budynków uznanych przez miasto za ukończone. Porównaliśmy je z obrysami budynków hrabstwa Cook z 2022 r. i pominęliśmy jeden, który nie powstał.
A business is open. | Hay un negocio abierto. | 有商家营业。 | Działa firma.
An active city business license at the address, inside the building’s outline or around its corner, or a business shown there on OpenStreetMap. Licenses for home businesses and upstairs units don’t count. | Una licencia comercial vigente en la dirección, dentro del contorno del edificio o a la vuelta de la esquina, o un negocio que aparece ahí en OpenStreetMap. No cuentan las licencias de negocios en casa ni de unidades de arriba. | 该地址、楼房轮廓内或转角处有有效营业执照，或 OpenStreetMap 标有商家。居家生意和楼上单元的执照不计。 | Ważna miejska licencja pod adresem, w obrysie budynku lub za rogiem, albo firma widoczna w OpenStreetMap. Licencje na działalność domową i lokale na piętrach się nie liczą.
No business today. | Sin negocio hoy. | 如今没有商家。 | Dziś bez firmy.
None of those as of December 2026. 59 of the 78 never had one that we could find. Some offices, clinics and nonprofits need no city license, so a few of these spaces may be in use. We checked every one a second time and moved the ones we could see were open. | Nada de eso a diciembre de 2026. En 59 de los 78 nunca encontramos uno. Algunas oficinas, clínicas y organizaciones no necesitan licencia, así que unos pocos locales podrían estar en uso. Los revisamos todos por segunda vez y movimos los que vimos abiertos. | 截至2026年12月均无上述情况。78家中有59家从未查到商家。部分办公室、诊所和非营利机构无需执照，因此少数空间可能在使用。我们逐一复查，把看到营业的移出。 | Nic takiego w grudniu 2026 r. W 59 z 78 nigdy niczego nie znaleźliśmy. Część biur, przychodni i organizacji nie potrzebuje licencji, więc kilka lokali może być w użyciu. Każdy sprawdziliśmy ponownie i przenieśliśmy te, które działały.
Left out. | Lo que quitamos. | 未计入。 | Pominięte.
Nine buildings where the only license could belong to the place next door. | Nueve edificios donde la única licencia podría ser del local de al lado. | 九栋楼的唯一执照可能属于隔壁。 | Dziewięć budynków, gdzie jedyna licencja mogła należeć do sąsiada.
Cars. | Autos. | 车流。 | Auta.
The state’s newest count for the busiest street the building faces, not counting expressways. Side streets with no state count are at the low end. | El conteo estatal más reciente de la calle con más tráfico frente al edificio, sin contar autopistas. Las calles laterales sin conteo van en el extremo bajo. | 州政府对楼房所临最繁忙街道的最新统计，不含高速。没有统计的小街归入最低组。 | Najnowszy pomiar stanowy dla najruchliwszej ulicy przy budynku, bez autostrad. Boczne ulice bez pomiaru są w najniższej grupie.
People. | Gente. | 人数。 | Ludzie.
Residents and jobs within a quarter mile, plus riders at the CTA stations and bus stops nearby. The bus stop counts are from 2012, the last the CTA published by stop. | Residentes y empleos a un cuarto de milla, más los pasajeros de las estaciones y paradas de la CTA cercanas. Los conteos por parada son de 2012, los últimos que publicó la CTA. | 四分之一英里内的居民和工作岗位，加上附近 CTA 车站和公交站的乘客。公交站数据为2012年，是 CTA 最后一次按站公布。 | Mieszkańcy i miejsca pracy w promieniu ćwierć mili oraz pasażerowie pobliskich stacji i przystanków CTA. Dane z przystanków są z 2012 r., ostatnie opublikowane przez CTA.
Does it hold up? | ¿Se sostiene? | 站得住脚吗？ | Czy to się broni?
The pattern is the same for buildings from 2021 and earlier (the half with fewer people: 28% empty; the half with more: 12%) and outside downtown (33% and 12%). This shows where shops stay empty. It doesn’t prove why. Rent, size and parking matter too, and we have no data on them. | El patrón es el mismo en edificios de 2021 o antes (la mitad con menos gente: 28 % vacíos; la mitad con más: 12 %) y fuera del centro (33 % y 12 %). Muestra dónde siguen vacíos los locales, no prueba por qué. La renta, el tamaño y el estacionamiento también importan, y no tenemos esos datos. | 2021年及更早的楼房（人少的一半空置28%，人多的一半12%）和市中心以外（33%和12%）规律相同。这说明空铺在哪里，并不证明原因。租金、面积和停车也有影响，但我们没有数据。 | Prawidłowość jest taka sama dla budynków z 2021 r. i starszych (połowa z mniejszą liczbą ludzi: 28% pustych; z większą: 12%) oraz poza śródmieściem (33% i 12%). Pokazuje, gdzie lokale stoją puste, ale nie dowodzi dlaczego. Liczą się też czynsz, metraż i parking, a tych danych nie mamy.
The zoning count. | El conteo de zonificación. | 分区统计。 | Liczby o przepisach.
Today’s zoning at each address: B1, B3, C1, C2, DX or DC. Those zones allow an apartment on the ground floor only with | La zonificación actual de cada dirección: B1, B3, C1, C2, DX o DC. Esas zonas permiten un apartamento en la planta baja solo con | 各地址现行分区：B1、B3、C1、C2、DX 或 DC。这些分区只有获得 | Dzisiejsze przeznaczenie pod każdym adresem: B1, B3, C1, C2, DX lub DC. Te strefy dopuszczają mieszkanie na parterze tylko z
a special exception | una excepción especial | 特别许可 | specjalnym wyjątkiem
. Another 94 are in planned developments with their own rules. The other 31 are in B2 and other zones where ground-floor homes are allowed. | . Otros 94 están en desarrollos planificados con reglas propias. Los otros 31 están en B2 y otras zonas que permiten viviendas en la planta baja. | 才允许底层公寓。另有94个位于有自己规定的规划开发区。其余31个在 B2 等允许底层住宅的分区。 | . Kolejne 94 są w zabudowie planowanej z własnymi zasadami. Pozostałe 31 jest w B2 i innych strefach dopuszczających mieszkania na parterze.
business licenses | licencias comerciales | 营业执照 | licencje na działalność
Illinois Department of Transportation traffic counts | conteos de tráfico del Departamento de Transporte de Illinois | 伊利诺伊州交通局车流统计 | pomiary ruchu Illinois Department of Transportation
, 2020 Census, Census LEHD jobs, CTA ridership, | , Censo 2020, empleos LEHD del Censo, pasajeros de la CTA, | 、2020年人口普查、普查局 LEHD 就业数据、CTA 客流、 | , spis z 2020 r., miejsca pracy Census LEHD, pasażerowie CTA,
OpenStreetMap contributors | colaboradores de OpenStreetMap | OpenStreetMap 贡献者 | współtwórcy OpenStreetMap
, Cook County building outlines. | , contornos de edificios del condado de Cook. | 、库克县建筑轮廓。 | , obrysy budynków hrabstwa Cook.
A map of 398 approved sites. The text beside it says what each view shows. | Un mapa de 398 sitios aprobados. El texto de al lado dice qué muestra cada vista. | 398个获批地点的地图。旁边文字说明每个视图。 | Mapa 398 zatwierdzonych miejsc. Tekst obok mówi, co pokazuje każdy widok.
New building | Edificio nuevo | 新楼 | Nowy budynek
Added to the old one | Agregadas al viejo | 加在旧楼里 | Dodane do starego
Nothing on file | Nada registrado | 没有记录 | Brak wpisu
Not clear | No está claro | 不明确 | Niejasne
The City Council said yes. Then what? | El Concejo dijo que sí. ¿Y luego? | 市议会同意了。然后呢？ | Rada Miasta powiedziała „tak”. I co dalej?
The City Council said yes. Then what? · Shape Chicago | El Concejo dijo que sí. ¿Y luego? · Shape Chicago | 市议会同意了。然后呢？ · Shape Chicago | Rada Miasta powiedziała „tak”. I co dalej? · Shape Chicago
A vote at City Hall can allow new homes. It can’t build them. We went looking for every home the Council approved over four years. | Un voto en el Ayuntamiento puede permitir viviendas nuevas. No puede construirlas. Salimos a buscar cada vivienda que el Concejo aprobó en cuatro años. | 市政厅的表决可以允许建房，却不能把房子建起来。我们追查了市议会四年间批准的每一套住房。 | Głosowanie w ratuszu może dopuścić nowe mieszkania. Nie może ich zbudować. Szukaliśmy każdego mieszkania zatwierdzonego przez Radę w ciągu czterech lat.
Scroll | Desplázate | 向下滚动 | Przewiń
It starts with a vote | Empieza con un voto | 从一次表决开始 | Zaczyna się od głosowania
On June 21, 2023, the City Council said yes to | El 21 de junio de 2023, el Concejo Municipal dijo que sí a | 2023年6月21日，市议会批准了 | 21 czerwca 2023 r. Rada Miasta zgodziła się na
a 46-story tower at 1300 W. Lake St. | una torre de 46 pisos en 1300 W. Lake St. | 1300 W. Lake St. 的46层塔楼 | 46-piętrową wieżę przy 1300 W. Lake St.
The plan had 593 apartments. Three and a half years later, the city has no permit on file to build it. | El plan tenía 593 apartamentos. Tres años y medio después, la ciudad no tiene registrado ningún permiso para construirla. | 方案有593套公寓。三年半后，市政府仍无建造许可记录。 | Plan obejmował 593 mieszkania. Trzy i pół roku później miasto nie ma pozwolenia na budowę.
It wasn’t the only one | No fue la única | 它不是唯一的 | Nie był jedyny
Most of those votes led somewhere | La mayoría de esos votos llevó a algo | 多数表决有了结果 | Większość tych głosowań do czegoś doprowadziła
At 144 places, someone got a permit for a new building. At 110 more, the permits say they’re adding homes to the building that was already there. | En 144 lugares alguien obtuvo permiso para un edificio nuevo. En otros 110, los permisos dicen que agregan viviendas al edificio que ya estaba. | 144处有人拿到新建许可。另有110处的许可写明在原有楼房中增加住房。 | W 144 miejscach ktoś dostał pozwolenie na nowy budynek. W 110 kolejnych pozwolenia mówią o dodaniu mieszkań do istniejącego.
Then there are the other 111 | Y luego están los otros 111 | 还有另外111处 | Zostaje jeszcze 111
Every one has had at least two years. We checked each address for a permit that adds even one home, and found none. Another 33 have permits too vague to call. | Todos han tenido al menos dos años. Buscamos en cada dirección un permiso que agregara aunque fuera una vivienda, y no hallamos ninguno. Otros 33 tienen permisos demasiado vagos. | 每处都已过去至少两年。我们逐一查找哪怕只增加一套住房的许可，一个也没有。另有33处的许可过于含糊，无法判断。 | Każde miało co najmniej dwa lata. Szukaliśmy pozwolenia dodającego choć jedno mieszkanie i nie znaleźliśmy. Kolejne 33 mają zbyt ogólne pozwolenia.
Together they would hold 2,313 homes | Juntos tendrían 2,313 viviendas | 合计可容纳2313套住房 | Razem miałyby 2313 mieszkań
Here is each of the 111, drawn by how many homes it promised. Half of those homes were in just three plans, all in Fulton Market. | Aquí está cada uno de los 111, según cuántas viviendas prometía. La mitad estaba en solo tres planes, todos en Fulton Market. | 这里是111处，按承诺的住房数绘制。其中一半仅来自三个方案，全在 Fulton Market。 | Oto wszystkie 111, narysowane według liczby obiecanych mieszkań. Połowa z nich była w zaledwie trzech planach, wszystkie w Fulton Market.
A yes goes further in some neighborhoods | Un sí rinde más en algunos barrios | 在有些社区，批准更能落地 | W niektórych dzielnicach zgoda znaczy więcej
All seven approvals in Uptown have a new building permit. So do nine of the 11 in North Center. On the Near West Side, eight of 24 have nothing. | Las siete aprobaciones de Uptown tienen permiso para un edificio nuevo. También nueve de las 11 de North Center. En Near West Side, ocho de 24 no tienen nada. | Uptown 的七项批准都已有新建许可，North Center 的11项中有九项。Near West Side 的24项中有八项毫无动静。 | Wszystkie siedem zgód w Uptown ma pozwolenie na nowy budynek. Podobnie dziewięć z 11 w North Center. Na Near West Side osiem z 24 nie ma nic.
What happened near you? | ¿Qué pasó cerca de ti? | 你附近的情况如何？ | Co się stało w Twojej okolicy?
Each bar is one neighborhood’s approvals. Open one to see every address. | Cada barra son las aprobaciones de un barrio. Ábrela para ver cada dirección. | 每条代表一个社区的批准。点开查看每个地址。 | Każdy pasek to zgody w jednej dzielnicy. Otwórz go, by zobaczyć adresy.
New building permitted | Edificio nuevo con permiso | 新楼已获许可 | Pozwolenie na nowy budynek
Homes being added to the old building | Viviendas agregadas al edificio viejo | 在旧楼中增加住房 | Mieszkania dodawane do starego budynku
Why would anyone stop after a yes? | ¿Por qué alguien pararía después de un sí? | 获批后为什么会停下？ | Dlaczego ktoś zatrzymuje się po zgodzie?
A zoning vote is permission. Whoever owns the land still needs a loan, investors and a building permit, and any of those can fall through. A Chicago Tribune editorial | Un voto de zonificación es un permiso. El dueño del terreno todavía necesita un préstamo, inversionistas y un permiso de construcción, y cualquiera puede fallar. Un editorial del Chicago Tribune | 分区表决只是许可。土地所有者还需要贷款、投资人和建筑许可，任何一项都可能落空。《芝加哥论坛报》社论 | Głosowanie to tylko zgoda. Właściciel wciąż potrzebuje kredytu, inwestorów i pozwolenia na budowę, a każde może nie dojść do skutku. Artykuł redakcyjny Chicago Tribune
counted at least 21 big projects | contó al menos 21 proyectos grandes | 统计出至少21个大项目 | naliczył co najmniej 21 dużych projektów
in Fulton Market alone that had the city’s approval and no financing. | solo en Fulton Market con la aprobación de la ciudad y sin financiamiento. | 仅在 Fulton Market 就已获市政府批准却没有融资。 | w samym Fulton Market z zgodą miasta, lecz bez finansowania.
Compare by | Comparar por | 比较方式 | Porównaj według
Size of the plan | Tamaño del plan | 方案规模 | Wielkość planu
Year of the vote | Año del voto | 表决年份 | Rok głosowania
1 to 3 homes | 1 a 3 viviendas | 1至3套 | 1–3 mieszkania
4 to 9 | 4 a 9 | 4至9套 | 4–9
10 to 24 | 10 a 24 | 10至24套 | 10–24
25 to 99 | 25 a 99 | 25至99套 | 25–99
Mid-size plans did best. 59% of those for 25 to 99 homes have a new building permit. Of the seven plans for 100 homes or more, one does. | A los planes medianos les fue mejor. El 59 % de los de 25 a 99 viviendas tiene permiso para un edificio nuevo. De los siete planes de 100 viviendas o más, uno lo tiene. | 中等规模的方案表现最好。25至99套的方案中59%已有新建许可。七个100套以上的方案中只有一个。 | Najlepiej wypadły plany średnie. 59% planów na 25–99 mieszkań ma pozwolenie na nowy budynek. Z siedmiu planów na 100 lub więcej ma je jeden.
The 2023 votes did worst: 30 of 82 have nothing on file. 2024 is already doing better, even though those plans have had less time. | A los votos de 2023 les fue peor: 30 de 82 no tienen nada registrado. Los de 2024 ya van mejor, aunque han tenido menos tiempo. | 2023年的表决结果最差：82项中30项毫无记录。2024年虽时间更短，却已好于前者。 | Najgorzej wypadły głosowania z 2023 r.: 30 z 82 nie ma żadnego wpisu. Rok 2024 już wypada lepiej, choć minęło mniej czasu.
Some homes don’t need a vote at all | Algunas viviendas no necesitan ningún voto | 有些住房根本不用表决 | Niektóre mieszkania nie wymagają głosowania
Today’s zoning already allows about 110,000 homes on empty private lots outside downtown, mostly on the South and West sides. What does it allow on your block? | La zonificación actual ya permite unas 110,000 viviendas en lotes privados vacíos fuera del centro, sobre todo en el sur y el oeste. ¿Qué permite en tu cuadra? | 现行分区已允许在市中心以外的私有空地上建约11万套住房，多在南区和西区。你的街区允许什么？ | Dzisiejsze przepisy już dopuszczają około 110 000 mieszkań na pustych prywatnych działkach poza śródmieściem, głównie na południu i zachodzie. A co dopuszczają na Twojej ulicy?
Check your address | Consulta tu dirección | 查询你的地址 | Sprawdź swój adres
Next story: the empty shops | Siguiente: los locales vacíos | 下一篇：空店铺 | Następny: puste lokale
By size of the plan | Por tamaño del plan | 按方案规模 | Według wielkości planu
Old building | Edificio viejo | 旧楼 | Stary budynek
Nothing | Nada | 没有 | Nic
By year of the vote | Por año del voto | 按表决年份 | Według roku głosowania
Every approval | Todas las aprobaciones | 每项批准 | Każda zgoda
The list. | La lista. | 名单。 | Lista.
Every zoning change the Council passed from Jan. 2021 to Dec. 24, 2024, when the application gives a number of homes. We read that number from the application by computer. In a hand check of 50, it was right 46 times. A place approved twice counts once, by its latest vote. | Todos los cambios de zonificación que el Concejo aprobó de enero de 2021 al 24 de diciembre de 2024 cuya solicitud indica un número de viviendas. Leemos ese número por computadora. En una revisión a mano de 50, acertó 46 veces. Un lugar aprobado dos veces cuenta una, por su último voto. | 市议会2021年1月至2024年12月24日通过、申请中写明住房数的每项分区变更。数字由电脑读取；人工抽查50项，46项正确。两次获批的地点只按最近一次计一次。 | Każda zmiana przeznaczenia uchwalona od stycznia 2021 r. do 24 grudnia 2024 r., gdy wniosek podaje liczbę mieszkań. Liczbę odczytał komputer; w ręcznej próbie 50 była poprawna 46 razy. Miejsce zatwierdzone dwa razy liczymy raz, według ostatniego głosowania.
New building permitted. | Edificio nuevo con permiso. | 新楼已获许可。 | Pozwolenie na nowy budynek.
A city permit for new homes on the rezoned land, at the same address, or right around the corner for about the same number of homes. Three were matched by hand. | Un permiso de la ciudad para viviendas nuevas en el terreno rezonificado, en la misma dirección o a la vuelta, para más o menos el mismo número de viviendas. Tres se emparejaron a mano. | 在变更地块上、同一地址或转角处、住房数相近的新建许可。三项由人工匹配。 | Miejskie pozwolenie na nowe mieszkania na tym terenie, pod tym samym adresem lub tuż za rogiem, na podobną liczbę mieszkań. Trzy dopasowano ręcznie.
Homes being added to the old building. | Viviendas agregadas al edificio viejo. | 在旧楼中增加住房。 | Mieszkania dodawane do starego budynku.
No new-building permit, but a renovation permit after the vote that says it adds homes, converts space to homes or builds an addition. Our copy of renovation permits ends Nov. 6, 2026. | Sin permiso de edificio nuevo, pero con uno de renovación posterior al voto que dice agregar viviendas, convertir espacio o ampliar. Nuestra copia de permisos de renovación llega al 6 de noviembre de 2026. | 没有新建许可，但表决后有翻修许可写明增加住房、改建为住房或扩建。我们的翻修许可数据截至2026年11月6日。 | Brak pozwolenia na nowy budynek, ale po głosowaniu jest pozwolenie na remont, które dodaje mieszkania, przekształca przestrzeń lub rozbudowuje. Nasza kopia pozwoleń na remont kończy się 6 listopada 2026 r.
Not clear. | No está claro. | 不明确。 | Niejasne.
A renovation permit that doesn’t say whether it adds homes. | Un permiso de renovación que no dice si agrega viviendas. | 翻修许可没有说明是否增加住房。 | Pozwolenie na remont, które nie mówi, czy dodaje mieszkania.
Nothing on file. | Nada registrado. | 没有记录。 | Brak wpisu.
None of the above. It doesn’t mean the plan is dead. It could still be waiting on money or a permit, and a permit under a different address could slip past us. | Nada de lo anterior. No significa que el plan esté muerto. Podría estar esperando dinero o un permiso, y uno con otra dirección se nos podría escapar. | 以上皆无。并不表示方案已终止，可能仍在等资金或许可；用其他地址申请的许可也可能被漏掉。 | Nic z powyższych. Nie znaczy to, że plan upadł. Może czekać na pieniądze lub pozwolenie, a pozwolenie pod innym adresem mogło nam umknąć.
City Clerk legislation records | registros legislativos de la Secretaría Municipal | 市书记官立法记录 | akta legislacyjne Sekretarza Miasta
Chicago zoning map | mapa de zonificación de Chicago | 芝加哥分区图 | mapa przeznaczenia terenów w Chicago
593 apartments approved | 593 apartamentos aprobados | 获批593套公寓 | 593 zatwierdzone mieszkania
Navy Pier | Navy Pier | 海军码头 | Navy Pier
What’s about to be decided | Lo que está por decidirse | 即将决定的事 | Co zaraz się rozstrzygnie
days | días | 天 | dni
day | día | 天 | dzień
See both plans | Ver los dos planes | 查看两个方案 | Zobacz oba plany
See your ward, zoning, nearby permits and help you can apply for. | Mira tu distrito, la zonificación, los permisos cercanos y las ayudas que puedes pedir. | 查看你的选区、分区、附近许可和可申请的援助。 | Zobacz swój okręg, przepisy, pobliskie pozwolenia i pomoc, o którą możesz się ubiegać.
More stories | Más reportajes | 更多专题 | Więcej reportaży
See them all | Ver todos | 查看全部 | Zobacz wszystkie
A brick two-flat on a Chicago block | Un two-flat de ladrillo en una cuadra de Chicago | 芝加哥街区的砖砌两层公寓楼 | Ceglany two-flat na chicagowskiej ulicy
We checked 350 new buildings. 78 have no business. | Revisamos 350 edificios nuevos. 78 no tienen negocio. | 我们查了350栋新楼，78栋没有商家。 | Sprawdziliśmy 350 nowych budynków. W 78 nie ma firmy.
111 of them have nothing to show for it. | 111 no tienen nada que mostrar. | 其中111个毫无动静。 | 111 z nich nie ma się czym pochwalić.
See what happened | Mira qué pasó | 看看后来怎样 | Zobacz, co się stało
What does it cost to live here? | ¿Cuánto cuesta vivir aquí? | 住在这里要花多少钱？ | Ile kosztuje życie tutaj?
What are the big projects? | ¿Cuáles son los grandes proyectos? | 有哪些大项目？ | Jakie są wielkie projekty?
They were. This year is worse. | Lo eran más. Este año va peor. | 曾经是。今年更糟。 | Były. Ten rok jest gorszy.
New this week | Nuevo esta semana | 本周新增 | Nowe w tym tygodniu
''')
R = [
  P('A Shape Chicago analysis. Permits through Dec. 24, 2026.', 'Un análisis de Shape Chicago. Permisos hasta el @1.', 'Shape Chicago 分析。许可截至@1。', 'Analiza Shape Chicago. Pozwolenia do @1.'),
  [r'^(\d+) of (\d+) ha(?:ve|s) no business\.$', '$1 de $2 no tienen negocio.', '$2家中$1家没有商家。', '$1 z $2 nie ma firmy.'], [r'^All (\d+) have a business\.$', 'Los $1 tienen negocio.', '$1家都有商家。', 'W każdym z $1 działa firma.'],
  [r'^([\d,]+) cars a day$', '$1 autos al día', '每天$1辆车', '$1 aut dziennie'], [r'^([\d,]+) homes, (.+)$', '$1 viviendas, $2', '$1套住房，$2', '$1 mieszkań, $2'],
  [r'^([\d,]+) homes?, passed (.+)$', '$1 viviendas, aprobado el [[$2]]', '$1套住房，[[$2]]通过', '$1 mieszkań, uchwalone [[$2]]'],
  [r'^(\d+) need a shop, or a special exception; (\d+) follow rules written for that one project; (\d+) allow homes on the ground floor$', '$1 exigen un local o una excepción especial; $2 siguen reglas propias del proyecto; $3 permiten viviendas en la planta baja', '$1个须有店铺或特别许可；$2个遵循项目专门规定；$3个允许底层住宅', '$1 wymaga lokalu lub wyjątku; $2 podlega zasadom projektu; $3 dopuszcza mieszkania na parterze'],
  [r'^Map of the block around (.+?),? with cars passing on the main street and people on the sidewalks\.$', 'Mapa de la cuadra alrededor de $1, con autos en la calle principal y gente en las aceras.', '$1 周边街区地图，主街上有车流，人行道上有行人。', 'Mapa okolicy $1 z autami na głównej ulicy i ludźmi na chodnikach.'],
  [r'^(\d+) rows: address, permit date, homes, traffic, people nearby and what we found\.$', '$1 filas: dirección, fecha del permiso, viviendas, tráfico, gente cercana y lo que encontramos.', '$1行：地址、许可日期、住房数、车流、附近人数和查到的情况。', 'Wiersze: $1. Adres, data pozwolenia, mieszkania, ruch, ludzie w pobliżu i co znaleźliśmy.'],
  [r'^(\d+) rows: address, date of the vote, homes planned and what we found\.$', '$1 filas: dirección, fecha del voto, viviendas planeadas y lo que encontramos.', '$1行：地址、表决日期、计划住房数和查到的情况。', 'Wiersze: $1. Adres, data głosowania, planowane mieszkania i co znaleźliśmy.'],
  [r'^(.+): (\d+) approvals, (\d+) new building, (\d+) added to the old building, (\d+) not clear, (\d+) nothing on file$', '$1: $2 aprobaciones, $3 edificio nuevo, $4 agregadas al viejo, $5 no claro, $6 nada registrado', '$1：$2项批准，新楼$3，旧楼加建$4，不明确$5，无记录$6', '$1: $2 zgód, nowy budynek $3, dodane do starego $4, niejasne $5, brak wpisu $6'],
  Q('Show all {#} neighborhoods', 'Mostrar los {1} barrios', '显示全部{1}个社区', 'Pokaż wszystkie dzielnice ({1})'), Q('Show fewer neighborhoods', 'Mostrar menos barrios', '收起', 'Pokaż mniej dzielnic'),
  Q('{#} housing plans got a yes. {#} have nothing to show for it.', '{1} planes de vivienda recibieron un sí. {2} no tienen nada que mostrar.', '{1}个住房方案获批，{2}个毫无动静。', '{1} planów mieszkaniowych dostało zgodę. {2} nie ma się czym pochwalić.'),
  Q('Not yet. The city permitted {#} fewer in {#} than in {#}.', 'Todavía no. La ciudad autorizó un {1} menos en {2} que en {3}.', '还没有。{2}年批准量比{3}年少{1}。', 'Jeszcze nie. W {2} r. miasto wydało zgody na {1} mniej niż w {3} r.'),
  Q('Nine plans could add {#} homes.', 'Nueve planes podrían sumar {1} viviendas.', '九个规划可新增{1}套住房。', 'Dziewięć planów może dać {1} mieszkań.'),
  Q('Slowly. CTA carried {#} of its {#} rides in {#}.', 'Despacio. La CTA llevó en {3} el {1} de los viajes de {2}.', '很慢。CTA {3}年客流是{2}年的{1}。', 'Powoli. CTA przewiozło w {3} r. {1} tego co w {2} r.'),
  Q('Chicago has {#} days to pass a budget.', 'A Chicago le quedan {1} días para aprobar un presupuesto.', '芝加哥还有{1}天通过预算。', 'Chicago ma {1} dni na uchwalenie budżetu.'), Q('Chicago has {#} day to pass a budget.', 'A Chicago le queda {1} día para aprobar un presupuesto.', '芝加哥还有{1}天通过预算。', 'Chicago ma {1} dzień na uchwalenie budżetu.'),
]
