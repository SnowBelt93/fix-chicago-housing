"""Dec. 29, 2026: rows that must be tried before the general 'Ward N' patterns."""
from i18n_re import P, Q
T = {}
R = [
 P('Most: Ward 27 (2,580), Ward 34 (1,275), Ward 3 (1,217). Tap a ward to open it.', 'Más: distrito #1 (#2), distrito #3 (#4), distrito #5 (#6). Toca un distrito para abrirlo.', '最多：第#1选区（#2）、第#3选区（#4）、第#5选区（#6）。点选区打开。', 'Najwięcej: okręg #1 (#2), okręg #3 (#4), okręg #5 (#6). Dotknij okręgu, by go otworzyć.'),
 P('Ward 16: pick 1 of 2', 'Distrito #1: elige #2 de #3', '第#1选区：#3选#2', 'Okręg #1: wybierz #2 z #3'),
 P('District 7: pick up to 3 of 5', 'Distrito policial #1: elige hasta #2 de #3', '第#1警区：#3人中最多选#2人', 'Okręg policyjny #1: wybierz do #2 z #3'),
 P('Ward 16: one person is running', 'Distrito #1: se postula una persona', '第#1选区：一人参选', 'Okręg #1: startuje jedna osoba'),
 Q('An example. Ward {#} · {}', 'Un ejemplo. Distrito {1} · {2}', '示例。第{1}选区 · {2}', 'Przykład. Okręg {1} · {2}'),
 Q('Ward {#} · {}', 'Distrito {1} · {2}', '第{1}选区 · {2}', 'Okręg {1} · {2}'),
]
