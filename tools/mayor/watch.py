"""What each campaign site for mayor of Chicago spends its words on, and what changed since the last look. Runs daily (.github/workflows/mayor-watch.yml).
Counted: pages about plans. Left out for everyone: news, press, events, endorsements, newsletters, blogs and biographies (still watched for changes). Never opened: admin and sign-in pages.
Same steps for every site: start at the home page, follow links on the same site (up to PAGES pages, English only, robots.txt obeyed), keep the paragraphs,
count each paragraph once per site, and split its words between the issues whose words appear in it. Nothing a campaign wrote is stored: only word counts and
short fingerprints of each paragraph, so tomorrow's run can tell what is new. Output: tools/raw/mayor/sites.json."""
import hashlib, html, json, os, re, subprocess, sys, time, urllib.parse as U, urllib.request, urllib.robotparser
from datetime import datetime, timezone, timedelta
OUT = 'tools/raw/mayor/sites.json'; PAGES = 60; UA = 'Mozilla/5.0 (compatible; ShapeChicagoBot/1.0; +https://shapechicago.city/about/)'
SITES = dict(kelly='https://johnkellyforchi.com/', giannoulias='https://alexiforchi.com/', brewer='https://mattbrewer.com/', wilson='https://williewilson2027.com/', quigley='https://www.quigleyforchicago.com/',
 johnson='https://brandonforchicago.com/', mendoza='https://susanamendoza.com/', nee='https://www.lisaneeforchicago.com/', quinlan='https://quinlanforchicago.com/', holberg='https://joeforchicago.com/',
 ma='https://zoemaformayor.com/', carter='https://dannicformayor.com/', cardenas='https://cardenas4chicago.com/')
# the words that mark each issue. The list is printed on the page.
K = dict(
 housing=r'hous(?:e|es|ing)\b(?! of representatives)|homes?\b|homeless\w*|rent(?:s|er|ers|al|als)?\b|apartment\w*|zoning|landlord\w*|tenant\w*|mortgage\w*|vacant lot\w*|coach house\w*|two-flat\w*|three-flat\w*',
 taxes=r'tax(?:es|ed|ing|payer|payers|ation)?\b|budget\w*|deficit\w*|spending|fiscal\w*|revenue\w*|debt\w*|\btifs?\b|waste|audit\w*',
 pensions=r'pension\w*|retiree\w*',
 police=r'police\w*|officer\w*|crime\w*|criminal\w*|shotspotter|public safety|gun\w*|shooting\w*|detective\w*|curfew\w*|carjacking\w*|homicide\w*|murder\w*|superintendent',
 care=r'mental health|violence prevention|violence interruption|trauma|addiction|overdose\w*|counsel(?:ing|or|ors)|crisis (?:team|response)\w*|clinic\w*|treatment',
 cta=r'\bcta\b|transit|train(?:s)\b|\bbus(?:es)?\b|red line|blue line|green line|orange line|\bl stations?\b|fare\w*|bike\w*|commut\w*|traffic|street safety',
 schools=r'school\w*|student\w*|teacher\w*|education\w*|\bcps\b|classroom\w*|preschool|pre-k|child ?care|graduat\w*',
 immigration=r'immigra\w*|migrant\w*|\bice\b|welcoming city|sanctuary|deport\w*|undocumented',
 jobs=r'jobs?\b|business\w*|employ(?:er|ers|ment|ee|ees)\b|wage\w*|worker\w*|union\w*|econom\w*|entrepreneur\w*|corridor\w*|licens\w*|contractor\w*',
 water=r'lead (?:pipe|service|water)\w*|water (?:pipe|main|bill|system)\w*|flood\w*|climate|environment\w*|pollution|air quality|clean energy|renewable|solar|comed|utility|utilities|electric\w*')
K = {k: re.compile(v, re.I) for k, v in K.items()}
SKIP = re.compile(r'(/admin|/badges|/account|/dashboard|sign-?in|donat|contribut|volunteer|privacy|terms|login|cart|/tag/|/category/|/author/|/feed|/es/|/es$|espanol|/pl/|/zh/|wp-json|mailto:|tel:|\.(pdf|jpe?g|png|gif|svg|webp|mp4|mp3|zip|css|js|xml|ico)(\?|$))', re.I)

ASIDE = re.compile(r'(news|press|event|endorse|update|blog|article|media|about|/bio|/meet-|accomplish|contact|get-involved|register|cookie|on-the-trail|/ask$|20\d\d|^/[^/]*(-[^/]*){5,}$)', re.I)   # watched for changes, not counted; a top-level page with a name of six words or more is an article

def get(u):
    r = urllib.request.Request(u, headers={'User-Agent': UA, 'Accept': 'text/html'}); q = urllib.request.urlopen(r, timeout=30)
    if 'html' not in q.headers.get('content-type', 'html'): return q.geturl(), ''
    return q.geturl(), q.read(4_000_000).decode('utf-8', 'replace')
def rendered(u):
    try: return subprocess.run(['google-chrome', '--headless=new', '--disable-gpu', '--no-sandbox', '--virtual-time-budget=12000', '--user-agent=' + UA, '--dump-dom', u], capture_output=True, timeout=60).stdout.decode('utf-8', 'replace')
    except Exception: return ''
