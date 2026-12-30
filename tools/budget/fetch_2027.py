"""The 2027 budget that passed Dec. 29, 2026, as the City Clerk has it. Runs in GitHub Actions (the workspace can't reach the Clerk's API).
Reads only the five records of that budget (never a wider search: other records name private people) and writes
tools/raw/budget/b27.json: [{record, title, status, actions:[{date, body, action, votes:[[alderperson, vote]]}], text}], where text is the
revenue ordinance's taxes, fees and effective dates, and the management ordinance's lines on bus and bike lane cameras."""
import json, os, re, subprocess, tempfile, time, urllib.parse, urllib.request
OUT = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'raw', 'budget'); E = 'https://api.chicityclerkelms.chicago.gov'
REC = {'SO2026-0030854': 'revenue', 'SO2026-0030855': 'management', 'SO2026-0030857': '', 'SO2026-0030858': '', 'O2026-0030829': ''}
def get(u):
    for t in range(3):
        try: return urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'shapechicago'}), timeout=180).read()
        except Exception as e: print('retry', t, u[:140], e, flush=True); time.sleep(5 * (t + 1))
def ej(path, **p):
    b = get(E + path + ('?' + urllib.parse.urlencode(p) if p else '')); return json.loads(b) if b else {}
ids = {}
for term in ('"2027 Revenue Ordinance"', '"Year 2027"', '"2027 Budget Recommendations"', '"Fiscal Year 2027"', '"management, structure"', '"Appropriation"', '"2027"'):
    for m in ej('/search', search=term, filter='introductionDate ge 2026-10-01T00:00:00Z', top='200', sort='introductionDate desc').get('data') or []:
        if m.get('recordNumber') in REC: ids[m['recordNumber']] = m['matterId']
out = []
for rec, mid in ids.items():
    d = ej('/matter/' + mid); text = ''
    for f in (d.get('attachments') or []) if REC[rec] else []:
        n = f.get('fileName') or ''; b = get(f.get('path') or '') if 'ubstitute' in n else None
        if not b: continue
        with tempfile.NamedTemporaryFile(suffix='.pdf') as t:
            t.write(b); t.flush(); x = subprocess.run(['pdftotext', '-layout', t.name, '-'], capture_output=True, text=True).stdout
        x = re.sub(r'[ \t]+', ' ', x); x = re.sub(r'\n\s*\n+', '\n', x)
        if REC[rec] == 'management':
            L = x.split('\n'); keep = set()
            for i, l in enumerate(L):
                if re.search(r'smart street|automated (bus|bike|enforcement|camera)|January 2027', l, re.I) or re.match(r' ?ARTICLE ', l): keep.update(range(max(0, i - 2), i + 6))
            x = '\n'.join(L[i] for i in sorted(keep) if i < len(L))
        text += x
    out.append({'record': rec, 'title': d.get('title'), 'status': d.get('status'), 'text': text[:900000],
                'actions': [{'date': a.get('actionDate'), 'body': a.get('actionByName'), 'action': a.get('actionName'), 'votes': [[v.get('voterName'), v.get('vote')] for v in a.get('votes') or []]} for a in d.get('actions') or []]})
    print(rec, d.get('status'), len(text), [(a['action'], len(a['votes'])) for a in out[-1]['actions']], flush=True)
if out: json.dump(out, open(os.path.join(OUT, 'b27.json'), 'w'), ensure_ascii=False, indent=0)
