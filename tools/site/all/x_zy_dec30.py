"""Dec. 30, 2026: the five-item menu, home, 2027 budget, your address, What's next, City data and Tools (written by tools/site/hubs.py), and news by subject."""
from i18n_re import rows, P, Q
T = rows("""
2027 budget | Presupuesto 2027 | 2027年预算 | Budżet 2027
City data | Datos de la ciudad | 城市数据 | Dane o mieście
Shape Chicago pages | Páginas de Shape Chicago | Shape Chicago 页面 | Strony Shape Chicago
What passed, and what changes | Qué se aprobó y qué cambia | 通过了什么，有哪些变化 | Co przyjęto i co się zmienia
Fourteen candidates, and your ballot | Catorce candidatos y tu boleta | 14位候选人和你的选票 | Czternaścioro kandydatów i Twoja karta
Your ward, ballot, zoning and grants | Tu distrito, boleta, zonificación y subsidios | 你的选区、选票、分区和补助 | Twój okręg, karta, strefowanie i dotacje
Housing, getting around, city money | Vivienda, transporte y dinero de la ciudad | 住房、出行和市政资金 | Mieszkania, transport, pieniądze miasta
Housing, getting around and city money | Vivienda, transporte y dinero de la ciudad | 住房、出行和市政资金 | Mieszkania, transport i pieniądze miasta
Simulators, lessons and shared plans | Simuladores, lecciones y planes compartidos | 模拟器、课程和大家分享的方案 | Symulatory, lekcje i udostępnione plany
Our analysis | Nuestro análisis | 我们的分析 | Nasze analizy
Follow | Sigue | 关注 | Śledź
Look up an address | Busca una dirección | 查询地址 | Sprawdź adres
Look up your address | Busca tu dirección | 查询你的地址 | Sprawdź swój adres
Ward records | Registros por distrito | 选区记录 | Dane o okręgach
Search | Buscar | 搜索 | Szukaj
Show | Mostrar | 显示 | Pokaż
Chicago’s 2027 budget passed | Se aprobó el presupuesto 2027 de Chicago | 芝加哥2027年预算已通过 | Budżet Chicago na 2027 rok przyjęty
$17.6 billion, approved 27–23 on Dec. 29, with no city property tax increase. | $17,600 millones, aprobado 27 a 23 el 29 de diciembre, sin aumento del impuesto municipal a la propiedad. | 176亿美元，12月29日以27比23通过，不提高市房产税。 | 17,6 mld dol., przyjęty 27 do 23 głosów 29 grudnia, bez podwyżki miejskiego podatku od nieruchomości.
Chicago votes for mayor Feb. 23 | Chicago elige alcalde el 23 de febrero | 芝加哥2月23日选举市长 | Chicago wybiera burmistrza 23 lutego
Chicago votes for mayor today | Chicago elige alcalde hoy | 芝加哥今天选举市长 | Chicago wybiera dziś burmistrza
Early voting is open. Fourteen candidates are on the ballot. | La votación anticipada está abierta. Hay catorce candidatos en la boleta. | 提前投票已开始。选票上有14位候选人。 | Wczesne głosowanie trwa. Na karcie jest czternaścioro kandydatów.
Polls are open 6 a.m. to 7 p.m. Fourteen candidates are on the ballot. | Las casillas abren de 6 a.m. a 7 p.m. Hay catorce candidatos en la boleta. | 投票站早6点至晚7点开放。选票上有14位候选人。 | Lokale są otwarte od 6:00 do 19:00. Na karcie jest czternaścioro kandydatów.
Polls are open 6 a.m. to 7 p.m. | Las casillas abren de 6 a.m. a 7 p.m. | 投票站早6点至晚7点开放。 | Lokale są otwarte od 6:00 do 19:00.
What it means | Qué significa | 意味着什么 | Co to oznacza
What the 2027 budget changed | Qué cambió el presupuesto 2027 | 2027年预算改变了什么 | Co zmienił budżet na 2027 rok
short in 2028, by our estimate | de déficit en 2028, según nuestro cálculo | 2028年缺口（我们的估算） | luki w 2028 r. według naszych szacunków
borrowed for police settlements | en deuda para acuerdos por casos policiales | 为警察案件和解金借款 | pożyczone na ugody policyjne
borrowed to pay police settlements | en deuda para pagar acuerdos por casos policiales | 借款支付警察案件和解金 | pożyczone na opłacenie ugód policyjnych
See the full 2027 budget | Ver todo el presupuesto 2027 | 查看完整的2027年预算 | Zobacz cały budżet 2027
Election Day is Feb. 23 | Las elecciones son el 23 de febrero | 选举日是2月23日 | Wybory są 23 lutego
The next mayor inherits this budget. | El próximo alcalde hereda este presupuesto. | 下一任市长将接手这份预算。 | Następny burmistrz przejmie ten budżet.
Fourteen candidates are on the ballot. | Hay catorce candidatos en la boleta. | 选票上有14位候选人。 | Na karcie jest czternaścioro kandydatów.
See your ballot | Ver tu boleta | 查看你的选票 | Zobacz swoją kartę
Zoning and new buildings | Zonificación y edificios nuevos | 分区和新建筑 | Strefowanie i nowe budynki
See the full calendar | Ver el calendario completo | 查看完整日历 | Zobacz pełny kalendarz
More from Shape Chicago | Más de Shape Chicago | 更多 Shape Chicago 内容 | Więcej z Shape Chicago
Two-flats, empty shops and stalled projects | Edificios de dos pisos, locales vacíos y proyectos detenidos | 两层公寓、空置店铺和停滞项目 | Dwupiętrówki, puste lokale i wstrzymane projekty
Headlines from local newsrooms | Titulares de medios locales | 本地媒体头条 | Nagłówki lokalnych redakcji
Chicago now | Chicago ahora | 此刻的芝加哥 | Chicago teraz
› The 2027 budget | › El presupuesto 2027 | › 2027年预算 | › Budżet 2027
The 2027 budget | El presupuesto 2027 | 2027年预算 | Budżet 2027
The City Council passed a $17.6 billion budget 27–23 on Dec. 29, hours before the deadline to avoid a shutdown. | El Concejo Municipal aprobó un presupuesto de $17,600 millones por 27 a 23 el 29 de diciembre, horas antes del plazo para evitar un cierre. | 市议会12月29日以27比23通过176亿美元预算，距避免停摆的截止时间仅数小时。 | Rada Miasta przyjęła budżet 17,6 mld dol. głosami 27 do 23 w dniu 29 grudnia, na kilka godzin przed terminem grożącym paraliżem miasta.
About $30 million | Unos $30 millones | 约3000万美元 | Ok. 30 mln dol.
What changes for you | Qué cambia para ti | 对你有什么影响 | Co zmienia się dla Ciebie
No city property tax increase | Sin aumento del impuesto municipal a la propiedad | 市房产税不上涨 | Bez podwyżki miejskiego podatku od nieruchomości
The city sets about a fifth of a typical bill. | La ciudad fija cerca de una quinta parte de una factura típica. | 普通账单中约五分之一由市政府决定。 | Miasto ustala około jednej piątej typowego rachunku.
Airport rides cost $2 more | Los viajes al aeropuerto cuestan $2 más | 机场行程贵2美元 | Kursy na lotnisko drożeją o 2 dol.
The city’s fee on Uber and Lyft trips to O’Hare, Midway and McCormick Place goes from $5 to $7. | El cargo municipal a los viajes de Uber y Lyft a O’Hare, Midway y McCormick Place pasa de $5 a $7. | 前往奥黑尔、中途机场和 McCormick Place 的 Uber 和 Lyft 行程，市政收费从5美元涨到7美元。 | Miejska opłata za kursy Uberem i Lyftem na O’Hare, Midway i do McCormick Place rośnie z 5 do 7 dol.
Higher taxes on some purchases | Impuestos más altos en algunas compras | 部分消费的税更高 | Wyższe podatki od niektórych zakupów
Event tickets, store-bought alcohol, cigarettes, nicotine pouches and short-term rentals. | Boletos de eventos, alcohol de tienda, cigarros, bolsitas de nicotina y alquileres cortos. | 活动门票、商店酒类、香烟、尼古丁袋和短租。 | Bilety na wydarzenia, alkohol ze sklepu, papierosy, saszetki nikotynowe i najem krótkoterminowy.
Bus and bike lane cameras citywide | Cámaras en carriles de bus y bici en toda la ciudad | 公交道和自行车道摄像头覆盖全市 | Kamery na buspasach i drogach rowerowych w całym mieście
Today they cover downtown only. | Hoy solo cubren el centro. | 目前只覆盖市中心。 | Dziś obejmują tylko śródmieście.
What it means for the city | Qué significa para la ciudad | 对城市意味着什么 | Co to oznacza dla miasta
may not come in, says the Mayor’s budget office | podrían no llegar, dice la oficina de presupuesto del alcalde | 可能收不到，市长预算办公室称 | może nie wpłynąć, mówi biuro budżetowe burmistrza
empty city jobs frozen | puestos vacantes congelados | 个市政空缺职位被冻结 | zamrożone wakaty w urzędach
Fitch cut the city’s credit rating to BBB-, one step above junk, on Dec. 7. | Fitch bajó la calificación de la ciudad a BBB-, un escalón por encima de basura, el 7 de diciembre. | 惠誉12月7日将该市信用评级下调至BBB-，仅比垃圾级高一档。 | Fitch obniżył 7 grudnia rating miasta do BBB-, o stopień powyżej śmieciowego.
Taxes, fees and borrowing | Impuestos, cargos y deuda | 税、费和借款 | Podatki, opłaty i pożyczki
$1.87 billion levy | $1,870 millones | 征收18.7亿美元 | 1,87 mld dol.
Uber and Lyft airport trips | Viajes de Uber y Lyft al aeropuerto | Uber 和 Lyft 机场行程 | Kursy Uber i Lyft na lotnisko
Uber and Lyft, every trip | Uber y Lyft, cada viaje | Uber 和 Lyft，每次行程 | Uber i Lyft, każdy kurs
Event tickets | Boletos de eventos | 活动门票 | Bilety na wydarzenia
10% for two years | 10% por dos años | 10%，为期两年 | 10% przez dwa lata
Alcohol sold in stores | Alcohol vendido en tiendas | 商店出售的酒类 | Alkohol w sklepach
Sports betting | Apuestas deportivas | 体育博彩 | Zakłady sportowe
Blue marks a change from today. | El azul marca un cambio respecto a hoy. | 蓝色表示与今天不同。 | Niebieski oznacza zmianę względem dziś.
Cigarettes, a pack | Cigarros, por cajetilla | 香烟，每包 | Papierosy, paczka
Nicotine pouches, a can | Bolsitas de nicotina, por lata | 尼古丁袋，每罐 | Saszetki nikotynowe, puszka
Short-term rental surcharge | Recargo a alquileres cortos | 短租附加税 | Dopłata od najmu krótkoterminowego
Leased equipment and cloud software | Equipo arrendado y software en la nube | 租赁设备和云软件 | Leasing sprzętu i oprogramowanie w chmurze
Tax on large employers | Impuesto a grandes empleadores | 大型雇主税 | Podatek od dużych pracodawców
Downtown pilot | Piloto en el centro | 市中心试点 | Pilotaż w śródmieściu
Borrowing for police settlements | Deuda para acuerdos por casos policiales | 为警察案件和解金借款 | Pożyczki na ugody policyjne
When each change starts | Cuándo empieza cada cambio | 各项变化何时开始 | Kiedy zaczyna się każda zmiana
The budget year begins | Empieza el año presupuestario | 预算年度开始 | Początek roku budżetowego
Higher taxes start on store-bought alcohol, cigarettes, sports betting, short-term rentals and car rentals. | Suben los impuestos al alcohol de tienda, los cigarros, las apuestas deportivas, los alquileres cortos y la renta de autos. | 商店酒类、香烟、体育博彩、短租和租车的税开始上调。 | Rosną podatki od alkoholu ze sklepu, papierosów, zakładów sportowych, najmu krótkoterminowego i wynajmu aut.
The city begins adding bus and bike lane cameras outside downtown. | La ciudad empieza a poner cámaras en carriles de bus y bici fuera del centro. | 市政府开始在市中心以外增设公交道和自行车道摄像头。 | Miasto zaczyna montować kamery na buspasach i drogach rowerowych poza śródmieściem.
Event tickets and airport rides | Boletos de eventos y viajes al aeropuerto | 活动门票和机场行程 | Bilety na wydarzenia i kursy na lotnisko
The ticket tax goes to 10%. | El impuesto a los boletos sube a 10%. | 门票税升至10%。 | Podatek od biletów rośnie do 10%.
Streaming stays at 10.25%. | El streaming sigue en 10.25%. | 流媒体保持10.25%。 | Streaming zostaje przy 10,25%.
Uber and Lyft trips to O’Hare, Midway and McCormick Place go to $7. | Los viajes de Uber y Lyft a O’Hare, Midway y McCormick Place suben a $7. | 前往奥黑尔、中途机场和 McCormick Place 的 Uber 和 Lyft 行程升至7美元。 | Kursy Uberem i Lyftem na O’Hare, Midway i do McCormick Place drożeją do 7 dol.
Nicotine pouches | Bolsitas de nicotina | 尼古丁袋 | Saszetki nikotynowe
A new tax of $1.75 a can. | Un impuesto nuevo de $1.75 por lata. | 每罐1.75美元的新税。 | Nowy podatek 1,75 dol. od puszki.
Relief on old parking and camera tickets | Alivio en multas viejas de estacionamiento y cámaras | 旧停车和摄像头罚单减免 | Ulga na stare mandaty parkingowe i z kamer
Pay the original fine by Aug. 31 and the city waives the late penalties. | Paga la multa original antes del 31 de agosto y la ciudad perdona los recargos. | 8月31日前付清原罚款，市政府免除滞纳金。 | Zapłać pierwotny mandat do 31 sierpnia, a miasto umorzy kary za zwłokę.
It covers tickets finalized by the end of 2025. | Cubre multas firmes hasta fin de 2025. | 适用于2025年底前定案的罚单。 | Dotyczy mandatów prawomocnych do końca 2025 r.
Whoever owns a lot that day owes $2,500 and has to register it, for $25 a year. | Quien sea dueño de un lote ese día debe $2,500 y tiene que registrarlo por $25 al año. | 当天拥有空地的业主须付2500美元，并以每年25美元登记。 | Właściciel działki w tym dniu płaci 2500 dol. i musi ją zarejestrować za 25 dol. rocznie.
Side yards, community gardens, sites about to be built on and some lower-income owners are exempt. | Están exentos los patios laterales, los huertos comunitarios, los terrenos por construirse y algunos dueños de bajos ingresos. | 侧院、社区花园、即将施工的地块和部分低收入业主免缴。 | Zwolnione są ogródki przy domach, ogrody społeczne, działki tuż przed budową i część właścicieli o niższych dochodach.
The ticket tax returns to 9% | El impuesto a los boletos vuelve a 9% | 门票税恢复至9% | Podatek od biletów wraca do 9%
The increase lasts two years. | El aumento dura dos años. | 上调为期两年。 | Podwyżka trwa dwa lata.
Money added for programs | Dinero agregado a programas | 项目新增资金 | Dodatkowe pieniądze na programy
None added | Nada agregado | 没有新增 | Nic nie dodano
Also in the budget | También en el presupuesto | 预算中还有 | Także w budżecie
Car rentals | Renta de autos | 租车 | Wynajem aut
From 50 cents to $2.75 a rental | De 50 centavos a $2.75 por renta | 每次从50美分涨到2.75美元 | Z 50 centów do 2,75 dol. za wynajem
New driveways at homes | Entradas de autos nuevas en casas | 住宅新车道 | Nowe podjazdy przy domach
A one-time permit goes from $10 to $50 | El permiso único pasa de $10 a $50 | 一次性许可证从10美元涨到50美元 | Jednorazowe pozwolenie drożeje z 10 do 50 dol.
Backyard hens | Gallinas en el patio | 后院养鸡 | Kury na podwórku
Register by July 1, up to six on a standard lot | Regístralas antes del 1 de julio, hasta seis en un lote estándar | 7月1日前登记，标准地块最多六只 | Rejestracja do 1 lipca, do sześciu na zwykłej działce
Budget analysis | Análisis del presupuesto | 预算分析 | Analiza budżetu
The City Council gets its own budget office | El Concejo Municipal tendrá su propia oficina de presupuesto | 市议会将有自己的预算办公室 | Rada Miasta dostaje własne biuro budżetowe
How your alderperson voted | Cómo votó tu concejal | 你的市议员怎么投票 | Jak głosował Twój radny
This list appears when the City Clerk posts the roll call. | Esta lista aparecerá cuando la Secretaría Municipal publique la votación. | 市书记官公布唱名表决后，这里会显示名单。 | Lista pojawi się, gdy sekretarz miasta opublikuje wyniki głosowania.
Each name will link to the ward’s record. | Cada nombre llevará al registro del distrito. | 每个名字都会链接到该选区的记录。 | Każde nazwisko poprowadzi do danych okręgu.
Balance the 2028 budget | Equilibra el presupuesto 2028 | 平衡2028年预算 | Zrównoważ budżet 2028
Choose taxes, cuts and spending to close the next gap. | Elige impuestos, recortes y gastos para cerrar el próximo déficit. | 选择税收、削减和支出，填补下一个缺口。 | Wybierz podatki, cięcia i wydatki, by zamknąć kolejną lukę.
The next mayor takes office in May and writes the 2028 budget. | El próximo alcalde asume en mayo y redacta el presupuesto 2028. | 下一任市长5月就职，编制2028年预算。 | Następny burmistrz obejmie urząd w maju i napisze budżet na 2028 rok.
Share the comparison | Compartir la comparación | 分享对比图 | Udostępnij porównanie
Share the picture | Compartir la imagen | 分享图片 | Udostępnij obraz
Save the picture | Guardar la imagen | 保存图片 | Zapisz obraz
Chicago’s 2027 budget: today, the Mayor’s plan and what passed, in a table | Presupuesto 2027 de Chicago: hoy, el plan del alcalde y lo aprobado, en una tabla | 芝加哥2027年预算：今天、市长方案和通过版本的表格 | Budżet Chicago 2027: dziś, plan burmistrza i to, co przyjęto, w tabeli
Rates and start dates come from the revenue ordinance the Council passed, as filed with the City Clerk. | Las tasas y fechas vienen de la ordenanza de ingresos que aprobó el Concejo, tal como se presentó ante la Secretaría Municipal. | 税率和生效日期来自市议会通过、在市书记官处存档的收入条例。 | Stawki i daty pochodzą z uchwały o dochodach przyjętej przez Radę i złożonej u sekretarza miasta.
The Mayor’s column is his last plan, from Dec. 24. | La columna del alcalde es su último plan, del 24 de diciembre. | “市长方案”一栏是他12月24日的最后版本。 | Kolumna burmistrza to jego ostatni plan z 24 grudnia.
The ticket tax covers concerts, sports, theater and other events; streaming and cable are taxed at 10.25% and don’t change. | El impuesto a los boletos cubre conciertos, deportes, teatro y otros eventos; el streaming y el cable pagan 10.25% y no cambian. | 门票税适用于音乐会、体育、戏剧等活动；流媒体和有线电视税率为10.25%，保持不变。 | Podatek od biletów obejmuje koncerty, sport, teatr i inne wydarzenia; streaming i kablówka mają stawkę 10,25%, która się nie zmienia.
The $7 fee covers O’Hare, Midway and McCormick Place; Navy Pier and Wintrust Arena stay at $5. | El cargo de $7 cubre O’Hare, Midway y McCormick Place; Navy Pier y Wintrust Arena siguen en $5. | 7美元收费适用于奥黑尔、中途机场和 McCormick Place；海军码头和 Wintrust Arena 仍为5美元。 | Opłata 7 dol. dotyczy O’Hare, Midway i McCormick Place; Navy Pier i Wintrust Arena zostają przy 5 dol.
The vote was 27–23 on taxes and spending and 26–24 on the ordinance that carries them out. | La votación fue 27 a 23 para impuestos y gastos y 26 a 24 para la ordenanza que los aplica. | 税收和支出以27比23通过，执行条例以26比24通过。 | Podatki i wydatki przyjęto 27 do 23, a uchwałę wykonawczą 26 do 24.
WTTW reports that the Mayor won’t veto the budget. | WTTW informa que el alcalde no vetará el presupuesto. | WTTW 报道，市长不会否决预算。 | WTTW podaje, że burmistrz nie zawetuje budżetu.
The $614 million is our estimate: the city’s own August forecast for 2028, less the 2027 changes that continue. | Los $614 millones son nuestro cálculo: el pronóstico de la ciudad para 2028, de agosto, menos los cambios de 2027 que continúan. | 6.14亿美元是我们的估算：市政府8月对2028年的预测，减去2027年会延续的变化。 | 614 mln dol. to nasz szacunek: sierpniowa prognoza miasta na 2028 r. minus zmiany z 2027 r., które zostają.
The budget tool | La herramienta del presupuesto | 预算工具 | Narzędzie budżetowe
shows the calculation. | muestra el cálculo. | 列出了计算过程。 | pokazuje obliczenia.
Dollar figures for programs are the ones each side or the outlets below reported. | Las cifras de los programas son las que dio cada parte o los medios de abajo. | 各项目金额为各方或下列媒体所报道的数字。 | Kwoty na programy podały obie strony lub wymienione niżej redakcje.
The $350 million in borrowing is by Illinois Policy’s and the Chicago Tribune’s count. | Los $350 millones de deuda son según Illinois Policy y el Chicago Tribune. | 3.5亿美元借款是 Illinois Policy 和《芝加哥论坛报》的统计。 | 350 mln dol. pożyczek to rachunek Illinois Policy i „Chicago Tribune”.
2027 Revenue Ordinance, City Clerk | Ordenanza de ingresos 2027, Secretaría Municipal | 2027年收入条例，市书记官 | Uchwała o dochodach 2027, sekretarz miasta
2027 Management Ordinance, City Clerk | Ordenanza de gestión 2027, Secretaría Municipal | 2027年管理条例，市书记官 | Uchwała zarządcza 2027, sekretarz miasta
ABC7, Dec. 24, the Mayor’s last plan | ABC7, 24 de diciembre, el último plan del alcalde | ABC7，12月24日，市长的最后方案 | ABC7, 24 grudnia, ostatni plan burmistrza
Illinois Policy, Dec. 29, on borrowing | Illinois Policy, 29 de diciembre, sobre la deuda | Illinois Policy，12月29日，关于借款 | Illinois Policy, 29 grudnia, o pożyczkach
Fitch’s rating, Dec. 7 | Calificación de Fitch, 7 de diciembre | 惠誉评级，12月7日 | Rating Fitch, 7 grudnia
Voted yes | Votó sí | 投赞成票 | Głosował za
Voted no | Votó no | 投反对票 | Głosował przeciw
Budget news | Noticias del presupuesto | 预算新闻 | Wiadomości o budżecie
All budget news | Todas las noticias del presupuesto | 全部预算新闻 | Wszystkie wiadomości o budżecie
Housing news | Noticias de vivienda | 住房新闻 | Wiadomości o mieszkaniach
All housing news | Todas las noticias de vivienda | 全部住房新闻 | Wszystkie wiadomości o mieszkaniach
Transit and street news | Noticias de transporte y calles | 交通和街道新闻 | Wiadomości o transporcie i ulicach
All transit news | Todas las noticias de transporte | 全部交通新闻 | Wszystkie wiadomości o transporcie
City money news | Noticias del dinero de la ciudad | 市政资金新闻 | Wiadomości o pieniądzach miasta
Bears stadium news | Noticias del estadio de los Bears | 熊队体育场新闻 | Wiadomości o stadionie Bears
All Bears stadium news | Todas las noticias del estadio de los Bears | 全部熊队体育场新闻 | Wszystkie wiadomości o stadionie Bears
News on the race | Noticias de la contienda | 选情新闻 | Wiadomości o wyborach
All news on the race | Todas las noticias de la contienda | 全部选情新闻 | Wszystkie wiadomości o wyborach
Your alderperson | Tu concejal | 你的市议员 | Twój radny
Homes permitted in the ward since 2023 | Viviendas con permiso en el distrito desde 2023 | 2023年以来选区获批住房 | Mieszkania z pozwoleniem w okręgu od 2023 r.
Zoning changes since May 2023 | Cambios de zonificación desde mayo de 2023 | 2023年5月以来的分区变更 | Zmiany strefowania od maja 2023 r.
Vote on the 2027 budget | Voto sobre el presupuesto 2027 | 对2027年预算的投票 | Głos w sprawie budżetu 2027
See the full record | Ver el registro completo | 查看完整记录 | Zobacz pełne dane
Call the office | Llamar a la oficina | 致电办公室 | Zadzwoń do biura
Zoning on this lot | Zonificación de este lote | 这块地的分区 | Strefowanie tej działki
home allowed today | vivienda permitida hoy | 套住房目前允许 | mieszkanie dozwolone dziś
homes allowed today | viviendas permitidas hoy | 套住房目前允许 | mieszkań dozwolonych dziś
home there now | vivienda ahí ahora | 套现有住房 | mieszkanie jest tam teraz
homes there now | viviendas ahí ahora | 套现有住房 | mieszkań jest tam teraz
Zoned | Zonificación | 分区代码 | Strefa
. This building couldn’t be built today. | . Este edificio no podría construirse hoy. | 。这栋楼如今不能建。 | . Tego budynku nie można by dziś zbudować.
. This building probably couldn’t be built today. | . Este edificio probablemente no podría construirse hoy. | 。这栋楼如今很可能不能建。 | . Tego budynku prawdopodobnie nie można by dziś zbudować.
. The building fits today’s rules. | . El edificio cumple las reglas de hoy. | 。这栋楼符合现行规定。 | . Budynek mieści się w dzisiejszych przepisach.
. The rules leave room for one more. | . Las reglas dejan espacio para una más. | 。规定还允许再建一套。 | . Przepisy pozwalają na jedno więcej.
. This site has its own plan, approved by the City Council. | . Este terreno tiene su propio plan, aprobado por el Concejo Municipal. | 。这块地有市议会批准的专门规划。 | . Ta działka ma własny plan zatwierdzony przez Radę Miasta.
. The zoning here doesn’t allow homes. | . La zonificación aquí no permite viviendas. | 。这里的分区不允许建住房。 | . Strefowanie nie pozwala tu na mieszkania.
Type a street address to see what the rules allow on its lot. | Escribe una dirección para ver qué permiten las reglas en su lote. | 输入街道地址，查看该地块允许建什么。 | Wpisz adres, by zobaczyć, na co przepisy pozwalają na tej działce.
Open the zoning tool | Abrir la herramienta de zonificación | 打开分区工具 | Otwórz narzędzie strefowania
See the lot in 3D | Ver el lote en 3D | 查看地块3D图 | Zobacz działkę w 3D
Choose what describes you to see the programs you may qualify for. | Elige lo que te describe para ver los programas a los que podrías calificar. | 选择符合你情况的选项，查看你可能符合条件的项目。 | Wybierz, co do Ciebie pasuje, by zobaczyć programy, do których możesz się kwalifikować.
Home buyer | Comprador de vivienda | 购房者 | Kupujący mieszkanie
Homeowner | Dueño de vivienda | 房主 | Właściciel domu
Renter | Inquilino | 租客 | Najemca
Landlord | Arrendador | 房东 | Wynajmujący
Business owner | Dueño de negocio | 企业主 | Właściciel firmy
Your ballot, Feb. 23 | Tu boleta, 23 de febrero | 你的选票，2月23日 | Twoja karta, 23 lutego
Questions | Preguntas | 公投问题 | Pytania
Nearest early voting, from Feb. 8: | Votación anticipada más cercana, desde el 8 de febrero: | 最近的提前投票点（2月8日起）： | Najbliższe wczesne głosowanie, od 8 lutego:
See every name | Ver todos los nombres | 查看所有姓名 | Zobacz wszystkie nazwiska
New buildings nearby | Edificios nuevos cerca | 附近的新建筑 | Nowe budynki w pobliżu
No new homes permitted within half a mile since 2023. | Ninguna vivienda nueva con permiso a media milla desde 2023. | 2023年以来半英里内没有获批的新住房。 | Od 2023 r. w promieniu pół mili nie wydano pozwoleń na nowe mieszkania.
See the map | Ver el mapa | 查看地图 | Zobacz mapę
Votes, rezonings and street projects in all 50 wards. | Votos, cambios de zonificación y obras viales en los 50 distritos. | 全部50个选区的投票、分区变更和街道项目。 | Głosowania, zmiany strefowania i projekty uliczne we wszystkich 50 okręgach.
Every race and question on Feb. 23. | Cada contienda y pregunta del 23 de febrero. | 2月23日的每项选举和公投。 | Wszystkie wybory i pytania 23 lutego.
What can be built on a lot, in 3D. | Qué se puede construir en un lote, en 3D. | 一块地上能建什么，3D展示。 | Co można zbudować na działce, w 3D.
Programs for buyers, owners, renters and businesses. | Programas para compradores, dueños, inquilinos y negocios. | 面向购房者、房主、租客和企业的项目。 | Programy dla kupujących, właścicieli, najemców i firm.
One address, everything we have on it. | Una dirección, todo lo que tenemos sobre ella. | 一个地址，我们掌握的全部信息。 | Jeden adres i wszystko, co o nim mamy.
Your location | Tu ubicación | 你的位置 | Twoja lokalizacja
Finding your location… | Buscando tu ubicación… | 正在定位… | Ustalamy Twoją lokalizację…
Looking it up… | Buscando… | 正在查询… | Sprawdzamy…
That address is outside Chicago. | Esa dirección está fuera de Chicago. | 该地址不在芝加哥市内。 | Ten adres jest poza Chicago.
The records for this address didn’t load. Refresh to try again. | No se cargaron los registros de esta dirección. Recarga para intentar de nuevo. | 该地址的记录未能加载。请刷新重试。 | Dane tego adresu się nie wczytały. Odśwież, by spróbować ponownie.
The city voted on Feb. 23. | La ciudad votó el 23 de febrero. | 全市已于2月23日投票。 | Miasto głosowało 23 lutego.
If no one won more than half, a runoff decides it on April 6. | Si nadie ganó más de la mitad, se decide en segunda vuelta el 6 de abril. | 如无人得票过半，4月6日决选。 | Jeśli nikt nie zdobył ponad połowy, rozstrzygnie druga tura 6 kwietnia.
Test a change to Chicago and see its effect. | Prueba un cambio en Chicago y mira su efecto. | 试着改变芝加哥，看看效果。 | Sprawdź zmianę w Chicago i zobacz jej skutek.
Change the zoning and see how many homes get built. | Cambia la zonificación y mira cuántas viviendas se construyen. | 改变分区，看看会建多少住房。 | Zmień strefowanie i zobacz, ile mieszkań powstanie.
Draw a new line and see who would ride it. | Dibuja una línea nueva y mira quién la usaría. | 画一条新线路，看看谁会乘坐。 | Narysuj nową linię i zobacz, kto by nią jeździł.
Change the payments and see what the city owes. | Cambia los pagos y mira cuánto debe la ciudad. | 改变缴款，看看市政府欠多少。 | Zmień wpłaty i zobacz, ile miasto jest winne.
Compare eight sites, or add your own. | Compara ocho sitios o agrega el tuyo. | 比较八个地点，或添加你自己的。 | Porównaj osiem miejsc albo dodaj własne.
Short lessons on housing, transit and city money. | Lecciones cortas sobre vivienda, transporte y dinero de la ciudad. | 关于住房、交通和市政资金的短课程。 | Krótkie lekcje o mieszkaniach, transporcie i pieniądzach miasta.
Plans other people have shared. | Planes que otras personas compartieron. | 其他人分享的方案。 | Plany udostępnione przez innych.
Then and now | Antes y ahora | 今昔对比 | Dawniej i dziś
Every building, by the decade it was built. | Cada edificio, según la década en que se construyó. | 每栋建筑，按建成年代显示。 | Każdy budynek według dekady budowy.
› City data | › Datos de la ciudad | › 城市数据 | › Dane o mieście
› Housing | › Vivienda | › 住房 | › Mieszkania
› Getting around | › Transporte | › 出行 | › Transport
› City money | › Dinero de la ciudad | › 市政资金 | › Pieniądze miasta
› Our analysis | › Nuestro análisis | › 我们的分析 | › Nasze analizy
› Your address › Ward records | › Tu dirección › Registros por distrito | › 你的地址 › 选区记录 | › Twój adres › Dane o okręgach
Public records on how Chicago is doing, updated daily. | Registros públicos sobre cómo va Chicago, actualizados a diario. | 反映芝加哥现状的公开记录，每日更新。 | Publiczne dane o tym, jak radzi sobie Chicago, aktualizowane codziennie.
The 2027 budget, building and repairs, and pensions. | El presupuesto 2027, obras y reparaciones, y pensiones. | 2027年预算、建设维修和养老金。 | Budżet 2027, budowy i remonty oraz emerytury.
Every new building in Chicago, on a map. | Cada edificio nuevo en Chicago, en un mapa. | 芝加哥每栋新建筑，尽在地图。 | Każdy nowy budynek w Chicago na mapie.
Transit and street safety. | Transporte y seguridad vial. | 公共交通和街道安全。 | Transport i bezpieczeństwo na ulicach.
Homes, rents and what gets built. | Viviendas, rentas y lo que se construye. | 住房、租金和建设情况。 | Mieszkania, czynsze i to, co powstaje.
Where Chicago’s money goes. | A dónde va el dinero de Chicago. | 芝加哥的钱花在哪里。 | Na co idą pieniądze Chicago.
What is in the 2027 budget? | ¿Qué hay en el presupuesto 2027? | 2027年预算里有什么？ | Co jest w budżecie na 2027 rok?
$17.6 billion, passed 27–23 on Dec. 29. | $17,600 millones, aprobado 27 a 23 el 29 de diciembre. | 176亿美元，12月29日以27比23通过。 | 17,6 mld dol., przyjęty 27 do 23 głosów 29 grudnia.
What is Chicago building? | ¿Qué está construyendo Chicago? | 芝加哥在建什么？ | Co buduje Chicago?
What does the city owe on pensions? | ¿Cuánto debe la ciudad en pensiones? | 市政府欠多少养老金？ | Ile miasto jest winne na emerytury?
About $36 billion. | Unos $36,000 millones. | 约360亿美元。 | Około 36 mld dol.
27% of what the four funds need is saved. | Está ahorrado el 27% de lo que necesitan los cuatro fondos. | 四个基金所需资金只存了27%。 | Odłożono 27% tego, czego potrzebują cztery fundusze.
Not yet. | Todavía no. | 还不够。 | Jeszcze nie.
On pace this year. | A buen ritmo este año. | 今年达到进度。 | W tym roku zgodnie z planem.
More often than before. | Más que antes. | 比以前多。 | Częściej niż dawniej.
Not often. | No muy seguido. | 不常。 | Nieczęsto.
Mostly in a few places. | Sobre todo en pocos lugares. | 大多集中在少数地方。 | Głównie w kilku miejscach.
Spread across the city. | Repartidas por la ciudad. | 分布在全市各处。 | Rozrzucone po całym mieście.
Slowly. | Poco a poco. | 缓慢回升。 | Powoli.
Not this year. | Este año no. | 今年没有。 | Nie w tym roku.
So far, yes. | Hasta ahora, sí. | 到目前为止，是的。 | Na razie tak.
Some, slowly. | Algunos, poco a poco. | 部分在缓慢推进。 | Niektóre, powoli.
City Hall meetings, elections and Springfield deadlines on one calendar. | Reuniones del Ayuntamiento, elecciones y plazos de Springfield en un solo calendario. | 市政会议、选举和州议会截止日期，尽在一个日历。 | Posiedzenia w ratuszu, wybory i terminy w Springfield w jednym kalendarzu.
Elections | Elecciones | 选举 | Wybory
Jan. | ene. | 1月 | sty
Feb. | feb. | 2月 | lut
March | marzo | 3月 | marzec
April | abril | 4月 | kwiecień
June | junio | 6月 | czerwiec
July | julio | 7月 | lipiec
Aug. | ago. | 8月 | sie
Sept. | sept. | 9月 | wrz
Oct. | oct. | 10月 | paź
Nov. | nov. | 11月 | lis
Dec. | dic. | 12月 | gru
January | Enero | 1月 | Styczeń
February | Febrero | 2月 | Luty
August | Agosto | 8月 | Sierpień
September | Septiembre | 9月 | Wrzesień
October | Octubre | 10月 | Październik
November | Noviembre | 11月 | Listopad
December | Diciembre | 12月 | Grudzień
The 2027 budget takes effect | Entra en vigor el presupuesto 2027 | 2027年预算生效 | Budżet 2027 wchodzi w życie
The Council passed it 27–23 on Dec. 29. | El Concejo lo aprobó 27 a 23 el 29 de diciembre. | 市议会12月29日以27比23通过。 | Rada przyjęła go 27 do 23 głosów 29 grudnia.
Ticket tax and airport ride fees go up | Suben el impuesto a los boletos y el cargo al aeropuerto | 门票税和机场行程费上涨 | Rośnie podatek od biletów i opłata za kursy na lotnisko
Event tickets go to 10%, and airport trips on Uber and Lyft to $7. | Los boletos de eventos pasan a 10% y los viajes de Uber y Lyft al aeropuerto a $7. | 活动门票税升至10%，Uber 和 Lyft 机场行程升至7美元。 | Podatek od biletów rośnie do 10%, a kursy Uber i Lyft na lotnisko do 7 dol.
The ticket tax returns to 9% in 2029. | El impuesto a los boletos vuelve a 9% en 2029. | 门票税2029年恢复至9%。 | Podatek od biletów wraca do 9% w 2029 r.
Streaming doesn’t change. | El streaming no cambia. | 流媒体不变。 | Streaming bez zmian.
City land sales and housing rules. | Venta de terrenos municipales y reglas de vivienda. | 市有土地出售和住房规定。 | Sprzedaż miejskich działek i zasady mieszkaniowe.
Zoning changes and landmarks. | Cambios de zonificación y monumentos. | 分区变更和地标。 | Zmiany strefowania i zabytki.
Borrowing, tax breaks and settlements. | Deuda, exenciones fiscales y acuerdos legales. | 借款、税收减免和诉讼和解。 | Pożyczki, ulgi podatkowe i ugody.
Street safety, bikes and scooters. | Seguridad vial, bicicletas y scooters. | 街道安全、自行车和滑板车。 | Bezpieczeństwo na ulicach, rowery i hulajnogi.
Streets, sidewalks and transit. | Calles, banquetas y transporte. | 街道、人行道和公共交通。 | Ulice, chodniki i transport.
City spending. | Gasto municipal. | 市政支出。 | Wydatki miasta.
Final votes. | Votos finales. | 最终表决。 | Głosowania końcowe.
City Council meeting | Sesión del Concejo Municipal | 市议会会议 | Posiedzenie Rady Miasta
Open to the public, in person and online. | Abierta al público, en persona y en línea. | 向公众开放，可现场或线上参加。 | Otwarte dla publiczności, na miejscu i online.
Agenda and how to comment | Agenda y cómo comentar | 议程和发表意见的方式 | Porządek obrad i jak zabrać głos
State housing bill deadline | Plazo de la ley estatal de vivienda | 州住房法案截止日 | Termin na stanową ustawę mieszkaniową
Would allow small apartment buildings and coach houses statewide. | Permitiría edificios pequeños de apartamentos y casas traseras en todo el estado. | 将允许全州建小型公寓楼和后院小屋。 | Pozwoliłaby na małe budynki mieszkalne i domki na tyłach w całym stanie.
It expires if it doesn’t pass. | Caduca si no se aprueba. | 若未通过即失效。 | Przepadnie, jeśli nie zostanie przyjęta.
The governor’s plan would allow small apartment buildings and coach houses across Illinois. | El plan del gobernador permitiría edificios pequeños de apartamentos y casas traseras en todo Illinois. | 州长的方案将允许伊利诺伊州各地建小型公寓楼和后院小屋。 | Plan gubernatora pozwoliłby na małe budynki mieszkalne i domki na tyłach w całym Illinois.
It hasn’t had a floor vote, and it has to start over if it doesn’t pass before the new legislature is sworn in on Jan. 13. | No se ha votado en el pleno y tendrá que empezar de nuevo si no se aprueba antes de que asuma la nueva legislatura el 13 de enero. | 它尚未经全院表决；若在1月13日新一届议会就职前未通过，就得从头再来。 | Nie było głosowania plenarnego, a jeśli ustawa nie przejdzie przed zaprzysiężeniem nowego zgromadzenia 13 stycznia, trzeba zacząć od nowa.
How it gets decided | Cómo se decide | 如何决定 | Jak zapadnie decyzja
10 a.m. to noon. In person, with a ticket. | De 10 a.m. a mediodía. En persona, con boleto. | 上午10点至中午。现场参加，需门票。 | Od 10:00 do południa. Na miejscu, z biletem.
Candidates not named yet. | Aún no se anuncian los candidatos. | 候选人名单尚未公布。 | Kandydatów jeszcze nie podano.
Chicago’s Bears stadium plan is due | Vence el plan de Chicago para el estadio de los Bears | 芝加哥的熊队体育场方案到期 | Termin planu Chicago na stadion Bears
The city’s proposal to keep the team. | La propuesta de la ciudad para conservar al equipo. | 市政府留住球队的提案。 | Propozycja miasta, by zatrzymać drużynę.
The Bears gave Chicago until Jan. 19 to hand in a stadium plan. | Los Bears dieron a Chicago hasta el 19 de enero para entregar un plan de estadio. | 熊队要求芝加哥在1月19日前提交体育场方案。 | Bears dali Chicago czas do 19 stycznia na złożenie planu stadionu.
Arlington Heights and Hammond, Indiana, are still in the running. | Arlington Heights y Hammond, Indiana, siguen en la contienda. | 阿灵顿高地和印第安纳州哈蒙德仍在考虑之列。 | W grze pozostają Arlington Heights i Hammond w Indianie.
137 S. State St. and 69 W. Washington St. | 137 S. State St. y 69 W. Washington St. | 137 S. State St. 和 69 W. Washington St. | 137 S. State St. i 69 W. Washington St.
Any Chicago voter can use either location. | Cualquier votante de Chicago puede usar cualquiera de los dos. | 任何芝加哥选民都可使用任一地点。 | Każdy wyborca z Chicago może głosować w obu miejscach.
Any Chicago voter can use any location. | Cualquier votante de Chicago puede usar cualquier lugar. | 任何芝加哥选民都可使用任一地点。 | Każdy wyborca z Chicago może głosować w dowolnym miejscu.
6 to 7:30 p.m. WBEZ 91.5 FM, or the Sun-Times on YouTube. | De 6 a 7:30 p.m. WBEZ 91.5 FM o el Sun-Times en YouTube. | 晚6点至7点30分。WBEZ 91.5 FM，或《太阳时报》YouTube。 | 18:00–19:30. WBEZ 91.5 FM albo Sun-Times na YouTube.
Five invited: Kelly, Giannoulias, Quigley, Johnson and Mendoza. | Cinco invitados: Kelly, Giannoulias, Quigley, Johnson y Mendoza. | 受邀五人：Kelly、Giannoulias、Quigley、Johnson 和 Mendoza。 | Zaproszono pięcioro: Kelly, Giannoulias, Quigley, Johnson i Mendoza.
The hosts picked them mostly by money raised. | Los organizadores los eligieron sobre todo por el dinero recaudado. | 主办方主要按筹款额挑选。 | Organizatorzy wybrali ich głównie według zebranych pieniędzy.
International House, 1414 E. 59th St. Seats are full. | International House, 1414 E. 59th St. No quedan lugares. | International House，1414 E. 59th St.，座位已满。 | International House, 1414 E. 59th St. Miejsca zajęte.
Seats are full. | No quedan lugares. | 座位已满。 | Miejsca zajęte.
8 to 10 p.m. WTTW, wttw.com, YouTube or Facebook. | De 8 a 10 p.m. WTTW, wttw.com, YouTube o Facebook. | 晚8点至10点。WTTW、wttw.com、YouTube 或 Facebook。 | 20:00–22:00. WTTW, wttw.com, YouTube lub Facebook.
Everyone on the ballot. | Todos los de la boleta. | 选票上的所有人。 | Wszyscy z karty do głosowania.
WTTW’s studio. | Estudio de WTTW. | WTTW 演播室。 | Studio WTTW.
After this, you register in person when you vote. | Después de esta fecha, te registras en persona al votar. | 此后须在投票时现场登记。 | Potem rejestrujesz się osobiście przy głosowaniu.
Check your registration with the Board of Elections. | Verifica tu registro con la Junta Electoral. | 向选举委员会核实你的登记。 | Sprawdź swoją rejestrację w komisji wyborczej.
1 to 3 p.m. Free with a sign-up, or WCPT 820 AM. | De 1 a 3 p.m. Gratis con registro, o WCPT 820 AM. | 下午1点至3点。登记后免费，或收听 WCPT 820 AM。 | 13:00–15:00. Bezpłatnie po zapisaniu się albo WCPT 820 AM.
WCPT and Columbia College Chicago | WCPT y Columbia College Chicago | WCPT 和 Columbia College Chicago | WCPT i Columbia College Chicago
Find the nearest three | Encuentra los tres más cercanos | 查找最近的三个 | Znajdź trzy najbliższe
New tax on nicotine pouches | Nuevo impuesto a las bolsitas de nicotina | 尼古丁袋新税 | Nowy podatek od saszetek nikotynowych
$1.75 a can. | $1.75 por lata. | 每罐1.75美元。 | 1,75 dol. od puszki.
Runoff election, if needed | Segunda vuelta, si hace falta | 决选（如需要） | Druga tura, jeśli będzie potrzebna
If no one wins more than half the vote for mayor. | Si nadie gana más de la mitad de los votos para alcalde. | 若市长选举无人得票过半。 | Jeśli nikt nie zdobędzie ponad połowy głosów na burmistrza.
The top two candidates advance. | Avanzan los dos más votados. | 得票前两名进入决选。 | Przechodzi dwoje najlepszych.
City Council races can go to a runoff too. | Las contiendas del Concejo también pueden ir a segunda vuelta. | 市议会选举也可能决选。 | Wybory do Rady też mogą mieć drugą turę.
Pay the original fine and the late penalties are waived. | Paga la multa original y se perdonan los recargos. | 付清原罚款即免滞纳金。 | Zapłać pierwotny mandat, a kary za zwłokę znikną.
It runs through Aug. 31 and covers tickets finalized by the end of 2025. | Dura hasta el 31 de agosto y cubre multas firmes hasta fin de 2025. | 截至8月31日，适用于2025年底前定案的罚单。 | Trwa do 31 sierpnia i obejmuje mandaty prawomocne do końca 2025 r.
New term begins | Empieza el nuevo periodo | 新任期开始 | Początek nowej kadencji
The next mayor and City Council take office. | Asumen el próximo alcalde y el Concejo Municipal. | 新市长和市议会就职。 | Urząd obejmują nowy burmistrz i Rada Miasta.
City labor contracts expire | Vencen los contratos laborales de la ciudad | 市政劳工合同到期 | Wygasają miejskie umowy zbiorowe
Contracts with 30 trade unions and the police. | Contratos con 30 sindicatos de oficios y la policía. | 与30个行业工会和警察的合同。 | Umowy z 30 związkami branżowymi i policją.
The next mayor will negotiate the new ones. | El próximo alcalde negociará los nuevos. | 新合同由下一任市长谈判。 | Nowe wynegocjuje następny burmistrz.
Unions in the mayor’s race | Sindicatos en la contienda por la alcaldía | 市长竞选中的工会 | Związki w wyścigu o fotel burmistrza
Empty lot tax and registration | Impuesto y registro de lotes baldíos | 空地税和登记 | Podatek i rejestracja pustych działek
Owners owe $2,500 a lot, and have to register it. | Los dueños deben $2,500 por lote y tienen que registrarlo. | 业主每块地须付2500美元并登记。 | Właściciele płacą 2500 dol. od działki i muszą ją zarejestrować.
Nothing scheduled. | No hay nada programado. | 暂无安排。 | Nic nie zaplanowano.
Waiting for a date | Sin fecha todavía | 日期待定 | Czekają na termin
No date set | Sin fecha | 未定日期 | Brak daty
Add City Hall to your calendar | Agrega el Ayuntamiento a tu calendario | 把市政会议加入日历 | Dodaj ratusz do swojego kalendarza
Every City Council and committee meeting, kept up to date. | Cada sesión del Concejo y sus comités, siempre al día. | 市议会和各委员会的每次会议，持续更新。 | Wszystkie posiedzenia Rady i komisji, na bieżąco.
How each alderperson votes, ward by ward. | Cómo vota cada concejal, distrito por distrito. | 每位市议员如何投票，逐区查看。 | Jak głosuje każdy radny, okręg po okręgu.
Original reporting from the city’s own records. | Reportajes propios con los registros de la ciudad. | 基于市政记录的原创报道。 | Własne materiały na podstawie miejskich danych.
Not on the Council then | No estaba en el Concejo entonces | 当时不在市议会 | Wtedy poza Radą
How many plans cut or raised each department’s budget. | Cuántos planes recortaron o aumentaron el presupuesto de cada departamento. | 有多少方案削减或增加了各部门预算。 | Ile planów ścięło lub podniosło budżet każdego wydziału.
Amusement tax on event tickets | Impuesto a boletos de eventos | 活动门票娱乐税 | Podatek od biletów na wydarzenia
+77¢ every trip | +77¢ por viaje | 每程加77美分 | +77 ¢ za kurs
Railroad | Ferrocarril | 铁路 | Kolej
City property tax | Impuesto municipal a la propiedad | 市房产税 | Miejski podatek od nieruchomości
Most common choices is now part of Community plans. | «Opciones más elegidas» ahora está en Planes de la comunidad. | “最常见的选择”现已并入“社区方案”。 | „Najczęstsze wybory” są teraz częścią Planów innych.
""")
R = [
 P(', Dec. 29', ', @1', '，@1', ', @1'), P(', Dec. 29, 2026', ', @1', '，@1', ', @1'),
 Q('{}, Dec. 29', '{1}, 29 de diciembre', '{1}，12月29日', '{1}, 29 grudnia'),
 P('$5 a trip', '#1 por viaje', '每次 #1', '#1 za kurs'), P('$1,900 a lot', '#1 por lote', '每块 #1', '#1 od działki'),
 Q('Show the other {#}', 'Mostrar los otros {1}', '显示其余 {1} 项', 'Pokaż pozostałe {1}'),
 P('14 candidates', '#1 candidatos', '#1 位候选人', '#1 kandydatów'), P('1 candidate', '#1 candidato', '#1 位候选人', '#1 kandydat'),
 Q('Alderperson, Ward {#}', 'Concejal, distrito {1}', '市议员，第 {1} 选区', 'Radny, okręg {1}'), Q('Choose up to 3 of {#}', 'Elige hasta 3 de {1}', '最多选3位，共 {1} 位', 'Wybierz do 3 z {1}'),
 Q('News in Ward {#}', 'Noticias del distrito {1}', '第 {1} 选区新闻', 'Wiadomości z okręgu {1}'),
 Q('Ward {#}, Police District {#}.', 'Distrito {1}, distrito policial {2}.', '第 {1} 选区，第 {2} 警区。', 'Okręg {1}, dystrykt policji {2}.'), Q('Ward {#}.', 'Distrito {1}.', '第 {1} 选区。', 'Okręg {1}.'),
 Q(', {#} miles.', ', a {1} millas.', '，{1} 英里。', ', {1} mili.'), [r'^, less than 0\.1 miles\.$', ', a menos de 0.1 millas.', '，不到0.1英里。', ', mniej niż 0,1 mili.'],
 Q('Street projects committed in {#}', 'Obras viales comprometidas en {1}', '{1} 年已承诺的街道项目', 'Projekty uliczne zatwierdzone w {1} r.'),
 Q('{#} homes permitted within half a mile since 2023.', '{1} viviendas con permiso a media milla desde 2023.', '2023年以来半英里内获批 {1} 套住房。', 'Od 2023 r. w promieniu pół mili wydano pozwolenia na {1} mieszkań.'),
 Q('{#} home permitted within half a mile since 2023.', '{1} vivienda con permiso a media milla desde 2023.', '2023年以来半英里内获批 {1} 套住房。', 'Od 2023 r. w promieniu pół mili wydano pozwolenie na {1} mieszkanie.'),
 P('2 homes, Oct. 2026', '#1 viviendas, @2', '#1 套，@2', '#1 mieszk., @2'), P('1 home, Oct. 2026', '#1 vivienda, @2', '#1 套，@2', '#1 mieszk., @2'),
 Q('homes there now, built in {#}', 'viviendas ahí ahora, de {1}', '套现有住房，建于 {1} 年', 'mieszkań jest tam teraz, z {1} r.'), Q('home there now, built in {#}', 'vivienda ahí ahora, de {1}', '套现有住房，建于 {1} 年', 'mieszkanie jest tam teraz, z {1} r.'),
 Q('. The rules leave room for {#} more.', '. Las reglas dejan espacio para {1} más.', '。规定还允许再建 {1} 套。', '. Przepisy pozwalają na {1} więcej.'),
 Q('No record for {#}; using {#}, the closest number on that street.', 'No hay registro del {1}; usamos el {2}, el número más cercano de esa calle.', '没有 {1} 号的记录；使用该街最近的 {2} 号。', 'Brak danych dla numeru {1}; używamy {2}, najbliższego na tej ulicy.'),
 [r'^Close the 2028 gap: (\$[\d.,]+ (?:million|billion)), by our estimate\.$', 'Cierra el déficit de 2028: [[$1]], según nuestro cálculo.', '填补2028年缺口：我们估算为[[$1]]。', 'Zamknij lukę na 2028 r.: [[$1]] według naszych szacunków.'],
 Q('{#} homes permitted this year.', '{1} viviendas con permiso este año.', '今年获批 {1} 套住房。', '{1} mieszkań z pozwoleniem w tym roku.'), Q('The city needs {#} a year.', 'La ciudad necesita {1} al año.', '全市每年需要 {1} 套。', 'Miasto potrzebuje {1} rocznie.'),
 Q('CTA is at {#} of its 2019 riders, up {#} so far this year.', 'La CTA tiene {1} de los pasajeros de 2019, {2} más en lo que va del año.', 'CTA 客流为2019年的 {1}，今年至今增长 {2}。', 'CTA ma {1} pasażerów z 2019 r., w tym roku o {2} więcej.'),
 Q('CTA is at {#} of its 2019 riders, down {#} so far this year.', 'La CTA tiene {1} de los pasajeros de 2019, {2} menos en lo que va del año.', 'CTA 客流为2019年的 {1}，今年至今下降 {2}。', 'CTA ma {1} pasażerów z 2019 r., w tym roku o {2} mniej.'),
 Q('{#} people had died in traffic by {}, up from {#} by then last year.', '{1} personas habían muerto en el tránsito al {2}, frente a {3} a esa fecha del año pasado.', '截至 {2}，已有 {1} 人死于交通事故，去年同期为 {3} 人。', 'Do {2} w ruchu drogowym zginęło {1} osób, rok temu do tego dnia {3}.'),
 Q('{#} people had died in traffic by {}, down from {#} by then last year.', '{1} personas habían muerto en el tránsito al {2}, frente a {3} a esa fecha del año pasado.', '截至 {2}，已有 {1} 人死于交通事故，去年同期为 {3} 人。', 'Do {2} w ruchu drogowym zginęło {1} osób, rok temu do tego dnia {3}.'),
 Q('{#} people had died in traffic by {}, the same as {#} by then last year.', '{1} personas habían muerto en el tránsito al {2}, igual que a esa fecha del año pasado.', '截至 {2}，已有 {1} 人死于交通事故，与去年同期相同。', 'Do {2} w ruchu drogowym zginęło {1} osób, tyle samo co rok temu.'),
 [r'^(\$[\d.,]+ (?:million|billion)) over five years\.$', '[[$1]] en cinco años.', '五年共[[$1]]。', '[[$1]] w ciągu pięciu lat.'],
 Q('Airports, water and sewers get {#} of it.', 'Los aeropuertos, el agua y el drenaje reciben {1}.', '机场、供水和下水道占 {1}。', 'Lotniska, wodociągi i kanalizacja dostają {1}.'),
 Q('{#} of {#}’s votes had a building permit within a year.', '{1} de los votos de {2} tuvo permiso de construcción en un año.', '{2} 年的表决中有 {1} 在一年内拿到建筑许可。', '{1} głosowań z {2} r. dało pozwolenie na budowę w ciągu roku.'),
 Q('Five of the 50 wards hold {#} of the {#} homes on the city’s list.', 'Cinco de los 50 distritos tienen {1} de las {2} viviendas de la lista de la ciudad.', '50个选区中有5个占全市名单 {2} 套住房的 {1}。', 'Pięć z 50 okręgów ma {1} z {2} mieszkań na miejskiej liście.'),
 Q('{#} a month.', '{1} al mes.', '每月 {1}。', '{1} miesięcznie.'),
 Q('The typical asking rent, {}, up {#} in a year.', 'La renta anunciada típica, {1}, {2} más en un año.', '{1} 典型挂牌租金，一年上涨 {2}。', 'Typowy czynsz w ogłoszeniach, {1}, o {2} więcej niż rok temu.'), Q('The typical asking rent, {}, down {#} in a year.', 'La renta anunciada típica, {1}, {2} menos en un año.', '{1} 典型挂牌租金，一年下降 {2}。', 'Typowy czynsz w ogłoszeniach, {1}, o {2} mniej niż rok temu.'),
 Q('{#} of {#} planned homes are finished.', 'Están terminadas {1} de {2} viviendas planeadas.', '规划的 {2} 套住房已完工 {1} 套。', 'Gotowe jest {1} z {2} planowanych mieszkań.'),
 Q('{#} state bills on Chicago housing, transit, taxes and pensions.', '{1} proyectos de ley estatales sobre vivienda, transporte, impuestos y pensiones de Chicago.', '{1} 项州法案，涉及芝加哥住房、交通、税收和养老金。', '{1} projektów ustaw stanowych o mieszkaniach, transporcie, podatkach i emeryturach w Chicago.'),
 [r'^(\d+) p\.m\., City Hall\.$', '$1 p.m., Ayuntamiento.', '下午$1点，市政厅。', '$1 po południu, ratusz.'], [r'^(\d+) a\.m\., City Hall\.$', '$1 a.m., Ayuntamiento.', '上午$1点，市政厅。', '$1 rano, ratusz.'],
 [r'^(\d+) p\.m\., City Hall\. (.+)$', '$1 p.m., Ayuntamiento. [[$2]]', '下午$1点，市政厅。[[$2]]', '$1 po południu, ratusz. [[$2]]'], [r'^(\d+) a\.m\., City Hall\. (.+)$', '$1 a.m., Ayuntamiento. [[$2]]', '上午$1点，市政厅。[[$2]]', '$1 rano, ratusz. [[$2]]'],
 [r'^(\d+(?::\d+)?) p\.m\., City Hall\.$', '$1 p.m., Ayuntamiento.', '下午$1，市政厅。', '$1 po południu, ratusz.'], [r'^(\d+(?::\d+)?) a\.m\., City Hall\.$', '$1 a.m., Ayuntamiento.', '上午$1，市政厅。', '$1 rano, ratusz.'], [r'^[Nn]oon, City Hall\.$', 'Mediodía, Ayuntamiento.', '中午，市政厅。', 'Południe, ratusz.'],
 [r'^Written comments are due (.+?) at (\d+(?::\d+)?) a\.m\.$', 'Los comentarios escritos se reciben hasta el [[$1]] a las $2 a.m.', '书面意见截止[[$1]]上午$2。', 'Uwagi na piśmie do [[$1]], godz. $2 rano.'], [r'^Written comments are due (.+?) at (\d+(?::\d+)?) p\.m\.$', 'Los comentarios escritos se reciben hasta el [[$1]] a las $2 p.m.', '书面意见截止[[$1]]下午$2。', 'Uwagi na piśmie do [[$1]], godz. $2 po południu.'],
 [r'^(\d+(?::\d+)?) p\.m\., City Hall\. (.+)$', '$1 p.m., Ayuntamiento. [[$2]]', '下午$1，市政厅。[[$2]]', '$1 po południu, ratusz. [[$2]]'], [r'^(\d+(?::\d+)?) a\.m\., City Hall\. (.+)$', '$1 a.m., Ayuntamiento. [[$2]]', '上午$1，市政厅。[[$2]]', '$1 rano, ratusz. [[$2]]'],
 [r'^Written comments are due (.+?) at (\d+(?::\d+)?) (a|p)\.m\. (Open to the public, in person and online\.)$', 'Los comentarios escritos se reciben hasta el [[$1]] a las $2 $3.m. [[$4]]', '书面意见截止[[$1]] $2 $3.m.。[[$4]]', 'Uwagi na piśmie do [[$1]], $2 $3.m. [[$4]]'],
 Q('Yes, {#}', 'Sí, {1}', '赞成，{1}', 'Za, {1}'), Q('No, {#}', 'No, {1}', '反对，{1}', 'Przeciw, {1}'),
 Q('Passed {}', 'Aprobado: {1}', '{1} 通过', 'Przyjęto {1}'), Q('Approved {}', 'Aprobado: {1}', '{1} 批准', 'Zatwierdzono {1}'),
 Q('of {#} zoning changes allowed more homes', 'de {1} cambios de zonificación permitieron más viviendas', '项（共 {1} 项分区变更）允许更多住房', 'z {1} zmian planu pozwoliło na więcej mieszkań'),
]
