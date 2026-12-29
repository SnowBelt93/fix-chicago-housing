"""Shapes and counts for the ballot page. Run by .github/workflows/elections.yml when this file changes.
1. Police district and precinct outlines from the city's data portal -> tools/raw/elections/police.geojson.gz, precincts.geojson.gz (number columns only).
2. The Board of Elections' candidate list (PDF): how many people are listed for each office and their status, as a check on what the site shows -> counts.json.
   The PDF prints home addresses. Nothing from it but office, status and a count is ever printed or saved here."""
import gzip, json, os, re, subprocess, sys, urllib.parse, urllib.request
OUT = 'tools/raw/elections/'; os.makedirs(OUT, exist_ok=True)
UA = {'User-Agent': 'Mozilla/5.0 (compatible; ShapeChicagoBot/1.0; +https://shapechicago.city/about/)'}
get = lambda u: urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=90).read()
PDF = 'https://cboeprod.blob.core.usgovcloudapi.net/prod/2026-12/Candidate%20List_20261222-1.pdf'

def shapes(q, want, name, key):
    cat = json.loads(get('https://api.us.socrata.com/api/catalog/v1?' + urllib.parse.urlencode({'domains': 'data.cityofchicago.org', 'q': q, 'limit': 40})))
    ids = []
    for r in cat['results']:
        x = r['resource']; print(' ', x['id'], x['type'], x['name'], x.get('updatedAt', '')[:10])
        if re.search(want, x['name'], re.I): ids += [x['id']] + (x.get('parent_fxf') or [])
    for i in ids:
        try: g = json.loads(get(f'https://data.cityofchicago.org/resource/{i}.geojson?$limit=5000'))
        except Exception as e: print('  no', i, e); continue
        F = [f for f in g.get('features', []) if f.get('geometry')]
        if not F: print('  empty', i); continue
        cols = list(F[0]['properties']); print('  use', i, len(F), cols)
        keep = [c for c in cols if re.search(key, c, re.I)]
        json.dump({'src': f'https://data.cityofchicago.org/d/{i}', 'features': [{'p': {c: f['properties'].get(c) for c in keep}, 'g': f['geometry']} for f in F]}, gzip.open(OUT + name, 'wt')); return
    print('nothing for', q)

shapes('boundaries police districts', r'police districts?', 'police.geojson.gz', r'dist|num')
shapes('ward precincts', r'precincts?.*(2023|current)|(2023|current).*precincts?', 'precincts.geojson.gz', r'ward|prec')
try:
    open('/tmp/l.pdf', 'wb').write(get(PDF)); t = subprocess.run(['pdftotext', '-layout', '/tmp/l.pdf', '-'], capture_output=True, text=True).stdout
    office, C = '', {}
    for ln in t.split('\n'):
        m = re.search(r'(?i)\b(mayor|city clerk|clerk|city treasurer|treasurer)\b', ln); w = re.search(r'(?i)(\d+)(?:st|nd|rd|th)?\s+ward\b.*alder|alder.*?(\d+)(?:st|nd|rd|th)?\s+ward', ln); p = re.search(r'(?i)police district.*?(\d+)|(\d+)(?:st|nd|rd|th)?\s+police district', ln)
        s = re.search(r'\b(Candidate|Challenged|Removed|Withdrawn)\b', ln)
        if w: office = 'ward ' + str(int(w[1] or w[2]))
        elif p: office = 'police ' + str(int(p[1] or p[2]))
        elif m and not s: office = m[1].lower()
        if s: C.setdefault(office, {}).setdefault(s[1], 0); C[office][s[1]] += 1
    print(len(t), 'characters;', len(C), 'offices'); print(json.dumps(C)); json.dump({'date': '2026-12-22', 'url': PDF, 'counts': C}, open(OUT + 'counts.json', 'w'), indent=0)
    # the shape of a page with every word blanked, to fix the reader without showing anyone's name or address
    print('\n'.join(re.sub(r'[A-Za-z]', 'x', re.sub(r'\d', '9', l)) for l in t.split('\n')[:40]))
except Exception as e: print('list', type(e).__name__, e)
