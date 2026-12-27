# Labels that change while something plays: the housing simulator's years and the homes map (they used to turn English for every year but 2041).
R = [
    ['^new homes by (20\\d\\d)$', 'viviendas nuevas para $1', '$1 年前新增住房', 'nowych mieszkań do $1'],
    ['^short in (20\\d\\d)$', 'faltan en $1', '套缺口（$1 年）', 'brakuje w $1'],
    ['^Shortage closed by (20\\d\\d)$', 'Déficit cerrado para $1', '到 $1 年缺口已补上', 'Niedobór zamknięty do $1'],
    ['^rent in (20\\d\\d)$', 'renta en $1', '$1 年房租', 'czynsz w $1'],
    ['^rent in (20\\d\\d), (.+) no change$', 'renta en $1, [[$2]] sin cambios', '$1 年房租，[[$2]]（与不改变相比）', 'czynsz w $1, [[$2]] bez zmian'],
    ['^built anyway by (20\\d\\d)$', 'se construirán de todos modos para $1', '到 $1 年原本就会建成', 'i tak powstanie do $1'],
    ['^built anyway by (20\\d\\d), down from ([\\d,]+)$', 'se construirán de todos modos para $1 (antes $2)', '到 $1 年原本就会建成（原为 $2）', 'i tak powstanie do $1 (wcześniej $2)'],
    ['^\\+([\\d,]+) new homes by (20\\d\\d)$', '+$1 viviendas nuevas para $2', '到 $2 年新增 $1 套住房', '+$1 nowych mieszkań do $2'],
    ['^([\\d,]+) homes so far$', '$1 viviendas hasta ahora', '迄今 $1 套住房', '$1 mieszkań do tej pory'],
]
