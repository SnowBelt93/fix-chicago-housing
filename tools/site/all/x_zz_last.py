# Loaded last on purpose: general shapes, tried only when nothing more exact fits (mostly labels that screen readers read out).
R = [
    ['^From (.{2,60})$', 'De [[$1]]', '来自[[$1]]', 'Z: [[$1]]'],
    ['^About: (.+)$', 'Sobre: [[$1]]', '关于：[[$1]]', 'O: [[$1]]'],
    ['^About ([^.]{3,90})$', 'Sobre: [[$1]]', '关于：[[$1]]', 'O: [[$1]]'],
    ['^([^:]{4,80}): (No|Yes|Today|Some|Phase in|Off|On|State law|The law’s dates|What funds assume \\(about [\\d.]+%\\))$', '[[$1]]: [[$2]]', '[[$1]]：[[$2]]', '[[$1]]: [[$2]]'],
    ['^([^:]{4,80}): ([\\d.]+[%¢]) today$', '[[$1]]: hoy $2', '[[$1]]：今天 $2', '[[$1]]: dziś $2'],
    ['^([^:]{4,80}): ([+−-][\\d.$¢]+) every trip$', '[[$1]]: $2 por viaje', '[[$1]]：每次行程 $2', '[[$1]]: $2 za przejazd'],
    ['^([^:]{4,80}): (20% with breaks)$', '[[$1]]: [[$2]]', '[[$1]]：[[$2]]', '[[$1]]: [[$2]]'],
]
