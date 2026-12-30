"""Your ballot (/ballot/) and the card on Your ward that says who's running (Dec. 28, 2026)."""
from i18n_re import Q, rows
T = rows('''
What’s on your ballot? | ¿Qué hay en tu boleta? | 你的选票上有什么？ | Co jest na Twojej karcie do głosowania?
Your ballot | Tu boleta | 你的选票 | Twoja karta do głosowania
Chicago votes on Tuesday, Feb. 23. Enter your address to see every race and question on your ballot. | Chicago vota el martes 23 de febrero. Tu dirección muestra todas las contiendas y preguntas que te tocan. | 芝加哥将于2月23日星期二投票。输入地址即可看到你会投的每一场选举和每一个问题。 | Chicago głosuje we wtorek 23 lutego. Twój adres pokaże wszystkie wyścigi i pytania, które dostaniesz.
A paper ballot and a pencil | Una boleta de papel y un lápiz | 一张纸质选票和一支铅笔 | Papierowa karta do głosowania i ołówek
Type your address | Escribe tu dirección | 输入你的地址 | Wpisz swój adres
Show my ballot | Ver mi boleta | 查看我的选票 | Pokaż moją kartę
Choose your ward | Elige tu distrito | 选择你的选区 | Wybierz swój okręg
or | o | 或 | lub
Your ward | Tu distrito | 你的选区 | Twój okręg
Police district | Distrito policial | 警区 | Okręg policyjny
Early voting runs Feb. 8 to 22 in every ward. On Feb. 23, polls are open 6 a.m. to 7 p.m. | La votación anticipada es del 8 al 22 de febrero en todos los distritos. El 23 de febrero se vota de 6 a.m. a 7 p.m. | 每个选区都可在2月8日至22日提前投票。2月23日投票时间为早上6点至晚上7点。 | Wcześniejsze głosowanie trwa od 8 do 22 lutego w każdym okręgu. 23 lutego lokale są czynne od 6:00 do 19:00.
Open Feb. 8 to 22, and Feb. 23 from 6 a.m. to 7 p.m. | Abierto del 8 al 22 de febrero, y el 23 de febrero de 6 a.m. a 7 p.m. | 2月8日至22日开放，2月23日早上6点至晚上7点开放。 | Czynne od 8 do 22 lutego oraz 23 lutego od 6:00 do 19:00.
All the places | Todos los lugares | 所有地点 | Wszystkie miejsca
Your official ballot | Tu boleta oficial | 你的官方选票 | Twoja oficjalna karta
Pick 1 | Elige 1 | 选1人 | Wybierz 1
Pick up to 3 | Elige hasta 3 | 最多选3人 | Wybierz do 3
Mayor | Alcalde | 市长 | Burmistrz
City clerk | Secretario municipal | 市书记官 | Sekretarz miasta
City treasurer | Tesorero municipal | 市司库 | Skarbnik miasta
Alderperson | Concejal | 市议员 | Radny
Police district council | Consejo de distrito policial | 警区委员会 | Rada okręgu policyjnego
Yes-or-no questions | Preguntas de sí o no | 是非题 | Pytania tak lub nie
Runs the city’s departments, writes the budget each fall and picks who leads the police. | Dirige los departamentos de la ciudad, prepara el presupuesto cada otoño y elige a quien encabeza la policía. | 管理市政府各部门，每年秋天编制预算，并挑选警察局长。 | Kieruje wydziałami miasta, co jesień pisze budżet i wybiera szefa policji.
Keeps the city’s records and sells city stickers. | Guarda los registros de la ciudad y vende las calcomanías para autos. | 保管市政档案，并出售城市车贴。 | Przechowuje dokumenty miasta i sprzedaje naklejki na samochody.
Manages the city’s cash and investments. | Cuida el dinero y las inversiones de la ciudad. | 管理市政府的现金和投资。 | Dba o gotówkę i inwestycje miasta.
Votes on the budget and city laws, and has the most influence over what gets built in the ward. | Vota el presupuesto y las leyes de la ciudad, y pesa mucho en lo que se construye en el distrito. | 对预算和市法律投票，并对选区内建什么有很大发言权。 | Głosuje nad budżetem i prawem miejskim i ma duży wpływ na to, co powstaje w okręgu.
Three people who meet with neighbors and police commanders every month. | Tres personas que se reúnen cada mes con vecinos y mandos de la policía. | 三人组成，每月与居民和警区指挥官开会。 | Trzy osoby, które co miesiąc spotykają się z mieszkańcami i dowódcami policji.
They ask for your opinion. The result doesn’t change a law. | Piden tu opinión. El resultado no cambia ninguna ley. | 只征求你的意见，结果不会改变法律。 | Pytają o Twoją opinię. Wynik nie zmienia prawa.
Compare candidates | Compáralos | 比较他们 | Porównaj ich
Each campaign for mayor has a private link to a form for its budget, transit and housing plan. We keep the draft and what the campaign sends. A draft is never published. What the campaign sends can be published as written, except its note to us. | Cada campaña a la alcaldía tiene un enlace privado a un formulario para su plan de presupuesto, transporte y vivienda. Guardamos el borrador y lo que la campaña envía. Los borradores nunca se publican. Lo que la campaña envía puede publicarse tal como lo escribió, salvo su nota para nosotros. | 每个市长竞选团队都有一个专用链接，用来填写其预算、交通和住房计划。我们会保存草稿和竞选团队提交的内容。草稿绝不会公开。竞选团队提交的内容可能会原样公布，写给我们的备注除外。 | Każda kampania na burmistrza ma prywatny link do formularza na plan budżetu, transportu i mieszkań. Przechowujemy szkic i to, co kampania wyśle. Szkic nigdy nie jest publikowany. To, co kampania wyśle, może zostać opublikowane bez zmian, oprócz notatki do nas.
Incumbent | Titular en el cargo | 现任 | Obecnie na stanowisku
Challenged | Impugnado | 受到质疑 | Zakwestionowana
One person is running. | Se postula una persona. | 只有一人参选。 | Kandyduje jedna osoba.
The current alderperson isn’t running. | El concejal actual no se postula. | 现任市议员没有参选。 | Obecny radny nie kandyduje.
Add your address to see who’s running in your ward. | Agrega tu dirección para ver quién se postula en tu distrito. | 输入地址，查看你的选区有谁参选。 | Dodaj adres, aby zobaczyć, kto kandyduje w Twoim okręgu.
Add your address to see who’s running in your police district. | Agrega tu dirección para ver quién se postula en tu distrito policial. | 输入地址，查看你的警区有谁参选。 | Dodaj adres, aby zobaczyć, kto kandyduje w Twoim okręgu policyjnym.
What’s happened in the ward | Qué ha pasado en el distrito | 选区近况 | Co się działo w okręgu
homes permitted since 2023 | viviendas autorizadas desde 2023 | 2023年以来获批的住房 | mieszkań dopuszczonych od 2023 r.
zoning changes since May 2023 | cambios de zonificación desde mayo de 2023 | 2023年5月以来的分区变更 | zmian stref od maja 2023 r.
committed to its streets in 2026 | comprometidos para sus calles en 2026 | 2026年投入街道的资金 | przeznaczone na ulice w 2026 r.
See the ward’s record | Ver el historial del distrito | 查看选区记录 | Zobacz dorobek okręgu
Yes: | Sí: | 赞成： | Tak:
Only in some precincts of this ward | Solo en algunos recintos de este distrito | 仅限本选区的部分投票分区 | Tylko w niektórych obwodach tego okręgu
See it in the transit simulator | Verlo en el simulador de transporte | 在交通模拟器中查看 | Zobacz w symulatorze transportu
Compare the stadium sites | Comparar los sitios para el estadio | 比较体育场选址 | Porównaj miejsca na stadion
Finding your ballot… | Buscando tu boleta… | 正在查找你的选票… | Szukamy Twojej karty…
That’s outside Chicago. | Eso queda fuera de Chicago. | 该地点不在芝加哥市内。 | To poza Chicago.
Your ballot didn’t load. Refresh to try again. | Tu boleta no cargó. Actualiza la página para intentarlo otra vez. | 选票未能加载。请刷新重试。 | Karta się nie wczytała. Odśwież stronę.
We couldn’t find that street. Try a number and a street name. | No encontramos esa calle. Prueba con un número y el nombre de la calle. | 找不到这条街。请输入门牌号和街名。 | Nie znaleźliśmy tej ulicy. Podaj numer i nazwę ulicy.
Your browser can’t share a location. Type an address. | Tu navegador no puede compartir la ubicación. Escribe una dirección. | 你的浏览器无法共享位置。请输入地址。 | Przeglądarka nie może udostępnić lokalizacji. Wpisz adres.
Finding you… | Buscándote… | 正在定位… | Szukamy Cię…
We couldn’t get your location. Type an address. | No pudimos obtener tu ubicación. Escribe una dirección. | 无法获取你的位置。请输入地址。 | Nie udało się ustalić lokalizacji. Wpisz adres.
In charge of | A cargo de | 负责 | Odpowiada za
Not in charge of | No está a cargo de | 不负责 | Nie odpowiada za
Term | Mandato | 任期 | Kadencja
Four years, with no limit on terms | Cuatro años, sin límite de mandatos | 四年，连任不限 | Cztery lata, bez limitu kadencji
Four years, and no more than 12 years in all | Cuatro años, y no más de 12 años en total | 四年，累计不超过12年 | Cztery lata, łącznie nie więcej niż 12 lat
Writing the budget | Preparar el presupuesto | 编制预算 | Pisanie budżetu
Picking the heads of departments, such as the police superintendent | Elegir a los jefes de los departamentos, como el superintendente de policía | 挑选各部门负责人，例如警察局长 | Wybór szefów wydziałów, na przykład szefa policji
Passing the budget or a law. That takes the City Council. | Aprobar el presupuesto o una ley. Eso le toca al Concejo Municipal. | 通过预算或法律。这需要市议会。 | Uchwalanie budżetu ani prawa. To robi Rada Miasta.
The schools. An elected board takes over in January 2027. | Las escuelas. Una junta electa toma el control en enero de 2027. | 学校。民选委员会将于2027年1月接管。 | Szkoły. W styczniu 2027 r. przejmuje je wybrana rada.
Laws and records from the City Council | Las leyes y los registros del Concejo Municipal | 市议会的法律和记录 | Prawo i dokumenty Rady Miasta
City stickers and residential parking permits | Las calcomanías para autos y los permisos de estacionamiento residencial | 城市车贴和居民停车许可 | Naklejki miejskie i pozwolenia na parkowanie dla mieszkańców
The city’s ID card and dog registration | La identificación municipal y el registro de perros | 市民身份卡和犬只登记 | Miejski dowód tożsamości i rejestracja psów
City laws. The clerk keeps them but doesn’t vote on them. | Las leyes de la ciudad. Las guarda, pero no las vota. | 市法律。书记官负责保管，但不参与表决。 | Prawo miejskie. Sekretarz je przechowuje, ale nad nim nie głosuje.
The city’s bank accounts and investments | Las cuentas bancarias y las inversiones de la ciudad | 市政府的银行账户和投资 | Konta bankowe i inwestycje miasta
A seat on the boards that invest workers’ pensions | Un puesto en las juntas que invierten las pensiones de los trabajadores | 在负责投资员工养老金的委员会中占一席 | Miejsce w radach, które inwestują emerytury pracowników
Taxes and spending. The mayor and City Council decide those. | Los impuestos y el gasto. Eso lo deciden el alcalde y el Concejo Municipal. | 税收和支出。这些由市长和市议会决定。 | Podatki i wydatki. O nich decydują burmistrz i Rada Miasta.
One of 50 votes on the budget, city laws and the mayor’s picks | Uno de 50 votos sobre el presupuesto, las leyes y los nombramientos del alcalde | 对预算、市法律和市长提名的50票之一 | Jeden z 50 głosów nad budżetem, prawem i kandydatami burmistrza
Zoning changes in the ward | Los cambios de zonificación en el distrito | 选区内的分区变更 | Zmiany stref w okręgu
$1.5 million a year for the ward’s streets and sidewalks | 1.5 millones de dólares al año para las calles y banquetas del distrito | 每年150万美元用于选区街道和人行道 | 1,5 mln USD rocznie na ulice i chodniki w okręgu
Help with city services such as potholes and snow | Ayuda con servicios como los baches y la nieve | 协助处理路面坑洞、除雪等市政服务 | Pomoc w sprawach takich jak dziury w jezdni i odśnieżanie
City departments. They answer to the mayor. | Los departamentos de la ciudad. Responden al alcalde. | 市政府各部门。它们向市长负责。 | Wydziały miasta. Podlegają burmistrzowi.
A public meeting on policing at least once a month | Una reunión pública sobre la policía al menos una vez al mes | 每月至少举行一次关于警务的公开会议 | Publiczne spotkanie o pracy policji co najmniej raz w miesiącu
Neighborhood safety programs with the district commander | Programas de seguridad vecinal con el comandante del distrito | 与警区指挥官合作的社区安全项目 | Programy bezpieczeństwa z dowódcą okręgu
Nominating people for the city’s police oversight commission | Nominar a personas para la comisión que supervisa a la policía | 为市警务监督委员会提名人选 | Zgłaszanie kandydatów do komisji nadzorującej policję
Police officers, budgets or discipline | Los agentes, los presupuestos o la disciplina | 警员、预算或纪律处分 | Funkcjonariusze, budżety i kary
A monument to Chicago’s music and arts | Un monumento a la música y las artes de Chicago | 芝加哥音乐与艺术纪念碑 | Pomnik muzyki i sztuki Chicago
The city should build a permanent monument to what Chicago has given the world in music and the arts. | La ciudad debería construir un monumento permanente a lo que Chicago le ha dado al mundo en la música y las artes. | 市政府应建造一座永久纪念碑，纪念芝加哥在音乐和艺术上对世界的贡献。 | Miasto powinno zbudować stały pomnik tego, co Chicago dało światu w muzyce i sztuce.
The City Council’s own lawyers | Abogados propios para el Concejo Municipal | 市议会自己的律师 | Własni prawnicy Rady Miasta
The Council should have its own lawyers, separate from the city’s Law Department, and pay for them in full. | El Concejo debería tener sus propios abogados, aparte del Departamento Legal de la ciudad, y pagarlos por completo. | 市议会应有独立于市法律部的律师，并为其提供全额经费。 | Rada powinna mieć własnych prawników, niezależnych od miejskiego Wydziału Prawnego, i w pełni ich finansować.
City workers’ debts to the city | Las deudas de los empleados públicos con la ciudad | 公职人员欠市政府的债 | Długi pracowników wobec miasta
The city should hold back money from the CTA, public schools, Park District, City Colleges and Chicago Housing Authority if they don’t make their workers repay debts to the city. | La ciudad debería retener dinero de la CTA, las escuelas públicas, el Distrito de Parques, los City Colleges y la Autoridad de Vivienda si no obligan a sus empleados a pagar lo que le deben a la ciudad. | 如果CTA、公立学校、公园管理局、城市学院和芝加哥房屋管理局不要求员工偿还欠市政府的债，市政府应扣留拨款。 | Miasto powinno wstrzymywać pieniądze dla CTA, szkół publicznych, Park District, City Colleges i Chicago Housing Authority, jeśli nie każą one pracownikom spłacać długów wobec miasta.
A housing law with limits on rent | Una ley de vivienda con límites a la renta | 设定租金上限的住房法 | Ustawa mieszkaniowa z limitami czynszu
Officials should back a law with limits on rent, money for home repairs, property tax relief, local hiring, and a ban on splitting a building’s utility bill among tenants. | Las autoridades deberían apoyar una ley con límites a la renta, dinero para reparar casas, alivio del impuesto a la propiedad, contratación local y la prohibición de repartir la cuenta de servicios de un edificio entre los inquilinos. | 官员应支持一项法律：限制租金、资助房屋维修、减轻房产税、雇用本地人，并禁止把整栋楼的水电费分摊给租户。 | Władze powinny poprzeć ustawę z limitami czynszu, pieniędzmi na remonty domów, ulgą w podatku od nieruchomości, lokalnym zatrudnieniem i zakazem dzielenia rachunku budynku za media między lokatorów.
Bus rapid transit on Western Avenue | Autobús rápido en Western Avenue | Western Avenue 快速公交 | Szybki autobus na Western Avenue
Western Avenue should get faster buses from Howard to 79th, with their own lanes, better stops and changes to the traffic lights. | Western Avenue debería tener autobuses más rápidos de Howard a la 79, con carriles propios, mejores paradas y cambios en los semáforos. | Western Avenue 应从 Howard 到79街开通更快的公交，配备专用道、更好的车站并调整红绿灯。 | Western Avenue powinna mieć szybsze autobusy od Howard do 79th, z własnymi pasami, lepszymi przystankami i zmianami w sygnalizacji.
Ranked-choice voting | Voto por orden de preferencia | 排序选择投票 | Głosowanie preferencyjne
Voters should rank the candidates for city offices, which would end runoffs. | Los votantes deberían ordenar a los candidatos a cargos de la ciudad, lo que acabaría con las segundas vueltas. | 选民应对市级职位候选人排序，这样就不再需要决选。 | Wyborcy powinni ustawiać kandydatów na urzędy miejskie w kolejności, co skończyłoby z drugimi turami.
The future of DuSable Lake Shore Drive | El futuro de DuSable Lake Shore Drive | DuSable Lake Shore Drive 的未来 | Przyszłość DuSable Lake Shore Drive
The state should hold an open public process on the north half of the drive, looking at transit, safety, pollution, parks and getting to the lake. | El estado debería abrir un proceso público sobre la mitad norte de la avenida que considere el transporte, la seguridad, la contaminación, los parques y el acceso al lago. | 州政府应就该路北半段开展公开程序，考虑公交、安全、污染、公园和前往湖边的通道。 | Stan powinien przeprowadzić otwarte konsultacje o północnej połowie drogi: transport, bezpieczeństwo, zanieczyszczenie, parki i dostęp do jeziora.
The old Mars Wrigley factory site | El terreno de la antigua fábrica Mars Wrigley | 旧 Mars Wrigley 工厂用地 | Teren dawnej fabryki Mars Wrigley
The site at 2019 N. Oak Park Ave. should follow a neighborhood plan: a library, job training, sports, parking, a Mars museum and shops, with no high-density housing. | El terreno en 2019 N. Oak Park Ave. debería seguir un plan vecinal: biblioteca, capacitación laboral, deportes, estacionamiento, un museo de Mars y tiendas, sin vivienda de alta densidad. | 2019 N. Oak Park Ave. 的用地应按社区方案开发：图书馆、职业培训、体育、停车、Mars 博物馆和商店，不建高密度住房。 | Teren przy 2019 N. Oak Park Ave. powinien powstać według planu sąsiadów: biblioteka, szkolenia zawodowe, sport, parking, muzeum Mars i sklepy, bez gęstej zabudowy mieszkaniowej.
A public mental health center in Woodlawn | Un centro público de salud mental en Woodlawn | Woodlawn 的公立心理健康中心 | Publiczne centrum zdrowia psychicznego w Woodlawn
The city should reopen a public mental health center in Woodlawn, run by its own health department. | La ciudad debería reabrir un centro público de salud mental en Woodlawn, a cargo de su propio departamento de salud. | 市政府应重新开放 Woodlawn 的公立心理健康中心，由市卫生部门直接运营。 | Miasto powinno ponownie otworzyć publiczne centrum zdrowia psychicznego w Woodlawn, prowadzone przez własny wydział zdrowia.
A national park on the lakefront | Un parque nacional a la orilla del lago | 湖滨国家公园 | Park narodowy nad jeziorem
The parks and public land along Lake Michigan should be nominated as a national park. | Los parques y terrenos públicos junto al lago Michigan deberían postularse como parque nacional. | 密歇根湖沿岸的公园和公共土地应被提名为国家公园。 | Parki i tereny publiczne nad jeziorem Michigan powinny zostać zgłoszone jako park narodowy.
Public money for a Bears stadium | Dinero público para un estadio de los Bears | 用公款建熊队体育场 | Publiczne pieniądze na stadion Bears
The state, county and city should give public money to a new Bears stadium on contaminated land. | El estado, el condado y la ciudad deberían dar dinero público para un nuevo estadio de los Bears en terreno contaminado. | 州、县和市政府应出公款，在受污染土地上建新的熊队体育场。 | Stan, hrabstwo i miasto powinny dać publiczne pieniądze na nowy stadion Bears na skażonym terenie.
A lakefront high-rise at Sheridan and Thorndale | Una torre frente al lago en Sheridan y Thorndale | Sheridan 与 Thorndale 路口的湖滨高楼 | Wieżowiec nad jeziorem przy Sheridan i Thorndale
The land should be rezoned for about 600 homes with a 30-year tax break, even though the building is over Sheridan Road’s height and density limits. | El terreno debería rezonificarse para unas 600 viviendas con una exención de impuestos de 30 años, aunque el edificio supere los límites de altura y densidad de Sheridan Road. | 该地块应重新分区，建约600套住房并享受30年税收减免，尽管该楼超过 Sheridan Road 的高度和密度限制。 | Teren powinien zmienić strefę pod około 600 mieszkań z 30-letnią ulgą podatkową, choć budynek przekracza limity wysokości i gęstości przy Sheridan Road.
Barriers on Granville Avenue | Barreras en Granville Avenue | Granville Avenue 路障 | Bariery na Granville Avenue
The city should take out the barriers and signs put up in 2025 that keep cars off Granville from Broadway and Clark. | La ciudad debería quitar las barreras y señales de 2025 que impiden que los autos entren a Granville desde Broadway y Clark. | 市政府应拆除2025年设置的路障和标志，它们禁止车辆从 Broadway 和 Clark 驶入 Granville。 | Miasto powinno usunąć bariery i znaki z 2025 r., które nie wpuszczają samochodów na Granville od Broadway i Clark.
A tax on large companies | Un impuesto a las grandes empresas | 对大公司征税 | Podatek od dużych firm
The alderperson should back a tax on companies with 500 or more workers, except grocery stores and nonprofits, to pay for youth jobs, mental health care and violence prevention. | El concejal debería apoyar un impuesto a las empresas con 500 empleados o más, salvo supermercados y organizaciones sin fines de lucro, para pagar empleos para jóvenes, salud mental y prevención de la violencia. | 市议员应支持对员工达500人以上的公司征税（食品超市和非营利组织除外），用于青年就业、心理健康和预防暴力。 | Radny powinien poprzeć podatek od firm z co najmniej 500 pracownikami, poza sklepami spożywczymi i organizacjami non profit, na pracę dla młodzieży, zdrowie psychiczne i zapobieganie przemocy.
The names and questions come from the | Los nombres y las preguntas vienen de la~ | 姓名和问题来自 | Nazwiska i pytania pochodzą z~
Board of Elections’ list of Dec. 22, 2026 | lista de la Junta Electoral del 22 de diciembre de 2026 | 选举委员会2026年12月22日的名单 | listy komisji wyborczej z 22 grudnia 2026 r.
, in ballot order. We left out people the board lists as removed or withdrawn. “Challenged” means someone has asked the board to take that name off, so the list can still change. | , en el orden de la boleta. Dejamos fuera a quienes la junta marca como retirados. “Impugnado” significa que alguien pidió a la junta quitar ese nombre, así que la lista todavía puede cambiar. | ，按选票顺序排列。我们没有列出被委员会除名或已退选的人。“受到质疑”表示有人要求委员会删除该姓名，因此名单仍可能变动。 | , w kolejności z karty. Pominęliśmy osoby, które komisja oznaczyła jako skreślone lub wycofane. „Zakwestionowana” znaczy, że ktoś poprosił komisję o skreślenie tego nazwiska, więc lista może się jeszcze zmienić.
We mark incumbents, except on the police district councils, where we haven’t checked. | Marcamos a quien ocupa cada cargo, salvo en los consejos de distrito policial, que no hemos revisado. | 我们标注了各职位的现任者，警区委员会除外，那部分我们尚未核对。 | Zaznaczamy, kto teraz pełni każdy urząd, poza radami okręgów policyjnych, których nie sprawdziliśmy.
The questions are summarized here. The ballot has the full wording. | Las preguntas son versiones cortas nuestras. Tu boleta tendrá el texto completo. | 问题是我们的简短版本。你的选票上会有完整措辞。 | Pytania to nasze skróty. Na karcie będzie pełne brzmienie.
We match your address to the city’s maps of wards, | Ubicamos tu dirección en los mapas de la ciudad de distritos,~ | 我们在你自己的设备上，把地址与市政府的选区、 | Dopasowujemy adres do miejskich map okręgów wyborczych,~
police districts | distritos policiales | 警区 | okręgów policyjnych
and |  y~ | 和 |  i~
precincts | recintos | 投票分区 | obwodów
on your own device. If you live right on a line, check the |  en tu propio dispositivo. Si vives justo en un límite, consulta la~ | 地图对应。如果你正好住在分界线上，请查看 |  na Twoim urządzeniu. Jeśli mieszkasz na samej granicy, sprawdź~
elections board’s lookup | búsqueda de la junta electoral | 选举委员会的查询工具 | wyszukiwarkę komisji wyborczej
Homes permitted cover the last three full years and this one. Zoning changes are since May 2023, when this Council took office. Street funding is what the ward has committed in 2026. | Las viviendas autorizadas cubren los últimos tres años completos y este. Los cambios de zonificación son desde mayo de 2023, cuando este Concejo asumió. El dinero para calles es lo que el distrito ha comprometido en 2026. | 获批住房涵盖过去三个完整年度和今年。分区变更从2023年5月本届市议会就任算起。街道资金为选区在2026年已投入的金额。 | Mieszkania dopuszczone obejmują trzy ostatnie pełne lata i ten rok. Zmiany stref liczymy od maja 2023 r., gdy ta Rada objęła urząd. Pieniądze na ulice to kwota przeznaczona przez okręg w 2026 r.
We don’t endorse or score anyone. | No respaldamos ni calificamos a nadie. | 我们不支持任何人，也不打分。 | Nikogo nie popieramy ani nie oceniamy.
What else is on your ballot? | ¿Qué más hay en tu boleta? | 你的选票上还有什么？ | Co jeszcze jest na Twojej karcie?
Your alderperson, police district council and the yes-or-no questions, by address. | Tu concejal, el consejo de distrito policial y las preguntas de sí o no, por dirección. | 按地址查看市议员、警区委员会和是非题。 | Radny, rada okręgu policyjnego i pytania tak lub nie, według adresu.
See your whole ballot | Ver tu boleta completa | 查看完整选票 | Zobacz całą kartę
Chicago votes on Feb. 23. | Chicago vota el 23 de febrero. | 芝加哥将于2月23日投票。 | Chicago głosuje 23 lutego.
“Challenged” means someone has asked the elections board to take that name off. | “Impugnado” significa que alguien pidió a la junta electoral quitar ese nombre. | “受到质疑”表示有人要求选举委员会删除该姓名。 | „Zakwestionowana” znaczy, że ktoś poprosił komisję wyborczą o skreślenie tego nazwiska.
One person is running for alderperson | Una persona se postula para concejal | 1人竞选市议员 | O fotel radnego ubiega się 1 osoba
Two people are running for alderperson | Dos personas se postulan para concejal | 2人竞选市议员 | O fotel radnego ubiegają się 2 osoby
Three people are running for alderperson | Tres personas se postulan para concejal | 3人竞选市议员 | O fotel radnego ubiegają się 3 osoby
Four people are running for alderperson | Cuatro personas se postulan para concejal | 4人竞选市议员 | O fotel radnego ubiegają się 4 osoby
Five people are running for alderperson | Cinco personas se postulan para concejal | 5人竞选市议员 | O fotel radnego ubiega się 5 osób
Six people are running for alderperson | Seis personas se postulan para concejal | 6人竞选市议员 | O fotel radnego ubiega się 6 osób
One person is running for three seats. | Una persona se postula para tres puestos. | 1人竞选三个席位。 | O trzy miejsca ubiega się 1 osoba.
Two people are running for three seats. | Dos personas se postulan para tres puestos. | 2人竞选三个席位。 | O trzy miejsca ubiegają się 2 osoby.
Three people are running for three seats. | Tres personas se postulan para tres puestos. | 3人竞选三个席位。 | O trzy miejsca ubiegają się 3 osoby.
''')
R = [
 Q('Nearest early voting place, about {#} miles away:', 'Lugar de votación anticipada más cercano, a unas {1} millas:', '最近的提前投票点，约{1}英里：', 'Najbliższe miejsce wcześniejszego głosowania, około {1} mili stąd:'),
 Q('Nearest early voting place, {#} miles away:', 'Lugar de votación anticipada más cercano, a {1} millas:', '最近的提前投票点，{1}英里：', 'Najbliższe miejsce wcześniejszego głosowania, {1} mili stąd:'),
 Q('{#} people are running for alderperson', '{1} personas se postulan para concejal', '{1}人竞选市议员', 'O fotel radnego ubiega się {1} osób'),
 Q('District {#}', 'Distrito policial {1}', '第{1}警区', 'Okręg policyjny {1}'),
 Q('What the {} does', 'Qué hace: {1}', '职责：{1}', 'Co robi: {1}'),
]
