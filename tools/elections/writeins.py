"""Has the Chicago Board of Elections posted who filed as a write-in for Feb. 23, 2027? Looks through the board's own pages for candidate and write-in lists (obeys robots.txt) and keeps names, offices and dates only.
The board's candidate lists print home addresses: nothing but the names it marks as write-ins ever leaves the runner's memory, not even into the log.
   python3 tools/elections/writeins.py links     prints the board's own links about candidates and write-ins"""
import html, re, sys, urllib.parse, urllib.request, urllib.robotparser
UA = 'Mozilla/5.0 (compatible; ShapeChicagoBot/1.0; +https://shapechicago.city/about/)'; HOME = 'https://chicagoelections.gov/'
get = lambda u: urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': UA, 'Accept': 'text/html'}), timeout=40).read().decode('utf-8', 'replace')
rp = urllib.robotparser.RobotFileParser()
try: rp.parse(get(HOME + 'robots.txt').splitlines())
except Exception as e: print('robots.txt', e); rp.parse([])
seen, todo, found = set(), [HOME, HOME + 'elections', HOME + 'candidates'], {}
while todo and len(seen) < 40:
    u = todo.pop(0)
    if u in seen or not rp.can_fetch('ShapeChicagoBot', u): continue
    seen.add(u)
    try: h = get(u)
    except Exception as e: print('-', u, e); continue
    for a, t in re.findall(r'(?is)<a\b[^>]*href="([^"#]+)"[^>]*>(.*?)</a>', h):
        v = urllib.parse.urljoin(u, html.unescape(a)); t = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', t))).strip()
        if re.search(r'candidate|write.?in|referend|ballot', v + ' ' + t, re.I):
            found.setdefault(v, t)
            if v.startswith(HOME) and not re.search(r'\.(pdf|xlsx?|docx?)($|\?)', v, re.I): todo.append(v)
print(len(seen), 'pages read'); [print(t[:90], '|', v) for v, t in sorted(found.items(), key=lambda r: r[1])]
