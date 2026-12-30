"""Race for mayor (/mayor/, /mayor/money/): everything but the candidates' lines, which are in x_mayor_lines.py."""
from i18n_re import P, Q, rows
T = rows('''
Race for mayor | Carrera por la alcaldía | 市长竞选 | Wybory burmistrza
› Race for mayor | › Carrera por la alcaldía | › 市长竞选 | › Wybory burmistrza
Who’s paying for the race for mayor? | ¿Quién paga la carrera por la alcaldía? | 谁在为市长竞选出钱？ | Kto płaci za wybory burmistrza?
Who’s paying for the race for mayor? · Shape Chicago | ¿Quién paga la carrera por la alcaldía? · Shape Chicago | 谁在为市长竞选出钱？ · Shape Chicago | Kto płaci za wybory burmistrza? · Shape Chicago
A ballot box between stacks of coins | Una urna entre pilas de monedas | 硬币堆之间的投票箱 | Urna wyborcza między stosami monet
Pick a question | Elige una pregunta | 选择一个问题 | Wybierz pytanie
Who raised the most? | ¿Quién recaudó más? | 谁筹得最多？ | Kto zebrał najwięcej?
Where did it come from? | ¿De dónde salió? | 钱从哪里来？ | Skąd są te pieniądze?
Who backed more than one? | ¿Quién apoyó a más de uno? | 谁支持了不止一人？ | Kto wsparł więcej niż jedną osobę?
Who deals with City Hall? | ¿Quién trata con el Ayuntamiento? | 谁与市政厅有往来？ | Kto ma sprawy z ratuszem?
This counts everything since the 2023 election for mayor, including money some of them raised for other offices. | Cuenta todo desde la elección de alcalde de 2023, incluso el dinero que algunos recaudaron para otros cargos. | 统计自2023年市长选举以来的全部款项，包括部分人为竞选其他职位筹集的钱。 | Liczymy wszystko od wyborów burmistrza w 2023 r., także pieniądze zebrane przez niektórych na inne urzędy.
Unions | Sindicatos | 工会 | Związki
Own money and loans | Dinero propio y préstamos | 自有资金和贷款 | Własne pieniądze i pożyczki
Political funds | Fondos políticos | 政治基金 | Fundusze polityczne
Select a name to see that candidate’s donors. | Toca un nombre para seguir su dinero. | 点击名字，查看其资金来源。 | Dotknij nazwiska, by prześledzić pieniądze.
Chicago votes. A runoff, if needed, is April 6. | Chicago vota. Si hace falta, la segunda vuelta es el 6 de abril. | 芝加哥投票。如需决选，日期为4月6日。 | Chicago głosuje. Ewentualna druga tura 6 kwietnia.
The new term starts. | Empieza el nuevo mandato. | 新任期开始。 | Zaczyna się nowa kadencja.
Contracts with 30 city trade unions run out. | Vencen los contratos con 30 sindicatos de oficios de la ciudad. | 市政府与30个行业工会的合同到期。 | Wygasają umowy z 30 związkami branżowymi.
So does the police contract. | También el contrato de la policía. | 警察合同也同时到期。 | Wygasa też umowa z policją.
Which candidates received it | Quién recibió su dinero | 谁收到了他们的钱 | Kto dostał ich pieniądze
The biggest givers that deal with City Hall | Los mayores donantes que tratan con el Ayuntamiento | 与市政厅有往来的最大捐款方 | Najwięksi darczyńcy, którzy mają sprawy z ratuszem
Look up anyone who gave | Busca a cualquier donante | 查找任何捐款方 | Sprawdź dowolnego darczyńcę
Everyone’s plans, record and money. | Los planes, la trayectoria y el dinero de cada uno. | 每个人的主张、履历和资金。 | Plany, dorobek i pieniądze każdej osoby.
Attorney, former housing authority chair | Abogado, expresidente de la autoridad de vivienda | 律师，前房管局董事长 | Prawnik, były szef zarządu mieszkaniowego
Medical supply company founder | Fundador de una empresa de suministros médicos | 医疗用品公司创办人 | Założyciel firmy z artykułami medycznymi
Member of Congress | Miembro del Congreso | 国会议员 | Członek Kongresu
Illinois comptroller | Contralora de Illinois | 伊利诺伊州审计长 | Kontrolerka stanu Illinois
Attorney | Abogado | 律师 | Prawnik
Cook County treasurer | Tesorera del condado de Cook | 库克县财长 | Skarbniczka hrabstwa Cook
Financial advice company founder | Fundador de una empresa de asesoría financiera | 理财咨询公司创办人 | Założyciel firmy doradztwa finansowego
Real estate developer | Desarrolladora de bienes raíces | 房地产开发商 | Deweloperka
Small business owner | Dueña de un pequeño negocio | 小企业主 | Właścicielka małej firmy
County Board of Review commissioner | Comisionado de la Junta de Revisión del condado | 县复审委员会委员 | Komisarz County Board of Review
All the candidates are invited to | Todos los candidatos están invitados al | 所有候选人均受邀参加 | Wszyscy kandydaci są zaproszeni na
WTTW’s forum | foro de WTTW | WTTW 论坛 | debatę WTTW
, 8 p.m. on Channel 11. | , a las 8 p. m. en el Canal 11. | ，晚上8点，11频道。 | , godz. 20, kanał 11.
Election day. | Día de las elecciones. | 选举日。 | Dzień wyborów.
How to register and vote | Cómo registrarse y votar | 如何登记和投票 | Jak się zarejestrować i głosować
, and what else is on the ballot. | , y qué más hay en la boleta. | ，以及选票上的其他内容。 | , i co jeszcze jest na karcie.
Methodology and sources | Cómo lo hicimos | 我们怎么做的 | Jak to zrobiliśmy
Campaign money comes from reports filed with the state, sorted by type of giver by the Institute for the Public Good. It starts the day after the 2023 election for mayor, so it includes money raised for other offices. Unions, businesses and political groups are named as they were reported. People aren’t, and neither are law firms or businesses that carry a person’s full name. Loans may be from the candidate, family or others. We leave out interest and refunds, so our totals run up to 6% below Illinois Sunshine’s. | El dinero de campaña sale de los informes presentados al estado, clasificados por tipo de donante por el Institute for the Public Good. Empieza el día después de la elección de alcalde de 2023, así que incluye dinero para otros cargos. Nombramos a sindicatos, empresas y grupos políticos tal como se reportaron. No nombramos a personas, ni a bufetes o negocios con el nombre completo de una persona. Los préstamos pueden ser del candidato, su familia u otros. Dejamos fuera intereses y reembolsos, por eso nuestros totales quedan hasta un 6 % por debajo de los de Illinois Sunshine. | 竞选资金来自提交州政府的报告，由 Institute for the Public Good 按捐款类型分类。统计从2023年市长选举次日开始，因此包括为其他职位筹集的钱。工会、企业和政治团体按申报名称列出；个人不列名，律师事务所和带有个人全名的企业也不列名。贷款可能来自候选人、家人或他人。我们不计利息和退款，因此总额比 Illinois Sunshine 最多低6%。 | Dane pochodzą ze sprawozdań składanych stanowi, pogrupowanych według rodzaju darczyńcy przez Institute for the Public Good. Zaczynają się dzień po wyborach burmistrza w 2023 r., więc obejmują też pieniądze na inne urzędy. Związki, firmy i grupy polityczne podajemy z nazwy, jak w sprawozdaniach. Osób nie wymieniamy, podobnie kancelarii i firm z pełnym imieniem i nazwiskiem. Pożyczki mogą pochodzić od kandydata, rodziny lub innych. Pomijamy odsetki i zwroty, dlatego nasze sumy są do 6% niższe niż w Illinois Sunshine.
’s is higher because we count both of his committees. | ~ tiene un total mayor porque contamos sus dos comités. | 的总额更高，因为我们计入了他的两个委员会。 | ~ ma wyższą sumę, bo liczymy oba jego komitety.
“Deals with City Hall” means one of three things: a labor contract covering | “Trata con el Ayuntamiento” significa una de tres cosas: un contrato laboral que cubre a | “与市政厅有往来”指三种情况之一：劳动合同覆盖 | „Ma sprawy z ratuszem” oznacza jedno z trzech: umowę zbiorową obejmującą
city workers | trabajadores de la ciudad | 市政员工 | pracowników miasta
, at least $20,000 | , al menos $20,000 | ；自2023年4月以来凭市政府合同至少获 | , co najmniej 20 000 dol.
paid | pagados | 付2万美元 | wypłacone
under a city contract since April 2023, or a | por un contrato con la ciudad desde abril de 2023, o un | ；或自2023年以来有 | w ramach umowy z miastem od kwietnia 2023 r. albo
registered lobbyist | cabildero registrado | 登记游说者 | zarejestrowanego lobbystę
since 2023. We matched names by hand. Law firms the city has paid are left out, because a settlement goes to the client’s lawyer first. Projects are often filed under a company made for that one building, so some ties won’t show. | desde 2023. Comparamos los nombres a mano. Dejamos fuera a los bufetes que cobraron de la ciudad, porque un acuerdo judicial pasa primero por el abogado del cliente. Los proyectos suelen presentarse con una empresa creada para ese edificio, así que algunos vínculos no se ven. | 。名称由人工比对。收到市政府付款的律师事务所不计，因为和解金会先付给客户的律师。项目常以专为该楼设立的公司申报，因此有些关系看不出来。 | od 2023 r. Nazwy dopasowaliśmy ręcznie. Pomijamy kancelarie opłacone przez miasto, bo ugody trafiają najpierw do prawnika klienta. Projekty często zgłasza spółka założona dla jednego budynku, więc część powiązań się nie pokaże.
“Groups” are the unions, companies, trade groups and political funds named in the reports. Money | Los “grupos” son los sindicatos, empresas, asociaciones y fondos políticos nombrados en los informes. El dinero que | “团体”指报告中列名的工会、公司、行业协会和政治基金。 | „Grupy” to związki, firmy, organizacje branżowe i fundusze polityczne wymienione w sprawozdaniach. Pieniądze, które
moved over from his fund for Congress is counted under political funds. | pasó desde su fondo para el Congreso se cuenta como fondos políticos. | 从其国会竞选基金转入的钱计入政治基金。 | przeniósł ze swojego funduszu na wybory do Kongresu, liczymy jako fundusze polityczne.
People are in ballot order, except in the money charts, where the largest amount comes first. The names come from the | Las personas van en el orden de la boleta, salvo en los gráficos de dinero, donde va primero la cantidad mayor. Los nombres vienen de la | 除资金图表按金额由高到低排列外，人名按选票顺序排列。名单来自 | Osoby są w kolejności z karty do głosowania, poza wykresami pieniędzy, gdzie najwyższa kwota jest pierwsza. Nazwiska pochodzą z
Board of Elections’ list of Dec. 22 | lista de la Junta Electoral del 22 de diciembre | 选举委员会12月22日的名单 | listy komisji wyborczej z 22 grudnia
. Challenges could still take names off. | . Las impugnaciones aún podrían quitar nombres. | 。仍可能有人因资格异议被除名。 | . Sprzeciwy mogą jeszcze usunąć nazwiska.
We don’t endorse or score anyone, and no campaign has paid for or reviewed this page. | No respaldamos ni calificamos a nadie, y ninguna campaña pagó ni revisó esta página. | 我们不支持任何人，也不打分；没有任何竞选团队为本页付费或审阅。 | Nikogo nie popieramy ani nie oceniamy; żaden sztab nie zapłacił za tę stronę ani jej nie sprawdzał.
Joe Holberg’s answer on the employer tax comes from | La respuesta de Joe Holberg sobre el impuesto a empleadores viene de | Joe Holberg 对雇主税的回答来自 | Odpowiedź Joego Holberga o podatku od pracodawców pochodzi z
a candidate guide | una guía de candidatos | 一份候选人指南 | przewodnika po kandydatach
that quotes The Real Deal. We couldn’t open the original. | que cita a The Real Deal. No pudimos abrir el original. | ，其中引用了 The Real Deal。我们未能打开原文。 | cytującego The Real Deal. Nie udało nam się otworzyć oryginału.
To report an error or omission, email | ¿Algo está mal o falta? Escribe a | 有错误或遗漏？请写信至 | Coś jest nie tak albo czegoś brakuje? Napisz na
with a link. | con un enlace. | ，并附上链接。 | i dołącz link.
They have a labor contract with the city, get paid by it or have hired lobbyists to work on it. A gift doesn’t prove a favor. | Tienen un contrato laboral con la ciudad, cobran de ella o han contratado cabilderos. Una donación no prueba un favor. | 他们与市政府有劳动合同、从市政府收款，或雇过游说者。捐款并不证明有利益交换。 | Mają umowę zbiorową z miastem, dostają od niego pieniądze lub wynajęli lobbystów. Wpłata nie dowodzi przysługi.
We found nothing from groups that deal with City Hall. | No encontramos nada de grupos que traten con el Ayuntamiento. | 未发现来自与市政厅有往来的团体的捐款。 | Nie znaleźliśmy wpłat od grup mających sprawy z ratuszem.
Plans, record and money | Planes, trayectoria y dinero | 主张、履历和资金 | Plany, dorobek i pieniądze
All 14 candidates | Los 14 candidatos | 全部14位候选人 | Wszystkich 14 kandydatów
Plans | Planes | 主张 | Plany
Money | Dinero | 资金 | Pieniądze
What changed | Qué cambió | 有何变化 | Co się zmieniło
We didn’t find a campaign site. | No encontramos un sitio de campaña. | 未找到竞选网站。 | Nie znaleźliśmy strony kampanii.
Campaign site | Sitio de campaña | 竞选网站 | Strona kampanii
Other candidates | Otros candidatos | 其他候选人 | Inni kandydaci
We found nothing on | No encontramos nada sobre | 以下议题未找到内容： | Nic nie znaleźliśmy na tematy:
taxes | impuestos | 税收 | podatki
pensions | pensiones | 养老金 | emerytury
housing | vivienda | 住房 | mieszkania
police | policía | 警务 | policja
mental health | salud mental | 心理健康 | zdrowie psychiczne
the CTA | la CTA | CTA | CTA
schools | escuelas | 学校 | szkoły
jobs | empleos | 就业 | praca
immigration | inmigración | 移民 | imigracja
water and air | agua y aire | 水与空气 | woda i powietrze
Mental health | Salud mental | 心理健康 | Zdrowie psychiczne
CTA | CTA | CTA | CTA
Schools | Escuelas | 学校 | Szkoły
Immigration | Inmigración | 移民 | Imigracja
Water and air | Agua y aire | 水与空气 | Woda i powietrze
Gifts of $150 or less | Donaciones de $150 o menos | 150美元及以下的捐款 | Wpłaty do 150 dol.
Bigger gifts from people | Donaciones mayores de personas | 个人较大额捐款 | Większe wpłaty od osób
Businesses and their groups | Empresas y sus asociaciones | 企业及其协会 | Firmy i ich organizacje
Own money, family and loans | Dinero propio, familia y préstamos | 自有资金、家人和贷款 | Własne pieniądze, rodzina i pożyczki
Politicians, parties and other funds | Políticos, partidos y otros fondos | 政界人士、政党和其他基金 | Politycy, partie i inne fundusze
Campaigns report these as one sum, with no names. | Las campañas los reportan como una sola suma, sin nombres. | 竞选团队按总额申报，不列姓名。 | Sztaby podają je jedną sumą, bez nazwisk.
Everyone else | Todos los demás | 其他所有人 | Wszyscy pozostali
Small givers | Donantes pequeños | 小额捐款方 | Drobni darczyńcy
Named after a person or family | Con nombre de una persona o familia | 以个人或家族命名 | Z nazwiskiem osoby lub rodziny
His own fund for Congress | Su propio fondo para el Congreso | 他自己的国会竞选基金 | Jego własny fundusz na Kongres
The candidate or their family | El candidato o su familia | 候选人或家人 | Kandydat lub rodzina
Loans from other people | Préstamos de otras personas | 他人贷款 | Pożyczki od innych osób
Loans from a business | Préstamos de una empresa | 企业贷款 | Pożyczki od firmy
Loan from | Préstamo de | 贷款方： | Pożyczka od
Other work | Otros trabajos | 其他职业 | Inna praca
Didn’t say | No lo dijo | 未说明 | Nie podano
Business owners and executives | Dueños y directivos de empresas | 企业主和高管 | Właściciele i szefowie firm
Not working or in school | No trabaja o estudia | 不工作或在读 | Nie pracuje lub się uczy
Self-employed | Trabajo por cuenta propia | 自雇 | Samozatrudnieni
Retired | Jubilados | 退休 | Emeryci
Construction and contractors | Construcción y contratistas | 建筑与承包 | Budownictwo i wykonawcy
Consulting, lobbying and professional services | Consultoría, cabildeo y servicios profesionales | 咨询、游说和专业服务 | Doradztwo, lobbing i usługi profesjonalne
Education | Educación | 教育 | Edukacja
Finance, insurance and investment | Finanzas, seguros e inversión | 金融、保险和投资 | Finanse, ubezpieczenia i inwestycje
Government and public sector | Gobierno y sector público | 政府和公共部门 | Administracja i sektor publiczny
Healthcare and pharma | Salud y farmacéuticas | 医疗和制药 | Ochrona zdrowia i farmacja
Hospitality, restaurants and food | Hotelería, restaurantes y alimentos | 酒店、餐饮和食品 | Hotele, restauracje i żywność
Legal work | Trabajo legal | 法律 | Praca prawnicza
Manufacturing and industrial | Manufactura e industria | 制造和工业 | Produkcja i przemysł
Nonprofit, religious and civic | Organizaciones sin fines de lucro, religiosas y cívicas | 非营利、宗教和公益 | Organizacje non profit, religijne i obywatelskie
Philanthropy, family offices and trusts | Filantropía, oficinas familiares y fideicomisos | 慈善、家族办公室和信托 | Filantropia, biura rodzinne i fundusze powiernicze
Real estate and development | Bienes raíces y desarrollo | 房地产和开发 | Nieruchomości i deweloperzy
Retail and auto dealers | Comercio y concesionarios de autos | 零售和汽车经销 | Handel i dealerzy samochodów
Tech, media and communications | Tecnología, medios y comunicaciones | 科技、媒体和通讯 | Technologia, media i komunikacja
Transportation and logistics | Transporte y logística | 运输和物流 | Transport i logistyka
Weapons | Armas | 武器 | Broń
› Who gave | › Quién dio | › 谁捐了款 | › Kto wpłacił
Search donors | Busca quién dio | 查找捐款方 | Sprawdź, kto wpłacił
Search donors · Shape Chicago | Busca quién dio · Shape Chicago | 查找捐款方 · Shape Chicago | Sprawdź, kto wpłacił · Shape Chicago
Unions, businesses and groups by name. | Sindicatos, empresas y grupos por nombre. | 按名称列出工会、企业和团体。 | Związki, firmy i grupy z nazwy.
Kind of money | Tipo de dinero | 资金类型 | Rodzaj pieniędzy
All money | Todo el dinero | 全部资金 | Wszystkie pieniądze
$150 or less | $150 o menos | 150美元及以下 | Do 150 dol.
Bigger gifts | Donaciones mayores | 较大额捐款 | Większe wpłaty
Own money | Dinero propio | 自有资金 | Własne pieniądze
Show as | Mostrar como | 显示方式 | Pokaż jako
Who gave | Quién dio | 谁捐了款 | Kto wpłacił
By candidate | Por candidato | 按候选人 | Według kandydata
Their share | Su proporción | 占其比例 | Udział
Which givers | Qué donantes | 哪些捐款方 | Którzy darczyńcy
Everyone | Todos | 全部 | Wszyscy
Gave to two or more | Dieron a dos o más | 捐给两人以上 | Wpłacili dwóm lub więcej
Deals with City Hall | Trata con el Ayuntamiento | 与市政厅有往来 | Ma sprawy z ratuszem
To | A | 捐给 | Dla
None reported: | Sin reportes: | 未申报： | Brak zgłoszeń:
, the largest share. | , la mayor proporción. | ，占比最高。 | , największy udział.
the largest share. | la mayor proporción. | 占比最高。 | największy udział.
more than the other 13 combined. | más que los otros 13 juntos. | 超过其余13人之和。 | więcej niż pozostałych 13 razem.
We don’t name private people. | No nombramos a particulares. | 我们不列出个人姓名。 | Nie wymieniamy osób prywatnych.
Gifts since Oct. 1 aren’t reported yet. | Las donaciones desde el 1 de octubre aún no se han reportado. | 10月1日以后的捐款尚未申报。 | Wpłaty od 1 października nie są jeszcze zgłoszone.
A gift next to a contract doesn’t show that one led to the other. | Que haya una donación y un contrato no muestra que uno llevara al otro. | 同时有捐款和合同，并不说明两者有因果关系。 | Wpłata obok umowy nie znaczy, że jedno wynikło z drugiego.
Most of their contracts run out on June 30, 2027, weeks after the next mayor takes office. | La mayoría de sus contratos vence el 30 de junio de 2027, semanas después de que asuma el próximo alcalde. | 其合同大多于2027年6月30日到期，即下任市长就职几周后。 | Większość ich umów wygasa 30 czerwca 2027 r., kilka tygodni po objęciu urzędu przez nowego burmistrza.
Represents firefighters and paramedics. | Representa a bomberos y paramédicos. | 代表消防员和急救人员。 | Reprezentuje strażaków i ratowników medycznych.
Represents bridge and heavy equipment operators. | Representa a operadores de puentes y maquinaria pesada. | 代表桥梁和重型设备操作员。 | Reprezentuje operatorów mostów i ciężkiego sprzętu.
people. | personas. | 个人。 | osób.
''')
JOBS = dict(l.split(' | ', 1) for l in '''laborers | obreros | 工人 | robotników
electricians | electricistas | 电工 | elektryków
pipefitters | instaladores de tuberías | 管道工 | monterów rurociągów
carpenters | carpinteros | 木工 | stolarzy
building engineers | ingenieros de edificios | 楼宇工程师 | inżynierów budynków
custodians and other staff | conserjes y otro personal | 清洁工和其他员工 | sprzątających i innych pracowników
elevator mechanics | mecánicos de ascensores | 电梯技工 | mechaników wind
ironworkers | trabajadores del hierro | 钢铁工 | zbrojarzy
nurses | enfermeras | 护士 | pielęgniarki
ornamental ironworkers | herreros ornamentales | 装饰铁工 | kowali artystycznych
painters | pintores | 油漆工 | malarzy
roofers | techadores | 屋顶工 | dekarzy
sheet metal workers | trabajadores de lámina metálica | 钣金工 | blacharzy
sprinkler fitters | instaladores de rociadores | 消防喷淋安装工 | instalatorów tryskaczy
truck drivers | choferes de camión | 卡车司机 | kierowców ciężarówek
plumbers | plomeros | 水管工 | hydraulików
boiler and maintenance workers | trabajadores de calderas y mantenimiento | 锅炉和维修工 | pracowników kotłowni i konserwacji'''.split('\n'))
for k, v in JOBS.items():
    s, z, p = v.split(' | '); T[f'Represents city {k}.'] = (f'Representa a {s} de la ciudad.', f'代表市政府{z}。', f'Reprezentuje miejskich {p}.' if k != 'nurses' else 'Reprezentuje miejskie pielęgniarki.')
