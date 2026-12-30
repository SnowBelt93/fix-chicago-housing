"""The 2027 budget as the City Clerk has it: the final roll calls (each alderperson's vote) and the lines of the revenue and
management ordinances that say when something starts. Runs in GitHub Actions (the workspace can't reach the Clerk's API).
Writes tools/raw/budget/b27.json: [{record, title, status, actions:[{date, action, votes}], when:[lines]}]."""
import json, os, re, subprocess, tempfile, time, urllib.parse, urllib.request
OUT = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'raw', 'budget'); E = 'https://api.chicityclerkelms.chicago.gov'
def get(u):
    for t in range(3):
        try: return urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'shapechicago'}), timeout=180).read()
        except Exception as e: print('retry', t, u[:140], e, flush=True); time.sleep(5 * (t + 1))
def ej(path, **p):
    b = get(E + path + ('?' + urllib.parse.urlencode(p) if p else '')); return json.loads(b) if b else {}
TERMS = ['"2027"', '"Year 2027"', '"Annual Appropriation Ordinance"', '"revenue"', '"management ordinance"', '"budget"', '"Smart Streets"', '"Amusement Tax"', '"tax levy"', '"Municipal Code" "2027"']
KEEP = re.compile(r'2027|budget|revenue|management|appropriation|amusement|liquor|cigarette|smart streets|vacant', re.I)
WHEN = re.compile(r'(take|takes|taking|in full force and) effect|effective (on|as of|date|january|february|march|april|may|june|july)|on (or|and) after (january|february|march|april|may|june|july)|beginning (on )?(january|february|march|april|may|june|july)|(january|february|march|april|may|june|july|december) \d{1,2}, 202[678]', re.I)
seen, out = set(), []
for term in TERMS:
    r = ej('/search', search=term, filter='introductionDate ge 2026-10-01T00:00:00Z', top='200', sort='introductionDate desc')
    for m in r.get('data') or []:
        if m['matterId'] in seen or not KEEP.search(m.get('title') or ''): continue
        seen.add(m['matterId']); d = ej('/matter/' + m['matterId']); acts = d.get('actions') or []
        if 'zoning' in (d.get('title') or '').lower(): continue
        q = {'record': d.get('recordNumber'), 'title': d.get('title'), 'status': d.get('status'), 'files': [], 'when': [],
             'actions': [{'date': a.get('actionDate'), 'body': a.get('actionByName'), 'action': a.get('actionName'), 'votes': [[v.get('voterName'), v.get('vote')] for v in a.get('votes') or []]} for a in acts]}
        for f in (d.get('attachments') or [])[:12]:
            n = f.get('fileName') or ''; u = f.get('path') or f.get('url') or ''; q['files'].append(n)
            if not re.search(r'\.pdf', n + u, re.I) or not re.search(r'revenue|management|budget|amend|municipal code|tax|smart', (d.get('title') or '') + n, re.I): continue
            b = get(u) if u else None
            if not b or len(b) > 60e6: continue
            with tempfile.NamedTemporaryFile(suffix='.pdf') as t:
                t.write(b); t.flush(); txt = subprocess.run(['pdftotext', '-layout', t.name, '-'], capture_output=True, text=True).stdout
            L = [re.sub(r'\s+', ' ', x).strip() for x in txt.split('\n')]; print(n, len(b), len(txt), flush=True)
            for i, x in enumerate(L):
                if WHEN.search(x): q['when'].append([n[:60], ' '.join(L[max(0, i - 3):i + 3])[:700]])
        q['when'] = q['when'][:400]; out.append(q); print(q['record'], q['status'], (q['title'] or '')[:110], [(a['action'], len(a['votes'])) for a in q['actions'] if a['votes']], len(q['when']), flush=True)
        time.sleep(.2)
json.dump(out, open(os.path.join(OUT, 'b27.json'), 'w'), ensure_ascii=False, indent=0); print('matters', len(out))
