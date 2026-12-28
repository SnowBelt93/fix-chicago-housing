"""Where people were killed or seriously hurt in traffic, last 12 months → tracker/crashes.json (Progress → Streets map).
   Police crash reports from the Chicago Data Portal (85ca-t3if): only the date, the place and the two injury counts are read, nothing about people.
     python3 tools/tracker/crash_map.py                      download (the daily job on main)
     python3 tools/tracker/crash_map.py --raw file.csv.gz    the same from a saved copy with the same columns
   Standard library only; keeps the last file if the download fails or looks short."""
import csv, gzip, io, json, os, re, sys, datetime, collections, time, urllib.parse, urllib.request
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); OUT = os.path.join(ROOT, 'tracker', 'crashes.json')
COLS = 'crash_date,injuries_fatal,injuries_incapacitating,street_name,latitude,longitude'; n = lambda s: int(float(s or 0))
name = lambda s: ' '.join(re.sub(r' (NB|SB|EB|WB|IB|OB|RAMP)$', '', re.sub(r'^(JEAN BAPTISTE POINTE? )?DU ?SABLE ', '', s.strip())).split())     # both directions of a drive are one street
def soda(q):
    for t in range(4):
        try: return list(csv.DictReader(io.StringIO(urllib.request.urlopen(urllib.request.Request('https://data.cityofchicago.org/resource/85ca-t3if.csv?' + urllib.parse.urlencode(q), headers={'User-Agent': 'shapechicago.city tracker'}), timeout=300).read().decode())))
        except Exception as e: print('retry', e); time.sleep(15 * (t + 1))
    raise RuntimeError('download failed')
def main():
    if '--raw' in sys.argv:
        R = list(csv.DictReader(gzip.open(sys.argv[sys.argv.index('--raw') + 1], 'rt'))); thru = max(r['crash_date'] for r in R)[:10]
    else:
        thru = soda({'$select': 'max(crash_date) as m'})[0]['m'][:10]; y = datetime.date.fromisoformat(thru) - datetime.timedelta(days=366)
        R = soda({'$select': COLS, '$where': f"crash_date >= '{y}' AND (injuries_incapacitating > 0 OR injuries_fatal > 0)", '$limit': 50000})
    t = datetime.date.fromisoformat(thru); since = (t - datetime.timedelta(days=364)).isoformat(); rows, S, lost = [], collections.defaultdict(lambda: [0, 0, 0]), [0, 0]
    for r in R:
        k, h = n(r['injuries_fatal']), n(r['injuries_incapacitating'])
        if not (k or h) or not since <= r['crash_date'][:10] <= thru: continue
        s = S[name(r['street_name'])]; s[0] += k; s[1] += h; s[2] += 1
        try: x, y = float(r['longitude']), float(r['latitude'])
        except ValueError: x = y = 0
        if -87.95 < x < -87.5 and 41.6 < y < 42.05: rows.append([round(x, 4), round(y, 4), k, h, name(r['street_name'])])
        else: lost[0] += k; lost[1] += h
    if len(rows) < 500: raise RuntimeError(f'only {len(rows)} crashes; keeping the last file')
    top = sorted(((k, *v) for k, v in S.items() if k), key=lambda r: -(r[1] + r[2]))[:12]
    # for looking up a street: every street's name and totals, and which street each dot is on (same order as rows)
    rows.sort(); names = sorted(k for k in S if k); at = {k: i for i, k in enumerate(names)}
    json.dump({'since': since, 'through': thru, 'rows': [r[:4] for r in rows], 'names': names, 'by': [S[k][:2] for k in names], 'on': [at.get(r[4], -1) for r in rows], 'streets': [list(r) for r in top], 'noplace': lost}, open(OUT, 'w'), separators=(',', ':'))
    print(len(rows), 'crashes', since, thru, 'killed', sum(r[2] for r in rows), 'hurt', sum(r[3] for r in rows), 'no place', lost, top[:4])
if __name__ == '__main__': main()
