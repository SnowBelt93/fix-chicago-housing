"""Where Chicago votes early and at vote centers, read from the Chicago Board of Elections' own page. Runs daily (.github/workflows/mayor-votes.yml).
Any voter may use any of these sites; the assigned polling place still comes only from the board's lookup. Obeys robots.txt. If the page can't be read or looks wrong, the last good file stays.
Output: tools/raw/mayor/votes.json {date, url, sites: [[ward (over 50 = downtown, not a ward), name, address, languages]], text: [the lines with dates and hours]}"""
import html, json, os, re, sys, urllib.request, urllib.robotparser
from datetime import datetime, timezone, timedelta
OUT = 'tools/raw/mayor/votes.json'; URL = 'https://chicagoelections.gov/voting/early-votingvote-centers'; UA = 'Mozilla/5.0 (compatible; ShapeChicagoBot/1.0; +https://shapechicago.city/about/)'
get = lambda u: urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': UA, 'Accept': 'text/html'}), timeout=40).read().decode('utf-8', 'replace')
rp = urllib.robotparser.RobotFileParser()
try: rp.parse(get('https://chicagoelections.gov/robots.txt').splitlines())
except Exception as e: print('robots.txt', e); rp.parse([])
if not rp.can_fetch('ShapeChicagoBot', URL): sys.exit('robots.txt says no')
h = get(URL); h = re.sub(r'(?is)<(script|style|noscript|svg|nav|form|header|footer)\b.*?</\1>', ' ', h)
clean = lambda t: re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', t))).strip()
rows = [[clean(c) for c in re.findall(r'(?is)<t[dh]\b[^>]*>(.*?)</t[dh]>', r)] for r in re.findall(r'(?is)<tr\b.*?</tr>', h)]
sites = [[r[0], r[1], r[2], r[3] if len(r) > 3 else ''] for r in rows if len(r) >= 3 and r[0].isdigit()]
body = re.sub(r'(?i)</?(p|div|li|h[1-6]|br|tr|table|ul|section)\b[^>]*>', '\n', h); text = [t for t in (clean(x) for x in body.split('\n')) if re.search(r'\d(:\d\d)? ?[ap]\.?m|20\d\d|State St|Washington', t) and len(t) < 400]
print(len(sites), 'sites'); [print(s) for s in sites]; [print('-', t) for t in text[:40]]
if sorted(int(s[0]) for s in sites if int(s[0]) <= 50) != list(range(1, 51)) or not 51 <= len(sites) <= 54: print('rows seen', rows[:6]); sys.exit('expected one site for each of the 50 wards and the downtown one; keeping the last good file')
new = dict(date=(datetime.now(timezone.utc) - timedelta(hours=6)).strftime('%Y-%m-%d'), url=URL, sites=sites, text=text[:40]); old = json.load(open(OUT)) if os.path.exists(OUT) else {}
if {k: v for k, v in old.items() if k != 'date'} == {k: v for k, v in new.items() if k != 'date'}: print('no change')
json.dump(new, open(OUT, 'w'), ensure_ascii=False, indent=0)
