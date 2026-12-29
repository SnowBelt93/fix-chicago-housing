"""What the site says because someone typed it, not because a daily job counted it: the list to read against the sources every week.
    python3 tools/checks/typed.py            what to check this week, the most urgent first
    python3 tools/checks/typed.py --all      everything
Prints each fact as the site says it, the date it was last read, and where it came from. It changes nothing. After checking one, fix the
words and its date together, in the file named beside it, then run that file's page builder."""
import ast, datetime, json, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); P = lambda *a: os.path.join(ROOT, *a); R = lambda *a: open(P(*a)).read()
TODAY = datetime.date.today(); ALL = '--all' in sys.argv; out = []
MON = {m: i + 1 for i, m in enumerate(['jan', 'feb', 'mar', 'apr', 'may', 'jun', 'jul', 'aug', 'sep', 'oct', 'nov', 'dec'])}
def when(s):   # "Dec. 25, 2026" or 2026-12-25
    s = str(s or ''); m = re.search(r'(\d{4})-(\d\d)-(\d\d)', s)
    if m: return datetime.date(*map(int, m.groups()))
    m = re.search(r'([A-Z][a-z]{2})[a-z]*\.? (\d{1,2}), (\d{4})', s); return datetime.date(int(m[3]), MON[m[1].lower()], int(m[2])) if m else None
strip = lambda t: re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', str(t))).strip()
def add(group, name, says, read, urls, file, rank=5, why=''):
    d = when(read); old = (TODAY - d).days if d else 999; out.append(dict(group=group, name=name, says=strip(says)[:420], read=str(read), old=old, urls=[u for u in urls if u][:4], file=file, rank=rank, why=why))

# decisions coming up (tools/progress/build.py, DECISIONS)
b = R('tools', 'progress', 'build.py'); i = b.index('def src(t, u):'); j = b.index('DECISIONS = ['); tree = ast.parse(b[j:]); k = tree.body[0].end_lineno
ns = {}; exec(b[i:j] + '\n'.join(b[j:].split('\n')[:k]), ns)
for d in ns['DECISIONS']:
    v = when(d.get('vote')); left = (v - TODAY).days if v else 999; urls = re.findall(r'href="([^"]+)"', ''.join(d.get('sources', [])))
    if d.get('done') and not ALL: continue
    add('Decisions', d['name'], d['h1'], d['checked'], urls, 'tools/progress/build.py DECISIONS', 0 if left < 0 else 1 if left <= 14 else 3, 'the date has passed' if left < 0 else f'{left} days away')
# big projects (PROJ, PCHECK)
m = re.search(r'^PROJ = ', b, re.M); t = ast.parse(b[m.start():]); PROJ = ast.literal_eval(t.body[0].value); PC = re.search(r"^PCHECK = '([^']+)'", b, re.M)[1]
for n, h, bl, s, tx, sr, dt, u in PROJ: add('Big projects', n, f'{s}. {h:,} homes planned, {bl:,} built. {tx}', PC, [u], 'tools/progress/build.py PROJ and PCHECK', 4)
# race for mayor
sys.path.insert(0, P('tools', 'mayor')); import data as MD, polls as MP, debates as MDb, who as MW
add('Race for mayor', 'Newest poll on the page', f"{MP.P[0]['tab']}, {MP.P[0]['by']}; also " + ', '.join(p['tab'] for p in MP.P[1:]), max(re.findall(r"[A-Z][a-z]+\.? \d+(?:–\d+)?, \d{4}", ' '.join(p['when'] for p in MP.P)), key=lambda x: when(re.sub(r'–\d+', '', x)) or datetime.date.min), [v[1] for v in MP.SRC.values() if 'pollcheck' in v[1] or 'explainer' in v[1]], 'tools/mayor/polls.py P', 2, 'look for one newer than this')
for u in MDb.UP:
    d = when(u['day']); left = (d - TODAY).days
    add('Race for mayor', 'Debate: ' + u['n'], f"{u['day']} {u['t']}. {u['who']}. {u['at']}. {u['see']}", MD.CHECKED, [MDb.SRC[u['id']][1]] if u['id'] in MDb.SRC else [], 'tools/mayor/debates.py UP', 0 if left < 0 else 1 if left <= 10 else 3, 'it has happened: move it to PAST with what everyone said' if left < 0 else f'{left} days away')
