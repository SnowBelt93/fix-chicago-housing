# Patterns for the review of Dec. 26, 2026 (exact texts are in x_aa_review.py).
import re
from x_aa_review import CK
def esc(s): return re.escape(s).replace('’', "[’']")
UNIT = {'No story is dated in the future and every link is secure': ('stories', 'noticias', '篇报道', 'artykułów'), 'Crashes left off the map for having no location are under 3%': ('people', 'personas', '人', 'osób'),
        'The map holds the same lots as the numbers': ('lots', 'lotes', '块地', 'działek'), 'No project is listed twice': ('projects', 'proyectos', '个项目', 'projektów')}
R = [['^' + esc(k) + ': ([\\d,]+) ' + u[0] + '$', CK[k][0] + ': $1 ' + u[1], CK[k][1] + '：$1 ' + u[2], CK[k][2] + ': $1 ' + u[3]] for k, u in UNIT.items()]
R += [['^' + esc(k) + ': (.+)$', v[0] + ': [[$1]]', v[1] + '：[[$1]]', v[2] + ': [[$1]]'] for k, v in CK.items()]
D = r'([A-Z][a-z]+\.? \d{1,2}, \d{4}|[A-Z][a-z]+\.? \d{4})'; N = r'([\d,.$MB]+)'
R += [
    ['^' + D + ':$', '[[$1]]:', '[[$1]]：', '[[$1]]:'], ['^(\\d{4}) to (\\d{4})$', '$1 a $2', '$1 至 $2', '$1–$2'],
    ['^([^·]+) · ([^·]+) · Shape Chicago$', '[[$1]] · [[$2]] · Shape Chicago', '[[$1]] · [[$2]] · Shape Chicago', '[[$1]] · [[$2]] · Shape Chicago'],
    ['^last updated ' + D + '$', 'última actualización, [[$1]]', '最后更新于[[$1]]', 'ostatnia zmiana [[$1]]'],
    ['^newest (?:permit )?' + D + '$', 'el más reciente, [[$1]]', '最新为[[$1]]', 'najnowsze [[$1]]'],
    ['^through ' + D + '$', 'hasta [[$1]]', '截至[[$1]]', 'do [[$1]]'],
    ['^checked ' + D + '$', 'revisado el [[$1]]', '核对于[[$1]]', 'sprawdzono [[$1]]'],
    ['^' + N + ' and ' + N + '$', '$1 y $2', '$1 与 $2', '$1 i $2'],
    ['^' + N + ' of ' + N + '$', '$1 de $2', '$2 之中的 $1', '$1 z $2'],
    ['^ours ' + N + ', Census ' + N + '$', 'la nuestra $1, la del Censo $2', '我们 $1，普查 $2', 'nasza $1, spis $2'],
    ['^' + N + ' of ' + N + ' exact, ' + N + ' homes against ' + N + '$', '$1 de $2 exactos, $3 viviendas contra $4', '$2 份中 $1 份完全一致，$3 套对 $4 套', '$1 z $2 dokładnie, $3 mieszkań wobec $4'],
    ['^wards ' + N + ', city ' + N + '$', 'distritos $1, ciudad $2', '选区 $1，全市 $2', 'okręgi $1, miasto $2'],
    ['^map ' + N + ', totals ' + N + '$', 'mapa $1, totales $2', '地图 $1，总数 $2', 'mapa $1, wyniki $2'],
    ['^' + N + ' dots$', '$1 puntos', '$1 个点', '$1 kropek'], 
    ['^' + N + ' zoning changes with a home count$', '$1 cambios de zonificación con número de viviendas', '$1 项有住房数的分区变更', '$1 zmian stref z liczbą mieszkań'],
    ['^' + N + ' came earlier and is not counted$', '$1 fue anterior y no se cuenta', '$1 份较早，未计入', '$1 było wcześniejsze i się nie liczy'],
    ['^' + N + ' came earlier and are not counted$', '$1 fueron anteriores y no se cuentan', '$1 份较早，未计入', '$1 było wcześniejszych i się nie liczą'],
    ['^' + N + ' ahead$', '$1 por venir', '还有 $1 场', '$1 przed nami'], ['^' + N + ' without$', '$1 sin dato', '$1 栋没有', '$1 bez liczby'],
    ['^' + N + ' months through ' + D + '$', '$1 meses hasta [[$2]]', '截至[[$2]]共 $1 个月', '$1 miesięcy do [[$2]]'],
    ['^' + N + ' ZIP codes$', '$1 códigos postales', '$1 个邮编', '$1 kodów'], ['^fewest ' + N + '$', 'el menor, $1', '最少 $1 笔', 'najmniej $1'],
    ['^federal ' + N + ', CTA ' + N + '$', 'federal $1, CTA $2', '联邦 $1，CTA $2', 'federalne $1, CTA $2'],
    ['^' + N + ' by this date, ' + N + ' in all of (\\d{4})$', '$1 a esta fecha, $2 en todo $3', '至此日 $1，$3 全年 $2', '$1 do tej daty, $2 w całym $3'],
    ['^' + N + ' crashes$', '$1 choques', '$1 起事故', '$1 wypadków'], ['^' + D + ' to ' + D + '$', '[[$1]] a [[$2]]', '[[$1]]至[[$2]]', '[[$1]] do [[$2]]'],
    ['^' + N + ' on the map$', '$1 en el mapa', '地图上 $1 人', '$1 na mapie'], 
    ['^owe ' + N + ' in all$', 'deben $1 en total', '共欠 $1', 'razem winne $1'],
    ['^funds[’\'] reports for (\\d{4}): ' + N + '; the city for (\\d{4}): ' + N + '$', 'informes de los fondos de $1: $2; la ciudad para $3: $4', '基金 $1 年报告：$2；市政府 $3 年：$4', 'raporty funduszy za $1: $2; miasto za $3: $4'],
    ['^' + N + ' of ' + N + ' bills$', '$1 de $2 proyectos de ley', '$2 项法案中的 $1 项', '$1 z $2 projektów'], 
    ['^' + N + ' programs, oldest ' + D + '$', '$1 programas, el más antiguo del [[$2]]', '$1 个项目，最早核对于[[$2]]', '$1 programów, najstarszy z [[$2]]'], 
    ['^(/progress/\\S*) shows today[’\']s numbers: (.+)$', '$1 muestra los números de hoy: $2', '$1 显示今天的数字：$2', '$1 pokazuje dzisiejsze liczby: $2'],
    # labels read out loud by screen readers, and short lines built from a name
    ['^How it[’\']s modeled: (.+)$', 'Cómo se calcula: [[$1]]', '如何建模：[[$1]]', 'Jak to liczymy: [[$1]]'],
    ['^(Would|Up to) (?:add )?\\+([\\d,]+) homes(?:, ([\\d,]+) affordable)?$', '+$2 viviendas', '+$2 套住房', '+$2 mieszkań'],
    ['^Would cost ([\\d,]+) homes Chicago builds anyway$', 'Costaría $1 viviendas que Chicago construye de todos modos', '会减少芝加哥原本就会建的 $1 套住房', 'Kosztowałoby $1 mieszkań, które Chicago i tak buduje'],
    ['^(.+) · (\\d+) areas$', '[[$1]] · $2 zonas', '[[$1]] · $2 个社区', '[[$1]] · $2 obszary'],
    ['^(\\d+) items$', '$1 elementos', '$1 项', '$1 pozycji'], ['^(\\d+) fl$', '$1 pisos', '$1 层', '$1 pięter'],
    ['^(\\d+) (?:of|/) 77 neighborhoods$', '$1 de 77 barrios', '77 个社区中的 $1 个', '$1 z 77 dzielnic'],
    ['^(North Side|Downtown|West Side|South Side) ([\\d,]+) \\((\\d+%)\\)$', '[[$1]] $2 ($3)', '[[$1]] $2（$3）', '[[$1]] $2 ($3)'],
    ['^today (\\d+%) · no change (\\d+%)$', 'hoy $1 · sin cambios $2', '今天 $1 · 不变 $2', 'dziś $1 · bez zmian $2'],
    ['^Your plan: (\\d+%) of pay$', 'Tu plan: $1 del sueldo', '你的方案：收入的 $1', 'Twój plan: $1 pensji'],
    ['^Where (.+) applies$', 'Dónde se aplica: [[$1]]', '适用范围：[[$1]]', 'Gdzie obowiązuje: [[$1]]'],
    ['^Take off (.+)$', 'Quitar: [[$1]]', '移除：[[$1]]', 'Usuń: [[$1]]'],
    ['^Hide (.+)$', 'Ocultar: [[$1]]', '隐藏：[[$1]]', 'Ukryj: [[$1]]'],
    ['^Grade (.)$', 'Calificación $1', '评级 $1', 'Ocena $1'],
    ['^(All funds|Main budget), (\\d{4}): (\\S+)$', '[[$1]], $2: $3', '[[$1]]，$2：$3', '[[$1]], $2: $3'],
    ['^A Chicago river bridge standing open: (\\d+%) of the gap is closed$', 'Un puente del río Chicago abierto: se ha cerrado $1 de la brecha', '芝加哥河上的一座开启桥：缺口已补上 $1', 'Otwarty most na rzece Chicago: zamknięto $1 luki'],
    ['^A Chicago river bridge, fully closed: the budget balances$', 'Un puente del río Chicago cerrado: el presupuesto cuadra', '芝加哥河上的桥已合拢：预算平衡', 'Zamknięty most na rzece Chicago: budżet się bilansuje'],
    ['^Four rooftop water tanks in (\\d{4}): Municipal employees (\\d+%) full, Police (\\d+%) full, Fire (\\d+%) full, Laborers (\\d+%) full$', 'Cuatro tanques de agua en $1: empleados municipales $2, policía $3, bomberos $4, obreros $5', '$1 年的四座屋顶水塔：市政员工 $2，警察 $3，消防 $4，劳工 $5', 'Cztery zbiorniki na dachach w $1: pracownicy miejscy $2, policja $3, straż $4, robotnicy $5'],
    ['^Your plan, (\\d{4}) to (\\d{4}): (\\S+) in (\\d{4}), (\\S+) in (\\d{4})\\.$', 'Tu plan, $1 a $2: $3 en $4, $5 en $6.', '你的方案，$1 至 $2：$4 年 $3，$6 年 $5。', 'Twój plan, $1–$2: $3 w $4, $5 w $6.'],
    # meetings at City Hall
    ['^(\\d{1,2}(?::\\d\\d)?) a\\.m\\.$', '$1 a. m.', '上午$1', '$1 rano'], ['^(\\d{1,2}(?::\\d\\d)?) p\\.m\\.$', '$1 p. m.', '下午$1', '$1 po południu'],
    ['^(Monday|Tuesday|Wednesday|Thursday|Friday|Saturday|Sunday), (noon|[\\d:]+ [ap]\\.m\\.) · City Hall, Council Chamber$', '{{$1}}, [[$2]] · Ayuntamiento, Sala del Concejo', '{{$1}} [[$2]] · 市政厅议事厅', '{{$1}}, [[$2]] · Ratusz, sala obrad Rady'],
    ['^(Monday|Tuesday|Wednesday|Thursday|Friday|Saturday|Sunday), (noon|[\\d:]+ [ap]\\.m\\.) · City Hall, Room (\\S+)$', '{{$1}}, [[$2]] · Ayuntamiento, sala $3', '{{$1}} [[$2]] · 市政厅 $3 室', '{{$1}}, [[$2]] · Ratusz, sala $3'],
    ['^(Monday|Tuesday|Wednesday|Thursday|Friday|Saturday|Sunday), (noon|[\\d:]+ [ap]\\.m\\.) · (.+)$', '{{$1}}, [[$2]] · $3', '{{$1}} [[$2]] · $3', '{{$1}}, [[$2]] · $3'],
    ['^Written comments due (\\S+ \\d{1,2})(?:, (noon|[\\d:]+ [ap]\\.m\\.))?$', 'Comentarios escritos hasta el [[$1]], [[$2]]', '书面意见截止：[[$1]] [[$2]]', 'Uwagi na piśmie do [[$1]], [[$2]]'],
]
