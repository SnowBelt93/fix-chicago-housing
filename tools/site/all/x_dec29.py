"""Dec. 29: crashes by how people were getting around, write-in candidates."""
from i18n_re import rows, Q
T = rows('''
Who gets seriously hurt | Quién resulta gravemente herido | 哪些人受重伤 | Kto odnosi ciężkie obrażenia
Walking | A pie | 步行 | Pieszo
Biking | En bicicleta | 骑自行车 | Na rowerze
On a motorcycle | En moto | 骑摩托车 | Na motocyklu
In a car | En auto | 乘坐汽车 | W samochodzie
Everyone | Todos | 所有人 | Wszyscy
How people were getting around | Cómo se movía la gente | 人们的出行方式 | Jak poruszali się ludzie
No one in these 12 months | Nadie en estos 12 meses | 这12个月内没有人 | Nikt w ciągu tych 12 miesięcy
People killed, by how they were getting around | Personas muertas, según cómo se movían | 按出行方式统计的死亡人数 | Zabici według sposobu poruszania się
People seriously hurt, by how they were getting around | Heridos graves, según cómo se movían | 按出行方式统计的重伤人数 | Ciężko ranni według sposobu poruszania się
More people biking have been seriously hurt this year than in any year since at least 2019 | Este año han resultado gravemente heridas más personas en bicicleta que en cualquier otro desde al menos 2019 | 今年骑车受重伤的人数是至少2019年以来最多的 | W tym roku ciężko rannych zostało więcej rowerzystów niż w którymkolwiek roku co najmniej od 2019
Fewer people walking or in cars are seriously hurt than in 2019. These are counts, so more people riding would raise them too. | Hay menos heridos graves a pie o en auto que en 2019. Son conteos, así que también subirían si más gente anduviera en bicicleta. | 步行和乘车受重伤的人数都少于2019年。这些是人数统计，骑行的人变多也会使数字上升。 | Mniej pieszych i osób w samochodach odnosi ciężkie obrażenia niż w 2019. To liczby osób, więc rosną też, gdy więcej ludzi jeździ.
“In a car” includes trucks, vans and buses, and “On a motorcycle” includes mopeds. | “En auto” incluye camiones, camionetas y autobuses, y “En moto” incluye ciclomotores. | “乘坐汽车”包括卡车、厢式车和公交车，“骑摩托车”包括轻便摩托车。 | „W samochodzie” obejmuje też ciężarówki, furgonetki i autobusy, a „Na motocyklu” także motorowery.
The few people on scooters or in wheelchairs count in the totals and under Everyone on the map. | Las pocas personas en patineta eléctrica o silla de ruedas cuentan en los totales y en “Todos” en el mapa. | 少数使用滑板车或轮椅的人计入总数，并在地图的“所有人”中显示。 | Nieliczne osoby na hulajnogach lub wózkach inwalidzkich są w sumach i na mapie pod „Wszyscy”.
Fourteen candidates are on the ballot. Compare their backgrounds, plans, endorsements and funding. | Catorce personas están en la boleta. Aquí verás quiénes son, qué harían y quién las apoya. | 选票上有十四人。这里介绍他们是谁、会做什么、谁支持他们。 | Na karcie jest czternaście osób. Zobacz, kim są, co by zrobiły i kto je popiera.
Running as write-ins | Candidatos por escrito | 自填候选人 | Kandydaci dopisywani
These names won’t be printed. To vote for one, write it on the blank line under Mayor. | Estos nombres no aparecerán impresos. Para votar por uno, escríbelo en la línea en blanco bajo Alcalde. | 这些名字不会印在选票上。要投给其中一人，请在“市长”下方的空白行写上姓名。 | Tych nazwisk nie będzie na karcie. Aby zagłosować na jedną z tych osób, wpisz jej nazwisko w pustej linii pod „Mayor”.
A write-in vote only counts if that person filed with the elections board by Dec. 24. The board hasn’t posted who did. | Un voto por escrito solo cuenta si esa persona se registró ante la junta electoral antes del 24 de diciembre. La junta no ha publicado quiénes lo hicieron. | 只有在12月24日前向选举委员会登记的人，自填选票才算数。委员会尚未公布名单。 | Głos na dopisaną osobę liczy się tylko, jeśli zgłosiła się ona do komisji wyborczej do 24 grudnia. Komisja nie podała jeszcze, kto to zrobił.
We list a write-in when their campaign, their own site or a news report says they’re running as one, as of Dec. 29, 2026. | Incluimos a un candidato por escrito cuando su campaña, su sitio o una noticia dice que lo es, al 29 de diciembre de 2026. | 截至2026年12月29日，只要竞选团队、本人网站或新闻报道称其为自填候选人，我们就会列出。 | Podajemy kandydata dopisywanego, gdy mówi o tym jego sztab, jego strona lub media, stan na 29 grudnia 2026.
We haven’t looked into their backgrounds or plans. | No hemos investigado su trayectoria ni sus planes. | 我们没有查证他们的背景或计划。 | Nie sprawdzaliśmy ich życiorysów ani planów.
Write-in candidates | Quién es candidato por escrito | 谁是自填候选人 | Kto jest dopisywany
A compromise is up for a vote on the last day to pass one | Un acuerdo se somete a votación el último día para aprobarlo | 折中方案在最后期限当天付诸表决 | Kompromis trafia pod głosowanie w ostatnim możliwym dniu
A compromise is up for a vote on the last day to pass one. | Un acuerdo se somete a votación el último día para aprobarlo. | 折中方案在最后期限当天付诸表决。 | Kompromis trafia pod głosowanie w ostatnim możliwym dniu.
The City Council has a compromise to vote on, and Dec. 29 is the last day to pass a budget. | El Concejo tiene un acuerdo que votar, y el 29 de diciembre es el último día para aprobar un presupuesto. | 市议会将表决一项折中方案，12月29日是通过预算的最后一天。 | Rada Miasta ma kompromis do przegłosowania, a 29 grudnia to ostatni dzień na uchwalenie budżetu.
See what’s in it | Mira qué incluye | 查看内容 | Zobacz, co zawiera
on Dec. 29 to take up the compromise right away | el 29 de diciembre para tratar el acuerdo de inmediato | 12月29日表决立即审议折中方案 | 29 grudnia za natychmiastowym zajęciem się kompromisem
The compromise | El acuerdo | 折中方案 | Kompromis
No higher tax on most trips. Trips to or from the airports and McCormick Place go from $5 to $7 | Sin aumento en la mayoría de los viajes. Los viajes a o desde los aeropuertos y McCormick Place suben de $5 a $7 | 大多数行程不加税。往返机场和McCormick Place的行程从5美元涨到7美元 | Bez wyższego podatku od większości kursów. Kursy na lotniska i do McCormick Place oraz z powrotem drożeją z 5 do 7 dol.
Empty lots | Lotes baldíos | 空置地块 | Puste działki
New taxes on vacant property, about $26.1 million | Nuevos impuestos a propiedades vacías, unos $26.1 millones | 对空置房产征收新税，约2610万美元 | Nowe podatki od pustostanów, ok. 26,1 mln dol.
A tax of $2,500 a lot | Un impuesto de $2,500 por lote | 每块地2500美元的税 | Podatek 2500 dol. od działki
Other taxes | Otros impuestos | 其他税 | Inne podatki
No package tax. Amusement tax up from 9% to 10% for two years, 2% more on short-term rentals and $1.75 a pouch on nicotine | Sin impuesto a paquetes. El impuesto a espectáculos sube del 9% al 10% por dos años, 2% más en alquileres cortos y $1.75 por bolsita de nicotina | 不征包裹税。娱乐税两年内从9%升至10%，短租加征2%，尼古丁袋每袋1.75美元 | Bez podatku od paczek. Podatek od rozrywki z 9% do 10% na dwa lata, 2% więcej od najmu krótkoterminowego i 1,75 dol. od saszetki nikotynowej
Homelessness | Personas sin hogar | 无家可归者服务 | Bezdomność
Adds $30.5 million | Agrega $30.5 millones | 增加3050万美元 | Dodaje 30,5 mln dol.
Adds $15.5 million | Agrega $15.5 millones | 增加1550万美元 | Dodaje 15,5 mln dol.
Violence prevention | Prevención de la violencia | 暴力预防 | Zapobieganie przemocy
Adds $4 million | Agrega $4 millones | 增加400万美元 | Dodaje 4 mln dol.
Adds $4.1 million | Agrega $4.1 millones | 增加410万美元 | Dodaje 4,1 mln dol.
Summer jobs | Empleos de verano | 暑期工作 | Praca wakacyjna
Adds $14 million | Agrega $14 millones | 增加1400万美元 | Dodaje 14 mln dol.
Leaves it out | No lo incluye | 未包括 | Pomija
No cuts, paid for with social media tax money the Mayor had set aside for mental health. Tech companies are suing over that tax | Sin recortes, pagado con el impuesto a redes sociales que el alcalde había reservado para salud mental. Empresas tecnológicas demandaron por ese impuesto | 不削减，资金来自市长原本留给心理健康服务的社交媒体税。科技公司正就该税提起诉讼 | Bez cięć, z podatku od mediów społecznościowych, który burmistrz przeznaczył na zdrowie psychiczne. Firmy technologiczne zaskarżyły ten podatek
City jobs | Empleos municipales | 市政岗位 | Etaty miejskie
Cuts 304 empty positions | Elimina 304 puestos vacantes | 削减304个空缺岗位 | Likwiduje 304 nieobsadzone etaty
A tax on package deliveries | Un impuesto a las entregas de paquetes | 对包裹配送征税 | Podatek od dostaw paczek
The Council votes 49–1 to take up a compromise right away. It’s the last day to pass a budget and avoid a shutdown | El Concejo vota 49–1 para tratar un acuerdo de inmediato. Es el último día para aprobar un presupuesto y evitar un cierre | 市议会以49比1决定立即审议折中方案。这是通过预算、避免停摆的最后一天 | Rada głosuje 49–1 za natychmiastowym zajęciem się kompromisem. To ostatni dzień na uchwalenie budżetu i uniknięcie paraliżu
We last checked early in the afternoon of Dec. 29, before any report of a final vote. | Revisamos por última vez la tarde del 29 de diciembre, antes de que se informara de una votación final. | 我们最后一次查看是在12月29日下午早些时候，当时尚无最终表决的报道。 | Ostatnio sprawdzaliśmy 29 grudnia wczesnym popołudniem, przed doniesieniami o ostatecznym głosowaniu.
The Mayor hadn’t said whether he’d sign it, veto it or let it take effect without his signature. | El alcalde no había dicho si lo firmaría, lo vetaría o dejaría que entrara en vigor sin su firma. | 市长尚未表示会签署、否决还是任其不经签署生效。 | Burmistrz nie powiedział, czy podpisze budżet, zawetuje go, czy pozwoli mu wejść w życie bez podpisu.
His office says the compromise leans too much on one-time money. | Su oficina dice que el acuerdo depende demasiado de dinero de una sola vez. | 市长办公室称折中方案过于依赖一次性资金。 | Jego biuro twierdzi, że kompromis za bardzo opiera się na jednorazowych pieniądzach.
The budget simulator still has the two plans from before the compromise | El simulador de presupuesto todavía tiene los dos planes anteriores al acuerdo | 预算模拟器仍是折中方案之前的两份计划 | Symulator budżetu nadal zawiera dwa plany sprzed kompromisu
The Mayor proposes the budget and the City Council passes it. | El alcalde propone el presupuesto y el Concejo lo aprueba. | 市长提出预算，市议会通过。 | Burmistrz proponuje budżet, a Rada Miasta go uchwala.
It takes 26 of the 50 alderpeople’s votes. | Hacen falta 26 de los 50 votos de los concejales. | 需要50名市议员中的26票。 | Potrzeba 26 z 50 głosów radnych.
Dollar figures are the ones each side or the outlets above gave. | Las cifras son las que dio cada parte o los medios citados arriba. | 金额由各方或上述媒体提供。 | Kwoty podały obie strony lub wymienione wyżej media.
''')
R = [
  Q('up {#}% since 2019', '{1}% más que en 2019', '比2019年增加{1}%', 'o {1}% więcej niż w 2019'),
  Q('down {#}% since 2019', '{1}% menos que en 2019', '比2019年减少{1}%', 'o {1}% mniej niż w 2019'),
  Q('More people biking were seriously hurt in {#} than in any year since at least 2019', 'En {1} resultaron gravemente heridas más personas en bicicleta que en cualquier otro año desde al menos 2019', '{1}年骑车受重伤的人数是至少2019年以来最多的', 'W {1} ciężko rannych zostało więcej rowerzystów niż w którymkolwiek roku co najmniej od 2019'),
  Q('People seriously hurt each year. {#} runs through {}.', 'Personas gravemente heridas cada año. {1} llega hasta el {2}.', '每年重伤人数。{1}年截至{2}。', 'Ciężko ranni w każdym roku. {1} obejmuje dane do {2}.'),
]
