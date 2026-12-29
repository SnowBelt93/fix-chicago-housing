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
Fourteen people are on the ballot. Here’s who they are, what they’d do and who’s behind them. | Catorce personas están en la boleta. Aquí verás quiénes son, qué harían y quién las apoya. | 选票上有十四人。这里介绍他们是谁、会做什么、谁支持他们。 | Na karcie jest czternaście osób. Zobacz, kim są, co by zrobiły i kto je popiera.
Running as write-ins | Candidatos por escrito | 自填候选人 | Kandydaci dopisywani
These names won’t be printed. To vote for one, write it on the blank line under Mayor. | Estos nombres no aparecerán impresos. Para votar por uno, escríbelo en la línea en blanco bajo Alcalde. | 这些名字不会印在选票上。要投给其中一人，请在“市长”下方的空白行写上姓名。 | Tych nazwisk nie będzie na karcie. Aby zagłosować na jedną z tych osób, wpisz jej nazwisko w pustej linii pod „Mayor”.
A write-in vote only counts if that person filed with the elections board by Dec. 24. The board hasn’t posted who did. | Un voto por escrito solo cuenta si esa persona se registró ante la junta electoral antes del 24 de diciembre. La junta no ha publicado quiénes lo hicieron. | 只有在12月24日前向选举委员会登记的人，自填选票才算数。委员会尚未公布名单。 | Głos na dopisaną osobę liczy się tylko, jeśli zgłosiła się ona do komisji wyborczej do 24 grudnia. Komisja nie podała jeszcze, kto to zrobił.
We list a write-in when their campaign, their own site or a news report says they’re running as one, as of Dec. 29, 2026. | Incluimos a un candidato por escrito cuando su campaña, su sitio o una noticia dice que lo es, al 29 de diciembre de 2026. | 截至2026年12月29日，只要竞选团队、本人网站或新闻报道称其为自填候选人，我们就会列出。 | Podajemy kandydata dopisywanego, gdy mówi o tym jego sztab, jego strona lub media, stan na 29 grudnia 2026.
We haven’t looked into their backgrounds or plans. | No hemos investigado su trayectoria ni sus planes. | 我们没有查证他们的背景或计划。 | Nie sprawdzaliśmy ich życiorysów ani planów.
Who’s a write-in | Quién es candidato por escrito | 谁是自填候选人 | Kto jest dopisywany
''')
R = [
  Q('up {#}% since 2019', '{1}% más que en 2019', '比2019年增加{1}%', 'o {1}% więcej niż w 2019'),
  Q('down {#}% since 2019', '{1}% menos que en 2019', '比2019年减少{1}%', 'o {1}% mniej niż w 2019'),
  Q('More people biking were seriously hurt in {#} than in any year since at least 2019', 'En {1} resultaron gravemente heridas más personas en bicicleta que en cualquier otro año desde al menos 2019', '{1}年骑车受重伤的人数是至少2019年以来最多的', 'W {1} ciężko rannych zostało więcej rowerzystów niż w którymkolwiek roku co najmniej od 2019'),
  Q('People seriously hurt each year. {#} runs through {}.', 'Personas gravemente heridas cada año. {1} llega hasta el {2}.', '每年重伤人数。{1}年截至{2}。', 'Ciężko ranni w każdym roku. {1} obejmuje dane do {2}.'),
]
