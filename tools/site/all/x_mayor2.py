"""Race for mayor as a guide (Dec. 26, 2026): the race in brief, who's running, compare, endorsements, where to vote, and each person's background and record."""
from i18n_re import Q, rows
T = rows('''
Who’s running for mayor of Chicago? | ¿Quién se postula para la alcaldía de Chicago? | 谁在竞选芝加哥市长？ | Kto kandyduje na burmistrza Chicago?
Fourteen people want the job. Here’s who they are, what they’d do and who’s behind them. | Catorce personas quieren el puesto. Aquí verás quiénes son, qué harían y quién las apoya. | 十四人竞逐这一职位。看看他们是谁、想做什么、谁在支持他们。 | O ten urząd ubiega się czternaście osób. Zobacz, kim są, co chcą zrobić i kto je popiera.
A ballot box | Una urna | 投票箱 | Urna wyborcza
Who’s running | Quiénes se postulan | 候选人 | Kto kandyduje
Who’s backing them | Quién los apoya | 谁支持他们 | Kto ich popiera
Where to vote | Dónde votar | 去哪里投票 | Gdzie głosować
What’s waiting for the next mayor | Lo que le espera al próximo alcalde | 下任市长面临什么 | Co czeka nowego burmistrza
gap forecast in the 2028 budget | faltante previsto en el presupuesto de 2028 | 2028年预算的预计缺口 | prognozowana luka w budżecie na 2028 r.
27 cents | 27 centavos | 27美分 | 27 centów
saved for every $1 owed in city pensions | ahorrados por cada $1 que se debe en pensiones de la ciudad | 市政府每欠1美元养老金所存的钱 | odłożone na każdego dolara należnych emerytur miejskich
54,000 homes | 54,000 viviendas | 5.4万套住房 | 54 000 mieszkań
the city is short, by one estimate | le faltan a la ciudad, según un cálculo | 据一项估算，全市的住房缺口 | tylu brakuje w mieście według jednego z szacunków
when the police contract and 30 other union contracts run out | cuando vencen el contrato de la policía y otros 30 contratos sindicales | 警察合同和另外30份工会合同到期 | wygasa umowa z policją i 30 innych umów ze związkami
How the election works | Cómo funciona la elección | 选举怎么进行 | Jak przebiegają wybory
All 14 are on one ballot, with no party labels. If no one gets more than half the votes, the top two go to a runoff. The winner takes office on May 17 for four years. | Los 14 están en una sola boleta, sin partido. Si nadie obtiene más de la mitad de los votos, los dos primeros van a una segunda vuelta. Quien gane asume el 17 de mayo por cuatro años. | 14人列在同一张选票上，不标党派。如无人得票过半，前两名进入决选。获胜者于5月17日就职，任期四年。 | Cała czternastka jest na jednej karcie, bez nazw partii. Jeśli nikt nie zdobędzie ponad połowy głosów, dwie osoby z najlepszym wynikiem zmierzą się w drugiej turze. Zwycięzca obejmie urząd 17 maja na cztery lata.
Early voting opens downtown | Empieza el voto anticipado en el centro | 市中心开始提前投票 | Rusza wczesne głosowanie w centrum
TV forum | Foro por televisión | 电视论坛 | Debata telewizyjna
on WTTW, 8 p.m. | en WTTW, 8 p. m. | ，WTTW，晚上8点 | w WTTW, godz. 20
Last day for regular registration | Último día del registro regular | 常规选民登记截止日 | Ostatni dzień zwykłej rejestracji
Early voting opens in every ward | Empieza el voto anticipado en todos los distritos | 各选区开始提前投票 | Rusza wczesne głosowanie w każdym okręgu
Election Day | Día de las elecciones | 选举日 | Dzień wyborów
Runoff, if needed | Segunda vuelta, si hace falta | 决选（如需要） | Druga tura, jeśli będzie potrzebna
In ballot order. Tap a name for their background, record, plans and backers. | En el orden de la boleta. Toca un nombre para ver sus antecedentes, trayectoria, planes y apoyos. | 按选票顺序排列。点击名字，查看其背景、履历、主张和支持者。 | W kolejności z karty do głosowania. Dotknij nazwiska, by zobaczyć życiorys, dorobek, plany i poparcie.
Compare them | Compáralos | 比较候选人 | Porównaj ich
Two or three people | Dos o tres personas | 比较两三个人 | Dwie lub trzy osoby
Pick two or three people | Elige dos o tres personas | 选择两三个人 | Wybierz dwie lub trzy osoby
Pick two people | Elige dos personas | 请选两个人 | Wybierz dwie osoby
Pick one more | Elige una más | 再选一人 | Wybierz jeszcze jedną
All 14 on one issue | Los 14 en un tema | 14人谈同一议题 | Cała czternastka na jeden temat
Endorsements | Apoyos públicos | 公开支持 | Poparcie
Everyone who has endorsed | Todos los que han dado su apoyo | 所有公开表态支持的人和团体 | Wszyscy, którzy kogoś poparli
Alderpeople, by ward | Concejales, por distrito | 市议员（括号内为选区） | Radni, według okręgów
Others | Otros | 其他 | Inni
Groups | Grupos | 团体 | Grupy
Members of Congress | Miembros del Congreso | 国会议员 | Członkowie Kongresu
State lawmakers | Legisladores estatales | 州议员 | Członkowie legislatury stanowej
County and city officials | Funcionarios del condado y la ciudad | 县市官员 | Urzędnicy hrabstwa i miasta
Mayors elsewhere | Alcaldes de otras ciudades | 其他城市的市长 | Burmistrzowie innych miast
Former members of Congress | Exmiembros del Congreso | 前国会议员 | Byli członkowie Kongresu
We found none for | No encontramos ninguno para | 截至12月26日，未找到对以下候选人的公开支持： | Nie znaleźliśmy żadnego dla:
as of Dec. 26. | hasta el 26 de diciembre. | 。 | (stan na 26 grudnia).
We found none as of Dec. 26. | No encontramos ninguno hasta el 26 de diciembre. | 截至12月26日未找到。 | Do 26 grudnia nie znaleźliśmy żadnego.
Campaign money | Dinero de campaña | 竞选资金 | Pieniądze na kampanię
Find the nearest | Buscar el más cercano | 查找最近的投票点 | Znajdź najbliższe
Matching addresses | Direcciones que coinciden | 匹配的地址 | Pasujące adresy
Weekdays 9 a.m. to 6 p.m., Saturday 9 to 5, Sunday 10 to 4 | Lunes a viernes de 9 a. m. a 6 p. m., sábado de 9 a 5, domingo de 10 a 4 | 周一至周五上午9点至下午6点，周六9点至5点，周日10点至4点 | Pon.–pt. 9–18, sobota 9–17, niedziela 10–16
Feb. 8 to 22 | Del 8 al 22 de febrero | 2月8日至22日 | 8–22 lutego
Feb. 23, Election Day | 23 de febrero, día de las elecciones | 2月23日，选举日 | 23 lutego, dzień wyborów
6 a.m. to 7 p.m. | De 6 a. m. a 7 p. m. | 上午6点至晚上7点 | 6–19
Want to vote sooner? 137 S. State St. and the board’s office at 69 W. Washington St. open Jan. 21. | ¿Quieres votar antes? 137 S. State St. y la oficina de la junta en 69 W. Washington St. abren el 21 de enero. | 想早点投票？137 S. State St. 和选举委员会办公室（69 W. Washington St.）于1月21日开放。 | Chcesz głosować wcześniej? 137 S. State St. i biuro komisji przy 69 W. Washington St. otwierają się 21 stycznia.
Want to vote sooner? 137 S. State St. and the board’s office at 69 W. Washington St. are open now. | ¿Quieres votar antes? 137 S. State St. y la oficina de la junta en 69 W. Washington St. ya están abiertas. | 想早点投票？137 S. State St. 和选举委员会办公室（69 W. Washington St.）现已开放。 | Chcesz głosować wcześniej? 137 S. State St. i biuro komisji przy 69 W. Washington St. są już otwarte.
Check the hours at the elections board | Consulta los horarios en la junta electoral | 到选举委员会网站查看开放时间 | Sprawdź godziny na stronie komisji wyborczej
Election Day was Feb. 23. For the April 6 runoff, | La elección fue el 23 de febrero. Para la segunda vuelta del 6 de abril, | 选举日为2月23日。关于4月6日的决选，请 | Wybory odbyły się 23 lutego. O drugiej turze 6 kwietnia
check the elections board | consulta la junta electoral | 查看选举委员会网站 | dowiesz się na stronie komisji wyborczej
That’s outside Chicago. | Eso queda fuera de Chicago. | 该地点不在芝加哥市内。 | To poza Chicago.
Help in | Ayuda en | 语言协助： | Pomoc w językach:
Gujarati | guyaratí | 古吉拉特语 | gudżarati
Hindi | hindi | 印地语 | hindi
Korean | coreano | 韩语 | koreański
Urdu | urdu | 乌尔都语 | urdu
Spanish | español | 西班牙语 | hiszpański
Chinese | chino | 中文 | chiński
Polish | polaco | 波兰语 | polski
Under 0.1 mi | Menos de 0.1 mi | 不到0.1英里 | Poniżej 0,1 mi
Directions | Cómo llegar | 路线 | Trasa
Your browser can’t share a location. Type an address. | Tu navegador no puede compartir la ubicación. Escribe una dirección. | 你的浏览器无法提供位置。请输入地址。 | Twoja przeglądarka nie udostępnia lokalizacji. Wpisz adres.
We couldn’t get your location. Type an address. | No pudimos obtener tu ubicación. Escribe una dirección. | 无法获取你的位置。请输入地址。 | Nie udało się ustalić lokalizacji. Wpisz adres.
We couldn’t find that street. Try a number and a street name. | No encontramos esa calle. Prueba con un número y el nombre de la calle. | 找不到这条街。请输入门牌号和街名。 | Nie znaleźliśmy tej ulicy. Wpisz numer i nazwę ulicy.
Want your own polling place? | ¿Buscas tu propio lugar de votación? | 想找你所属的投票站？ | Szukasz swojego lokalu wyborczego?
On Election Day you can also vote at the one assigned to your address. Only the elections board can tell you which it is. | El día de las elecciones también puedes votar en el que corresponde a tu dirección. Solo la junta electoral puede decirte cuál es. | 选举日当天，你也可以在按地址分配的投票站投票。只有选举委员会能告诉你是哪一个。 | W dniu wyborów możesz też głosować w lokalu przypisanym do twojego adresu. Tylko komisja wyborcza może ci powiedzieć, który to lokal.
Look it up at the board | Consúltalo en la junta | 到选举委员会网站查询 | Sprawdź na stronie komisji
Register to vote | Regístrate para votar | 登记投票 | Zarejestruj się do głosowania
Chicago Board of Elections | Junta Electoral de Chicago | 芝加哥选举委员会 | komisji wyborczej (Chicago Board of Elections)
Candidates are in the order the elections board put them on the ballot. Plans come from their own sites, interviews and questionnaires. Backgrounds come from their sites and news profiles, and we leave out family, age and health. | Los candidatos van en el orden que la junta electoral les dio en la boleta. Los planes vienen de sus propios sitios, entrevistas y cuestionarios. Los antecedentes vienen de sus sitios y de perfiles de prensa; no incluimos familia, edad ni salud. | 候选人按选举委员会排定的选票顺序排列。主张来自其网站、采访和问卷。背景来自其网站和新闻报道；我们不列家庭、年龄和健康信息。 | Kandydaci są w kolejności ustalonej na karcie przez komisję wyborczą. Plany pochodzą z ich stron, wywiadów i ankiet. Życiorysy pochodzą z ich stron i artykułów prasowych; pomijamy rodzinę, wiek i zdrowie.
Endorsements come from each campaign’s own list or a news report, read Dec. 26, 2026. A campaign can list someone we couldn’t confirm. A gift isn’t an endorsement, and we don’t list private people. | Los apoyos vienen de la lista de cada campaña o de una nota de prensa, leídas el 26 de diciembre de 2026. Una campaña puede incluir a alguien que no pudimos confirmar. Una donación no es un apoyo público, y no incluimos a particulares. | 公开支持来自各竞选团队的名单或新闻报道，查阅于2026年12月26日。竞选团队列出的人，我们未必都能核实。捐款不等于公开支持；我们不列普通个人。 | Poparcie pochodzi z listy danej kampanii lub z prasy (stan na 26 grudnia 2026 r.). Sztab może wymienić kogoś, kogo nie udało nam się potwierdzić. Wpłata to nie poparcie, a osób prywatnych nie wymieniamy.
Voting sites, dates and hours come from the | Los lugares, fechas y horarios de votación vienen de la | 投票点、日期和时间来自 | Miejsca, daty i godziny głosowania pochodzą od
Back to the race | Volver a la carrera | 返回竞选主页 | Wróć do wyborów
Compare with | Comparar con | 与谁比较 | Porównaj z
Pick someone | Elige a alguien | 选择一人 | Wybierz osobę
Add a third | Agregar a otra persona | 再加一人 | Dodaj trzecią osobę
Background | Antecedentes | 背景 | Życiorys
Where they’re from | De dónde es | 来自 | Skąd pochodzi
School | Estudios | 学历 | Szkoły
Issue: pensions | pensiones | 养老金 | emerytury
Work | Trabajo | 工作 | Praca
Who supports them | Quién los apoya | 支持 | Poparcie
We didn’t find it. | No lo encontramos. | 未找到。 | Nie znaleźliśmy.
. We didn’t find a campaign site. | . No encontramos un sitio de campaña. | 。未找到竞选网站。 | . Nie znaleźliśmy strony kampanii.
Full page | Página completa | 完整页面 | Cała strona
Nothing found | No encontramos nada | 未找到 | Nic nie znaleźliśmy
None found | No encontramos ninguno | 未找到 | Nie znaleźliśmy
Money raised | Dinero recaudado | 筹款总额 | Zebrane pieniądze
Most from people | La mayoría, de personas | 多数来自个人 | Najwięcej od osób
Most from unions | La mayoría, de sindicatos | 多数来自工会 | Najwięcej od związków
Most from businesses | La mayoría, de empresas | 多数来自企业 | Najwięcej od firm
Most from their own money and loans | La mayoría, dinero propio y préstamos | 多数为自有资金和贷款 | Najwięcej z własnych pieniędzy i pożyczek
Most from political funds | La mayoría, de fondos políticos | 多数来自政治基金 | Najwięcej z funduszy politycznych
Other issues | Otros temas | 其他议题 | Inne tematy
We found nothing on this from | No encontramos nada sobre esto de | 未找到以下候选人对此议题的表态： | Nic na ten temat nie znaleźliśmy u:
Taxes and the budget | Impuestos y presupuesto | 税收与预算 | Podatki i budżet
Police and crime | Policía y delincuencia | 警务与犯罪 | Policja i przestępczość
Preventing violence and mental health | Prevención de la violencia y salud mental | 预防暴力与心理健康 | Zapobieganie przemocy i zdrowie psychiczne
CTA and getting around | CTA y transporte | CTA 与出行 | CTA i transport
Jobs and business | Empleos y negocios | 就业与商业 | Praca i biznes
Water, air and energy | Agua, aire y energía | 水、空气与能源 | Woda, powietrze i energia
The mayor proposes zoning and permit rules, and the City Council votes on them. | El alcalde propone las reglas de zonificación y permisos, y el Concejo Municipal las vota. | 市长提出分区和许可规则，由市议会表决。 | Burmistrz proponuje przepisy o strefowaniu i pozwoleniach, a Rada Miasta nad nimi głosuje.
The mayor writes the city budget each fall, and the Council passes or changes it. The city sets about a fifth of a property tax bill. | El alcalde redacta el presupuesto cada otoño y el Concejo lo aprueba o lo cambia. La ciudad fija cerca de una quinta parte de la factura del impuesto predial. | 市长每年秋季编制市预算，由市议会通过或修改。房产税账单中约五分之一由市政府决定。 | Burmistrz pisze budżet każdej jesieni, a Rada go uchwala lub zmienia. Miasto ustala około jednej piątej rachunku za podatek od nieruchomości.
The city owes its four pension funds about $36 billion. State law sets the payments, and the mayor can budget more. | La ciudad debe unos $36,000 millones a sus cuatro fondos de pensiones. La ley estatal fija los pagos y el alcalde puede presupuestar más. | 市政府欠四个养老基金约360亿美元。付款额由州法律规定，市长可以在预算中多付。 | Miasto jest winne swoim czterem funduszom emerytalnym około 36 mld dol. Wpłaty ustala prawo stanowe, a burmistrz może zaplanować więcej.
The mayor picks the superintendent from a civilian commission’s finalists, and sets the police budget with the Council. | El alcalde elige al superintendente entre los finalistas de una comisión civil y fija el presupuesto de la policía con el Concejo. | 市长从民间委员会提名的入围者中选出警察局长，并与市议会共同决定警务预算。 | Burmistrz wybiera szefa policji spośród finalistów komisji obywatelskiej i ustala budżet policji z Radą.
The city runs its own clinics, sends crisis teams to some 911 calls and pays outreach groups that work to stop shootings. | La ciudad tiene sus propias clínicas, envía equipos de crisis a algunas llamadas al 911 y paga a grupos comunitarios que trabajan para frenar los tiroteos. | 市政府开设自己的诊所，派危机小组处理部分911报警，并资助致力于制止枪击的外展团体。 | Miasto prowadzi własne przychodnie, wysyła zespoły kryzysowe do części zgłoszeń na 911 i płaci grupom, które starają się powstrzymać strzelaniny.
The mayor names part of the board of the new regional transit agency, which now oversees the CTA, and runs the city’s streets. | El alcalde nombra a parte de la junta de la nueva agencia regional de transporte, que ahora supervisa la CTA, y administra las calles de la ciudad. | 新的区域交通机构现负责监管 CTA，其董事会部分成员由市长任命；市长还管理全市街道。 | Burmistrz mianuje część zarządu nowej regionalnej agencji transportu, która nadzoruje teraz CTA, i zarządza ulicami miasta.
An elected board runs the public schools starting in January 2027. The mayor still controls city money the schools rely on. | Una junta electa dirige las escuelas públicas desde enero de 2027. El alcalde aún controla dinero de la ciudad del que dependen las escuelas. | 从2027年1月起，公立学校由民选委员会管理。学校所依赖的市政府资金仍由市长掌握。 | Od stycznia 2027 r. szkołami publicznymi kieruje wybierana rada. Burmistrz nadal decyduje o miejskich pieniądzach, od których szkoły zależą.
City law limits when Chicago police can help federal agents with immigration arrests. The Council can change it. | La ley de la ciudad limita cuándo la policía de Chicago puede ayudar a agentes federales en arrestos migratorios. El Concejo puede cambiarla. | 市法律限制芝加哥警察协助联邦人员进行移民逮捕的情形。市议会可以修改该法。 | Prawo miejskie ogranicza, kiedy policja w Chicago może pomagać agentom federalnym przy zatrzymaniach imigracyjnych. Rada może je zmienić.
The mayor and Council set the city’s minimum wage, business taxes, licenses and fees. | El alcalde y el Concejo fijan el salario mínimo de la ciudad, los impuestos a negocios, las licencias y las tarifas. | 市长和市议会决定全市最低工资、商业税、执照和费用。 | Burmistrz i Rada ustalają płacę minimalną w mieście, podatki od firm, licencje i opłaty.
The city owns the water system and signs the agreement with the electric company. | La ciudad es dueña del sistema de agua y firma el acuerdo con la compañía eléctrica. | 市政府拥有供水系统，并与电力公司签订协议。 | Miasto jest właścicielem wodociągów i podpisuje umowę z firmą energetyczną.
Try rezoning the city yourself | Prueba a rezonificar la ciudad | 亲自试试重新分区 | Spróbuj zmienić strefy w mieście
Try closing the gap yourself | Intenta cerrar el faltante | 亲自试试填补缺口 | Spróbuj zamknąć lukę
See what paying sooner does | Mira qué pasa si se paga antes | 看看提前付款的效果 | Zobacz, co daje wcześniejsza spłata
Draw your own line | Dibuja tu propia línea | 画出你自己的线路 | Narysuj własną linię
Compare the candidates for mayor › | Compara a los candidatos a la alcaldía › | 比较市长候选人 › | Porównaj kandydatów na burmistrza ›
Background, record, plans and backers of all 14 | Antecedentes, trayectoria, planes y apoyos de los 14 | 14人的背景、履历、主张和支持者 | Życiorysy, dorobek, plany i poparcie całej czternastki
Find where to vote › | Busca dónde votar › | 查找投票地点 › | Znajdź miejsce głosowania ›
The nearest early voting site, and the board’s lookup for your own polling place | El sitio de voto anticipado más cercano y el buscador de la junta para tu lugar de votación | 最近的提前投票点，以及选举委员会的投票站查询 | Najbliższe miejsce wczesnego głosowania i wyszukiwarka komisji dla twojego lokalu
His campaign site | Su sitio de campaña | 其竞选网站 | Strona jego kampanii
Her campaign site | Su sitio de campaña | 其竞选网站 | Strona jej kampanii
His campaign’s list | La lista de su campaña | 其竞选团队的名单 | Lista jego kampanii
(left the race in August) | (dejó la carrera en agosto) | （8月退选） | (zrezygnował w sierpniu)
(starts in January) | (empieza en enero) | （1月就任） | (od stycznia)
(Board of Review) | (Junta de Revisión) | （复审委员会） | (Board of Review)
(water district) | (distrito de agua) | （水务局） | (okręg wodny)
(city treasurer) | (tesorera de la ciudad) | （市财长） | (skarbniczka miasta)
(Massachusetts) | (Massachusetts) | （马萨诸塞州） | (Massachusetts)
(New York) | (Nueva York) | （纽约州） | (Nowy Jork)
(Atlanta) | (Atlanta) | （亚特兰大） | (Atlanta)
(Newark) | (Newark) | （纽瓦克） | (Newark)
(Savannah) | (Savannah) | （萨凡纳） | (Savannah)
(Oakland) | (Oakland) | （奥克兰） | (Oakland)
(Kansas City) | (Kansas City) | （堪萨斯城） | (Kansas City)
(Montgomery) | (Montgomery) | （蒙哥马利） | (Montgomery)
(Enfield, N.C.) | (Enfield, Carolina del Norte) | （北卡罗来纳州恩菲尔德） | (Enfield, Karolina Północna)
(Baltimore) | (Baltimore) | （巴尔的摩） | (Baltimore)
(Birmingham) | (Birmingham) | （伯明翰） | (Birmingham)
(Chicago) | (Chicago) | （芝加哥） | (Chicago)
(Western Region) | (Región Oeste) | （西部地区） | (region zachodni)
(Chicago and Midwest) | (Chicago y el Medio Oeste) | （芝加哥和中西部） | (Chicago i Środkowy Zachód)
(50th Ward) | (Distrito 50) | （第50选区） | (50. okręg)
Has lobbied in Chicago and Springfield for nearly 30 years | Casi 30 años de cabildeo en Chicago y Springfield | 在芝加哥和斯普林菲尔德从事游说近30年 | Od prawie 30 lat lobbysta w Chicago i Springfield
State treasurer from 2007 to 2011 | Tesorero estatal de 2007 a 2011 | 2007至2011年任州财长 | Skarbnik stanowy w latach 2007–2011
Ran the housing authority until this April | Dirigió la autoridad de vivienda hasta abril de este año | 执掌房管局至今年4月 | Do kwietnia tego roku kierował zarządem mieszkaniowym
This is his fourth run for mayor | Es su cuarta candidatura a la alcaldía | 第四次竞选市长 | Startuje na burmistrza po raz czwarty
Started out as an aide to a Lakeview alderperson | Empezó como asistente de un concejal de Lakeview | 从 Lakeview 市议员助理做起 | Zaczynał jako asystent radnego z Lakeview
Taught school and organized for the teachers union before politics | Antes de la política fue maestro y organizador del sindicato docente | 从政前当过教师，并为教师工会做组织工作 | Przed polityką uczył w szkole i działał w związku nauczycieli
This is her second run for mayor | Es su segunda candidatura a la alcaldía | 第二次竞选市长 | Startuje na burmistrza po raz drugi
Reported unread heart tests at a veterans hospital | Denunció pruebas cardíacas sin leer en un hospital de veteranos | 曾举报一家退伍军人医院的心脏检查无人判读 | Zgłosiła nieodczytane badania serca w szpitalu dla weteranów
Was general counsel to Gov. Rod Blagojevich | Fue asesor jurídico principal del gobernador Rod Blagojevich | 曾任州长 Rod Blagojevich 的首席法律顾问 | Był głównym prawnikiem gubernatora Roda Blagojevicha
Trained as a psychologist and a lawyer | Formada como psicóloga y abogada | 受过心理学和法律训练 | Z wykształcenia psycholożka i prawniczka
Taught math on the West Side | Enseñó matemáticas en el West Side | 曾在西区教数学 | Uczył matematyki na West Side
Came from China in 1994 to study at UIC | Llegó de China en 1994 para estudiar en la UIC | 1994年从中国来到 UIC 求学 | Przyjechała z Chin w 1994 r. na studia na UIC
Ran a personal training business | Tuvo un negocio de entrenamiento personal | 经营过私人健身训练业务 | Prowadziła firmę trenerską
The South Side | El South Side | 南区 | South Side
Louisiana | Luisiana | 路易斯安那州 | Luizjana
Has lived in Lakeview since 1982 | Vive en Lakeview desde 1982 | 1982年起住在 Lakeview | Od 1982 r. mieszka w Lakeview
Elgin | Elgin | 埃尔金（Elgin） | Elgin
Little Village, then Bolingbrook | Little Village y luego Bolingbrook | 先住 Little Village，后住 Bolingbrook | Little Village, potem Bolingbrook
Humboldt Park | Humboldt Park | 洪堡公园（Humboldt Park） | Humboldt Park
Sauganash, on the Northwest Side | Sauganash, en el Northwest Side | 西北区的 Sauganash | Sauganash na Northwest Side
West Virginia | Virginia Occidental | 西弗吉尼亚州 | Wirginia Zachodnia
Michigan | Míchigan | 密歇根州 | Michigan
Shenyang, China | Shenyang, China | 中国沈阳 | Shenyang, Chiny
Santiago Papasquiaro, Mexico, then Chicago from 1978 | Santiago Papasquiaro, México; en Chicago desde 1978 | 墨西哥 Santiago Papasquiaro，1978年起在芝加哥 | Santiago Papasquiaro w Meksyku, od 1978 r. Chicago
Mount Carmel High School; Illinois Wesleyan University, political science | Secundaria Mount Carmel; Illinois Wesleyan University, ciencias políticas | Mount Carmel 高中；伊利诺伊卫斯理大学，政治学 | Liceum Mount Carmel; Illinois Wesleyan University, politologia
Boston University, economics; Tulane University, law | Boston University, economía; Tulane University, derecho | 波士顿大学，经济学；杜兰大学，法学 | Boston University, ekonomia; Tulane University, prawo
Mount Carmel High School; Stanford University; Yale, law; Harvard, business | Secundaria Mount Carmel; Stanford University; Yale, derecho; Harvard, negocios | Mount Carmel 高中；斯坦福大学；耶鲁大学，法学；哈佛大学，商科 | Liceum Mount Carmel; Stanford University; Yale, prawo; Harvard, biznes
Left school after seventh grade | Dejó la escuela después del séptimo grado | 读完七年级后辍学 | Skończył naukę po siódmej klasie
Roosevelt University; University of Chicago, public policy; Loyola University, law | Roosevelt University; University of Chicago, políticas públicas; Loyola University, derecho | 罗斯福大学；芝加哥大学，公共政策；洛约拉大学，法学 | Roosevelt University; University of Chicago, polityka publiczna; Loyola University, prawo
Aurora University, youth development and teaching | Aurora University, desarrollo juvenil y enseñanza | 奥罗拉大学，青少年发展和教学 | Aurora University, praca z młodzieżą i nauczanie
Truman State University, business | Truman State University, negocios | 杜鲁门州立大学，商科 | Truman State University, biznes
Loyola University Chicago; Northwestern University, business | Loyola University Chicago; Northwestern University, negocios | 芝加哥洛约拉大学；西北大学，商科 | Loyola University Chicago; Northwestern University, biznes
University of Illinois; Georgetown University, law | University of Illinois; Georgetown University, derecho | 伊利诺伊大学；乔治城大学，法学 | University of Illinois; Georgetown University, prawo
West Liberty State; West Virginia University; Loyola University, doctorate in counseling and psychology; Chicago-Kent, law | West Liberty State; West Virginia University; Loyola University, doctorado en consejería y psicología; Chicago-Kent, derecho | 西自由州立大学；西弗吉尼亚大学；洛约拉大学，咨询与心理学博士；芝加哥肯特法学院，法学 | West Liberty State; West Virginia University; Loyola University, doktorat z poradnictwa i psychologii; Chicago-Kent, prawo
University of Michigan | University of Michigan | 密歇根大学 | University of Michigan
University of Illinois Chicago, sociology and business | University of Illinois Chicago, sociología y negocios | 伊利诺伊大学芝加哥分校，社会学和商科 | University of Illinois Chicago, socjologia i biznes
Lane Tech High School; Northeastern Illinois University | Secundaria Lane Tech; Northeastern Illinois University | Lane Tech 高中；东北伊利诺伊大学 | Liceum Lane Tech; Northeastern Illinois University
Worked for the state attorney general, then ran a winning campaign for county assessor in 1998. | Trabajó para el fiscal general del estado y en 1998 dirigió la campaña ganadora de un tasador del condado. | 曾为州总检察长工作，1998年主持了一场胜选的县估税官竞选。 | Pracował dla prokuratora generalnego stanu, a w 1998 r. poprowadził zwycięską kampanię na asesora hrabstwa.
Has run All-Circo, a lobbying firm, since then. | Desde entonces dirige All-Circo, una firma de cabildeo. | 此后一直经营游说公司 All-Circo。 | Od tego czasu prowadzi firmę lobbingową All-Circo.
Co-founded a private security company. | Cofundó una empresa de seguridad privada. | 参与创办一家私人保安公司。 | Współzałożyciel prywatnej firmy ochroniarskiej.
Played professional basketball in Greece for two years. | Jugó baloncesto profesional en Grecia durante dos años. | 在希腊打过两年职业篮球。 | Przez dwa lata grał zawodowo w koszykówkę w Grecji.
Vice president of Broadway Bank in Chicago. | Vicepresidente de Broadway Bank en Chicago. | 曾任芝加哥 Broadway Bank 副总裁。 | Wiceprezes Broadway Bank w Chicago.
State treasurer from 2007 to 2011, then founded a company that invests in start-ups. | Tesorero estatal de 2007 a 2011; luego fundó una empresa que invierte en empresas nuevas. | 2007至2011年任州财长，之后创办了一家投资初创企业的公司。 | Skarbnik stanowy w latach 2007–2011, potem założył firmę inwestującą w start-upy.
Secretary of state since 2023. | Secretario de Estado de Illinois desde 2023. | 2023年起任州务卿。 | Sekretarz stanu Illinois od 2023 r.
Worked in the music business in Beijing on a fellowship. | Trabajó en la industria musical en Pekín con una beca. | 曾凭奖学金项目在北京音乐行业工作。 | Na stypendium pracował w branży muzycznej w Pekinie.
Partner at a law firm. | Socio de un bufete de abogados. | 律师事务所合伙人。 | Wspólnik w kancelarii prawnej.
Co-owns the Wiener’s Circle and a marijuana dispensary. | Copropietario de Wiener’s Circle y de un dispensario de marihuana. | 与人共同拥有热狗店 Wiener’s Circle 和一家大麻店。 | Współwłaściciel baru Wiener’s Circle i sklepu z marihuaną.
Grew up a sharecropper’s son, in the cotton fields. | Hijo de un aparcero, creció en los campos de algodón. | 佃农之子，在棉花田里长大。 | Syn dzierżawcy, dorastał na polach bawełny.
Owned McDonald’s restaurants and hosted a gospel show on TV. | Fue dueño de restaurantes McDonald’s y presentó un programa de góspel en televisión. | 曾拥有多家麦当劳餐厅，并主持电视福音音乐节目。 | Miał restauracje McDonald’s i prowadził w telewizji program z muzyką gospel.
Founded Omar Supplies, a medical supply company. | Fundó Omar Supplies, una empresa de suministros médicos. | 创办医疗用品公司 Omar Supplies。 | Założyciel Omar Supplies, firmy z artykułami medycznymi.
Aide to Ald. Bernard Hansen (44th) from 1983 to 1989. | Asistente del concejal Bernard Hansen (distrito 44) de 1983 a 1989. | 1983至1989年任市议员 Bernard Hansen（第44选区）的助理。 | Asystent radnego Bernarda Hansena (44. okręg) w latach 1983–1989.
Cook County commissioner for 11 years. | Comisionado del condado de Cook durante 11 años. | 任库克县委员11年。 | Przez 11 lat komisarz hrabstwa Cook.
In Congress since 2009. | En el Congreso desde 2009. | 2009年起任国会议员。 | W Kongresie od 2009 r.
Taught social studies at two Chicago public schools, starting in 2007. | Enseñó estudios sociales en dos escuelas públicas de Chicago desde 2007. | 2007年起先后在两所芝加哥公立学校教社会科。 | Od 2007 r. uczył wiedzy o społeczeństwie w dwóch szkołach publicznych w Chicago.
Organizer for the Chicago Teachers Union from 2011. | Organizador del Chicago Teachers Union desde 2011. | 2011年起为芝加哥教师工会做组织工作。 | Od 2011 r. organizator w Chicago Teachers Union.
Cook County commissioner from 2018 to 2023, then mayor. | Comisionado del condado de Cook de 2018 a 2023; después, alcalde. | 2018至2023年任库克县委员，之后任市长。 | Komisarz hrabstwa Cook w latach 2018–2023, potem burmistrz.
State representative for six terms. | Representante estatal durante seis mandatos. | 连任六届州众议员。 | Przez sześć kadencji w stanowej Izbie Reprezentantów.
City clerk from 2011 to 2016. | Secretaria municipal de 2011 a 2016. | 2011至2016年任市书记官。 | Sekretarz miasta w latach 2011–2016.
State comptroller since 2016. | Contralora estatal desde 2016. | 2016年起任州审计长。 | Kontrolerka stanu od 2016 r.
Started as a nurse, then became a heart doctor. | Empezó como enfermera y luego se hizo cardióloga. | 先做护士，后成为心脏科医生。 | Zaczynała jako pielęgniarka, potem została kardiolożką.
Worked at the Hines VA hospital. | Trabajó en el hospital de veteranos Hines. | 曾在 Hines 退伍军人医院工作。 | Pracowała w szpitalu dla weteranów Hines.
Now advises health care organizations. | Ahora asesora a organizaciones de salud. | 现为医疗机构提供咨询。 | Teraz doradza placówkom ochrony zdrowia.
General counsel to Gov. Rod Blagojevich for three years. Left after the governor’s arrest. | Asesor jurídico principal del gobernador Rod Blagojevich durante tres años. Se fue tras el arresto del gobernador. | 任州长 Rod Blagojevich 首席法律顾问三年，在州长被捕后离职。 | Przez trzy lata główny prawnik gubernatora Roda Blagojevicha. Odszedł po aresztowaniu gubernatora.
Runs his own law firm. | Tiene su propio bufete. | 经营自己的律师事务所。 | Prowadzi własną kancelarię.
Election lawyer for Democrats, including Barack Obama’s 2012 campaign. | Abogado electoral de demócratas, incluida la campaña de Barack Obama en 2012. | 民主党人的选举律师，曾为奥巴马2012年竞选团队工作。 | Prawnik wyborczy demokratów, m.in. kampanii Baracka Obamy w 2012 r.
Lawyer in private practice since 1982. | Abogada en ejercicio privado desde 1982. | 1982年起私人执业律师。 | Od 1982 r. prowadzi prywatną praktykę prawniczą.
Cook County commissioner from 1990 to 1998. | Comisionada del condado de Cook de 1990 a 1998. | 1990至1998年任库克县委员。 | Komisarz hrabstwa Cook w latach 1990–1998.
County treasurer since 1998. | Tesorera del condado desde 1998. | 1998年起任县财长。 | Skarbniczka hrabstwa od 1998 r.
AmeriCorps member, then a math teacher on the West Side. | Miembro de AmeriCorps y luego maestro de matemáticas en el West Side. | 曾参加 AmeriCorps，后在西区教数学。 | Wolontariusz AmeriCorps, potem nauczyciel matematyki na West Side.
Started a financial advice company in 2015. A larger firm bought it. | Fundó una empresa de asesoría financiera en 2015. La compró una firma más grande. | 2015年创办理财咨询公司，后被一家更大的公司收购。 | W 2015 r. założył firmę doradztwa finansowego. Kupiła ją większa firma.
Wrote a guide to personal finance. | Escribió una guía de finanzas personales. | 写过一本个人理财指南。 | Napisał poradnik o finansach osobistych.
Worked for nonprofits, then in mortgage lending. | Trabajó en organizaciones sin fines de lucro y luego en préstamos hipotecarios. | 曾在非营利机构工作，后从事房贷业务。 | Pracowała w organizacjach non profit, potem przy kredytach hipotecznych.
Has developed real estate since 2008, including an assisted-living building in Wisconsin. | Desarrolla bienes raíces desde 2008, incluido un edificio de vivienda asistida en Wisconsin. | 2008年起从事房地产开发，包括威斯康星州的一栋辅助生活住宅。 | Od 2008 r. deweloperka, m.in. domu opieki w Wisconsin.
Manages affordable apartments. | Administra apartamentos asequibles. | 管理平价公寓。 | Zarządza niedrogimi mieszkaniami.
Fitness trainer who started her own personal training business. | Entrenadora que fundó su propio negocio de entrenamiento personal. | 健身教练，创办了自己的私人训练业务。 | Trenerka fitness, która założyła własną firmę treningów personalnych.
Served in the U.S. Navy. | Sirvió en la Marina de Estados Unidos. | 曾在美国海军服役。 | Służył w marynarce wojennej USA.
Accountant, auditor and management consultant. | Contador, auditor y consultor de gestión. | 会计师、审计师和管理顾问。 | Księgowy, audytor i konsultant do spraw zarządzania.
Alderperson from 2003 to 2022, then a commissioner on the county board that hears property tax appeals. | Concejal de 2003 a 2022; luego, comisionado de la junta del condado que atiende apelaciones del impuesto predial. | 2003至2022年任市议员，之后任县房产税申诉委员会委员。 | Radny w latach 2003–2022, potem komisarz w organie hrabstwa rozpatrującym odwołania od podatku od nieruchomości.
Negotiated the deal that brought Bally’s, the city’s first casino. | Negoció el acuerdo que trajo Bally’s, el primer casino de la ciudad. | 谈成了引进该市首家赌场 Bally’s 的协议。 | Wynegocjował umowę, dzięki której powstało Bally’s, pierwsze kasyno w mieście.
Lobbied for the White Sox and the United Center. | Hizo cabildeo para los White Sox y el United Center. | 曾为白袜队和 United Center 游说。 | Lobbował dla White Sox i United Center.
Hasn’t held elected office, as far as we found. | Hasta donde encontramos, no ha tenido un cargo electo. | 据我们查到的资料，未担任过民选职务。 | Według naszych ustaleń: dotąd żadnego urzędu z wyboru.
Pushed a state law that protects public libraries from book bans, his campaign says. | Impulsó una ley estatal que protege a las bibliotecas públicas de la prohibición de libros, según su campaña. | 其竞选团队称，他推动了一项保护公共图书馆免受禁书影响的州法律。 | Według jego sztabu doprowadził do uchwalenia ustawy chroniącej biblioteki publiczne przed zakazami książek.
Added appointments and moved more driver services online, his campaign says. | Agregó citas y pasó más trámites de conductores a internet, según su campaña. | 其竞选团队称，他推行了预约制，并把更多驾驶人业务搬到网上。 | Według jego sztabu wprowadził umawianie wizyt i przeniósł więcej usług dla kierowców do internetu.
Lost the 2010 race for U.S. Senate. | Perdió la elección al Senado de Estados Unidos en 2010. | 2010年竞选联邦参议员落败。 | Przegrał wybory do Senatu USA w 2010 r.
On the Chicago Housing Authority’s board since 2013. Ran the agency from September 2025 until a new CEO took over in April 2026. | En la junta de la Chicago Housing Authority desde 2013. Dirigió la agencia desde septiembre de 2025 hasta que llegó un nuevo director en abril de 2026. | 2013年起任芝加哥房管局董事。2025年9月起执掌该局，直至2026年4月新任首席执行官接手。 | W zarządzie Chicago Housing Authority od 2013 r. Kierował agencją od września 2025 r. do kwietnia 2026 r., gdy przyszedł nowy dyrektor.
Led the board when it voted 7–2 to hire that CEO over the Mayor’s objections. | Presidía la junta cuando votó 7–2 para contratar a ese director pese a las objeciones del alcalde. | 任董事长期间，董事会不顾市长反对，以7比2投票聘用了该首席执行官。 | Przewodniczył zarządowi, gdy ten głosami 7–2 zatrudnił tego dyrektora mimo sprzeciwu burmistrza.
Ran for mayor in 2015, 2019 and 2023. In 2019 he finished fourth, with 10.6%. | Se postuló a alcalde en 2015, 2019 y 2023. En 2019 quedó cuarto, con el 10.6 %. | 2015、2019和2023年竞选市长。2019年以10.6%的得票率排名第四。 | Kandydował na burmistrza w 2015, 2019 i 2023 r. W 2019 r. był czwarty z wynikiem 10,6%.
Ran for president in 2016 and U.S. Senate in 2020. | Se postuló a presidente en 2016 y al Senado de Estados Unidos en 2020. | 2016年竞选总统，2020年竞选联邦参议员。 | Kandydował na prezydenta w 2016 r. i do Senatu USA w 2020 r.
Top Democrat on the House panel that writes transportation and housing spending in 2023 and 2024. Announced $200 million for new CTA rail cars with Illinois’ senators. | Principal demócrata en el panel de la Cámara que redacta el gasto en transporte y vivienda en 2023 y 2024. Anunció $200 millones para nuevos vagones de la CTA junto con los senadores de Illinois. | 2023和2024年是众议院交通与住房拨款小组的民主党首席议员。与伊利诺伊州参议员共同宣布拨款2亿美元购置新的 CTA 列车。 | W 2023 i 2024 r. najwyższy rangą demokrata w komisji Izby piszącej budżet transportu i mieszkalnictwa. Z senatorami z Illinois ogłosił 200 mln dol. na nowe wagony CTA.
Announced $210 million in federal money to fix freight and rail bottlenecks. | Anunció $210 millones federales para resolver cuellos de botella ferroviarios y de carga. | 宣布2.1亿美元联邦资金，用于疏通货运和铁路瓶颈。 | Ogłosił 210 mln dol. federalnych na usunięcie wąskich gardeł na kolei i w transporcie towarów.
Got a $1.25 billion bond for housing and jobs passed. | Logró que se aprobara un bono de $1,250 millones para vivienda y empleo. | 促成通过12.5亿美元的住房和就业债券。 | Doprowadził do uchwalenia obligacji na 1,25 mld dol. na mieszkania i miejsca pracy.
Proposed a $300 million property tax increase for 2025. The Council voted it down 50–0, then passed his budget 27–23 without it. | Propuso subir $300 millones el impuesto predial para 2025. El Concejo lo rechazó 50–0 y luego aprobó su presupuesto 27–23 sin ese aumento. | 提议2025年增收3亿美元房产税。市议会以50比0否决，随后以27比23通过了不含该项的预算。 | Zaproponował podwyżkę podatku od nieruchomości o 300 mln dol. na 2025 r. Rada odrzuciła ją 50–0, a potem przyjęła jego budżet bez niej 27–23.
For 2026 the Council passed its own budget, without his tax on large companies. He let it become law. | Para 2026 el Concejo aprobó su propio presupuesto, sin el impuesto del alcalde a las grandes empresas. Él dejó que se convirtiera en ley. | 2026年，市议会通过了自己的预算，未采纳他对大公司征税的方案。他任其成为法律。 | Na 2026 r. Rada uchwaliła własny budżet, bez jego podatku od dużych firm. Pozwolił, by wszedł w życie.
The state’s unpaid bills fell from a high of $16.7 billion to about $2.9 billion by early 2022. | Las facturas sin pagar del estado bajaron de un máximo de $16,700 millones a unos $2,900 millones a principios de 2022. | 州政府未付账单从最高的167亿美元降至2022年初的约29亿美元。 | Niezapłacone rachunki stanu spadły ze szczytu 16,7 mld dol. do około 2,9 mld dol. na początku 2022 r.
Her 2022 opponent said federal pandemic money did much of that. | Su rival de 2022 dijo que gran parte se debió al dinero federal por la pandemia. | 她2022年的对手称，这在很大程度上得益于联邦疫情资金。 | Jej rywalka z 2022 r. twierdziła, że to w dużej mierze zasługa federalnych pieniędzy z czasu pandemii.
As city clerk, spread city sticker sales across the year. | Como secretaria municipal, repartió la venta de calcomanías vehiculares a lo largo del año. | 任市书记官期间，把车辆贴纸的销售分散到全年。 | Jako sekretarz miasta rozłożyła sprzedaż miejskich naklejek na cały rok.
Ran for mayor in 2019 and finished fifth, with about 9%. | Se postuló a la alcaldía en 2019 y quedó quinta, con cerca del 9 %. | 2019年竞选市长，以约9%的得票率排名第五。 | Kandydowała na burmistrza w 2019 r. i była piąta z wynikiem około 9%.
Reported heart tests that no one had read at the Hines VA hospital, and testified to a U.S. Senate panel. | Denunció pruebas cardíacas que nadie había leído en el hospital de veteranos Hines y testificó ante un panel del Senado. | 举报 Hines 退伍军人医院有心脏检查无人判读，并在联邦参议院小组作证。 | Zgłosiła badania serca, których nikt nie odczytał w szpitalu dla weteranów Hines, i zeznawała przed komisją Senatu USA.
Represented Pedro Martinez, the former schools CEO. | Representó a Pedro Martinez, exdirector de las escuelas. | 曾代理前公立学校首席执行官 Pedro Martinez。 | Reprezentował Pedra Martineza, byłego szefa szkół.
Chairs the board of Lawrence Hall, which serves children who have been through trauma. | Preside la junta de Lawrence Hall, que atiende a niños que han vivido traumas. | 任 Lawrence Hall 董事会主席，该机构帮助经历过创伤的儿童。 | Przewodniczy radzie Lawrence Hall, organizacji pomagającej dzieciom po traumie.
Sued to make three rivals choose between two offices. A judge threw it out in October. | Demandó para obligar a tres rivales a elegir entre dos cargos. Un juez desestimó la demanda en octubre. | 曾起诉，要求三名对手在两个职位之间二选一。法官于10月驳回。 | Pozwał trzech rywali, by musieli wybrać jeden z dwóch urzędów. Sędzia oddalił pozew w październiku.
Put property tax payments online in 2001. | Puso en internet el pago del impuesto predial en 2001. | 2001年推出房产税网上缴费。 | W 2001 r. wprowadziła płacenie podatku od nieruchomości przez internet.
Publishes studies on who pays property taxes and where the money goes. | Publica estudios sobre quién paga el impuesto predial y a dónde va el dinero. | 发布研究，说明谁在缴房产税、钱用到哪里。 | Publikuje analizy o tym, kto płaci podatek od nieruchomości i na co idą pieniądze.
In spring 2026, $186 million in refunds was held up. The county blamed a contractor’s computer system, and the contractor blamed missing county data. Refunds started going out in May. | En la primavera de 2026 se retrasaron $186 millones en reembolsos. El condado culpó al sistema informático de un contratista, y el contratista, a datos faltantes del condado. Los reembolsos empezaron a salir en mayo. | 2026年春，1.86亿美元退款被延误。县方归咎于承包商的电脑系统，承包商则归咎于县方数据缺失。退款于5月开始发放。 | Wiosną 2026 r. wstrzymano 186 mln dol. zwrotów. Hrabstwo winiło system komputerowy wykonawcy, a wykonawca brak danych z hrabstwa. Zwroty zaczęto wypłacać w maju.
His students gained three years of learning in one, his campaign says. | Sus alumnos avanzaron tres años en uno, según su campaña. | 其竞选团队称，他的学生一年取得了三年的进步。 | Według jego sztabu uczniowie w rok nadrobili trzy lata nauki.
Chairs the Cook County Green Party. | Preside el Partido Verde del condado de Cook. | 任库克县绿党主席。 | Przewodniczy Partii Zielonych hrabstwa Cook.
Co-founded Chicago Flips Red and testified in Congress against the city’s immigration law. | Cofundó Chicago Flips Red y testificó en el Congreso contra la ley de inmigración de la ciudad. | 参与创办 Chicago Flips Red，并在国会作证反对该市的移民法。 | Współzałożycielka Chicago Flips Red; w Kongresie zeznawała przeciw miejskiemu prawu imigracyjnemu.
Chaired the Council’s environment committee. | Presidió el comité de medio ambiente del Concejo. | 曾任市议会环境委员会主席。 | Przewodniczył komisji środowiska w Radzie.
Voted for a $94 million property tax increase in 2020. It passed 28–22. | Votó a favor de subir $94 millones el impuesto predial en 2020. Se aprobó 28–22. | 2020年投票赞成增收9400万美元房产税，以28比22通过。 | W 2020 r. głosował za podwyżką podatku od nieruchomości o 94 mln dol. Przeszła 28–22.
Abstained when the Council leased out the parking meters under Mayor Daley. | Se abstuvo cuando el Concejo arrendó los parquímetros en la época del alcalde Daley. | 戴利市长任内市议会出租停车咪表时，他投了弃权票。 | Wstrzymał się od głosu, gdy Rada wydzierżawiła parkometry za burmistrza Daleya.
Alderperson for the 12th Ward for nearly 20 years | Concejal del distrito 12 durante casi 20 años | 任第12选区市议员近20年 | Przez prawie 20 lat radny 12. okręgu
Early voting | Voto anticipado | 提前投票 | Wczesne głosowanie
''')
ONE = r'(?:alderperson|alderpeople|unions?|groups?|current or former officials?|former candidates?)'; IT = r'(\d+ ' + ONE + ')'
R = [
  [r'^(\d+) alderperson$', '$1 concejal', '$1名市议员', 'radni: $1'], [r'^(\d+) alderpeople$', '$1 concejales', '$1名市议员', 'radni: $1'],
  [r'^(\d+) union$', '$1 sindicato', '$1个工会', 'związki: $1'], [r'^(\d+) unions$', '$1 sindicatos', '$1个工会', 'związki: $1'], [r'^(\d+) group$', '$1 grupo', '$1个团体', 'grupy: $1'], [r'^(\d+) groups$', '$1 grupos', '$1个团体', 'grupy: $1'],
  [r'^(\d+) current or former official$', '$1 funcionario actual o anterior', '$1名现任或前任官员', 'obecni lub byli urzędnicy: $1'], [r'^(\d+) current or former officials$', '$1 funcionarios actuales o anteriores', '$1名现任或前任官员', 'obecni lub byli urzędnicy: $1'],
  [r'^(\d+) former candidate$', '$1 excandidato', '$1名前候选人', 'byli kandydaci: $1'], [r'^(\d+) former candidates$', '$1 excandidatos', '$1名前候选人', 'byli kandydaci: $1'],
  [r'^(\d+ ' + ONE + r'.*)\.$', '[[$1]].', '[[$1]]。', '[[$1]].'],
  [f'^{IT} and {IT}$', '[[$1]] y [[$2]]', '[[$1]]和[[$2]]', '[[$1]] i [[$2]]'], [f'^{IT}, {IT}, and {IT}$', '[[$1]], [[$2]] y [[$3]]', '[[$1]]、[[$2]]和[[$3]]', '[[$1]], [[$2]] i [[$3]]'],
  [f'^{IT}, {IT}, {IT}, and {IT}$', '[[$1]], [[$2]], [[$3]] y [[$4]]', '[[$1]]、[[$2]]、[[$3]]和[[$4]]', '[[$1]], [[$2]], [[$3]] i [[$4]]'], [f'^{IT}, {IT}, {IT}, {IT}, and {IT}$', '[[$1]], [[$2]], [[$3]], [[$4]] y [[$5]]', '[[$1]]、[[$2]]、[[$3]]、[[$4]]和[[$5]]', '[[$1]], [[$2]], [[$3]], [[$4]] i [[$5]]'],
  Q('{#} of the 50 alderpeople have picked someone.', '{1} de los 50 concejales ya eligieron a alguien.', '50名市议员中有{1}人已表态支持某位候选人。', 'Spośród 50 radnych {1} już kogoś poparło.'),
  Q('Any Chicago voter can use any of these {#} places, wherever you live in the city.', 'Cualquier votante de Chicago puede usar cualquiera de estos {1} lugares, viva donde viva en la ciudad.', '无论住在市内哪里，芝加哥选民都可以在这{1}个地点中的任何一个投票。', 'Każdy wyborca z Chicago może głosować w dowolnym z tych {1} miejsc, niezależnie od adresu.'),
  Q('gap forecast in the {#} budget', 'faltante previsto en el presupuesto de {1}', '{1}年预算的预计缺口', 'prognozowana luka w budżecie na {1} r.'),
  [r'^([\d.]+) mi$', '$1 mi', '$1英里', '$1 mi'],
  [r'^Candidate (\d)$', 'Candidato $1', '候选人$1', 'Kandydat $1'],
  [r'^Checked (.+?) · money through (.+)$', 'Revisado el [[$1]] · dinero hasta el [[$2]]', '核查于[[$1]] · 资金截至[[$2]]', 'Sprawdzono [[$1]] · pieniądze do [[$2]]'],
  [r'^, last read (.+?)\. Distances are straight lines\. Your address and location stay on your device\.$', ', leída por última vez el [[$1]]. Las distancias son en línea recta. Tu dirección y ubicación se quedan en tu dispositivo.', '，最后查阅于[[$1]]。距离为直线距离。你的地址和位置只留在你的设备上。', ', ostatnio odczytane [[$1]]. Odległości są w linii prostej. Twój adres i lokalizacja zostają na twoim urządzeniu.'],
  [r'^(.+) · Who’s running for mayor of Chicago\?$', '[[$1]] · ¿Quién se postula para la alcaldía de Chicago?', '[[$1]] · 谁在竞选芝加哥市长？', '[[$1]] · Kto kandyduje na burmistrza Chicago?'],
]
