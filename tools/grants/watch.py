"""Weekly check of every program page the grants finder cites (grants/data/programs.json on shape-v1).
Downloads each link, strips tags and dates, and keeps a hash of the text in tools/raw/grants/watch.json. When a page's
text changes, its entry gets "changed": <date> so the program can be re-read and its `checked` date updated in
tools/grants/programs.py on shape-v1. Pages that fail to load get "error". Nothing else is stored (no page text).
Also writes tools/raw/grants/flags.json, which the page reads: for each program, "changed" = the last day one of its pages changed, and "shut" = the
day its own page was last seen saying it isn't taking applications. The page then shows the program as closed by itself, with no one editing it."""
import json, os, re, sys, hashlib, subprocess, datetime, urllib.request
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.join(ROOT, 'tools', 'raw', 'grants'); os.makedirs(OUT, exist_ok=True)
UA = {'User-Agent': 'Mozilla/5.0 (compatible; shapechicago-watch/1.0)'}
progs = json.loads(subprocess.check_output(['git', 'show', 'origin/shape-v1:grants/data/programs.json'], cwd=ROOT))['programs']
path = os.path.join(OUT, 'watch.json')
W = json.load(open(path)) if os.path.exists(path) else {}
today = datetime.date.today().isoformat()
SHUT = re.compile(r"(?:no longer|not (?:currently |now |presently )?|n't (?:currently )?)accept(?:ing)? (?:any )?(?:new )?applications|has reached (?:its )?capacity|"
                  r"applications? (?:is|are|period is|portal is|window is) (?:now |currently )?closed|program is (?:now |currently )?(?:closed|paused)|funds? (?:is|are|have been) (?:now |fully )?(?:exhausted|committed|depleted)", re.I)
urls = {}; shut = {}
for p in progs:
    for u in [p['link']] + [s[1] for s in p.get('src', [])]: urls.setdefault(u, set()).add(p['id'])
for u, ids in sorted(urls.items()):
    e = W.get(u, {}); e['ids'] = sorted(ids)
    try:
        b = urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=60).read()
        if u.lower().endswith('.pdf'): h = hashlib.sha256(b).hexdigest()[:16]
        else:
            t = re.sub(r'<script.*?</script>|<style.*?</style>', ' ', b.decode('utf-8', 'replace'), flags=re.S | re.I)
            t = re.sub(r'<[^>]+>', ' ', t); t = re.sub(r'\b(19|20)\d\d-\d\d-\d\d\b|\s+', ' ', t)
            h = hashlib.sha256(t.encode()).hexdigest()[:16]
            m = SHUT.search(t.replace('\u2019', "'"))
            if m: e['shut'] = today; e['says'] = m.group(0)[:80]
            else: e.pop('shut', None); e.pop('says', None)
        if e.get('hash') and e['hash'] != h: e['changed'] = today
        e['hash'] = h; e['ok'] = today; e.pop('error', None)
    except Exception as x:
        e['error'] = f'{today} {type(x).__name__}'
    W[u] = e
json.dump(W, open(path, 'w'), indent=1, sort_keys=True)
F = {}
for p in progs:
    E = [W[u] for u in {p['link'], *(s[1] for s in p.get('src', []))} if u in W]; f = {}
    c = [e['changed'] for e in E if e.get('changed')]; z = [e['shut'] for e in E if e.get('shut')]
    if c: f['changed'] = max(c)
    if z: f['shut'] = max(z)
    if f: F[p['id']] = f
json.dump({'updated': today, 'programs': F}, open(os.path.join(OUT, 'flags.json'), 'w'), indent=1, sort_keys=True)
print('SAYS CLOSED', {i: next((W[u].get('says') for u in urls if i in W[u]['ids'] and W[u].get('says')), '') for i, f in F.items() if 'shut' in f})
ch = [u for u, e in W.items() if e.get('changed') == today]
print(len(W), 'pages,', len(ch), 'changed today,', sum(1 for e in W.values() if 'error' in e), 'errors')
for u in ch: print('CHANGED', u, W[u]['ids'])
