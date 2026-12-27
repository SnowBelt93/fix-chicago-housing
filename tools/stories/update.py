"""The two-flats story, brought up to date (run every Monday by .github/workflows/stories.yml on main):
    python3 tools/stories/update.py <folder with main's checkout>
Counts again from the newest permits, checks the result against last week's, then writes the page, the list of stories and
the home page's card. A result that fails a check is thrown away: last week's files come back and this exits 1, which makes
GitHub email the owner."""
import csv, datetime, json, os, re, shutil, subprocess, sys, tempfile
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); D = os.path.join(ROOT, 'stories', 'two-flats')
MAIN = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else os.path.join(os.path.dirname(ROOT), 'fch-main')
FILES = ['data.json', 'lots.json', 'two-flats.csv', 'index.html']
keep = tempfile.mkdtemp()
OTHER = [os.path.join(ROOT, 'index.html'), os.path.join(ROOT, 'stories', 'index.html')]
for f in FILES: shutil.copy(os.path.join(D, f), keep)
for i, f in enumerate(OTHER): shutil.copy(f, os.path.join(keep, f'other{i}'))
def back(why):
    for f in FILES: shutil.copy(os.path.join(keep, f), D)
    for i, f in enumerate(OTHER): shutil.copy(os.path.join(keep, f'other{i}'), f)
    print('KEPT LAST WEEK’S NUMBERS:', why); sys.exit(1)
run = lambda *a: subprocess.run([sys.executable, *a], cwd=ROOT).returncode
old = json.load(open(os.path.join(D, 'data.json')))
if run('tools/stories/twoflats.py', MAIN): back('the count didn’t finish')
new = json.load(open(os.path.join(D, 'data.json'))); a, b = old['city'], new['city']; bad = []
def ok(t, say):
    if not t: bad.append(say)
ok(sum(b['out'][:6]) == b['n'], f"outcomes add up to {sum(b['out'][:6])}, not {b['n']}")
ok(sum(x['n'] for x in new['areas'].values()) == b['n'] and len(new['areas']) == 77, 'the neighborhoods don’t add up to the city')
ok(abs(b['n'] - a['n']) <= 25, f"buildings counted went from {a['n']} to {b['n']}")
for i, k in enumerate(['empty', 'one house', 'fewer homes', 'same', 'more', 'other']):
    ok(abs(b['out'][i] / b['n'] - a['out'][i] / a['n']) <= .015, f"{k}: {a['out'][i]} to {b['out'][i]}")
ok(new['through'] >= old['through'], f"permits run to {new['through']}, before last time’s {old['through']}")
ok((datetime.date.today() - datetime.date.fromisoformat(new['through'])).days <= 45, f"the newest demolition permit is from {new['through']}")
for y, n in old['years'].items():
    if y < new['through'][:4]: ok(abs(new['years'].get(y, 0) - n) <= 8, f"{y}: {n} to {new['years'].get(y)}")
ok(a['conv'] - 5 <= b['conv'] <= a['conv'] + 60, f"conversions went from {a['conv']} to {b['conv']}")
ok(abs(b['before'] - a['before']) <= 80 and abs(b['after'] - a['after']) <= 250, f"homes before and after: {a['before']}, {a['after']} to {b['before']}, {b['after']}")
rows = list(csv.DictReader(open(os.path.join(D, 'two-flats.csv'))))
ok(list(rows[0]) == ['address', 'community_area', 'lat', 'lon', 'year_torn_down', 'homes_before', 'what_is_there', 'homes_after'], 'the CSV has different columns')
ok(all(re.match(r'^(\d+|None) [NSEW] [\w .’\'-]+$', r['address']) for r in rows), 'an address in the CSV isn’t just an address')
if bad: back('; '.join(bad))
if run('tools/stories/page.py') or run('tools/stories/index_page.py'): back('the page couldn’t be written')
print(f"two-flats: {a['n']} to {b['n']} buildings, empty {a['out'][0]} to {b['out'][0]}, one house {a['out'][1]} to {b['out'][1]}, conversions {a['conv']} to {b['conv']}, through {new['through']}")