def paras(h):
    h = re.sub(r'(?is)<(script|style|noscript|svg|template|nav|form|button|select|iframe)\b.*?</\1>', ' ', h); h = re.sub(r'(?s)<!--.*?-->', ' ', h); h = re.sub(r'(?is)<head\b.*?</head>', ' ', h)
    h = re.sub(r'(?i)</?(p|div|li|ul|ol|h[1-6]|br|section|article|td|tr|table|header|footer|main|blockquote|figure|figcaption|dt|dd|summary|details)\b[^>]*>', '\n', h); t = html.unescape(re.sub(r'<[^>]+>', ' ', h))
    return [p for p in (re.sub(r'\s+', ' ', x).strip() for x in t.split('\n')) if len(p.split()) >= 6 and not re.search(r'paid for by|all rights reserved|©|cookie|opt[- ]?out|msg ?& ?data|message and data rates|subscribe', p, re.I)]
def links(h, base):
    host = U.urlsplit(base).netloc.replace('www.', ''); out = []
    for m in re.findall(r'(?i)<a\b[^>]*?href=["\']([^"\'#]+)', h):
        u = U.urldefrag(U.urljoin(base, html.unescape(m)))[0]; s = U.urlsplit(u)
        if s.scheme in ('http', 'https') and s.netloc.replace('www.', '') == host and not SKIP.search(u): out.append(U.urlunsplit((s.scheme, s.netloc, s.path.rstrip('/') or '/', '', '')))
    return out
def split(p):
    n = len(p.split()); hit = {k: len(r.findall(p)) for k, r in K.items()}; s = sum(hit.values())
    return n, {k: n * v / s for k, v in hit.items() if v} if s else {}
def crawl(k, start):
    rp = urllib.robotparser.RobotFileParser()
    try: rp.parse(urllib.request.urlopen(urllib.request.Request(U.urljoin(start, '/robots.txt'), headers={'User-Agent': UA}), timeout=20).read().decode('utf-8', 'replace').splitlines())
    except Exception: rp.parse([])
    todo, seen, P, n, bad, chrome = [start], set(), {}, 0, 0, False
    while todo and n < PAGES:
        u = todo.pop(0); key = re.sub(r'^https?://(www\.)?', '', u).rstrip('/')
        if key in seen: continue
        seen.add(key)
        if not rp.can_fetch('ShapeChicagoBot', u): continue
        try: real, h = get(u)
        except Exception as e:
            h, real = '', u; bad += 1
            if n == 0: print(k, 'home page:', repr(e)[:90])
        L = paras(h)
        if (chrome or n == 0) and sum(len(p.split()) for p in L) < 80: h2 = rendered(u); L2 = paras(h2); (h, L, chrome) = (h2, L2, True) if len(L2) > len(L) else (h, L, chrome)
        if not h: continue
        n += 1; path = U.urlsplit(u).path or '/'
        for p in L: P.setdefault(hashlib.sha1(p.lower().encode()).hexdigest()[:10], (path, p))
        todo += [x for x in links(h, real) if re.sub(r'^https?://(www\.)?', '', x).rstrip('/') not in seen]; time.sleep(.7)
    words, by, prints = 0, {i: 0 for i in K}, {}
    for h_, (path, p) in P.items():
        w, s = split(p); c = not ASIDE.search(path); words += w * c; top = max(s, key=s.get) if s else ''
        for i, v in s.items(): by[i] += v * c
        prints[h_] = [w, top, path]
    if os.environ.get('SAMPLE'): print(k, 'counted pages:', sorted({a for a, _ in P.values() if not ASIDE.search(a)})); print(k, 'left out:', sorted({a for a, _ in P.values() if ASIDE.search(a)})[:40])
    return dict(pages=n, failed=bad, words=words, by={i: round(v) for i, v in by.items()}, p=prints, js=chrome)

old = json.load(open(OUT)) if os.path.exists(OUT) else {'sites': {}, 'log': []}
day = datetime.now(timezone(timedelta(hours=-6))).strftime('%Y-%m-%d'); new = {'date': day, 'sites': {}, 'log': old['log']}
for k, u in SITES.items():
    try: r = crawl(k, u)
    except Exception as e: r = None; print(k, 'FAILED', repr(e)[:120])
    was = old['sites'].get(k)
    tot = lambda x: sum(v[0] for v in x['p'].values())
    if not r or tot(r) < 60 or (was and tot(was) > 400 and tot(r) < tot(was) * .35):       # a bad fetch, not a change: keep yesterday's
        print(k, 'kept the last good copy' if was else 'nothing readable', r and tot(r))
        if was: new['sites'][k] = {**was, 'stale': was.get('stale', was.get('seen'))}
        continue
    r['seen'] = day; new['sites'][k] = r
    if was:
        add = [v for h_, v in r['p'].items() if h_ not in was['p']]; gone = [v for h_, v in was['p'].items() if h_ not in r['p']]; wa, wg = sum(v[0] for v in add), sum(v[0] for v in gone)
        if wa >= 40 or wg >= 40:
            c = {}; [c.__setitem__(v[1], c.get(v[1], 0) + v[0]) for v in add if v[1]]; pg = {}; [pg.__setitem__(v[2], pg.get(v[2], 0) + v[0]) for v in add]
            new['log'] = [x for x in new['log'] if not (x['d'] == day and x['k'] == k)] + [dict(d=day, k=k, add=wa, gone=wg, on=sorted(c, key=c.get, reverse=True)[:2], page=max(pg, key=pg.get) if pg else '')]
    print(f"{k:12} pages {r['pages']:3} words {r['words']:6} js {r['js']} failed {r['failed']}", {i: round(100 * v / max(1, sum(r['by'].values()))) for i, v in r['by'].items()})
new['log'] = new['log'][-200:]; os.makedirs(os.path.dirname(OUT), exist_ok=True); json.dump(new, open(OUT, 'w'), separators=(',', ':'))
