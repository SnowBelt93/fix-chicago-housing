"""Dec. 28, 2026: the 25 page changes (home order, grouped Progress, affordable explainer, street lookup, decisions side by side,
grants one question at a time, lot example, plans with what people picked, permit tracker map, two-flats blocks, news)."""
from i18n_re import rows, Q
T = rows('''
All nine questions | Las nueve preguntas | 全部九个问题 | Wszystkie dziewięć pytań
Getting around | Moverse por la ciudad | 出行 | Poruszanie się po mieście
City Hall and Springfield | El Ayuntamiento y Springfield | 市政厅与斯普林菲尔德 | Ratusz i Springfield
What does “affordable” mean here? | ¿Qué significa “asequible” aquí? | 这里的“可负担”是什么意思？ | Co tu znaczy „przystępne cenowo”?
People in your home | Personas en tu casa | 家中人数 | Osoby w Twoim domu
The typical asking rent | El alquiler típico anunciado | 典型挂牌租金 | Typowy czynsz z ogłoszeń
Rent and utilities that take no more than 30% of income, for people under an income limit. For a home of three, the usual limit is | Alquiler y servicios que no pasan del 30% del ingreso, para personas por debajo de un límite de ingresos. Para un hogar de tres, el límite habitual es de | 房租加水电费不超过收入的30%，面向收入低于上限的人。三口之家的常用上限是 | Czynsz i media, które nie przekraczają 30% dochodu, dla osób poniżej limitu dochodów. Dla trzyosobowego domu zwykły limit to
a year, so rent tops out near | al año, así que el alquiler llega como máximo a cerca de | 一年，所以租金最高约为 | rocznie, więc czynsz sięga najwyżej około
a month. | al mes. | 一个月。 | miesięcznie.
Monthly rent with utilities. The dark bar is the usual limit: 60% of the area’s median income. | Alquiler mensual con servicios. La barra oscura es el límite habitual: 60% del ingreso medio del área. | 含水电费的月租。深色条是常用上限：地区中位收入的60%。 | Miesięczny czynsz z mediami. Ciemny pasek to zwykły limit: 60% mediany dochodu w regionie.
What HUD says a modest home rents for, with utilities. Choose a ZIP code, or select one on the map. | Lo que cuesta alquilar una vivienda modesta según HUD, con servicios. Elige el tuyo o toca el mapa. | HUD认定的普通住房租金，含水电费。选择你的邮编，或点地图。 | Ile według HUD kosztuje wynajem skromnego mieszkania, z mediami. Wybierz swój kod albo dotknij mapy.
Look up your street | Busca tu calle | 查查你的街道 | Sprawdź swoją ulicę
Most bills are still in committee | La mayoría de los proyectos sigue en comité | 大多数法案仍在委员会 | Większość projektów nadal tkwi w komisjach
bills that touch how Chicago builds, rides or pays became law this session. The rest have until January. | proyectos que afectan cómo Chicago construye, se mueve o paga se convirtieron en ley en este periodo. El resto tiene hasta enero. | 项影响芝加哥建设、出行或财政的法案在本届成为法律。其余的期限到一月。 | projektów dotyczących tego, jak Chicago buduje, jeździ i płaci, stało się prawem w tej kadencji. Reszta ma czas do stycznia.
Committee | Comité | 委员会 | Komisja
One chamber | Una cámara | 一院通过 | Jedna izba
Both | Ambas | 两院通过 | Obie izby
Agendas come out a few days before a meeting, so an item may not be on the next one. | Las agendas salen unos días antes de cada reunión, así que un tema puede no estar en la próxima. | 议程在会议前几天才公布，所以某个议题未必在下次会上。 | Porządek obrad pojawia się kilka dni przed posiedzeniem, więc sprawy może nie być na najbliższym.
The two plans, side by side | Los dos planes, lado a lado | 两个方案并排看 | Dwa plany obok siebie
Tax on leased equipment and cloud software | Impuesto a equipos alquilados y software en la nube | 租赁设备和云软件税 | Podatek od wynajmowanego sprzętu i oprogramowania w chmurze
Up from 15% to 16.25%, about $75.7 million a year. He first asked for 20% | Sube del 15% al 16.25%, unos $75.7 millones al año. Primero pidió 20% | 从15%升至16.25%，每年约7570万美元。他最初要求20% | Z 15% do 16,25%, około 75,7 mln dol. rocznie. Najpierw chciał 20%
Uber and Lyft | Uber y Lyft | Uber和Lyft | Uber i Lyft
Higher fees on trips, about $98.1 million | Cargos más altos por viaje, unos $98.1 millones | 提高每趟费用，约9810万美元 | Wyższe opłaty za przejazdy, około 98,1 mln dol.
No higher tax on most trips. The airport surcharge goes from $5 to $7 | Sin aumento en la mayoría de los viajes. El recargo del aeropuerto pasa de $5 a $7 | 大多数行程不加税。机场附加费从5美元升至7美元 | Bez podwyżki dla większości przejazdów. Dopłata lotniskowa rośnie z 5 do 7 dol.
Other new money | Otros ingresos nuevos | 其他新收入 | Inne nowe pieniądze
New taxes on vacant property, about $26.1 million | Nuevos impuestos a propiedades vacías, unos $26.1 millones | 对空置房产征收新税，约2610万美元 | Nowe podatki od pustych nieruchomości, około 26,1 mln dol.
A higher amusement tax, about $18.4 million, and automated parking tickets (Smart Streets) citywide. $149.2 million in all | Un impuesto al entretenimiento más alto, unos $18.4 millones, y multas automáticas de estacionamiento (Smart Streets) en toda la ciudad. En total, $149.2 millones | 提高娱乐税，约1840万美元，并在全市推行自动停车罚单（Smart Streets）。合计1.492亿美元 | Wyższy podatek od rozrywki, około 18,4 mln dol., i automatyczne mandaty za parkowanie (Smart Streets) w całym mieście. Razem 149,2 mln dol.
Tax on big employers | Impuesto a grandes empleadores | 大雇主税 | Podatek od dużych pracodawców
Dropped Dec. 11 | Retirado el 11 de diciembre | 12月11日撤回 | Wycofany 11 grudnia
Adds $30.5 million for homelessness, $14 million for summer jobs and $4 million for violence prevention | Suma $30.5 millones para personas sin hogar, $14 millones para empleos de verano y $4 millones para prevenir la violencia | 增加3050万美元用于无家可归问题、1400万美元用于暑期工作、400万美元用于预防暴力 | Dodaje 30,5 mln dol. na pomoc bezdomnym, 14 mln na pracę wakacyjną i 4 mln na zapobieganie przemocy
Cuts $113.9 million, including $29.9 million from 304 long-empty positions, $15 million from phone lines and office leases, and $7.5 million from skipped raises | Recorta $113.9 millones, incluidos $29.9 millones de 304 puestos vacíos desde hace mucho, $15 millones de líneas telefónicas y alquiler de oficinas, y $7.5 millones de aumentos que no se darán | 削减1.139亿美元，包括304个长期空缺职位的2990万、电话线路和办公室租约的1500万，以及不加薪省下的750万 | Tnie 113,9 mln dol., w tym 29,9 mln z 304 od dawna pustych etatów, 15 mln z linii telefonicznych i najmu biur oraz 7,5 mln z pominiętych podwyżek
Libraries | Bibliotecas | 图书馆 | Biblioteki
Adds $30.1 million | Suma $30.1 millones | 增加3010万美元 | Dodaje 30,1 mln dol.
Covers a $27.1 million gap with social media tax money. The Mayor’s office says that money is committed to mental health | Cubre un faltante de $27.1 millones con el impuesto a redes sociales. La oficina del alcalde dice que ese dinero ya está comprometido para salud mental | 用社交媒体税填补2710万美元缺口。市长办公室说这笔钱已用于心理健康 | Pokrywa lukę 27,1 mln dol. z podatku od mediów społecznościowych. Biuro burmistrza mówi, że te pieniądze są przeznaczone na zdrowie psychiczne
Fire Department | Departamento de Bomberos | 消防局 | Straż pożarna
Cuts 13 positions | Elimina 13 puestos | 裁减13个职位 | Likwiduje 13 etatów
Puts them back | Los devuelve | 恢复这些职位 | Przywraca je
Police settlements | Acuerdos legales por casos policiales | 警务和解金 | Ugody w sprawach policji
Borrows $351 million, down from $481 million | Pide prestados $351 millones, menos que los $481 millones de antes | 借款3.51亿美元，低于原来的4.81亿美元 | Pożycza 351 mln dol. zamiast 481 mln
We haven’t seen a number | No hemos visto una cifra | 我们还没看到数字 | Nie widzieliśmy kwoty
Security deposits | Depósitos de garantía | 押金 | Kaucje
One month’s rent at most | Máximo un mes de alquiler | 最多一个月租金 | Najwyżej jeden czynsz
A month and a half at most | Máximo un mes y medio | 最多一个半月租金 | Najwyżej półtora czynszu
Application fees | Cargos por solicitud | 申请费 | Opłaty za wniosek
$20 at most | $20 como máximo | 最多20美元 | Najwyżej 20 dol.
Move-in fees | Cargos de mudanza | 入住费 | Opłaty za wprowadzenie się
Allowed if they match the cost of a move-in | Permitidos si equivalen al costo real de la mudanza | 若与入住的实际成本相符则允许 | Dozwolone, jeśli odpowiadają kosztom wprowadzenia
Landlords register | Registro de propietarios | 房东登记 | Rejestr właścicieli
Every year, for $20 to $60 a unit. Owners who live in a building of six units or fewer don’t pay | Cada año, por $20 a $60 por unidad. No pagan los dueños que viven en un edificio de seis unidades o menos | 每年一次，每单元20至60美元。住在六单元及以下楼内的房主不用交 | Co roku, 20–60 dol. za lokal. Nie płacą właściciele mieszkający w budynku do sześciu lokali
Every two years. No fee is listed | Cada dos años. No se indica ningún cargo | 每两年一次。未列费用 | Co dwa lata. Opłaty nie podano
Also | Además | 另外 | Ponadto
Would start | Empezaría | 开始时间 | Początek
Mostly July 1, 2027 | En su mayoría, el 1 de julio de 2027 | 大部分从2027年7月1日起 | Głównie 1 lipca 2027
Filter | Filtrar | 筛选 | Filtr
Top story this week | La noticia más grande de la semana | 本周最大新闻 | Najważniejszy temat tygodnia
Where the vote stands | Cómo va la votación | 表决进展 | Na czym stoi głosowanie
350 new buildings, 78 shops with no business. More traffic doesn’t help. | 350 edificios nuevos, 78 locales sin negocio. Más tráfico no ayuda. | 350栋新楼，78间没有商家的店铺。车流多也没用。 | 350 nowych budynków, 78 lokali bez firmy. Większy ruch nie pomaga.
North Center | North Center | North Center | North Center
Pick a block | Elige una cuadra | 选择街区 | Wybierz kwartał
The same block today | La misma cuadra hoy | 同一街区今天的样子 | Ten sam kwartał dzisiaj
A Chicago block in 2013, with the small flats that later came down in brick red | Una cuadra de Chicago en 2013, con los edificios pequeños que luego se demolieron en rojo ladrillo | 2013年的芝加哥街区，后来被拆的小型公寓以砖红色标出 | Kwartał w Chicago w 2013 r.; małe kamienice, które później zburzono, w kolorze cegły
Slide between 2013 and today | Desliza entre 2013 y hoy | 在2013年与今天之间滑动 | Przesuwaj między 2013 r. a dziś
Small flat, since torn down | Edificio pequeño, ya demolido | 小型公寓，已拆除 | Mała kamienica, już zburzona
What replaced them | Qué los reemplazó | 取而代之的是什么 | Co je zastąpiło
Select all that apply. | Elige todas las que apliquen. | 可多选。 | Wybierz wszystkie pasujące.
Status as of our last check. | Abiertos cuando los revisamos por última vez. | 我们上次查看时开放申请。 | Otwarte, gdy ostatnio sprawdzaliśmy.
Do you live in the building? | ¿Vives en el edificio? | 你住在这栋楼里吗？ | Czy mieszkasz w tym budynku?
Yes, I live there | Sí, vivo ahí | 是，我住在那里 | Tak, mieszkam tam
No, I don’t | No | 不住 | Nie
Kind of help | Tipo de ayuda | 帮助类型 | Rodzaj pomocy
Every kind of help | Todo tipo de ayuda | 所有类型 | Każdy rodzaj pomocy
Sort | Ordenar | 排序 | Sortuj
How many homes are in it? | ¿Cuántas viviendas tiene? | 楼里有几套住房？ | Ile jest w nim mieszkań?
Have you owned a home in the last three years? | ¿Has tenido casa propia en los últimos tres años? | 过去三年你拥有过住房吗？ | Czy w ostatnich trzech latach miałeś własne mieszkanie lub dom?
No, I haven’t | No | 没有 | Nie
Yes, I have | Sí | 有 | Tak
What’s the address? | ¿Cuál es la dirección? | 地址是什么？ | Jaki to adres?
It has to be in Chicago. No address yet? Skip this one. | Tiene que ser en Chicago. ¿Aún no tienes dirección? Sáltate esta. | 必须在芝加哥市内。还没有地址？跳过即可。 | Musi być w Chicago. Nie masz jeszcze adresu? Pomiń to pytanie.
How many people are in your household? | ¿Cuántas personas hay en tu hogar? | 你家有几口人？ | Ile osób jest w Twoim gospodarstwie domowym?
Count yourself. | Cuéntate a ti. | 包括你自己。 | Policz też siebie.
What does your household earn in a year? | ¿Cuánto gana tu hogar al año? | 你家一年收入多少？ | Ile zarabia rocznie Twoje gospodarstwo?
Before taxes, everyone together. A guess is fine. | Antes de impuestos, entre todos. Un aproximado basta. | 税前，全家合计。估算即可。 | Przed podatkiem, wszyscy razem. Wystarczy szacunek.
Does any of this fit your household? | ¿Algo de esto aplica a tu hogar? | 以下情况符合你家吗？ | Czy coś z tego pasuje do Twojego gospodarstwa?
Pick any, or none. | Elige las que quieras, o ninguna. | 可多选，也可不选。 | Wybierz dowolne albo żadne.
None of these | Ninguna de estas | 都不符合 | Żadne z nich
See them below | Míralos abajo | 见下方 | Zobacz je poniżej
Each answer narrows it down. | Cada respuesta reduce la lista. | 每回答一题，范围就更准。 | Każda odpowiedź zawęża listę.
Nothing fits these answers. | Nada encaja con estas respuestas. | 没有符合这些答案的项目。 | Nic nie pasuje do tych odpowiedzi.
Your answers | Tus respuestas | 你的回答 | Twoje odpowiedzi
Tap one to change it. | Toca una para cambiarla. | 点一下即可修改。 | Dotknij, aby zmienić.
Working on | En qué trabajas | 目标 | Cel
Living there | Vives ahí | 是否自住 | Zamieszkanie
Owned a home lately | Casa propia reciente | 近年是否有房 | Niedawna własność
Skipped | Omitida | 已跳过 | Pominięto
Yearly income | Ingreso anual | 年收入 | Roczny dochód
Household | Hogar | 家庭情况 | Gospodarstwo
Skip | Saltar | 跳过 | Pomiń
Change answers | Cambiar respuestas | 修改回答 | Zmień odpowiedzi
A veteran | Una persona veterana | 退伍军人 | Weteran
An example. Type your address above, or see: | Un ejemplo. Escribe tu dirección arriba, o mira: | 这是示例。在上方输入你的地址，或看看： | Przykład. Wpisz swój adres powyżej albo zobacz:
For each Chicago household | Por cada hogar de Chicago | 平均每户芝加哥家庭 | Na każde gospodarstwo domowe w Chicago
The share for each household | La parte de cada hogar | 每户分摊 | Część przypadająca na gospodarstwo
About the share for each household | Sobre la parte de cada hogar | 关于每户分摊 | O części na gospodarstwo
The city’s 2027 payment divided by Chicago’s 1.17 million households, rounded to $10. It’s an average to show the size, not a bill: property taxes cover part of it, and businesses, visitors and other city money cover the rest. | El pago de la ciudad en 2027 dividido entre los 1.17 millones de hogares de Chicago, redondeado a $10. Es un promedio para mostrar el tamaño, no una factura: los impuestos a la propiedad cubren una parte, y negocios, visitantes y otros fondos de la ciudad cubren el resto. | 市政府2027年的支付额除以芝加哥117万户家庭，四舍五入到10美元。这是用来说明规模的平均数，不是账单：一部分来自房产税，其余来自企业、游客和其他市政收入。 | Wpłata miasta w 2027 r. podzielona przez 1,17 mln gospodarstw w Chicago, zaokrąglona do 10 dol. To średnia pokazująca skalę, a nie rachunek: część pokrywają podatki od nieruchomości, resztę firmy, goście i inne pieniądze miasta.
The most common choices in each simulator, and plans shared by users. | Lo que la gente elige en cada simulador y los planes que compartió. | 大家在每个模拟器里的选择，以及他们分享的方案。 | Co ludzie wybierają w każdym symulatorze i jakie plany udostępnili.
Shared plans | Planes compartidos | 分享的方案 | Udostępnione plany
Based on | Basado en | 依据 | Na podstawie
plans run to 2041. | planes llevados hasta 2041. | 个运行到2041年的方案。 | planów uruchomionych do 2041 r.
shared budget plans. | planes de presupuesto compartidos. | 个分享的预算方案。 | udostępnionych planów budżetu.
shared pension plans. | planes de pensiones compartidos. | 个分享的养老金方案。 | udostępnionych planów emerytalnych.
shared transit plans. | planes de transporte compartidos. | 个分享的公交方案。 | udostępnionych planów transportu.
rezoned at least one neighborhood | cambió la zonificación de al menos un barrio | 至少调整了一个社区的分区 | zmieniło strefy w co najmniej jednej dzielnicy
allowed more homes near the L | permitió más viviendas cerca del L | 允许在L车站附近建更多住房 | dopuściło więcej mieszkań przy L
no policy turned on yet | ninguna política activada todavía | 还没有打开任何政策 | nie włączono jeszcze żadnej polityki
Everything people picked | Todo lo que la gente eligió | 大家的全部选择 | Wszystko, co wybrali ludzie
Neighborhoods people rezoned | Barrios que la gente cambió | 大家调整过分区的社区 | Dzielnice ze zmienionymi strefami
Darker means more plans changed its zoning. | Más oscuro: más planes cambiaron su zonificación. | 颜色越深，调整它的方案越多。 | Im ciemniej, tym więcej planów zmieniło jej strefy.
Map: share of plans that rezoned each neighborhood | Mapa: porcentaje de planes que cambió cada barrio | 地图：调整每个社区分区的方案比例 | Mapa: odsetek planów zmieniających strefy w każdej dzielnicy
Tap a neighborhood | Toca un barrio | 点一个社区 | Dotknij dzielnicy
Fewer plans | Menos planes | 较少方案 | Mniej planów
Rezoned most | Los que más cambiaron | 调整最多的社区 | Najczęściej zmieniane
Share of plans that changed each neighborhood. | Porcentaje de planes que cambió cada barrio. | 调整每个社区的方案比例。 | Odsetek planów, które zmieniły każdą dzielnicę.
No neighborhood rezoned yet. | Ningún barrio cambiado todavía. | 还没有调整任何社区。 | Nie zmieniono jeszcze żadnej dzielnicy.
Policies people turned on | Políticas que la gente activó | 大家打开的政策 | Włączone polityki
Share of plans with each policy on. | Porcentaje de planes con cada política activada. | 打开每项政策的方案比例。 | Odsetek planów z każdą włączoną polityką.
Policies that cut housing | Políticas que reducen la vivienda | 减少住房的政策 | Polityki ograniczające budowę mieszkań
Megaprojects built | Megaproyectos construidos | 大型项目建成 | Megaprojekty zbudowane
Housing on commercial land | Vivienda en suelo comercial | 商业用地建住房 | Mieszkania na terenach handlowych
Coach houses everywhere | Casas traseras en todas partes | 全市允许后院小屋 | Domki na tyłach wszędzie
Minneapolis plan | El plan de Minneapolis | 明尼阿波利斯方案 | Plan Minneapolis
Small-lot homes | Casas en lotes pequeños | 小地块住宅 | Domy na małych działkach
Build on vacant lots | Construir en lotes baldíos | 在空地上建房 | Budowa na pustych działkach
Faster permits | Permisos más rápidos | 加快许可 | Szybsze pozwolenia
Build on city lots | Construir en lotes de la ciudad | 在市有地块上建房 | Budowa na działkach miasta
No parking minimums | Sin mínimos de estacionamiento | 取消最低停车要求 | Bez minimów parkingowych
Single-stair buildings | Edificios con una sola escalera | 单楼梯建筑 | Budynki z jedną klatką schodową
Rein in prerogative | Limitar la prerrogativa de los concejales | 限制议员特权 | Ograniczenie prerogatywy radnych
4-story apartments everywhere | Edificios de 4 pisos en todas partes | 全市允许4层公寓 | 4-piętrowe budynki wszędzie
Triple the social housing fund | Triplicar el fondo de vivienda social | 社会住房基金增至三倍 | Potrojenie funduszu mieszkań społecznych
Empty-homes tax | Impuesto a viviendas vacías | 空置住房税 | Podatek od pustych mieszkań
Parking minimums back | Vuelven los mínimos de estacionamiento | 恢复最低停车要求 | Powrót minimów parkingowych
Downzoning | Reducir la zonificación | 收紧分区 | Zaostrzenie stref
Rent control on new buildings | Control de alquileres en edificios nuevos | 对新楼实行租金管制 | Kontrola czynszów w nowych budynkach
Moratoriums | Moratorias | 暂停审批 | Moratoria
Mansion tax | Impuesto a mansiones | 豪宅税 | Podatek od rezydencji
How far people went | Hasta dónde llegó la gente | 大家走了多远 | Jak daleko poszli ludzie
The tallest buildings each plan allowed, by place. | Los edificios más altos que permitió cada plan, por lugar. | 每个方案在各类地点允许的最高建筑。 | Najwyższe budynki dopuszczone w każdym planie, według miejsca.
Near the L | Cerca del L | L车站附近 | Przy L
Near Metra | Cerca de Metra | Metra车站附近 | Przy Metrze
On main streets | En avenidas principales | 主要街道沿线 | Przy głównych ulicach
Other choices | Otras decisiones | 其他选择 | Inne wybory
Old offices turned into homes | Oficinas viejas convertidas en viviendas | 旧办公楼改住房 | Stare biura zamienione w mieszkania
Affordable homes required | Viviendas asequibles exigidas | 要求的可负担住房 | Wymagane mieszkania przystępne cenowo
3-flats | Edificios de 3 viviendas | 三户楼 | Kamienice 3-mieszkaniowe
6-flats | Edificios de 6 viviendas | 六户楼 | Kamienice 6-mieszkaniowe
Mid-rises | Edificios medianos | 中层楼 | Budynki średniej wysokości
High-rises | Edificios altos | 高层楼 | Wieżowce
Towers | Torres | 塔楼 | Wieże
Supertalls | Superrascacielos | 超高层 | Superwieżowce
No change | Sin cambio | 不变 | Bez zmian
no change | sin cambio | 不变 | bez zmian
No limit | Sin límite | 无限制 | Bez limitu
Limits | Límites | 有限制 | Limity
Short-term rentals | Alquileres de corto plazo | 短期出租 | Najem krótkoterminowy
20% (today) | 20% (hoy) | 20%（现行） | 20% (dziś)
Program details come from each agency in English. | Los detalles de cada programa vienen de cada agencia en inglés. | 项目详情由各机构以英文提供。 | Szczegóły programów pochodzą od urzędów i są po angielsku.
Income limits are HUD’s for the Chicago area, fiscal 2026: 30%, 60% and 80% are worked out from the 50% limit for each household size, and the rent is 30% of that income. | Los límites de ingresos son los de HUD para el área de Chicago, año fiscal 2026: 30%, 60% y 80% se calculan a partir del límite de 50% para cada tamaño de hogar, y el alquiler es el 30% de ese ingreso. | 收入上限采用HUD的芝加哥地区2026财年标准：30%、60%和80%按各户人数的50%上限推算，租金为该收入的30%。 | Limity dochodu pochodzą z HUD dla regionu Chicago na rok 2026: 30%, 60% i 80% wyliczamy z limitu 50% dla każdej wielkości gospodarstwa, a czynsz to 30% tego dochodu.
Programs set their own limits, so a building’s can differ. | Cada programa fija sus propios límites, así que los de un edificio pueden variar. | 各项目自行设定上限，所以具体楼宇可能不同。 | Programy ustalają własne limity, więc w danym budynku mogą być inne.
of the | de los | / | z
The stadium law: a Cook County town of 70,000 or more (Chicago or Arlington Heights) can set up an authority to own a stadium for a team such as the Bears | La ley del estadio: un municipio del condado de Cook con 70,000 habitantes o más (Chicago o Arlington Heights) puede crear una autoridad que sea dueña de un estadio para un equipo como los Bears | 体育场法：库克县7万人以上的市镇（芝加哥或阿灵顿高地）可设立机构，为熊队等球队持有体育场 | Ustawa stadionowa: miejscowość w hrabstwie Cook licząca co najmniej 70 000 mieszkańców (Chicago lub Arlington Heights) może powołać instytucję będącą właścicielem stadionu dla drużyny takiej jak Bears
Tight limits | Límites estrictos | 严格限制 | Ścisłe limity
None | Ninguna | 无 | Brak
Cuts housing | Reduce la vivienda | 减少住房 | Ogranicza mieszkania
Includes policies that cut housing | Incluye políticas que reducen la vivienda | 含减少住房的政策 | Zawiera polityki ograniczające mieszkania
Map of what the plan rezones | Mapa de lo que cambia el plan | 方案调整的分区地图 | Mapa zmian stref w planie
These are choices people made in the simulators, not a poll of Chicago. Housing counts every plan someone ran, with no names; the others count shared plans. | Son decisiones que la gente tomó en los simuladores, no una encuesta de Chicago. En vivienda se cuentan todos los planes ejecutados, sin nombres; en los demás, los compartidos. | 这些是人们在模拟器里的选择，不是芝加哥民调。住房统计所有运行过的方案，不含姓名；其他统计分享的方案。 | To wybory dokonane w symulatorach, a nie sondaż w Chicago. W mieszkaniach liczymy każdy uruchomiony plan, bez nazwisk; w pozostałych plany udostępnione.
close the whole 2027 gap | cierran todo el déficit de 2027 | 补上了2027年全部缺口 | zamyka całą lukę na 2027 r.
use some one-time money | usan algo de dinero de una sola vez | 使用了一次性资金 | używa jednorazowych pieniędzy
count on Springfield or the voters | dependen de Springfield o de los votantes | 依赖州议会或选民 | liczy na Springfield lub wyborców
Options people changed most | Opciones que más cambió la gente | 改动最多的选项 | Najczęściej zmieniane opcje
Share of plans that moved each option away from today. | Porcentaje de planes que cambió cada opción respecto a hoy. | 改动每个选项的方案比例。 | Odsetek planów, które zmieniły każdą opcję względem dziś.
No changes yet. | Sin cambios todavía. | 还没有改动。 | Jeszcze bez zmian.
Departments people funded up or down | Departamentos que la gente aumentó o recortó | 大家增减拨款的部门 | Wydziały, którym ludzie dodali lub ujęli
How many plans cut or raised each department’s 2027 budget. | Cuántos planes recortaron o aumentaron el presupuesto 2027 de cada departamento. | 有多少方案削减或增加了各部门2027年预算。 | Ile planów ścięło lub podniosło budżet każdego wydziału na 2027 r.
No plan has changed a department yet. | Ningún plan ha cambiado un departamento todavía. | 还没有方案改动部门拨款。 | Żaden plan nie zmienił jeszcze wydziału.
No budget plans shared yet | Todavía no hay planes de presupuesto compartidos | 还没有人分享预算方案 | Nie ma jeszcze udostępnionych planów budżetu
No pensions plans shared yet | Todavía no hay planes de pensiones compartidos | 还没有人分享养老金方案 | Nie ma jeszcze udostępnionych planów emerytalnych
No transit plans shared yet | Todavía no hay planes de transporte compartidos | 还没有人分享公交方案 | Nie ma jeszcze udostępnionych planów transportu
No plans shared yet | Todavía no hay planes compartidos | 还没有人分享方案 | Nie ma jeszcze udostępnionych planów
. Build one in the budget simulator and share it from the front page you get when you send it to the Council. | . Arma uno en el simulador de presupuesto y compártelo desde la portada que recibes al enviarlo al Concejo. | 。在预算模拟器里做一个，提交市议会后从头版分享。 | . Stwórz go w symulatorze budżetu i udostępnij ze strony tytułowej po wysłaniu do Rady.
. Build one in the pensions simulator and share it with the Share button. | . Arma uno en el simulador de pensiones y compártelo con el botón Compartir. | 。在养老金模拟器里做一个，用“分享”按钮分享。 | . Stwórz go w symulatorze emerytur i udostępnij przyciskiem Udostępnij.
. Build one in the transit simulator and share it from Share. | . Arma uno en el simulador de transporte y compártelo desde Compartir. | 。在公交模拟器里做一个，从“分享”发布。 | . Stwórz go w symulatorze transportu i udostępnij przez Udostępnij.
. Build one in the housing simulator and share it from the results page. | . Arma uno en el simulador de vivienda y compártelo desde la página de resultados. | 。在住房模拟器里做一个，从结果页分享。 | . Stwórz go w symulatorze mieszkań i udostępnij ze strony wyników.
Open the budget simulator | Abrir el simulador de presupuesto | 打开预算模拟器 | Otwórz symulator budżetu
Open the pensions simulator | Abrir el simulador de pensiones | 打开养老金模拟器 | Otwórz symulator emerytur
Open the transit simulator | Abrir el simulador de transporte | 打开公交模拟器 | Otwórz symulator transportu
Open the housing simulator | Abrir el simulador de vivienda | 打开住房模拟器 | Otwórz symulator mieszkań
middle year plans reach 90% funded (state law: 2058) | año intermedio en que los planes llegan al 90% de fondos (ley estatal: 2058) | 方案达到90%资金率的中位年份（州法：2058年） | środkowy rok, w którym plany osiągają 90% (prawo stanowe: 2058)
changed the payment schedule | cambió el calendario de pagos | 改变了付款时间表 | zmieniło harmonogram wpłat
borrowed with a pension bond | pidió prestado con un bono de pensiones | 用养老金债券借款 | pożyczyło, emitując obligacje emerytalne
What people chose | Lo que eligió la gente | 大家的选择 | Co wybrali ludzie
Share of shared plans picking each option. | Porcentaje de planes compartidos que eligió cada opción. | 选择每个选项的分享方案比例。 | Odsetek udostępnionych planów z każdą opcją.
Reach 90% funded by | Llegar al 90% de fondos para | 达到90%资金率的年份 | Osiągnięcie 90% do
Pension bond | Bono de pensiones | 养老金债券 | Obligacje emerytalne
Pool the funds’ investments | Juntar las inversiones de los fondos | 合并各基金投资 | Połączenie inwestycji funduszy
Every line people shared | Todas las líneas que la gente compartió | 大家分享的所有线路 | Wszystkie udostępnione linie
Proposals added most | Propuestas más agregadas | 最常添加的提案 | Najczęściej dodawane propozycje
Share of plans that switched each one on. | Porcentaje de planes que activó cada una. | 打开每项提案的方案比例。 | Odsetek planów, które włączyły każdą z nich.
Lines people drew themselves | Líneas que la gente dibujó | 大家自己画的线路 | Linie narysowane samodzielnie
Metra upgrades | Mejoras de Metra | Metra升级 | Ulepszenia Metry
Share of plans with each one. | Porcentaje de planes con cada una. | 含每项的方案比例。 | Odsetek planów z każdym z nich.
Share of plans with each switch on. | Porcentaje de planes con cada opción activada. | 打开每个开关的方案比例。 | Odsetek planów z każdym włączonym przełącznikiem.
upgraded at least one Metra line | mejoró al menos una línea de Metra | 至少升级了一条Metra线 | ulepszyło co najmniej jedną linię Metry
made the fleet cleaner | hizo la flota más limpia | 让车队更清洁 | uczyniło tabor czystszym
Map of buildings with new homes permitted in Chicago | Mapa de edificios con viviendas nuevas autorizadas en Chicago | 芝加哥获批新住房的建筑地图 | Mapa budynków z nowymi mieszkaniami dopuszczonymi w Chicago
Show or hide the list | Mostrar u ocultar la lista | 显示或隐藏列表 | Pokaż lub ukryj listę
Loading the city’s permits… | Cargando los permisos de la ciudad… | 正在加载市政许可… | Wczytywanie pozwoleń miasta…
Chicago permitted | Chicago autorizó | 芝加哥过去12个月批准了 | Chicago wydało pozwolenia na
homes in the last 12 months. | viviendas en los últimos 12 meses. | 套住房。 | mieszkań w ostatnich 12 miesiącach.
Is that enough? › | ¿Es suficiente? › | 这够吗？› | Czy to dość? ›
An address or a street in Chicago | Una dirección o calle en Chicago | 芝加哥的地址或街道 | Adres lub ulica w Chicago
What to show | Qué mostrar | 显示内容 | Co pokazać
Coming next | Lo que viene | 即将到来 | Co dalej
Buildings with 5 or more homes, newest permits first. | Edificios de 5 viviendas o más, con los permisos más recientes primero. | 5套及以上住房的建筑，最新许可在前。 | Budynki z co najmniej 5 mieszkaniami, od najnowszych pozwoleń.
Zoning changes the City Council passed for buildings with homes, newest first. | Cambios de zonificación que el Concejo aprobó para edificios con viviendas, los más recientes primero. | 市议会为含住房的建筑通过的分区变更，最新在前。 | Zmiany stref przyjęte przez Radę Miasta dla budynków z mieszkaniami, od najnowszych.
By ward | Por distrito | 按选区 | Według okręgów
By neighborhood | Por barrio | 按社区 | Według dzielnic
All of Chicago | Todo Chicago | 整个芝加哥 | Całe Chicago
What could be built here | Qué se podría construir aquí | 这里能建什么 | Co można tu zbudować
See this lot’s zoning › | Ver la zonificación de este lote › | 查看此地块的分区 › | Zobacz strefę tej działki ›
Read the ordinance › | Leer la ordenanza › | 阅读法令 › | Przeczytaj uchwałę ›
Has a permit | Ya tiene permiso | 已有许可 | Ma pozwolenie
No permit yet | Aún sin permiso | 尚无许可 | Jeszcze bez pozwolenia
Foundation permit only so far | Por ahora solo permiso de cimientos | 目前只有地基许可 | Na razie tylko pozwolenie na fundamenty
Permit expired | Permiso vencido | 许可已过期 | Pozwolenie wygasło
home | vivienda | 套 | mieszkanie
in the last 12 months | en los últimos 12 meses | 过去12个月 | w ostatnich 12 miesiącach
Where you are | Donde estás | 你所在的位置 | Gdzie jesteś
Finding you… | Buscándote… | 正在定位… | Szukamy Cię…
That’s outside Chicago. | Eso queda fuera de Chicago. | 那里不在芝加哥市内。 | To poza Chicago.
Your browser can’t share a location. Type an address instead. | Tu navegador no puede compartir la ubicación. Escribe una dirección. | 浏览器无法共享位置。请输入地址。 | Przeglądarka nie udostępnia lokalizacji. Wpisz adres.
Location is off. Type an address instead. | La ubicación está desactivada. Escribe una dirección. | 定位已关闭。请输入地址。 | Lokalizacja jest wyłączona. Wpisz adres.
The permit data didn’t load. Refresh the page to try again. | Los datos de permisos no cargaron. Actualiza la página para intentarlo de nuevo. | 许可数据未能加载。请刷新页面重试。 | Dane o pozwoleniach się nie wczytały. Odśwież stronę, aby spróbować ponownie.
Close popup | Cerrar | 关闭 | Zamknij
The city’s permit data has no “number of homes” field, so we read it from each permit’s written description. Then we check it. | Los datos de permisos no tienen un campo de “número de viviendas”, así que lo leemos en la descripción de cada permiso. Luego lo verificamos. | 市政许可数据没有“住房数量”字段，所以我们从每份许可的文字说明中读取，然后核对。 | Dane miasta nie mają pola „liczba mieszkań”, więc odczytujemy ją z opisu każdego pozwolenia. Potem to sprawdzamy.
when randomly picked permits were read a second time by hand. | cuando permisos elegidos al azar se leyeron a mano por segunda vez. | ——随机抽取的许可由人工再读一遍的结果。 | gdy losowo wybrane pozwolenia odczytano ponownie ręcznie.
A permit isn’t a finished home. | Un permiso no es una vivienda terminada. | 许可不等于建成的住房。 | Pozwolenie to nie gotowe mieszkanie.
Some are never built. Gray dots are permits that expired. | Algunas nunca se construyen. Los puntos grises son permisos vencidos. | 有些永远不会建。灰点是已过期的许可。 | Niektóre nigdy nie powstają. Szare kropki to wygasłe pozwolenia.
Each building counts once, | Cada edificio cuenta una vez, | 每栋建筑只计一次， | Każdy budynek liczymy raz,
in the year of its first permit, however many permits it needs. | en el año de su primer permiso, sin importar cuántos necesite. | 算在首个许可的年份，不论需要多少许可。 | w roku pierwszego pozwolenia, bez względu na ich liczbę.
Teardowns aren’t subtracted here. | Aquí no se restan las demoliciones. | 这里没有减去拆除的住房。 | Tu nie odejmujemy wyburzeń.
does that. | lo hace. | 里有减去后的数字。 | to robi.
and aren’t included. Offices turned into homes use a different kind of permit and aren’t either. | y no se incluyen. Las oficinas convertidas en viviendas usan otro tipo de permiso y tampoco se incluyen. | ，因此未计入。办公楼改住房用的是另一类许可，也未计入。 | i nie są wliczone. Biura zamieniane na mieszkania mają inny rodzaj pozwoleń i też ich tu nie ma.
City Clerk, Legislation API | Secretaría Municipal, API de legislación | 市书记官，立法API | Sekretarz Miasta, API legislacji
Census Bureau, Building Permits Survey | Oficina del Censo, encuesta de permisos de construcción | 人口普查局，建筑许可调查 | Biuro Spisu, badanie pozwoleń na budowę
Our code and method | Nuestro código y método | 我们的代码和方法 | Nasz kod i metoda
Print | Imprimir | 打印 | Drukuj
Each item on the docket says what it adds and where the number comes from. | Cada punto de la agenda dice cuánto suma y de dónde sale el número. | 议程上的每一项都写明增加多少，以及数字来源。 | Każdy punkt mówi, ile dodaje i skąd pochodzi liczba.
Myths | Mitos que ya viste | 你看过的误区 | Mity, które już widziałeś
Add 10,000 new homes any way you like. | Suma 10,000 viviendas nuevas como quieras. | 用任何方式新增1万套住房。 | Dodaj 10 000 nowych mieszkań dowolnym sposobem.
Race for mayor | Carrera por la alcaldía | 市长竞选 | Wyścig o fotel burmistrza
Mayor | Alcaldía | 市长 | Burmistrz
''')
R = [
 Q('From the public feeds of {}.', 'De los canales públicos de {1}.', '来自{1}的公开订阅源。', 'Z publicznych kanałów: {1}.'),
 Q('{#} plans', '{1} planes', '{1}个方案', '{1} planów'),
 Q('{#} plan', '{1} plan', '{1}个方案', '{1} plan'),
 Q('Earning up to {#}', 'Con ingresos de hasta {1}', '收入不超过{1}', 'Dochód do {1}'),
 Q('{#} people killed and {#} seriously hurt in 12 months', '{1} personas muertas y {2} con heridas graves en 12 meses', '12个月内{1}人死亡、{2}人重伤', '{1} zabitych i {2} ciężko rannych w 12 miesięcy'),
 Q('{#} person killed and {#} seriously hurt in 12 months', '{1} persona muerta y {2} con heridas graves en 12 meses', '12个月内{1}人死亡、{2}人重伤', '{1} zabity i {2} ciężko rannych w 12 miesięcy'),
 Q('{#} of the {#} are. This legislature’s term ends in January 2027, and a bill that hasn’t passed both chambers by then has to start over. The ones that matter most to Chicago come first.', '{1} de los {2} siguen ahí. El periodo de esta legislatura termina en enero de 2027, y un proyecto que no haya pasado ambas cámaras tendrá que empezar de nuevo. Los que más importan a Chicago van primero.', '{2}项中有{1}项。本届议会任期到2027年1月结束，届时未获两院通过的法案必须重新开始。对芝加哥最重要的排在前面。', '{1} z {2}. Kadencja kończy się w styczniu 2027 r., a projekt, który do tego czasu nie przejdzie obu izb, musi zacząć od nowa. Najważniejsze dla Chicago są na początku.'),
 Q('meets {}, {}', 'se reúne el {1}, {2}', '{1} {2}开会', 'zbiera się {1}, {2}'),
 Q('Every housing, street and budget meeting ({#})', 'Todas las reuniones de vivienda, calles y presupuesto ({1})', '所有住房、街道和预算会议（{1}）', 'Wszystkie posiedzenia o mieszkaniach, ulicach i budżecie ({1})'),
 Q('All {#} stories', 'Las {1} noticias', '全部{1}篇', 'Wszystkie artykuły ({1})'),
 Q('{#} of {#} tried', '{1} de {2} probadas', '已尝试{1}/{2}', 'Wypróbowano {1} z {2}'),
 Q('{#} small flats came down here.', 'Aquí se demolieron {1} edificios pequeños.', '这里拆掉了{1}栋小型公寓。', 'Zburzono tu {1} małych kamienic.'),
 Q('{#} of the {#} lots now hold one house each.', '{1} de los {2} lotes tienen ahora una sola casa.', '{2}块地中有{1}块如今各只有一栋独栋住宅。', 'Na {1} z {2} działek stoi dziś po jednym domu.'),
 Q('All {#} lots are empty.', 'Los {1} lotes están vacíos.', '{1}块地全部空置。', 'Wszystkie {1} działek jest pustych.'),
 Q('Around {} and {}', 'Cerca de {1} y {2}', '{1}与{2}附近', 'Okolice {1} i {2}'),
 Q('Add to my list: {}', 'Agregar a mi lista: {1}', '加入我的清单：{1}', 'Dodaj do mojej listy: {1}'),
 Q('Remove from my list: {}', 'Quitar de mi lista: {1}', '从我的清单移除：{1}', 'Usuń z mojej listy: {1}'),
 Q('{#} could fit', '{1} podrían servirte', '{1}项可能适合', '{1} może pasować'),
 Q('It has {#} homes; today’s zoning allows {#} on a lot this size.', 'Tiene {1} viviendas; la zonificación actual permite {2} en un lote de este tamaño.', '它有{1}套住房；按现行分区，这么大的地块只允许{2}套。', 'Ma {1} mieszkania; dzisiejsze przepisy dopuszczają {2} na działce tej wielkości.'),
 Q('most turned-on policy ({} of plans)', 'política más activada ({1} de los planes)', '打开最多的政策（{1}的方案）', 'najczęściej włączana polityka ({1} planów)'),
 Q('Most common: {} ({})', 'Lo más común: {1} ({2})', '最常见：{1}（{2}）', 'Najczęściej: {1} ({2})'),
 Q('{}: {} of plans', '{1}: {2} de los planes', '{1}：{2}的方案', '{1}: {2} planów'),
 Q('{}: {} of plans rezoned it', '{1}: lo cambió {2} de los planes', '{1}：{2}的方案调整了它', '{1}: zmieniło ją {2} planów'),
 Q('{#} less rent a month by 2041', '{1} menos de alquiler al mes para 2041', '到2041年月租低{1}', 'Czynsz niższy o {1} miesięcznie do 2041 r.'),
 Q('{} near the L and Metra', '{1} cerca del L y Metra', 'L和Metra车站附近的{1}', '{1} przy L i Metrze'),
 Q('{} near the L', '{1} cerca del L', 'L车站附近的{1}', '{1} przy L'),
 Q('{} near Metra', '{1} cerca de Metra', 'Metra车站附近的{1}', '{1} przy Metrze'),
 Q('{} on main streets', '{1} en avenidas principales', '主要街道沿线的{1}', '{1} przy głównych ulicach'),
 Q('added most ({} of plans)', 'la más agregada ({1} de los planes)', '添加最多（{1}的方案）', 'dodawana najczęściej ({1} planów)'),
 Q('Permits through {}.', 'Permisos hasta el {1}.', '许可截至{1}。', 'Pozwolenia do {1}.'),
 Q('Permitted {}', 'Autorizado el {1}', '{1}获批', 'Pozwolenie: {1}'),
 Q('Passed {}', 'Aprobado el {1}', '{1}通过', 'Przyjęto {1}'),
 Q('Homes permitted since {#}', 'Viviendas autorizadas desde {1}', '{1}年以来获批的住房', 'Mieszkania dopuszczone od {1} r.'),
 Q('Homes permitted since {#}. Tap one, here or on the map.', 'Viviendas autorizadas desde {1}. Toca uno, aquí o en el mapa.', '{1}年以来获批的住房。在这里或地图上点一个。', 'Mieszkania dopuszczone od {1} r. Dotknij tutaj albo na mapie.'),
 Q('homes permitted since {#}', 'viviendas autorizadas desde {1}', '{1}年以来获批的住房', 'mieszkań dopuszczonych od {1} r.'),
 Q('homes permitted within half a mile since {#}', 'viviendas autorizadas a menos de media milla desde {1}', '{1}年以来半英里内获批的住房', 'mieszkań dopuszczonych w promieniu pół mili od {1} r.'),
 Q('No new homes permitted here since {#}.', 'Ninguna vivienda nueva autorizada aquí desde {1}.', '{1}年以来这里没有新住房获批。', 'Od {1} r. nie dopuszczono tu nowych mieszkań.'),
 Q('Ward {#}’s record', 'Historial del distrito {1}', '第{1}选区的记录', 'Dorobek okręgu {1}'),
 Q('{#}% of the Census count.', '{1}% del conteo del Censo.', '相当于普查数字的{1}%。', '{1}% liczby ze spisu.'),
 Q('That’s our total next to the Census Bureau’s yearly permit survey for Chicago, {}. A typical year differs by {}.', 'Es nuestro total frente a la encuesta anual de permisos del Censo para Chicago, {1}. Un año típico difiere en {2}.', '这是我们的总数与人口普查局芝加哥年度许可调查（{1}）的比较。一般年份相差{2}。', 'To nasza suma obok rocznego badania pozwoleń Biura Spisu dla Chicago, {1}. Typowy rok różni się o {2}.'),
 Q('{#} of {#} matched exactly', '{1} de {2} coincidieron exactamente', '{2}份中有{1}份完全一致', '{1} z {2} zgadzało się dokładnie'),
 Q('{#} permits since {#} gave no home count', '{1} permisos desde {2} no indicaban cuántas viviendas', '{2}年以来有{1}份许可没有写明住房数量', '{1} pozwoleń od {2} r. nie podało liczby mieszkań'),
 Q('lists zoning changes whose application says how many homes are planned. Many are scans read by computer; a check of {#} matched {#}.', 'muestra cambios de zonificación cuya solicitud dice cuántas viviendas se planean. Muchas son escaneos leídos por computadora; al revisar {1}, coincidieron {2}.', '列出申请书写明计划住房数量的分区变更。许多是由电脑识读的扫描件；抽查{1}份，{2}份一致。', 'pokazuje zmiany stref, w których wniosek podaje liczbę planowanych mieszkań. Wiele to skany odczytane komputerowo; w próbie {1} zgadzało się {2}.'),
 Q('Around {}', 'Cerca de {1}', '{1}附近', 'Okolice {1}'),
]
