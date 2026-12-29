"""A candidate's page and the plan their campaign sent (campaign/plan.js, campaign/items.json). The form itself stays in English."""
from i18n_re import rows, Q
T = rows('''
What the campaign told us | Lo que nos dijo la campaña | 竞选团队告诉我们的 | Co przekazał nam sztab
What they’ve said elsewhere | Lo que ha dicho en otros lugares | 在其他场合的表态 | Co mówi gdzie indziej
Sent us a plan | Nos envió un plan | 已提交计划 | Przysłano nam plan
Compare with | Comparar con | 对比 | Porównaj z
In ballot order. Tap a name for their page. | En el orden de la boleta. Toca un nombre para ver su página. | 按选票顺序排列。点姓名查看其页面。 | W kolejności z karty. Dotknij nazwiska, aby otworzyć stronę.
If a campaign sends us its own plan, it goes at the top, as they wrote it. The form is the same for all 14. | Si una campaña nos envía su propio plan, va arriba, tal como lo escribió. El formulario es el mismo para los 14. | 如果竞选团队提交自己的计划，我们会原样放在最上方。14位候选人使用同一份表格。 | Jeśli sztab przyśle własny plan, trafia na górę w takiej postaci, w jakiej go napisał. Formularz jest taki sam dla całej czternastki.
Everything else is from their own site, interviews, questionnaires, public records and news reports, each with its source. We leave out family, age and health. | Todo lo demás viene de su sitio, entrevistas, cuestionarios, registros públicos y noticias, cada cosa con su fuente. No incluimos familia, edad ni salud. | 其余内容来自其官网、采访、问卷、公开记录和新闻报道，每条都附来源。我们不列出家庭、年龄和健康状况。 | Cała reszta pochodzi ze strony kandydata, wywiadów, ankiet, rejestrów publicznych i mediów, zawsze ze źródłem. Pomijamy rodzinę, wiek i zdrowie.
Parts of the plan | Partes del plan | 计划的各部分 | Części planu
Read the rest | Leer el resto | 阅读全文 | Czytaj dalej
Show less | Mostrar menos | 收起 | Pokaż mniej
Balanced | Equilibrado | 收支平衡 | Zrównoważony
balanced | equilibrado | 收支平衡 | zrównoważony
lasting | permanentes | 长期 | trwałe
one-time | una sola vez | 一次性 | jednorazowe
One-time | Una sola vez | 一次性 | Jednorazowo
new costs | costos nuevos | 新增支出 | nowe koszty
Raises or saves money | Recauda o ahorra dinero | 增加收入或节省开支 | Zwiększa wpływy lub daje oszczędności
Costs money | Cuesta dinero | 需要花钱 | Kosztuje
The campaign’s own ideas | Ideas propias de la campaña | 竞选团队自己的提议 | Własne pomysły sztabu
The campaign’s estimates. We haven’t checked them. | Son estimaciones de la campaña. No las hemos verificado. | 由竞选团队估算，我们未核实。 | To szacunki sztabu. Nie sprawdzaliśmy ich.
In the campaign’s words. We haven’t checked them. | En palabras de la campaña. No las hemos verificado. | 竞选团队原话，我们未核实。 | Słowami sztabu. Nie sprawdzaliśmy ich.
Left out on purpose | Descartado a propósito | 有意不采用 | Celowo pominięte
No amount given | No dio una cantidad | 未提供金额 | Nie podano kwoty
Source: | Fuente: | 来源： | Źródło:
Cost: | Costo: | 费用： | Koszt:
Would do | Sí lo haría | 会做 | Zrobi
Wouldn’t do | No lo haría | 不会做 | Nie zrobi
It depends | Depende | 视情况而定 | To zależy
Comments | Comentarios | 评论 | Komentarze
Their transit map | Su mapa de transporte | 其交通地图 | Mapa transportu sztabu
Their housing map | Su mapa de vivienda | 其住房地图 | Mapa mieszkaniowa sztabu
more homes by 2041 | más viviendas para 2041 | 到2041年新增住房 | więcej mieszkań do 2041 r.
of them affordable | de ellas asequibles | 其中为可负担住房 | w tym dostępne cenowo
Open it in the transit tool | Abrirlo en la herramienta de transporte | 在交通工具中打开 | Otwórz w narzędziu transportowym
Open it in the housing tool | Abrirlo en la herramienta de vivienda | 在住房工具中打开 | Otwórz w narzędziu mieszkaniowym
Dollar amounts, homes and trips are Shape Chicago’s estimates. The words are the campaign’s, as they wrote them. | Las cantidades en dólares, las viviendas y los viajes son estimaciones de Shape Chicago. Las palabras son de la campaña, tal como las escribió. | 金额、住房数和出行次数由Shape Chicago估算。文字为竞选团队原话。 | Kwoty, liczby mieszkań i podróży to szacunki Shape Chicago. Słowa należą do sztabu i podajemy je bez zmian.
Allow taller buildings near L stations | Permitir edificios más altos cerca de las estaciones del L | 允许在L线车站附近建更高的楼 | Zezwolić na wyższe budynki przy stacjach L
Allow taller buildings near Metra stations | Permitir edificios más altos cerca de las estaciones de Metra | 允许在Metra车站附近建更高的楼 | Zezwolić na wyższe budynki przy stacjach Metra
Allow apartments on main streets | Permitir apartamentos en las calles principales | 允许在主要街道建公寓 | Zezwolić na mieszkania przy głównych ulicach
Allow two- and three-flats on every residential lot | Permitir edificios de dos y tres apartamentos en cada terreno residencial | 允许在每块住宅地上建两户和三户楼 | Zezwolić na domy dwu- i trzymieszkaniowe na każdej działce mieszkalnej
Allow four-story apartment buildings on every residential lot | Permitir edificios de cuatro pisos en cada terreno residencial | 允许在每块住宅地上建四层公寓 | Zezwolić na czterokondygnacyjne budynki na każdej działce mieszkalnej
Let apartments go up on commercial land without a zoning change | Permitir apartamentos en terrenos comerciales sin cambiar la zonificación | 允许在商业用地上直接建公寓，无需改分区 | Zezwolić na mieszkania na działkach handlowych bez zmiany strefy
Allow coach houses and basement units in every ward | Permitir casas traseras y unidades en sótanos en todos los distritos | 允许在每个选区建后院小屋和地下室住宅 | Zezwolić na domki na tyłach i mieszkania w suterenach w każdym okręgu
Limit an alderperson’s say over housing in their ward | Limitar el poder de cada concejal sobre la vivienda en su distrito | 限制市议员对本选区住房的话语权 | Ograniczyć wpływ radnego na budowę mieszkań w jego okręgu
Speed up building permits | Agilizar los permisos de construcción | 加快建筑许可审批 | Przyspieszyć pozwolenia na budowę
Allow small apartment buildings with one staircase | Permitir edificios pequeños con una sola escalera | 允许小型公寓楼只设一部楼梯 | Zezwolić na małe budynki z jedną klatką schodową
Help the nine biggest planned projects get built | Ayudar a que se construyan los nueve proyectos más grandes | 推动九个最大的规划项目建成 | Pomóc w budowie dziewięciu największych planowanych inwestycji
Turn empty downtown offices into homes | Convertir oficinas vacías del centro en viviendas | 把市中心空置办公楼改成住房 | Zamienić puste biura w centrum na mieszkania
Build on the city’s empty lots | Construir en los terrenos vacíos de la ciudad | 在市有空地上建房 | Budować na pustych działkach miasta
Help pay to build on private empty lots | Ayudar a pagar la construcción en terrenos vacíos privados | 资助在私人空地上建房 | Dopłacać do budowy na prywatnych pustych działkach
Change how many homes in new buildings must be affordable | Cambiar cuántas viviendas de los edificios nuevos deben ser asequibles | 改变新楼中可负担住房的比例要求 | Zmienić wymaganą liczbę dostępnych cenowo mieszkań w nowych budynkach
Triple the city’s fund for social housing | Triplicar el fondo de la ciudad para vivienda social | 把市政府的社会住房基金增至三倍 | Potroić miejski fundusz mieszkań społecznych
Tax homes that sit empty | Cobrar un impuesto a las viviendas vacías | 对空置住房征税 | Opodatkować puste mieszkania
Limit short-term rentals like Airbnb | Limitar los alquileres cortos como Airbnb | 限制Airbnb等短租 | Ograniczyć najem krótkoterminowy, np. Airbnb
Limit how much rents can go up (rent control) | Limitar cuánto pueden subir las rentas (control de rentas) | 限制房租涨幅（租金管制） | Ograniczyć wzrost czynszów (kontrola czynszów)
Up to 3 stories | Hasta 3 pisos | 最高3层 | Do 3 kondygnacji
Up to 4 stories | Hasta 4 pisos | 最高4层 | Do 4 kondygnacji
Up to 6 stories | Hasta 6 pisos | 最高6层 | Do 6 kondygnacji
Up to 12 stories | Hasta 12 pisos | 最高12层 | Do 12 kondygnacji
Towers at the busiest stations | Torres en las estaciones con más pasajeros | 在最繁忙的车站建塔楼 | Wieżowce przy najbardziej ruchliwych stacjach
10% of homes | 10% de las viviendas | 10%的住房 | 10% mieszkań
Keep it at 20% | Dejarlo en 20% | 保持20% | Pozostawić 20%
30% of homes | 30% de las viviendas | 30%的住房 | 30% mieszkań
End the requirement | Eliminar el requisito | 取消该要求 | Znieść wymóg
Let wards ban new ones | Dejar que los distritos prohíban los nuevos | 允许选区禁止新增短租 | Pozwolić okręgom zakazać nowych
Only in someone’s main home | Solo en la vivienda principal de alguien | 仅限本人主要住所 | Tylko w głównym mieszkaniu gospodarza
Faster buses on Western Avenue | Autobuses más rápidos en Western Avenue | Western Avenue公交提速 | Szybsze autobusy na Western Avenue
Bus rapid transit on Ashland Avenue | Autobús de tránsito rápido en Ashland Avenue | Ashland Avenue快速公交 | Szybki autobus (BRT) na Ashland Avenue
Faster buses on Pulaski Road | Autobuses más rápidos en Pulaski Road | Pulaski Road公交提速 | Szybsze autobusy na Pulaski Road
Faster buses on Fullerton | Autobuses más rápidos en Fullerton | Fullerton公交提速 | Szybsze autobusy na Fullerton
Faster buses on 55th and Garfield | Autobuses más rápidos en 55th y Garfield | 55街和Garfield公交提速 | Szybsze autobusy na 55th i Garfield
Faster buses on Cottage Grove | Autobuses más rápidos en Cottage Grove | Cottage Grove公交提速 | Szybsze autobusy na Cottage Grove
Switch all CTA buses to electric | Cambiar todos los autobuses de la CTA a eléctricos | 把所有CTA公交车换成电动车 | Wymienić wszystkie autobusy CTA na elektryczne
Extend the Orange Line to Ford City | Extender la Línea Naranja a Ford City | 橙线延伸至Ford City | Przedłużyć linię pomarańczową do Ford City
Bring the Green Line back to Jackson Park | Llevar de nuevo la Línea Verde a Jackson Park | 绿线恢复通往Jackson Park | Przywrócić linię zieloną do Jackson Park
Extend the Yellow Line to Old Orchard | Extender la Línea Amarilla a Old Orchard | 黄线延伸至Old Orchard | Przedłużyć linię żółtą do Old Orchard
Build the Circle Line’s southern half | Construir la mitad sur de la Circle Line | 修建环线南半段 | Zbudować południową połowę Circle Line
Build the Mid-City line near Cicero Avenue | Construir la línea Mid-City cerca de Cicero Avenue | 在Cicero Avenue附近修建Mid-City线 | Zbudować linię Mid-City przy Cicero Avenue
Run Metra trains through Union Station | Hacer que los trenes de Metra crucen Union Station sin terminar allí | 让Metra列车贯穿联合车站 | Puścić pociągi Metra przelotowo przez Union Station
Dig a downtown tunnel for Metra | Excavar un túnel en el centro para Metra | 为Metra修建市中心隧道 | Wydrążyć tunel dla Metra w centrum
Run more trains all day on Metra’s lines | Más trenes durante todo el día en las líneas de Metra | Metra各线全天增加班次 | Więcej pociągów Metra przez cały dzień
Make every Metra line electric with level boarding | Hacer eléctricas todas las líneas de Metra, con abordaje a nivel | Metra全线电气化并实现平层上车 | Zelektryfikować wszystkie linie Metra i wyrównać perony
Run CTA buses and trains more often | Más frecuencia en autobuses y trenes de la CTA | 增加CTA公交和列车班次 | Częstsze autobusy i pociągi CTA
Put more police on trains and buses | Más policías en trenes y autobuses | 在列车和公交上增派警察 | Więcej policji w pociągach i autobusach
Put more transit workers on trains and in stations | Más empleados del transporte en trenes y estaciones | 在列车和车站增派工作人员 | Więcej pracowników w pociągach i na stacjach
Keep CTA fares where they are | Mantener las tarifas de la CTA como están | 保持CTA票价不变 | Utrzymać ceny biletów CTA
''')
R = [
 Q('Sent to us on {}. These are their words, and we didn’t edit them.', 'Nos lo enviaron el {1}. Son sus palabras y no las editamos.', '提交于{1}。均为原话，未经我们编辑。', 'Otrzymaliśmy {1}. To ich słowa, niczego nie zmienialiśmy.'),
 Q('Money comes from reports filed with the state through {}, as sorted by the Institute for the Public Good. We don’t name people who gave.', 'El dinero viene de los informes entregados al estado hasta el {1}, clasificados por el Institute for the Public Good. No nombramos a las personas que donaron.', '资金数据来自截至{1}提交给州政府的报告，由Institute for the Public Good分类。我们不公布个人捐款者姓名。', 'Dane o pieniądzach pochodzą ze sprawozdań złożonych w stanie do {1}, w podziale Institute for the Public Good. Nie podajemy nazwisk darczyńców.'),
 Q('How the campaign would close the city’s {} gap for {#}', 'Cómo cerraría la campaña el déficit de {1} de la ciudad para {2}', '竞选团队如何填补本市{2}年{1}的缺口', 'Jak sztab zamknąłby lukę {1} w budżecie miasta na {2} r.'),
 Q('With the campaign’s own ideas: {}', 'Con las ideas propias de la campaña: {1}', '加上竞选团队自己的提议：{1}', 'Z własnymi pomysłami sztabu: {1}'),
 Q('{} of it needs a yes from Springfield or the voters.', '{1} de eso necesita el sí de Springfield o de los votantes.', '其中{1}需经州议会或选民批准。', '{1} z tego wymaga zgody Springfield albo wyborców.'),
 Q('Balanced, with {} extra', 'Equilibrado, con {1} de sobra', '收支平衡，结余{1}', 'Zrównoważony, z nadwyżką {1}'),
 Q('balanced, with {} extra', 'equilibrado, con {1} de sobra', '收支平衡，结余{1}', 'zrównoważony, z nadwyżką {1}'),

 Q('{#} smaller ones, {} in all', '{1} más pequeñas, {2} en total', '另有{1}项较小的，共{2}', 'Mniejsze pozycje: {1}, razem {2}'),
 Q('About {#} homes by 2041, {#} of them affordable', 'Unas {1} viviendas para 2041, {2} de ellas asequibles', '到2041年约{1}套住房，其中{2}套为可负担住房', 'Około {1} mieszkań do 2041 r., w tym {2} dostępnych cenowo'),
 Q('About {#} homes by 2041, none of them required to be affordable', 'Unas {1} viviendas para 2041, sin exigir que ninguna sea asequible', '到2041年约{1}套住房，均无可负担要求', 'Około {1} mieszkań do 2041 r., bez wymogu dostępności cenowej'),
 Q('About {#} more homes by 2041 if six-story buildings are allowed near the L', 'Unas {1} viviendas más para 2041 si se permiten edificios de seis pisos cerca del L', '若允许在L线附近建六层楼，到2041年约多{1}套住房', 'Około {1} mieszkań więcej do 2041 r., jeśli przy L można budować do sześciu kondygnacji'),
 Q('About {#} fewer homes by 2041', 'Unas {1} viviendas menos para 2041', '到2041年约少{1}套住房', 'Około {1} mieszkań mniej do 2041 r.'),
 Q('About {#} homes by 2041', 'Unas {1} viviendas para 2041', '到2041年约{1}套住房', 'Około {1} mieszkań do 2041 r.'),
 Q('About {#} new transit trips a weekday', 'Unos {1} viajes nuevos en transporte por día laborable', '每个工作日约{1}次新增公交出行', 'Około {1} nowych podróży transportem w dzień roboczy'),
 [r'^(\$[\d.,]+ (?:million|billion)) to (\$[\d.,]+ (?:million|billion)) for each line$', '[[$1]] a [[$2]] por cada línea', '每条线[[$1]]至[[$2]]', 'od [[$1]] do [[$2]] za każdą linię'],
 [r'^(\$[\d.,]+ (?:million|billion)) to (\$[\d.,]+ (?:million|billion))$', '[[$1]] a [[$2]]', '[[$1]]至[[$2]]', 'od [[$1]] do [[$2]]'],
 [r'^(\$[\d.,]+ (?:million|billion)) short$', 'Faltan [[$1]]', '还差[[$1]]', 'Brakuje [[$1]]'],
 Q('{#} of the space that could convert', '{1} del espacio que se podría convertir', '可改造面积的{1}', '{1} powierzchni, którą można przekształcić'),
 Q('A bridge standing open: {#} of the gap is closed', 'Un puente abierto: {1} del déficit está cubierto', '一座打开的桥：缺口已填补{1}', 'Otwarty most: zamknięto {1} luki'),
 Q('{} is running for mayor of Chicago: background, record, plans, endorsements and campaign money.', '{1} se postula para alcalde de Chicago: trayectoria, historial, planes, respaldos y dinero de campaña.', '{1}竞选芝加哥市长：背景、履历、计划、支持者和竞选资金。', '{1} ubiega się o urząd burmistrza Chicago: życiorys, dorobek, plany, poparcie i pieniądze kampanii.'),
]