LOB = '''TIF money | dinero de TIF | TIF 资金 | pieniędzy z TIF
TIF money for The 78 | dinero de TIF para The 78 | The 78 的 TIF 资金 | pieniędzy z TIF dla The 78
a child care ballot question | una pregunta en la boleta sobre cuidado infantil | 托儿公投问题 | pytania wyborczego o opiece nad dziećmi
a development agreement | un acuerdo de desarrollo | 开发协议 | umowy deweloperskiej
alcohol taxes | impuestos al alcohol | 酒税 | podatków od alkoholu
housing costs and the real estate transfer tax | costos de vivienda e impuesto a la transferencia de inmuebles | 住房成本和房产交易税 | kosztów mieszkań i podatku od obrotu nieruchomościami
landmarks and a property tax break on LaSalle Street | edificios históricos y una rebaja del impuesto predial en LaSalle Street | 地标建筑和 LaSalle Street 房产税减免 | zabytków i ulgi w podatku od nieruchomości na LaSalle Street
moving parking meters | reubicar parquímetros | 停车咪表搬迁 | przenoszenia parkometrów
office buildings | edificios de oficinas | 办公楼 | biurowców
permits for a boat launch | permisos para un embarcadero | 船只下水点许可 | pozwoleń na slip dla łodzi
planning approvals | aprobaciones de planificación | 规划审批 | zgód planistycznych
plumbing rules | reglas de plomería | 管道规定 | przepisów hydraulicznych
street repairs and its special tax district | reparación de calles y su distrito fiscal especial | 街道维修及其特别税收区 | napraw ulic i jej specjalnego obszaru podatkowego
the city budget and labor rules | el presupuesto de la ciudad y reglas laborales | 市预算和劳工规定 | budżetu miasta i przepisów pracy
the city budget | el presupuesto de la ciudad | 市预算 | budżetu miasta
the employer tax and where the city banks | el impuesto a empleadores y los bancos de la ciudad | 雇主税和市政府开户银行 | podatku od pracodawców i wyboru banków miasta
the parking tax | el impuesto al estacionamiento | 停车税 | podatku parkingowego
the school budget | el presupuesto escolar | 学校预算 | budżetu szkół
zoning and Foundry Park | zonificación y Foundry Park | 分区和 Foundry Park | przeznaczenia działek i Foundry Park
zoning and TIF money | zonificación y dinero de TIF | 分区和 TIF 资金 | przeznaczenia działek i pieniędzy z TIF
zoning | zonificación | 分区 | przeznaczenia działek
nurse staffing | dotación de enfermeras | 护士配备 | obsady pielęgniarek
airport and rideshare rules | reglas del aeropuerto y de viajes compartidos | 机场和网约车规定 | przepisów lotniskowych i przewozowych
hospital funding | fondos para hospitales | 医院经费 | finansowania szpitali'''
R = []
for l in sorted(LOB.split('\n'), key=len, reverse=True):
    e, s, z, p = l.split(' | '); R.append([r'^Lobbied on ' + e.replace('.', r'\.') + r', ([\d–]+)\.$', f'Hizo cabildeo sobre {s}, $1.', f'就{z}进行游说，$1。', f'Lobbing w sprawie {p}, $1.'])
