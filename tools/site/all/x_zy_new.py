"""Dec. 30, 2026: the home page that leads with what's new, and our own number beside a story (tools/news/tryit.py)."""
from i18n_re import rows, P, Q
T = rows("""
Building and repairs | Obras y reparaciones | 建设维修 | Budowa i naprawy
Building and repairs › | Obras y reparaciones › | 建设维修 › | Budowa i naprawy ›
‹ Building and repairs | ‹ Obras y reparaciones | ‹ 建设维修 | ‹ Budowa i naprawy
Paste the code into your story. Charts in City data have an Embed button too. | Pega el código en tu nota. Las gráficas de Datos de la ciudad también tienen un botón Insertar. | 将代码粘贴到你的报道中。“城市数据”里的图表也有嵌入按钮。 | Wklej kod do swojego tekstu. Wykresy w dziale Dane o mieście też mają przycisk Osadź.
by then last year. | a esa fecha del año pasado. | 人。 | rok temu do tego dnia.
by then in 2025. | a esa fecha de 2025. | 人（2025年）。 | do tego dnia w 2025 r.
by then in 2026. | a esa fecha de 2026. | 人（2026年）。 | do tego dnia w 2026 r.
by then in 2027. | a esa fecha de 2027. | 人（2027年）。 | do tego dnia w 2027 r.
What’s new in Chicago | Lo nuevo en Chicago | 芝加哥最新动态 | Co nowego w Chicago
News, votes and city records, with the tools to test a change. | Noticias, votaciones y registros de la ciudad, con herramientas para probar un cambio. | 新闻、表决和市政记录，以及测试各种改变的工具。 | Wiadomości, głosowania i dane miasta oraz narzędzia do sprawdzania zmian.
City budget | Presupuesto de la ciudad | 市预算 | Budżet miasta
Transit and streets | Transporte y calles | 公交与街道 | Transport i ulice
Today, the date | Hoy | 今天 | Dziś
Yesterday | Ayer | 昨天 | Wczoraj
Next | Próximo | 接下来 | Następne
All news | Todas las noticias | 全部新闻 | Wszystkie wiadomości
Full calendar | Calendario completo | 完整日历 | Cały kalendarz
City Council passes the 2027 budget, 27–23 | El Concejo Municipal aprueba el presupuesto 2027, 27–23 | 市议会以27比23通过2027年预算 | Rada Miasta przyjmuje budżet na 2027 r., 27–23
See what changed | Ver qué cambió | 查看变化 | Zobacz, co się zmieniło
City permits, one week | Permisos de la ciudad, una semana | 市政府许可，一周 | Pozwolenia miejskie, jeden tydzień
City Council vote | Votación del Concejo Municipal | 市议会表决 | Głosowanie Rady Miasta
New poll of the race for mayor | Nueva encuesta sobre la alcaldía | 市长竞选最新民调 | Nowy sondaż przed wyborami burmistrza
short in the 2028 budget, by our estimate | faltan en el presupuesto 2028, según nuestro cálculo | 是我们估算的2028年预算缺口 | brakuje w budżecie na 2028 r., według naszych szacunków
Close the gap | Cerrar el déficit | 填补缺口 | Zamknij lukę
Change the zoning | Cambiar la zonificación | 修改区划 | Zmień plan zabudowy
of the CTA’s 2019 riders are back | de los pasajeros de la CTA de 2019 han vuelto | 的CTA 2019年客流已恢复 | pasażerów CTA z 2019 r. wróciło
Draw a new line | Dibujar una línea nueva | 画一条新线路 | Narysuj nową linię
compared on trains, traffic, parking and hotels | comparados en trenes, tráfico, estacionamiento y hoteles | 按列车、交通、停车和酒店比较 | porównane pod kątem pociągów, ruchu, parkingów i hoteli
stadium sites compared on trains, traffic, parking and hotels | sitios para el estadio comparados en trenes, tráfico, estacionamiento y hoteles | 个球场选址，按列车、交通、停车和酒店比较 | lokalizacji stadionu porównanych pod kątem pociągów, ruchu, parkingów i hoteli
Compare the sites | Comparar los sitios | 比较选址 | Porównaj lokalizacje
on Chicago housing, transit, taxes and pensions | de ley sobre vivienda, transporte, impuestos y pensiones de Chicago | 涉及芝加哥住房、公交、税收和养老金 | ustaw o mieszkaniach, transporcie, podatkach i emeryturach w Chicago
See the bills | Ver los proyectos | 查看法案 | Zobacz projekty
is Election Day | es el día de la elección | 是选举日 | to dzień wyborów
to the runoff, if one is needed | para la segunda vuelta, si hace falta | 距第二轮投票（如需举行） | do drugiej tury, jeśli będzie potrzebna
Every new building, on a map | Cada edificio nuevo, en un mapa | 地图上的每栋新建筑 | Każdy nowy budynek na mapie
Look up your address | Busca tu dirección | 查询您的地址 | Sprawdź swój adres
Try it in the budget | Probarlo en el presupuesto | 在预算中试试 | Wypróbuj w budżecie
Try a change | Probar un cambio | 试着调整 | Wypróbuj zmianę
Try it on the map | Probarlo en el mapa | 在地图上试试 | Wypróbuj na mapie
See the route | Ver la ruta | 查看线路 | Zobacz trasę
See this site | Ver este sitio | 查看此选址 | Zobacz tę lokalizację
See the zoning here | Ver la zonificación aquí | 查看此处区划 | Zobacz plan zabudowy
Change the payments | Cambiar los pagos | 调整付款 | Zmień wpłaty
a year from $25 a month per worker at large employers | al año con $25 al mes por trabajador en empresas grandes | 每年，若大型雇主每名员工每月缴25美元 | rocznie z opłaty 25 $ miesięcznie od pracownika w dużych firmach
more a year if the lease and cloud tax goes to 20% | más al año si el impuesto a la nube y al arrendamiento de equipos sube a 20% | 每年增收，若设备租赁和云软件税升至20% | rocznie więcej, jeśli podatek od leasingu i chmury wzrośnie do 20%
a year if the garbage fee covered the full cost | al año si la tarifa de basura cubriera todo el costo | 每年，若垃圾费覆盖全部成本 | rocznie, gdyby opłata za śmieci pokrywała cały koszt
a year from a $3 downtown fee, by the Metropolitan Planning Council’s estimate | al año con una tarifa de $3 en el centro, según el Metropolitan Planning Council | 每年，来自3美元的市中心通行费（Metropolitan Planning Council 估算） | rocznie z opłaty 3 $ za wjazd do centrum, według Metropolitan Planning Council
a year from 77 cents more on every Uber and Lyft trip | al año con 77 centavos más por cada viaje de Uber y Lyft | 每年，若每次 Uber 和 Lyft 行程加收77美分 | rocznie z 77 centów więcej za każdy przejazd Uberem i Lyftem
a year from a 1% city tax on groceries | al año con un impuesto municipal de 1% a los comestibles | 每年，来自1%的市食品杂货税 | rocznie z 1% miejskiego podatku od żywności
a year from raising the ticket tax to 10% | al año por subir a 10% el impuesto a las entradas | 每年，来自门票税升至10% | rocznie z podwyżki podatku od biletów do 10%
a year from raising the sports betting tax to 20% | al año por subir a 20% el impuesto a las apuestas deportivas | 每年，来自体育博彩税升至20% | rocznie z podwyżki podatku od zakładów sportowych do 20%
a year from a higher tax on sales over $1 million | al año con un impuesto mayor a las ventas de más de $1 millón | 每年，来自对100万美元以上房产交易提高税率 | rocznie z wyższego podatku od sprzedaży powyżej 1 mln $
a year from the new charge on empty lots and buildings | al año por el nuevo cargo a lotes y edificios vacíos | 每年，来自对空地和空置建筑的新收费 | rocznie z nowej opłaty za puste działki i budynki
a year from citywide bus and bike lane cameras | al año por las cámaras en carriles de bus y bici en toda la ciudad | 每年，来自全市公交和自行车道摄像头 | rocznie z kamer na buspasach i drogach rowerowych w całym mieście
more for the city if the TIF surplus matched 2026’s $1 billion | más para la ciudad si el excedente TIF igualara los $1,000 millones de 2026 | 市政府可多得，若TIF盈余达到2026年的10亿美元 | więcej dla miasta, gdyby nadwyżka TIF dorównała 1 mld $ z 2026 r.
a year at most from the city’s share of a sales tax on services | al año, como máximo, por la parte de la ciudad de un impuesto a los servicios | 每年最多，来自服务业销售税的市级分成 | rocznie co najwyżej z miejskiej części podatku od usług
of a police settlement comes due in 2028. The city can borrow it or pay it | de un acuerdo policial vencen en 2028. La ciudad puede pedirlos prestados o pagarlos | 的警察案件和解金将于2028年到期。市政府可以借款或直接支付 | ugody policyjnej przypada na 2028 r. Miasto może pożyczyć lub zapłacić
more a year on a typical home for each $100 million added to the city’s levy | más al año en una casa típica por cada $100 millones que se sumen al impuesto de la ciudad | 每年，市房产税每增加1亿美元，普通住宅多付的金额 | rocznie więcej od typowego domu za każde 100 mln $ dodane do podatku miejskiego
the city’s pension payment in 2027 | el pago de pensiones de la ciudad en 2027 | 2027年市政府的养老金付款 | wpłata miasta na emerytury w 2027 r.
weekday trips that wouldn’t be on transit today, in our model | viajes por día hábil que hoy no se hacen en transporte público, según nuestro modelo | 个工作日行程，是目前不乘公交的新增出行（我们的模型） | przejazdów w dzień roboczy, których dziś nie ma w transporcie publicznym, według naszego modelu
homes by 2041 from coach houses and basement units citywide, in our simulator | viviendas para 2041 con casas traseras y sótanos en toda la ciudad, según nuestro simulador | 套住房，到2041年来自全市后院屋和地下室单元（我们的模拟器） | mieszkań do 2041 r. z domków na tyłach i suteren w całym mieście, według naszego symulatora
homes in Chicago by 2041 from allowing two- and three-flats on every residential lot | viviendas en Chicago para 2041 si se permiten edificios de dos y tres pisos en cada lote residencial | 套住房，到2041年来自允许所有住宅地块建两至三户楼 | mieszkań w Chicago do 2041 r., jeśli na każdej działce mieszkalnej wolno będzie budować domy z 2–3 mieszkaniami
more homes by 2041 with six stories allowed near the L, in our simulator | viviendas más para 2041 si se permiten seis pisos cerca del L, según nuestro simulador | 套新增住房，到2041年，若L站附近允许六层楼（我们的模拟器） | mieszkań więcej do 2041 r., jeśli przy stacjach L wolno będzie budować sześć pięter, według naszego symulatora
affordable homes by 2041 at today’s 20%, with six stories allowed near the L | viviendas asequibles para 2041 con el 20% actual, si se permiten seis pisos cerca del L | 套可负担住房，到2041年，按现行20%且L站附近允许六层楼 | przystępnych mieszkań do 2041 r. przy obecnych 20%, jeśli przy stacjach L wolno będzie budować sześć pięter
homes by 2041 if a quarter of the office space that could convert does | viviendas para 2041 si se convierte una cuarta parte de las oficinas que podrían convertirse | 套住房，到2041年，若四分之一可改造的办公空间完成改造 | mieszkań do 2041 r., jeśli przebudowana zostanie jedna czwarta nadających się do tego biur
homes back on the market if short-term rentals were limited to main homes | viviendas de vuelta al mercado si los alquileres de corto plazo se limitaran a la residencia principal | 套住房重回市场，若短租仅限自住房 | mieszkań wróciłoby na rynek, gdyby najem krótkoterminowy ograniczyć do głównych mieszkań
homes by 2041 from tripling the city’s social housing fund | viviendas para 2041 si se triplica el fondo de vivienda social de la ciudad | 套住房，到2041年来自将市社会住房基金增至三倍 | mieszkań do 2041 r. z potrojenia miejskiego funduszu mieszkań społecznych
homes back in use by 2041 from a tax on empty homes | viviendas de nuevo en uso para 2041 con un impuesto a las viviendas vacías | 套住房重新启用，到2041年来自空置房税 | mieszkań wróci do użytku do 2041 r. dzięki podatkowi od pustostanów
fewer homes by 2041 if rent control covers new buildings, in our simulator | viviendas menos para 2041 si el control de rentas cubre edificios nuevos, según nuestro simulador | 套住房减少，到2041年，若租金管制涵盖新建筑（我们的模拟器） | mieszkań mniej do 2041 r., jeśli kontrola czynszów obejmie nowe budynki, według naszego symulatora
fewer homes by 2041 from downzoning, in our simulator | viviendas menos para 2041 al reducir la zonificación, según nuestro simulador | 套住房减少，到2041年，因降低区划密度（我们的模拟器） | mieszkań mniej do 2041 r. po zaostrzeniu planu zabudowy, według naszego symulatora
homes by 2041 from allowing six stories near every L station | viviendas para 2041 si se permiten seis pisos cerca de cada estación del L | 套住房，到2041年来自允许每个L站附近建六层楼 | mieszkań do 2041 r., jeśli przy każdej stacji L wolno będzie budować sześć pięter
homes by 2041 from two-flats on half of the city’s empty lots | viviendas para 2041 con edificios de dos pisos en la mitad de los lotes vacíos de la ciudad | 套住房，到2041年来自在市属空地的一半上建两户楼 | mieszkań do 2041 r. z domów dwurodzinnych na połowie pustych działek miasta
of fans would take a train to Hammond, by our estimate | de los aficionados iría en tren a Hammond, según nuestro cálculo | 的球迷会乘列车去 Hammond（我们的估算） | kibiców pojechałoby pociągiem do Hammond, według naszych szacunków
of fans would take a train to Arlington Park, by our estimate | de los aficionados iría en tren a Arlington Park, según nuestro cálculo | 的球迷会乘列车去 Arlington Park（我们的估算） | kibiców pojechałoby pociągiem do Arlington Park, według naszych szacunków
of fans would take a train to South Works, by our estimate | de los aficionados iría en tren a South Works, según nuestro cálculo | 的球迷会乘列车去 South Works（我们的估算） | kibiców pojechałoby pociągiem do South Works, według naszych szacunków
of fans would take a train to Michael Reese, by our estimate | de los aficionados iría en tren a Michael Reese, según nuestro cálculo | 的球迷会乘列车去 Michael Reese（我们的估算） | kibiców pojechałoby pociągiem do Michael Reese, według naszych szacunków
of fans would take a train to Rate Field, by our estimate | de los aficionados iría en tren a Rate Field, según nuestro cálculo | 的球迷会乘列车去 Rate Field（我们的估算） | kibiców pojechałoby pociągiem do Rate Field, według naszych szacunków
of fans would take a train to Soldier Field, by our estimate | de los aficionados iría en tren a Soldier Field, según nuestro cálculo | 的球迷会乘列车去 Soldier Field（我们的估算） | kibiców pojechałoby pociągiem do Soldier Field, według naszych szacunków
of fans would take a train to the north end of Soldier Field, by our estimate | de los aficionados iría en tren al extremo norte de Soldier Field, según nuestro cálculo | 的球迷会乘列车去 Soldier Field 北端（我们的估算） | kibiców pojechałoby pociągiem na północny kraniec Soldier Field, według naszych szacunków
Previous story | Noticia anterior | 上一条 | Poprzednia wiadomość
Next story | Siguiente noticia | 下一条 | Następna wiadomość
Pause | Pausa | 暂停 | Wstrzymaj
Play | Reproducir | 播放 | Odtwórz
Change the zoning | Cambia la zonificación | 修改区划 | Zmień plan zabudowy
Draw a new line | Traza una línea nueva | 画一条新线路 | Narysuj nową linię
Close the gap | Cierra el déficit | 填补缺口 | Zamknij lukę
Pay down the debt | Reduce la deuda | 减少欠款 | Spłać dług
Compare the sites | Compara los sitios | 比较选址 | Porównaj lokalizacje
See what’s being built | Mira qué se construye | 看看在建什么 | Zobacz, co się buduje
Who’s running | Quiénes se postulan | 谁在参选 | Kto kandyduje
What passed | Qué se aprobó | 通过了什么 | Co uchwalono
Housing, transit and money | Vivienda, transporte y dinero | 住房、交通与财政 | Mieszkania, transport i finanse
Two-flats and empty shops | Edificios de dos pisos y locales vacíos | 两层公寓与空置店铺 | Dwupiętrowce i puste lokale
Votes and meetings | Votaciones y reuniones | 投票与会议 | Głosowania i posiedzenia
Short lessons | Lecciones breves | 简短课程 | Krótkie lekcje
All tools | Todas las herramientas | 所有工具 | Wszystkie narzędzia
Two-flats, empty shops and stalled projects | Edificios de dos pisos, locales vacíos y proyectos detenidos | 两层公寓、空置店铺与停滞项目 | Dwupiętrowce, puste lokale i wstrzymane projekty
City Council vote, Dec. 29 | Votación del Concejo Municipal, 29 de dic. | 市议会投票，12月29日 | głosowanie Rady Miasta, 29 grudnia
All city data | Todos los datos | 全部城市数据 | Wszystkie dane
All stories | Todas las historias | 全部报道 | Wszystkie materiały
New homes | Viviendas nuevas | 新住房 | Nowe mieszkania
permitted in the past year | con permiso en el último año | 过去一年获批 | z pozwoleniem w ostatnim roku
needed a year | necesarias al año | 每年所需 | potrzebnych rocznie
bills that affect Chicago | proyectos de ley que afectan a Chicago | 项与芝加哥有关的法案 | projektów ustaw dotyczących Chicago
so far this year | en lo que va del año | 今年以来 | od początku roku
became law | ya son ley | 已成为法律 | stało się prawem
CTA riders | Pasajeros de la CTA | CTA乘客 | Pasażerowie CTA
of 2019’s riders are back | de los pasajeros de 2019 han vuelto | 的2019年乘客量已恢复 | pasażerów z 2019 r. wróciło
Read the story | Leer la historia | 阅读报道 | Czytaj materiał
people are running. See who paid for each campaign. | personas se postulan. Mira quién pagó cada campaña. | 人参选。看看谁为每个竞选出资。 | osób kandyduje. Zobacz, kto płacił za każdą kampanię.
new buildings have no business downstairs. | edificios nuevos no tienen ningún negocio en la planta baja. | 新楼底层没有商家。 | nowych budynków nie ma na parterze żadnej firmy.
approved housing plans have nothing to show for it. | planes de vivienda aprobados no han dado ningún resultado. | 获批的住房计划毫无进展。 | zatwierdzonych planów mieszkaniowych nie przyniosło niczego.
of the lots where one was torn down are still empty. | de los lotes donde se demolió uno siguen vacíos. | 的拆除地块仍然空着。 | działek po rozbiórce wciąż stoi pustych.
Takes effect | Entra en vigor | 生效 | Wchodzi w życie
Projects | Proyectos | 项目 | Inwestycje
Follow the city | Sigue a la ciudad | 关注城市动态 | Śledź sprawy miasta
No savings or revenue yet | Todavía sin ahorros ni ingresos | 还没有节省或收入 | Jeszcze bez oszczędności i dochodów
More years for Chicago and downstate TIF districts | Más años para distritos TIF de Chicago y del sur del estado | 延长芝加哥及州内其他地区TIF区的期限 | Więcej lat dla okręgów TIF w Chicago i na południu stanu
More years for Chicago and suburban TIF districts | Más años para distritos TIF de Chicago y los suburbios | 延长芝加哥及郊区TIF区的期限 | Więcej lat dla okręgów TIF w Chicago i na przedmieściach
Cook County’s 2023 tax sale moves to December 2026 | La venta de impuestos de 2023 del condado de Cook pasa a diciembre de 2026 | 库克县2023年度税务拍卖推迟至2026年12月 | Sprzedaż zaległych podatków za 2023 r. w hrabstwie Cook przesunięta na grudzień 2026 r.
""")
R = [
 Q('{} {#}%, {} {#}%, {} {#}%. Another {#}% aren’t sure.', '{1} {2}%, {3} {4}%, {5} {6}%. Otro {7}% no está seguro.', '{1} {2}%，{3} {4}%，{5} {6}%。另有{7}%尚未决定。', '{1} {2}%, {3} {4}%, {5} {6}%. Kolejne {7}% nie wie.'),
 Q('{#} new buildings permitted, with {#} homes', '{1} edificios nuevos con permiso, con {2} viviendas', '{1}栋新建筑获批，共{2}套住房', 'Pozwolenia na nowe budynki: {1}, mieszkań: {2}'),
 Q('{#} new building permitted, with {#} homes', '{1} edificio nuevo con permiso, con {2} viviendas', '{1}栋新建筑获批，共{2}套住房', 'Pozwolenia na nowe budynki: {1}, mieszkań: {2}'),
 Q('City Council approves {#} zoning changes', 'El Concejo Municipal aprueba {1} cambios de zonificación', '市议会批准{1}项区划变更', 'Rada Miasta zatwierdza zmiany planu zabudowy: {1}'),
 Q('homes permitted in {#}. The city needs {#} a year.', 'viviendas con permiso en {1}. La ciudad necesita {2} al año.', '套住房在{1}年获批。全市每年需要{2}套。', 'mieszkań z pozwoleniem w {1} r. Miasto potrzebuje {2} rocznie.'),
 Q('homes permitted in Ward {#} in the past year', 'viviendas con permiso en el Distrito {1} en el último año', '套住房过去一年在第{1}选区获批', 'mieszkań z pozwoleniem w okręgu {1} w ostatnim roku'),
 Q('home permitted in Ward {#} in the past year', 'vivienda con permiso en el Distrito {1} en el último año', '套住房过去一年在第{1}选区获批', 'mieszkanie z pozwoleniem w okręgu {1} w ostatnim roku'),
 Q('homes permitted in {#}', 'viviendas con permiso en {1}', '套住房在{1}年获批', 'mieszkań z pozwoleniem w {1} r.'),
 Q('{#} of {#}', '{1} de {2}', '{1}/{2}', '{1} z {2}'), Q('City Council vote, {}', 'Votación del Concejo Municipal, {1}', '市议会投票，{1}', 'głosowanie Rady Miasta, {1}'),
 Q('Story {#} of {#}', 'Noticia {1} de {2}', '第{1}条，共{2}条', 'Wiadomość {1} z {2}'),
 Q('{#} bills', '{1} proyectos', '{1}项法案', '{1} projektów'), Q('{#} sites', '{1} sitios', '{1}个选址', 'Lokalizacje: {1}'), Q('{#} days', '{1} días', '{1}天', 'Dni: {1}'), Q('{#} day', '{1} día', '{1}天', '{1} dzień'),
 P('to Election Day, Feb. 23', 'para el día de la elección, @1', '距选举日@1', 'do dnia wyborów, @1'),
 # the change of year (tools/progress/newyear.py)
 Q('homes so far in {#}. Closing the housing shortage by 2041 would take about', 'viviendas en lo que va de {1}. Cerrar el déficit para 2041 exigiría unas', '套住房（{1}年至今）。要在2041年前补上缺口，每年大约需要', 'mieszkań w {1} r. (do tej pory). Likwidacja niedoboru do 2041 r. wymagałaby rocznie około'),
 Q('homes in {#}. Closing the housing shortage by 2041 would take about', 'viviendas en {1}. Cerrar el déficit para 2041 exigiría unas', '套住房（{1}年全年）。要在2041年前补上缺口，每年大约需要', 'mieszkań w {1} r. Likwidacja niedoboru do 2041 r. wymagałaby rocznie około'),
 Q('It takes about {#} homes a year just to keep the shortage from growing, and Chicago last did that in {#}. Homes also come down: about {#} in {#}, which leaves a net gain of about {#}.', 'Hacen falta unas {1} viviendas al año solo para que el déficit no crezca, y Chicago lo logró por última vez en {2}. También se demuelen: unas {3} en {4}, lo que deja unas {5} netas.', '每年约需{1}套住房才能不让缺口扩大，上次做到是{2}年。也有住房被拆：{4}年约{3}套，净增约{5}套。', 'Potrzeba około {1} mieszkań rocznie, by niedobór nie rósł; ostatnio udało się to w {2} r. Mieszkań też ubywa: w {4} r. około {3}, co daje netto około {5}.'),
 Q('{#} homes permitted in {#}.', '{1} viviendas con permiso en {2}.', '{2}年获批 {1} 套住房。', '{1} mieszkań z pozwoleniem w {2} r.'),
 Q('CTA is at {#} of its 2019 riders, up {#} in {#}.', 'La CTA tiene {1} de los pasajeros de 2019, {2} más en {3}.', 'CTA 客流为2019年的 {1}，{3}年增长 {2}。', 'CTA ma {1} pasażerów z 2019 r., w {3} r. o {2} więcej.'),
 Q('CTA is at {#} of its 2019 riders, down {#} in {#}.', 'La CTA tiene {1} de los pasajeros de 2019, {2} menos en {3}.', 'CTA 客流为2019年的 {1}，{3}年下降 {2}。', 'CTA ma {1} pasażerów z 2019 r., w {3} r. o {2} mniej.'),
 *[Q('{#} people had died in traffic by {}, ' + e + ' {#} by then in {#}.', '{1} personas habían muerto en el tránsito al {2}, frente a {3} a esa fecha de {4}.', '截至 {2}，已有 {1} 人死于交通事故，{4}年同期为 {3} 人。', 'Do {2} w ruchu drogowym zginęło {1} osób, w {4} r. do tego dnia {3}.') for e in ('up from', 'down from', 'the same as')],
 Q('Not in {#}.', 'En {1}, no.', '{1}年没有。', 'Nie w {1} r.'), Q('Yes, in {#}.', 'En {1}, sí.', '{1}年达到了。', 'Tak, w {1} r.'), Q('Filled in {#}, by the same date', 'Reparados en {1}, a la misma fecha', '{1}年同期已修补', 'Załatane w {1} r. do tej samej daty'), Q('Filled in {#}', 'Reparados en {1}', '{1}年已修补', 'Załatane w {1} r.'),
 Q('They were. {#} had the fewest traffic deaths since at least {#}. {#} was worse:', 'Lo eran. {1} tuvo la menor cantidad de muertes viales desde al menos {2}. {3} fue peor:', '曾经是。{1}年交通死亡人数为至少{2}年以来最低。{3}年更糟：', 'Były. W {1} r. zginęło najmniej osób co najmniej od {2} r. {3} był gorszy:'),
 Q('{#} had the fewest traffic deaths since at least {#}. {#} was higher', '{1} tuvo la menor cifra de muertes de tránsito desde al menos {2}. {3} fue más alto', '{1}年交通死亡人数为至少{2}年以来最低，{3}年有所上升', 'W {1} roku zginęło najmniej osób od co najmniej {2}. W {3} było ich więcej'),
 Q('{#} had the fewest traffic deaths since at least {#}. {#} was lower', '{1} tuvo la menor cifra de muertes de tránsito desde al menos {2}. {3} fue más bajo', '{1}年交通死亡人数为至少{2}年以来最低，{3}年更低', 'W {1} roku zginęło najmniej osób od co najmniej {2}. W {3} było ich mniej'),
 Q('{#} had the fewest traffic deaths since at least {#}. {#} was running higher', '{1} tuvo la menor cifra de muertes de tránsito desde al menos {2}. {3} iba más alto', '{1}年交通死亡人数为至少{2}年以来最低，{3}年同期更高', 'W {1} roku zginęło najmniej osób od co najmniej {2}. W {3} było ich dotąd więcej'),
 Q('{#} had the fewest traffic deaths since at least {#}. {#} was running lower', '{1} tuvo la menor cifra de muertes de tránsito desde al menos {2}. {3} iba más bajo', '{1}年交通死亡人数为至少{2}年以来最低，{3}年同期更低', 'W {1} roku zginęło najmniej osób od co najmniej {2}. W {3} było ich dotąd mniej'),
 Q('{#} against {#}', '{1} frente a {2}', '{1}年与{2}年对比', '{1} wobec {2}'), Q('for streets in {#}', 'para calles en {1}', '用于{1}年街道', 'na ulice w {1} r.'), Q('The biggest projects permitted in {#}', 'Los proyectos más grandes autorizados en {1}', '{1}年批准的最大项目', 'Największe projekty z pozwoleniem w {1} r.'),
 Q('More people biking were seriously hurt in {#} than in any year since at least {#}', 'En {1} resultaron gravemente heridas más personas en bicicleta que en cualquier año desde al menos {2}', '{1}年骑车受重伤的人数是至少{2}年以来最多的', 'W {1} r. ciężko rannych zostało więcej rowerzystów niż w którymkolwiek roku co najmniej od {2}'),
 Q('No address near {#} on {}.', 'No hay ninguna dirección cerca del {1} en {2}.', '{2} 上 {1} 号附近没有地址。', 'Brak adresu w pobliżu numeru {1} przy {2}.'),
 Q('{#} added to the gap', '{1} más de déficit', '缺口增加 {1}', 'Luka większa o {1}'),
 Q('City data › {}', 'Datos de la ciudad › {1}', '城市数据 › {1}', 'Dane o mieście › {1}'),
]
