# Dec. 23, 2026: the bridge (budget) and the water tanks (pensions).
from i18n_re import P, Q
T = {
  'Lasting money': ('Dinero permanente', '长期资金', 'Pieniądze trwałe'), 'Start from': ('Empezar con', '起点', 'Zacznij od'),
  'What your budget does': ('Lo que hace tu presupuesto', '您的预算带来什么', 'Co zmienia Twój budżet'), "The city's money": ('El dinero de la ciudad', '城市的钱', 'Pieniądze miasta'),
  "KBRA's downgrade cited \"continued reliance on one-time budgetary fixes\"; Fitch's December cut cited the same worry.": ('La rebaja de KBRA citó la dependencia continua de arreglos de una sola vez; la de Fitch en diciembre citó lo mismo.', 'KBRA下调评级时提到持续依赖一次性手段；惠誉12月下调也出于同样担忧。', 'KBRA, obniżając ocenę, wskazała na ciągłe poleganie na jednorazowych rozwiązaniach; Fitch w grudniu podał ten sam powód.'),
  "City Hall with 100 windows. Each one is $65 million of the $6.5 billion budget. Gray windows are money the city can't cut this year.": ('El ayuntamiento con 100 ventanas. Cada una son $65 millones del presupuesto de $6,500 millones. Las grises son dinero que la ciudad no puede recortar este año.', '有100扇窗的市政厅。每扇代表65亿美元预算中的6500万美元。灰色窗是今年不能削减的钱。', 'Ratusz ze 100 oknami. Każde to 65 mln $ z budżetu 6,5 mld $. Szare okna to pieniądze, których miasto nie może w tym roku ciąć.'),
  'Every fix lowers the bridge. Close it.': ('Cada arreglo baja el puente. Ciérralo.', '每项措施都会让桥降低一点。把桥合上。', 'Każda zmiana opuszcza most. Zamknij go.'), 'No planks yet': ('Aún no hay tablas', '还没有桥板', 'Nie ma jeszcze desek'),
  "Pick options on the left, or start from the Mayor's or the Council's plan.": ('Elige opciones o empieza con el plan del alcalde o del Concejo.', '选择选项，或从市长或市议会的方案开始。', 'Wybierz opcje albo zacznij od planu burmistrza lub Rady.'),
  "Pick options, or start from the Mayor's or the Council's plan.": ('Elige opciones o empieza con el plan del alcalde o del Concejo.', '选择选项，或从市长或市议会的方案开始。', 'Wybierz opcje albo zacznij od planu burmistrza lub Rady.'),
  'Show fewer': ('Ver menos', '收起', 'Pokaż mniej'),
  'Money in the fund': ('Dinero en el fondo', '基金里的钱', 'Pieniądze w funduszu'), '90% goal': ('Meta del 90 %', '90%目标', 'Cel 90%'), 'the city pays': ('paga la ciudad', '市政府支付', 'płaci miasto'), 'still short': ('aún faltan', '仍缺', 'wciąż brakuje'),
  'What the city pays': ('Lo que paga la ciudad', '市政府付多少', 'Ile płaci miasto'), 'Payment plan': ('Plan de pagos', '付款方案', 'Plan płatności'), 'One-time payments': ('Dinero por adelantado', '先付的钱', 'Pieniądze z góry'), 'Borrow with a pension bond': ('Pedir prestado con un bono de pensiones', '发行养老金债券借款', 'Pożycz przez obligację emerytalną'),
  'Investment assumptions': ('Lo que rinde el dinero', '资金收益', 'Ile zarabiają pieniądze'), 'Investment returns': ('Rendimiento de las inversiones', '投资回报', 'Zwrot z inwestycji'), 'Yours': ('El tuyo', '您的方案', 'Twój'), "The city's 2027 payment": ('Pago de la ciudad en 2027', '市政府2027年付款', 'Płatność miasta w 2027'),
  'Biggest yearly payment': ('Mayor pago anual', '最高年付款', 'Największa roczna płatność'), "Total to 2060, in today's dollars": ('Total hasta 2060, en dólares de hoy', '至2060年总额（今日美元）', 'Razem do 2060, w dzisiejszych dolarach'), 'Still short in 2045': ('Faltante en 2045', '2045年仍缺', 'Brak w 2045'), '90% funded': ('90 % financiado', '达到90%', '90% pokrycia'),
  'Benefits workers earn this year:': ('Beneficios ganados este año:', '员工今年新增的福利：', 'Świadczenia zarobione w tym roku:'), "Interest on what's owed:": ('Intereses de lo que se debe:', '欠款利息：', 'Odsetki od długu:'), "Paying down what's owed:": ('Reducción de la deuda:', '偿还欠款：', 'Spłata długu:'),
  'Never': ('Nunca', '永远不会', 'Nigdy'), 'After 2070': ('Después de 2070', '2070年以后', 'Po 2070'), 'Full': ('Lleno', '已满', 'Pełny'), 'Municipal employees': ('Empleados municipales', '市政 雇员', 'Pracownicy miejscy'),
}
R = [
  P('All four funds run out of money, the first in 2060.', 'Los cuatro fondos se quedan sin dinero, el primero en #1.', '四个基金都会用光，最早在#1年。', 'Wszystkim czterem funduszom kończą się pieniądze, pierwszemu w #1.'),
  Q('{#} more, worth {#}', '{1} más, por {2}', '另有{1}项，共{2}', 'Jeszcze {1}, razem {2}'), Q('{#} more costs, {#}', '{1} costos más, {2}', '另有{1}项支出，{2}', 'Jeszcze {1} kosztów, {2}'), Q('{#} short', 'faltan {1}', '缺{1}', 'brak {1}'),
  P('funded in 2045', 'financiado en #1', '#1年已备资金', 'pokrycia w #1'),
  Q("{} Done before; your current plan doesn't.", '{1} Ya lo lograste; tu plan actual no.', '{1} 以前做到过；当前方案没有。', '{1} Było zrobione; obecny plan nie.'),
]
