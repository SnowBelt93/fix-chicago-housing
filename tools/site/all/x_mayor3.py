"""Race for mayor: the polls, the debates and what's been spent (Dec. 26, 2026)."""
from i18n_re import Q, rows
T = rows('''
Polls | Encuestas | 民意调查 | Sondaże
Debates | Debates | 辩论 | Debaty
Nov. 18–30 | 18–30 nov. | 11月18–30日 | 18–30 list.
Dec. 10–14 | 10–14 dic. | 12月10–14日 | 10–14 grud.
Sept. 13–23 | 13–23 sept. | 9月13–23日 | 13–23 wrz.
Nov. 18–30, 2026 | Del 18 al 30 de noviembre de 2026 | 2026年11月18–30日 | 18–30 listopada 2026 r.
Dec. 10–14, 2026 | Del 10 al 14 de diciembre de 2026 | 2026年12月10–14日 | 10–14 grudnia 2026 r.
Sept. 13–23, 2026 | Del 13 al 23 de septiembre de 2026 | 2026年9月13–23日 | 13–23 września 2026 r.
<1% | <1% | <1% | <1%
Pick a poll | Elige una encuesta | 选择一项民调 | Wybierz sondaż
No candidate is near the 50% needed to win outright. | Nadie se acerca al 50% que hace falta para ganar en la primera vuelta. | 没有人接近直接胜选所需的50%。 | Nikt nie zbliża się do 50% potrzebnych do wygranej w pierwszej turze.
Which choice | Qué opción | 哪个选择 | Który wybór
First choice | Primera opción | 首选 | Pierwszy wybór
Second choice | Segunda opción | 第二选择 | Drugi wybór
50% wins outright | Con 50% se gana directo | 过50%直接胜选 | 50% daje wygraną
Not sure | No saben | 不确定 | Niezdecydowani
The lighter part is the margin of error. The real number could be anywhere in it. | La parte más clara es el margen de error. La cifra real podría estar en cualquier punto de ella. | 浅色部分是误差范围，真实数字可能落在其中任何位置。 | Jaśniejsza część to margines błędu. Prawdziwa liczba może leżeć w dowolnym jej miejscu.
Pollster | Quién la hizo | 执行机构 | Kto przeprowadził
Sponsor | Quién la pagó | 出资方 | Kto zapłacił
Sample | A quién se preguntó | 调查对象 | Kogo pytano
When | Cuándo | 时间 | Kiedy
Margin of error | Margen de error | 误差范围 | Margines błędu
NORC, a University of Chicago research group | NORC, un grupo de investigación de la Universidad de Chicago | NORC，芝加哥大学的研究机构 | NORC, ośrodek badawczy przy University of Chicago
UChicago’s Mansueto Institute | El Instituto Mansueto de la Universidad de Chicago | 芝加哥大学曼苏埃托研究所 | Mansueto Institute przy University of Chicago
M3 Strategies, a Republican polling firm | M3 Strategies, una encuestadora republicana | M3 Strategies，一家共和党背景的民调公司 | M3 Strategies, republikańska firma sondażowa
Chicago Policy Center | Chicago Policy Center | Chicago Policy Center（政策研究机构） | Chicago Policy Center
About 4 points either way | Unos 4 puntos hacia arriba o hacia abajo | 上下约4个百分点 | Około 4 punktów w obie strony
413 or 488 voters. Two write-ups disagree. | 413 o 488 votantes. Dos artículos no coinciden. | 413名或488名选民，两篇报道说法不一。 | 413 lub 488 wyborców. Dwa artykuły podają różne liczby.
We couldn’t find it. It’s usually 4 to 5 points for a poll this size. | No lo encontramos. Para una encuesta de este tamaño suele ser de 4 a 5 puntos. | 我们没有找到。这种规模的民调通常为4到5个百分点。 | Nie znaleźliśmy go. Przy sondażu tej wielkości to zwykle 4–5 punktów.
About 4 points for all 1,108 adults asked. Not given for voters alone. | Unos 4 puntos para los 1,108 adultos encuestados. No se publicó solo para votantes. | 全部1,108名受访成年人约4个百分点，未单独公布选民部分的数字。 | Około 4 punktów dla wszystkich 1108 pytanych dorosłych. Dla samych wyborców nie podano.
How much should you trust a poll? | ¿Cuánto confiar en una encuesta? | 民调有多可信？ | Na ile ufać sondażom?
Polls this early can miss. At this point in the 2023 race, one had Brandon Johnson at 3%. He won. | Las encuestas tan tempranas pueden fallar. A estas alturas de la contienda de 2023, una le daba 3% a Brandon Johnson. Ganó. | 这么早的民调可能不准。2023年选举同一时期，有一项民调显示布兰登·约翰逊只有3%的支持率，而他最终胜选。 | Tak wczesne sondaże bywają mylne. Na tym etapie wyścigu w 2023 r. jeden dawał Brandonowi Johnsonowi 3%. Wygrał.
Polls not included | Encuestas que no incluimos | 未收录的民调 | Sondaże, które pominęliśmy
M3 Strategies asked 475 public employees, not voters across the city. | M3 Strategies preguntó a 475 empleados públicos, no a votantes de toda la ciudad. | M3 Strategies调查的是475名公职人员，而不是全市选民。 | M3 Strategies pytało 475 pracowników publicznych, a nie wyborców z całego miasta.
NORC asked 1,194 adults how they feel about the candidates, not whom they’d pick. | NORC preguntó a 1,194 adultos qué opinan de los candidatos, no a quién elegirían. | NORC询问1,194名成年人对候选人的看法，而没有问会选谁。 | NORC pytał 1194 dorosłych, co sądzą o kandydatach, a nie kogo by wybrali.
Suffolk University and the Tribune asked 500 adults the same kind of question. | La Universidad de Suffolk y el Tribune hicieron a 500 adultos el mismo tipo de pregunta. | 萨福克大学与《论坛报》向500名成年人提出了同类问题。 | Suffolk University i „Tribune” zadały 500 dorosłym podobne pytanie.
Victory Research asked 800 likely voters about two people only. Maria Pappas’s campaign paid for it. | Victory Research preguntó a 800 votantes probables solo por dos personas. La pagó la campaña de Maria Pappas. | Victory Research只就两个人询问了800名可能投票的选民，由玛丽亚·帕帕斯的竞选团队出资。 | Victory Research pytało 800 prawdopodobnych wyborców tylko o dwie osoby. Zapłaciła kampania Marii Pappas.
M3 Strategies asked 696 likely voters, before anyone had filed to run. | M3 Strategies preguntó a 696 votantes probables, antes de que nadie se inscribiera. | M3 Strategies调查了696名可能投票的选民，当时还没有人登记参选。 | M3 Strategies pytało 696 prawdopodobnych wyborców, zanim ktokolwiek się zgłosił.
We found these on a list kept by | Las encontramos en una lista de | 这些民调来自以下网站的列表： | Znaleźliśmy je na liście serwisu
and in news reports. We don’t average polls. | y en las noticias. No promediamos encuestas. | 以及新闻报道。我们不计算民调平均值。 | i w mediach. Nie uśredniamy sondaży.
Second choices look different. | Las segundas opciones cambian el panorama. | 第二选择的情况有所不同。 | Drugi wybór wygląda inaczej.
The 679 voters who named someone were also asked for a backup. In a runoff, those votes are up for grabs. | A los 679 votantes que nombraron a alguien también se les pidió otra opción. En una segunda vuelta, esos votos están en juego. | 679名说出首选的选民还被问及备选。若进入决选，这些票就有待争取。 | 679 wyborców, którzy kogoś wskazali, zapytano też o drugi wybór. W drugiej turze o te głosy będzie walka.
A second pollster finds the same top two. | Otra encuestadora encuentra a los mismos dos primeros. | 另一家机构的民调，前两名相同。 | Drugi ośrodek wskazuje tę samą pierwszą dwójkę.
Its write-ups don’t give the margin of error, so small gaps here may not mean much. | Los artículos sobre ella no dan el margen de error, así que las diferencias pequeñas quizá no digan mucho. | 相关报道没有给出误差范围，因此小的差距未必有意义。 | Artykuły o nim nie podają marginesu błędu, więc małe różnice mogą niewiele znaczyć.
The others are lumped together in the write-up. | El artículo agrupa a los demás. | 报道把其余的人合并计算。 | Pozostałych artykuł podaje łącznie.
In September, a third of voters weren’t sure. | En septiembre, un tercio de los votantes no sabía. | 9月时，三分之一的选民还不确定。 | We wrześniu jedna trzecia wyborców była niezdecydowana.
This was before the ballot was set. It asked about two people who aren’t on it, and not about five who are. | Fue antes de que se definiera la boleta. Preguntó por dos personas que no están en ella y no por cinco que sí. | 当时选票尚未确定。它问到两位不在选票上的人，却没有问到选票上的五位。 | To było przed ustaleniem karty do głosowania. Pytano o dwie osoby, których na niej nie ma, a nie pytano o pięć, które są.
Not asked about: | No se preguntó por: | 未问及： | Nie pytano o:
Manufacturing forum | Foro sobre manufactura | 制造业论坛 | Debata o przemyśle
UChicago, WBEZ and Sun-Times debate | Debate de UChicago, WBEZ y el Sun-Times | 芝加哥大学、WBEZ和《太阳时报》辩论 | Debata UChicago, WBEZ i „Sun-Times”
WTTW forum | Foro de WTTW | WTTW论坛 | Debata w WTTW
WCPT and Columbia College forum | Foro de WCPT y Columbia College | WCPT与哥伦比亚学院论坛 | Debata WCPT i Columbia College
10 a.m. to noon | De 10 a. m. a mediodía | 上午10点至中午12点 | 10:00–12:00
6 to 7:30 p.m. | De 6 a 7:30 p. m. | 晚上6点至7点半 | 18:00–19:30
8 to 10 p.m. | De 8 a 10 p. m. | 晚上8点至10点 | 20:00–22:00
1 to 3 p.m. | De 1 a 3 p. m. | 下午1点至3点 | 13:00–15:00
Five invited | Cinco invitados | 邀请五人 | Pięcioro zaproszonych
All candidates | Todos los candidatos | 全体候选人 | Wszyscy kandydaci
Tomorrow | Mañana | 明天 | Jutro
Nine candidates on schools, crime, housing and more | Nueve candidatos hablan de escuelas, crimen, vivienda y más | 九位候选人谈学校、治安、住房等议题 | Dziewięcioro kandydatów o szkołach, przestępczości, mieszkaniach i nie tylko
See spending | Ver en qué se ha gastado | 查看支出情况 | Zobacz wydatki
The polls are the ones that asked Chicago voters whom they’d pick for mayor since people began running. Percentages are rounded. We work out the margin for each number from the one the pollster published, which is for a number near 50%. | Las encuestas son las que preguntaron a votantes de Chicago a quién elegirían para la alcaldía desde que empezó la contienda. Los porcentajes están redondeados. Calculamos el margen de cada cifra a partir del que publicó la encuestadora, que es para una cifra cercana al 50%. | 所列民调均为竞选开始后询问芝加哥选民会选谁当市长的调查。百分比已四舍五入。每个数字的误差范围由我们根据民调机构公布的误差推算，公布值适用于接近50%的数字。 | Pokazujemy sondaże, w których od początku kampanii pytano wyborców z Chicago, kogo wybraliby na burmistrza. Procenty są zaokrąglone. Margines dla każdej liczby wyliczamy z podanego przez ośrodek, który dotyczy wyniku bliskiego 50%.
Money left | Dinero restante | 剩余资金 | Pozostałe pieniądze
In the latest poll that asked about all 14 | En la última encuesta que preguntó por los 14 | 最近一次涵盖全部14人的民调 | W najnowszym sondażu o całej 14
See the polls | Ver las encuestas | 查看民调 | Zobacz sondaże
› Debates | › Debates | › 辩论 | › Debaty
Debates and forums | Debates y foros | 辩论与论坛 | Debaty i spotkania
Upcoming events, and what candidates have said at past ones. | Cuándo verlos y qué han dicho hasta ahora. | 何时观看，以及他们至今说过什么。 | Kiedy oglądać i co dotąd powiedzieli.
Five speakers on a stage in front of an audience | Cinco oradores en un escenario frente al público | 五位发言人站在台上，面对观众 | Pięcioro mówców na scenie przed publicznością
Coming up | Próximos | 即将举行 | Wkrótce
Thurs. | Jue. | 周四 | czw.
Mon. | Lun. | 周一 | pon.
Time | Hora | 时间 | Godzina
Who | Quiénes | 人员 | Kto
Watch | Verlo | 观看 | Gdzie oglądać
Candidates not named yet | Aún no se anuncian los candidatos | 候选人名单尚未公布 | Kandydatów jeszcze nie podano
mHUB, 1623 W. Fulton St. | mHUB, 1623 W. Fulton St. | mHUB，1623 W. Fulton St. | mHUB, 1623 W. Fulton St.
In person, with a ticket | En persona, con boleto | 持票到场 | Na miejscu, z biletem
Add to my calendar | Agregar a mi calendario | 添加到我的日历 | Dodaj do kalendarza
Get tickets | Conseguir boletos | 获取门票 | Zdobądź bilety
Five invited: Kelly, Giannoulias, Quigley, Johnson and Mendoza. The hosts picked them mostly by money raised. | Cinco invitados: Kelly, Giannoulias, Quigley, Johnson y Mendoza. Los organizadores los eligieron sobre todo por el dinero recaudado. | 邀请五人：Kelly、Giannoulias、Quigley、Johnson和Mendoza。主办方主要依据筹款金额挑选。 | Pięcioro zaproszonych: Kelly, Giannoulias, Quigley, Johnson i Mendoza. Organizatorzy wybrali ich głównie według zebranych pieniędzy.
International House, 1414 E. 59th St. Seats are full. | International House, 1414 E. 59th St. Ya no hay asientos. | International House，1414 E. 59th St.，座位已满。 | International House, 1414 E. 59th St. Brak wolnych miejsc.
WBEZ 91.5 FM, or the Sun-Times on YouTube | WBEZ 91.5 FM o el Sun-Times en YouTube | WBEZ 91.5 FM，或《太阳时报》YouTube频道 | WBEZ 91.5 FM albo „Sun-Times” na YouTubie
See the event | Ver el evento | 查看活动 | Zobacz wydarzenie
Everyone on the ballot | Todos los que están en la boleta | 选票上的所有人 | Wszyscy z karty do głosowania
WTTW’s studio | El estudio de WTTW | WTTW演播室 | Studio WTTW
WTTW, wttw.com, YouTube or Facebook | WTTW, wttw.com, YouTube o Facebook | WTTW、wttw.com、YouTube或Facebook | WTTW, wttw.com, YouTube lub Facebook
Columbia College, 754 S. Wabash Ave. | Columbia College, 754 S. Wabash Ave. | 哥伦比亚学院，754 S. Wabash Ave. | Columbia College, 754 S. Wabash Ave.
Free with a sign-up, or WCPT 820 AM | Gratis con registro, o por WCPT 820 AM | 免费，需报名；也可收听WCPT 820 AM | Bezpłatnie po zapisaniu się albo WCPT 820 AM
Sign up | Registrarse | 报名 | Zapisz się
So far | Hasta ahora | 迄今 | Dotychczas
Ten of the candidates met at Temple Sholom in Lake View. The Sun-Times reported what these nine said. | Diez de los candidatos se reunieron en Temple Sholom, en Lake View. El Sun-Times publicó lo que dijeron estos nueve. | 十位候选人在湖景区的Temple Sholom同台。《太阳时报》报道了以下九人的发言。 | Dziesięcioro kandydatów spotkało się w Temple Sholom w Lake View. „Sun-Times” opisał wypowiedzi tych dziewięciorga.
Keep them open. “I want to fill the schools.” | Mantenerlas abiertas. “Quiero llenar las escuelas”. | 保留学校。“我想让学校坐满学生。” | Nie zamykać. „Chcę zapełnić szkoły”.
Close schools with few students. Renovate or build others that also work like rec centers. | Cerrar escuelas con pocos alumnos. Renovar o construir otras que también funcionen como centros recreativos. | 关闭学生少的学校，翻修或新建兼具活动中心功能的学校。 | Zamknąć szkoły z małą liczbą uczniów. Odnowić lub zbudować inne, działające też jak ośrodki rekreacji.
More school choice, with more public money for private schools. | Más opciones de escuela, con más dinero público para escuelas privadas. | 扩大择校，让更多公款流向私立学校。 | Większy wybór szkół i więcej publicznych pieniędzy dla prywatnych.
Crime | Crimen | 治安 | Przestępczość
Add 1,000 police officers. | Sumar 1,000 policías. | 增加1,000名警察。 | Dodać 1000 policjantów.
There’s no simple fix, such as hiring more officers. | No hay una solución simple, como contratar más policías. | 没有简单的解决办法，光靠多招警察不行。 | Nie ma prostego rozwiązania, takiego jak zatrudnienie większej liczby policjantów.
Build 50,000 affordable homes in neighborhoods that need them. | Construir 50,000 viviendas asequibles en los barrios que las necesitan. | 在有需要的社区建5万套可负担住房。 | Zbudować 50 000 dostępnych cenowo mieszkań w dzielnicach, które ich potrzebują.
City money | Dinero de la ciudad | 市财政 | Pieniądze miasta
Give the City Council its own budget office, like the one Congress has. | Darle al Concejo Municipal su propia oficina de presupuesto, como la del Congreso. | 让市议会拥有自己的预算办公室，就像国会那样。 | Dać Radzie Miasta własne biuro budżetowe, takie jak ma Kongres.
Start a basic income for the city. | Crear un ingreso básico para la ciudad. | 在全市推行基本收入。 | Wprowadzić w mieście dochód podstawowy.
Antisemitism | Antisemitismo | 反犹主义 | Antysemityzm
Redo the city’s report on it, which she called incomplete. | Rehacer el informe de la ciudad sobre el tema, que llamó incompleto. | 重做市政府的相关报告，她认为原报告不完整。 | Opracować na nowo raport miasta na ten temat, który nazwała niepełnym.
Why them | Por qué ellos | 为何选他们 | Dlaczego oni
Years as a lobbyist taught him to bring sides together. | Sus años como cabildero le enseñaron a unir a las partes. | 多年游说经历让他学会协调各方。 | Lata pracy lobbysty nauczyły go godzić strony.
Two mayors, Emanuel and Lightfoot, gave him city jobs. | Dos alcaldes, Emanuel y Lightfoot, le dieron cargos en la ciudad. | Emanuel和Lightfoot两任市长都曾委任他担任市政职务。 | Dwoje burmistrzów, Emanuel i Lightfoot, powierzyło mu miejskie stanowiska.
He spent 20 years on the City Council. | Pasó 20 años en el Concejo Municipal. | 他曾任市议员20年。 | Przez 20 lat był radnym.
was at a town hall on the budget. | ~ estaba en una reunión pública sobre el presupuesto. | 当时在参加预算市民会议。 | ~ był na spotkaniu z mieszkańcami o budżecie.
wasn’t there either. | ~ tampoco estuvo. | 也没有出席。 | ~ też nie przyszedł.
Issues without a stated position | Lo que aún no hemos oído | 我们还没听到的 | Czego jeszcze nie usłyszeliśmy
We couldn’t find a breakdown for the other 12. | No encontramos un desglose de los otros 12. | 我们没有找到其余12人的支出明细。 | Nie znaleźliśmy podziału wydatków pozostałych 12 osób.
We read their sites, interviews and questionnaires through Dec. 26. Tap an issue for what the others said. | Leímos sus sitios, entrevistas y cuestionarios hasta el 26 de diciembre. Toca un tema para ver qué dijeron los demás. | 我们查阅了截至12月26日的网站、采访和问卷。点击议题，查看其他人的说法。 | Przeczytaliśmy ich strony, wywiady i ankiety do 26 grudnia. Dotknij tematu, aby zobaczyć, co powiedzieli pozostali.
Dates, times and guests come from each host’s own page, last read Dec. 26, 2026. Confirm details with the host before attending. | Las fechas, horas e invitados vienen de la página de cada organizador, leída el 26 de diciembre de 2026. Los planes cambian, así que confirma antes de ir. | 日期、时间和嘉宾来自各主办方的页面，最后查阅于2026年12月26日。安排可能变动，出发前请确认。 | Daty, godziny i goście pochodzą ze stron organizatorów, odczytanych 26 grudnia 2026 r. Plany się zmieniają, więc sprawdź przed wyjściem.
What people said comes from news reports, in our words. We’ll add each debate after it happens. We don’t say who won. | Lo que dijeron viene de las noticias, con nuestras palabras. Agregaremos cada debate después de que ocurra. No decimos quién ganó. | 发言内容来自新闻报道，由我们转述。每场辩论结束后会补充进来。我们不评判胜负。 | Wypowiedzi pochodzą z mediów i są podane naszymi słowami. Każdą debatę dodamy po jej zakończeniu. Nie piszemy, kto wygrał.
Donors to each campaign, and how the money has been spent. | Quién dio a cada campaña y cuánto se ha gastado. | 谁捐给了各个竞选团队，以及花了多少。 | Kto wpłacił na każdą kampanię i ile wydano.
Campaign money | Dinero de campaña | 竞选资金 | Pieniądze kampanii
What’s been spent | Lo que se ha gastado | 支出情况 | Ile wydano
What to show | Qué mostrar | 显示内容 | Co pokazać
Spent so far | Gastado hasta ahora | 已支出 | Dotychczas wydane
Owed | Deudas | 欠款 | Długi
How it was spent | En qué se gastó | 钱花在哪里 | Na co poszły
spent $5.7 million from July to September, mostly on TV ads | ~ gastó $5.7 millones de julio a septiembre, sobre todo en anuncios de TV | 7月至9月花了570万美元，主要用于电视广告 | ~: 5,7 mln dol. wydane od lipca do września, głównie na reklamy w telewizji
spent most of his in those months on consultants for his field campaign, which contacts voters in person. About $25,000 went to online ads and video | ~ gastó en esos meses la mayor parte en asesores para su trabajo de calle, la gente que habla con los votantes en persona. Unos $25,000 fueron a anuncios y videos en línea | 同期的大部分支出用于基层动员顾问，即当面接触选民的团队；约2.5万美元用于网络广告和视频 | ~ wydał w tych miesiącach większość na doradców od pracy w terenie, czyli ludzi, którzy spotykają się z wyborcami. Około 25 000 dol. poszło na reklamy i filmy w internecie
Outside groups | Grupos externos | 外部团体 | Grupy zewnętrzne
. We found nothing for or against anyone else. | . No encontramos nada a favor ni en contra de nadie más. | 。没有发现支持或反对其他人的支出。 | . Nie znaleźliśmy wydatków za nikim innym ani przeciw nikomu innemu.
We couldn’t find a breakdown for the other 12. The next reports are due Jan. 15. | No encontramos un desglose de los otros 12. Los próximos informes deben entregarse el 15 de enero. | 我们没有找到其余12人的支出明细。下一批报告应于1月15日提交。 | Nie znaleźliśmy podziału wydatków pozostałych 12 osób. Następne sprawozdania mają termin 15 stycznia.
What’s been spent, what’s left and what’s owed come from the state’s quarterly reports, as read by the Institute for the Public Good. Spending starts after the 2023 election for mayor, so for some it includes running for or holding another office. | Lo gastado, lo que queda y lo que se debe vienen de los informes trimestrales del estado, leídos por el Institute for the Public Good. El gasto empieza después de la elección de alcalde de 2023, así que para algunos incluye postularse a otro cargo o ejercerlo. | 支出、余额和欠款来自提交给州政府的季度报告，由Institute for the Public Good整理。支出从2023年市长选举之后算起，因此部分人的数字包含竞选或担任其他公职的开支。 | Wydatki, stan konta i długi pochodzą z kwartalnych sprawozdań stanowych, odczytanych przez Institute for the Public Good. Wydatki liczymy od wyborów burmistrza w 2023 r., więc u niektórych obejmują też kampanię na inny urząd lub jego pełnienie.
. Money raised since then isn’t in here. | . No incluye el dinero recaudado desde entonces. | 。之后筹得的资金未计入。 | . Nie ma tu pieniędzy zebranych później.
Nothing owed: | Sin deudas: | 没有欠款： | Bez długów:
''')
ISSUE = rows('''
water and air | agua y aire | 水与空气 | wody i powietrza
immigration | inmigración | 移民 | imigracji
pensions | pensiones | 养老金 | emerytur
the CTA | la CTA | CTA公共交通 | CTA
mental health | salud mental | 心理健康 | zdrowia psychicznego
police | policía | 警察 | policji
jobs | empleo | 就业 | pracy
housing | vivienda | 住房 | mieszkań
schools | escuelas | 学校 | szkół
taxes | impuestos | 税收 | podatków
''')
R = [
  Q('{#} of voters aren’t sure yet. If no one tops 50% on Feb. 23, the top two go to a runoff.', 'El {1} de los votantes aún no sabe. Si nadie supera el 50% el 23 de febrero, los dos primeros van a una segunda vuelta.', '{1}的选民还不确定。如果2月23日无人过半，得票前两名将进入决选。', '{1} wyborców jeszcze nie wie. Jeśli 23 lutego nikt nie przekroczy 50%, dwoje najlepszych przejdzie do drugiej tury.'),
  Q('{#} likely voters', '{1} votantes probables', '{1}名可能投票的选民', 'Prawdopodobni wyborcy: {1}'), [r'^(\d+) others$', 'Otros $1', '其他$1人', 'Pozostali ($1)'], [r'^In (\d+) days$', 'En $1 días', '$1天后', 'Za $1 dni'],
  Q('What they said on {}', 'Lo que dijeron el {1}', '他们在{1}说了什么', 'Co powiedzieli {1}'), [r'^(\d+) of 14$', '$1 de 14', '14人中$1人', '$1 z 14'],
  Q('Spent {} and had {} left on {}', 'Gastó {1} y le quedaban {2} el {3}', '已支出{1}，截至{3}剩余{2}', 'Wydano {1}, na koncie zostało {2} ({3})'), [r'^On (.+ \d+)$', 'Al [[$1]]', '截至[[$1]]', 'Stan na [[$1]]'],
  Q('has {} left. The other {#} have {} between them.', ' tiene {1}. Los otros {2} suman {3}.', '还剩{1}，其余{2}人合计{3}。', ' – zostało {1}. Pozostałych {2} ma łącznie {3}.'), Q('has {} left, the most of the 14.', ' tiene {1}, más que nadie.', '还剩{1}，14人中最多。', ' – zostało {1}, najwięcej z 14 osób.'),
  Q('has spent the most, {}.', ' es quien más ha gastado: {1}.', '支出最多，共{1}。', ' – najwięcej wydane: {1}.'), Q('is next with {}.', ' le sigue con {1}.', '其次，{1}。', ' – następny wynik: {1}.'),
  Q('{#} of the 14 campaigns owe money.', '{1} de las 14 campañas deben dinero.', '14个竞选团队中有{1}个欠款。', 'Długi ma {1} z 14 kampanii.'), Q('’s owes the most, {}.', ': la que más debe, {1}.', '的团队欠款最多，共{1}。', ' – największy dług, {1}.'),
  Q('have spent {} to help', 'han gastado {1} para ayudar a', '已花费{1}支持', 'wydały {1}, aby pomóc'), Q('have spent {} against', 'han gastado {1} contra', '已花费{1}反对', 'wydały {1} przeciw'),
  Q('These numbers run through {}, or {} for', 'Estas cifras llegan hasta el {1}, o hasta el {2} en el caso de', '数据截至{1}，以下人员截至{2}：', 'Dane do {1}, a do {2} w przypadku:'), Q('These numbers run through {}. Money raised since then isn’t in here.', 'Estas cifras llegan hasta el {1}. No incluye el dinero recaudado desde entonces.', '数据截至{1}，之后筹得的资金未计入。', 'Dane do {1}. Nie ma tu pieniędzy zebranych później.'),
] + [Q(f'On {k}, we found nothing from {{#}} of the 14. Each bar shows how many of them we found no plan or position from.', f'Sobre {es}, no encontramos nada de {{1}} de los 14. Cada barra muestra de cuántos no encontramos ni plan ni postura.', f'关于{zh}，14人中有{{1}}人我们没有找到任何说法。每条横条表示有多少人没有可查的计划或立场。', f'W sprawie {pl} nie znaleźliśmy nic od {{1}} z 14 osób. Każdy pasek pokazuje, od ilu osób nie znaleźliśmy planu ani stanowiska.') for k, (es, zh, pl) in ISSUE.items()]