add('Race for mayor', 'Write-in candidates', ', '.join(n for n, _ in MW.WI), MW.WI_CHECKED, ['https://chicagoelections.gov/getting-ballot/candidates', 'https://chicagoelections.gov/'], 'tools/mayor/who.py WI', 1, 'the elections board has posted who filed as a write-in: keep only those people, for every race on /ballot/ too, and say so')
add('Race for mayor', 'The ballot, statements and endorsements', f'{len(MD.C)} candidates', MD.CHECKED, ['https://chicagoelections.gov/', 'https://chicagoexplainer.com/mayors/2027-election'], 'tools/mayor/data.py, who.py, money.py CH', 2, 'who dropped out or was removed, big endorsements, changed positions')
# Bears stadium sites
s = R('bears', 'index.html'); SRC = dict(re.findall(r'^  (\w+): \["(?:[^"\\]|\\.)*", "([^"]+)"\]', s, re.M)); BC = re.search(r'Checked ([A-Z][a-z]+\.? \d+, \d{4})', s)[1]
for m in re.finditer(r'\{id:"(\w+)", short:"([^"]+)".*?stand:"([^"]+)".*?\n   src:\[([^\]]*)\]', s, re.S): add('Bears stadium', m[2], m[3], BC, [SRC.get(x) for x in re.findall(r'"(\w+)"', m[4])][::-1], 'bears/index.html SITES stand, and "Checked"', 3)
# grants: the daily watcher (tools/grants/watch.py) already flags changed pages and closed programs
G = json.load(open(P('grants', 'data', 'programs.json'))); F = json.load(open(P('grants', 'data', 'flags.json'))).get('programs', {})
for g in G['programs']:
    f = F.get(g['id'], {}); st = g.get('status') or ['', '']; clash = 'shut' in f and st[0] != 'closed'
    add('Grants', g['name'], f"{st[0]}: {st[1]} {g.get('amount', '')}", g.get('checked') or G['checked'], [g.get('link')] + [x[1] for x in g.get('src', [])], 'tools/grants/programs.py', 1 if clash or 'changed' in f else 6, 'its own page says it’s closed' if clash else 'its page changed' if 'changed' in f else '')
# the budget tool
sys.path.insert(0, P('tools', 'elections')); import names as EN
add('Your ballot', 'Who is on the Feb. 23 ballot', "The elections board's list; people can still be removed. A newer list goes in tools/elections/names.py and questions.py, then page.py", datetime.date.fromisoformat(EN.LIST_DATE).strftime('%b. %-d, %Y'), ['https://chicagoelections.gov/elections'], 'tools/elections/names.py', 1 if datetime.date.today().isoformat() <= '2027-02-23' else 0, 'names can still come off')
add('Budget', 'Credit ratings and the two plans', 'S&P, Fitch, KBRA and Moody’s ratings; the Mayor’s and the Council majority’s plans', ns['DECISIONS'][0]['checked'], ['https://www.chicago.gov/city/en/depts/fin/supp_info/bond_issuances0.html'], 'budget/index.html', 4, 'after a budget passes: update both plans')

due = [x for x in out if ALL or x['rank'] <= 1 or x['old'] >= (6 if x['rank'] <= 4 else 45)]
due.sort(key=lambda x: (x['rank'], -x['old']))
print(f"{len(due)} of {len(out)} typed facts to read against their sources, {TODAY}\n")
for x in due: print(f"[{x['group']}] {x['name']}  (read {x['read']}{', ' + x['why'] if x['why'] else ''})\n  says: {x['says']}\n  file: {x['file']}\n  " + '\n  '.join(x['urls']) + '\n')