R += [
  [r'^(Represents city [^.]+\.) (Lobbied on [^.]+\.)$', '[[$1]] [[$2]]', '[[$1]][[$2]]', '[[$1]] [[$2]]'],
  [r'^Represents library, health and office workers\. (Lobbied on [^.]+\.)$', 'Representa a trabajadores de bibliotecas, salud y oficinas. [[$1]]', '代表图书馆、卫生和文职员工。[[$1]]', 'Reprezentuje pracowników bibliotek, zdrowia i biur. [[$1]]'],
  [r'^Had a registered city lobbyist, ([\d–]+)\.$', 'Tuvo un cabildero registrado ante la ciudad, $1.', '曾有在市政府登记的游说者，$1。', 'Miał zarejestrowanego lobbystę w mieście, $1.'],
  [r'^(\$[\d.,]+(?: million)?) from the city since 2023 for ([^.]+)\.(?: (Lobbied on [^.]+\.))?$', '[[$1]] de la ciudad desde 2023 por [[$2]]. [[$3]]', '2023年以来从市政府获[[$1]]，用于[[$2]]。[[$3]]', '[[$1]] od miasta od 2023 r. za [[$2]]. [[$3]]'],
  Q('Fourteen people have raised {}. We sorted it by who gave, then checked who also deals with City Hall.', 'Catorce personas han recaudado {1}. Lo ordenamos por quién dio y luego revisamos quién trata también con el Ayuntamiento.', '14人共筹集{1}。我们按捐款方分类，再核查谁同时与市政厅有往来。', 'Czternaście osób zebrało {1}. Podzieliliśmy to według darczyńców, a potem sprawdziliśmy, kto ma też sprawy z ratuszem.'),
  [r'^A Shape Chicago analysis · state reports through (.+)$', 'Un análisis de Shape Chicago · informes estatales hasta el [[$1]]', 'Shape Chicago 分析 · 州报告截至[[$1]]', 'Analiza Shape Chicago · sprawozdania stanowe do [[$1]]'],
  Q('has raised {}, more than the other 13 combined.', ' ha recaudado {1}, más que los otros 13 juntos.', '筹得{1}，超过其余13人之和。', ' – zebrane {1}, więcej niż pozostałych 13 razem.'),
  Q('has raised {}, the most of the 14.', ' ha recaudado {1}, más que nadie.', '筹得{1}，14人中最多。', ' – zebrane {1}, najwięcej z 14 osób.'),
  Q('has raised {},', ' ha recaudado {1},', '筹得{1}，', ' – zebrane {1},'), Q('has raised the most, {}.', ' ha recaudado más que nadie, {1}.', '筹得最多：{1}。', ' – najwięcej, {1}.'), Q('has raised {}.', ' ha recaudado {1}.', '筹得{1}。', ' – zebrane {1}.'),
  Q('{}, {}. Show where it came from', '{1}, {2}. Mostrar de dónde salió', '{1}，{2}。显示来源', '{1}, {2}. Pokaż, skąd są te pieniądze'),
  Q('The next mayor will bargain with {#} of the givers', 'El próximo alcalde negociará con {1} de los donantes', '下任市长将与其中{1}个捐款方谈判', 'Nowy burmistrz będzie negocjować z {1} darczyńcami'),
  Q('They’re unions with city workers, and they’ve given {} so far.', 'Son sindicatos con trabajadores de la ciudad y hasta ahora han dado {1}.', '他们是代表市政员工的工会，迄今已捐{1}。', 'To związki pracowników miasta; dotąd wpłaciły {1}.'),
  Q('We found nothing from them to the other {}.', 'No encontramos nada de ellos para los otros {1}.', '未发现他们捐给其余{1}人。', 'Nie znaleźliśmy ich wpłat dla pozostałych ({1}).'),
  Q('See all {#}', 'Ver los {1}', '查看全部{1}个', 'Zobacz wszystkie ({1})'), Q('Meet the {#}', 'Conoce a los {1}', '认识这{1}位', 'Poznaj tych {1}'),
  [r'^On each person’s page, a line is our short version of something they said or did, with a link to the original\. There are at most three an issue\. “Nothing found” doesn’t mean they have no opinion\. Last read (.+)\.$', 'En la página de cada persona, cada línea es nuestra versión corta de algo que dijo o hizo, con enlace al original; la traducción es nuestra. Hay como máximo tres por tema. “No encontramos nada” no significa que no tenga opinión. Última lectura: [[$1]].', '每个人的页面上，每行都是我们对其言行的简短概括，并附原文链接；译文由我们提供。每个议题最多三行。“未找到”不代表没有立场。最后查阅：[[$1]]。', 'Na stronie każdej osoby wiersz to nasz krótki zapis jej słów lub działań z linkiem do oryginału; tłumaczenie jest nasze. Najwyżej trzy na temat. „Nic nie znaleźliśmy” nie znaczy, że nie ma zdania. Ostatnio czytane: [[$1]].'],
  Q('Of every $100, people gave {#}, unions {#} and businesses {#}.', 'De cada $100, las personas dieron {1}, los sindicatos {2} y las empresas {3}.', '每100美元中，个人捐{1}，工会{2}，企业{3}。', 'Z każdych 100 dol. osoby dały {1}, związki {2}, a firmy {3}.'),
  Q('About {#} cents of it came in gifts of $150 or less.', 'Unos {1} centavos vinieron de donaciones de $150 o menos.', '其中约{1}美分来自150美元及以下的捐款。', 'Około {1} centów pochodziło z wpłat do 150 dol.'),
  Q('{#} unions, companies and groups gave to two or more people.', '{1} sindicatos, empresas y grupos dieron a dos o más personas.', '{1}个工会、公司和团体捐给了两人或以上。', '{1} związków, firm i grup wpłaciło dwóm lub więcej osobom.'),
  Q('That’s {}, more than half of what groups gave. The', 'Son {1}, más de la mitad de lo que dieron los grupos. El', '共{1}，占团体捐款的一半以上。', 'To {1}, ponad połowa wpłat grup.'),
  Q('That’s {}, {#} of what groups gave. The', 'Son {1}, el {2} de lo que dieron los grupos. El', '共{1}，占团体捐款的{2}。', 'To {1}, {2} wpłat grup.'),
  Q('About {#} of it came in gifts of $150 or less.', 'Cerca de {1} vinieron de donaciones de $150 o menos.', '其中约{1}来自150美元及以下的捐款。', 'Około {1} pochodziło z wpłat do 150 dol.'),
  Q('split {} between three.', 'repartió {1} entre tres.', '把{1}分给了三人。', 'podzielił {1} między trzy osoby.'),
  Q('{#} of the givers also deal with City Hall. They gave at least {}.', '{1} de los donantes también tratan con el Ayuntamiento. Dieron al menos {2}.', '{1}个捐款方也与市政厅有往来，共捐至少{2}。', '{1} darczyńców ma też sprawy z ratuszem. Wpłacili co najmniej {2}.'),
  [r'^All of it is their own money or loans\. (.+)$', 'Todo es dinero propio o préstamos. [[$1]]', '全部是自有资金或贷款。[[$1]]', 'Całość to własne pieniądze lub pożyczki. [[$1]]'],
  [r'^All of it came from (.+?)\. (.+)$', 'Todo vino de [[$1]]. [[$2]]', '全部来自[[$1]]。[[$2]]', 'Całość pochodzi od: [[$1]]. [[$2]]'],
  [r'^(Nearly all of it|Most of it|The largest part), (under 1%|\d+%), is their own money or loans\. (.+)$', '[[$1]], el $2, es dinero propio o préstamos. [[$3]]', '[[$1]]（$2）是自有资金或贷款。[[$3]]', '[[$1]], $2, to własne pieniądze lub pożyczki. [[$3]]'],
  [r'^(Nearly all of it|Most of it|The largest part), (under 1%|\d+%), came from (.+?)\. (.+)$', '[[$1]], el $2, vino de [[$3]]. [[$4]]', '[[$1]]（$2）来自[[$3]]。[[$4]]', '[[$1]], $2, pochodzi od: [[$3]]. [[$4]]'],
  [r'^At least (.+?), (under 1%|\d+%), came from groups that deal with City Hall\.$', 'Al menos [[$1]], el [[$2]], vino de grupos que tratan con el Ayuntamiento.', '至少[[$1]]（[[$2]]）来自与市政厅有往来的团体。', 'Co najmniej [[$1]], [[$2]], pochodzi od grup mających sprawy z ratuszem.'],
  Q('{} raised since April 2023.', '{1} recaudados desde abril de 2023.', '自2023年4月以来筹得{1}。', 'Od kwietnia 2023 r. zebrano {1}.'),
  [r'^([\d,]+) (?:people|person), (under 1%|\d+%) of it from Chicago\. By line of work:$', '$1 personas; el [[$2]] del dinero es de Chicago. Por tipo de trabajo:', '$1人，其中[[$2]]来自芝加哥。按职业：', 'Osoby: $1; [[$2]] pieniędzy z Chicago. Według pracy:'],
  Q('State reports from April 2023 to {}.', 'Informes estatales de abril de 2023 al {1}.', '州报告，2023年4月至{1}。', 'Sprawozdania stanowe od kwietnia 2023 r. do {1}.'),
  Q('gave the most, {}.', ' fue quien más dio, {1}.', '捐得最多：{1}。', ' – najwięcej, {1}.'),
  Q('{} gave the most of any line of work, {}.', '{1} es el tipo de trabajo que más dio, {2}.', '按职业，{1}捐得最多：{2}。', 'Najwięcej według pracy: {1}, {2}.'),
  [r'^(\d+) of the (\d+) named (givers|unions|businesses|groups) gave to two or more people\.$', '$1 de los $2 [[$3]] nombrados dieron a dos o más personas.', '$2个列名[[$3]]中有$1个捐给两人或以上。', '$1 z $2 ([[$3]]) wpłaciło dwóm lub więcej osobom.'],
  [r'^They gave (under 1%|\d+%) of the money from named (givers|unions|businesses|groups)\.$', 'Dieron el [[$1]] del dinero de los [[$2]] nombrados.', '占列名[[$2]]捐款的[[$1]]。', 'To [[$1]] pieniędzy od wymienionych z nazwy ([[$2]]).'],
  [r'^(\d+) of the (\d+) named (givers|unions|businesses|groups) also deals? with City Hall\.$', '$1 de los $2 [[$3]] nombrados también tratan con el Ayuntamiento.', '$2个列名[[$3]]中有$1个也与市政厅有往来。', '$1 z $2 ([[$3]]) ma też sprawy z ratuszem.'],
  [r'^(\d+) are unions with city workers\. (Most of their contracts .+)$', '$1 son sindicatos con trabajadores de la ciudad. [[$2]]', '其中$1个是代表市政员工的工会。[[$2]]', '$1 to związki pracowników miasta. [[$2]]'],
  [r'^(Gifts of \$150 or less|Bigger gifts from people|Unions|Businesses and their groups|Own money, family and loans|Politicians, parties and other funds): (.+?), (under 1%|\d+%) of all the money\.$', '[[$1]]: [[$2]], el [[$3]] de todo el dinero.', '[[$1]]：[[$2]]，占全部资金的[[$3]]。', '[[$1]]: [[$2]], [[$3]] wszystkich pieniędzy.'],
  [r'^(Gifts of \$150 or less|Bigger gifts from people|Unions|Businesses and their groups|Own money, family and loans|Politicians, parties and other funds): (under 1%|\d+%) of$', '[[$1]]: el [[$2]] de lo de', '[[$1]]：占以下候选人资金的[[$2]]：', '[[$1]]: [[$2]] pieniędzy:'],
  [r'^’s (\$.+?),$', ' ([[$1]]),', '（[[$1]]），', ' ([[$1]]),'], [r'^’s money,$', ',', '，', ','], [r'^’s,$', ',', '，', ','], [r'^’s, and$', ' y', '和', ' i'], [r'^’s and$', ' y', '和', ' i'],
  [r'^(\$[\d.,]+(?: million)?),$', ' [[$1]],', '[[$1]]，', ' [[$1]],'], [r'^(\$[\d.,]+(?: million)?),? and$', ' [[$1]] y', '[[$1]]和', ' [[$1]] i'], [r'^(\$[\d.,]+(?: million)?) and (\d+) more$', ' [[$1]] y $2 más', '[[$1]]，另有$2人', ' [[$1]] i jeszcze $2'],
  [r'^Source: (.+)$', 'Fuente: $1', '来源：$1', 'Źródło: $1'],
  Q('Show all {#}', 'Mostrar los {1}', '显示全部{1}个', 'Pokaż wszystkie ({1})'), Q('Show {#} more', 'Mostrar {1} más', '再显示{1}个', 'Pokaż jeszcze {1}'),
  [r'^Added about (\d+) words to the campaign site, mostly on (.+)\.$', 'Agregó unas $1 palabras a su sitio de campaña, sobre todo de [[$2]].', '竞选网站新增约$1个词，主要关于[[$2]]。', 'Na stronie kampanii przybyło około $1 słów, głównie: [[$2]].'], [r'^Added about (\d+) words to the campaign site\.$', 'Agregó unas $1 palabras a su sitio de campaña.', '竞选网站新增约$1个词。', 'Na stronie kampanii przybyło około $1 słów.'],
  [r'^([A-Z][\w’-]+ [\w’ -]+) · (Who’s paying for the race for mayor\? · Shape Chicago)$', '$1 · [[$2]]', '$1 · [[$2]]', '$1 · [[$2]]'],
]
T.update({'$1 million': ('$1 millón', '100万美元', '$1 mln'), 'Givers: People': ('Personas', '个人', 'Osoby'), 'Givers: Businesses': ('Empresas', '企业', 'Firmy'), 'Their record': ('Trayectoria', '履历', 'Dorobek'), ', and': (' y', '和', ' i'), 'under 1%': ('menos del 1 %', '不到1%', 'poniżej 1%'), '<1%': ('<1 %', '<1%', '<1%'), 'people': ('personas', '个人', 'osoby'), 'unions': ('sindicatos', '工会', 'związki'), 'businesses': ('empresas', '企业', 'firmy'), 'political funds': ('fondos políticos', '政治基金', 'fundusze polityczne'), 'givers': ('donantes', '捐款方', 'darczyńcy'), 'groups': ('grupos', '团体', 'grupy'), 'ten': ('diez', '十', '10'), 'nine': ('nueve', '九', '9'), 'eleven': ('once', '十一', '11'), 'eight': ('ocho', '八', '8'),
  'Nearly all of it': ('Casi todo', '几乎全部', 'Prawie całość'), 'Most of it': ('La mayor parte', '大部分', 'Większość'), 'The largest part': ('La parte más grande', '最大一部分', 'Największa część'), 'water department supplies': ('suministros del departamento de agua', '供水部门物资', 'materiały dla wydziału wodociągów'), 'water mains and street work': ('tuberías de agua y obras viales', '供水管道和道路工程', 'wodociągi i prace drogowe'), 'street and sewer engineering': ('ingeniería vial y de alcantarillado', '道路和下水道工程设计', 'projekty ulic i kanalizacji'), 'health department programs': ('programas del departamento de salud', '卫生局项目', 'programy wydziału zdrowia'), 'design and construction management': ('diseño y gestión de obras', '设计和施工管理', 'projektowanie i nadzór budowlany'), 'a school health program': ('un programa de salud escolar', '学校健康项目', 'program zdrowia w szkołach')})
