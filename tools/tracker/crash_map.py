"""Where people were killed or seriously hurt in traffic, last 12 months → tracker/crashes.json (Progress → Streets map).
   Police crash reports from the Chicago Data Portal: the date, the place and the two injury counts (85ca-t3if), and how each person killed or seriously hurt was getting around
   (u6pd-qa9d: walking, biking, on a scooter or in a wheelchair, on a motorcycle, in a car). Nothing else about a person is read, and no report or vehicle number is kept.
     python3 tools/tracker/crash_map.py                      download (the daily job on main)
     python3 tools/tracker/crash_map.py --raw file.csv.gz    the same from a saved copy with the same columns
   Standard library only; keeps the last file if the download fails or looks short."""
import csv, gzip, io, json, os, re, sys, datetime, collections, time, urllib.parse, urllib.request
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); OUT = os.path.join(ROOT, 'tracker', 'crashes.json')
COLS = 'crash_record_id,crash_date,injuries_fatal,injuries_incapacitating,street_name,latitude,longitude'; n = lambda s: int(float(s or 0))
name = lambda s: ' '.join(re.sub(r' (NB|SB|EB|WB|IB|OB|RAMP)$', '', re.sub(r'^(JEAN BAPTISTE POINTE? )?DU ?SABLE ', '', s.strip())).split())     # both directions of a drive are one street
def soda(q, ds='85ca-t3if'):
    for t in range(4):
        try: return list(csv.DictReader(io.StringIO(urllib.request.urlopen(urllib.request.Request(f'https://data.cityofchicago.org/resource/{ds}.csv?' + urllib.parse.urlencode(q), headers={'User-Agent': 'shapechicago.city tracker'}), timeout=300).read().decode())))
        except Exception as e: print('retry', e); time.sleep(15 * (t + 1))
    raise RuntimeError('download failed')
# how each person hurt was getting around: w walking, b biking, m motorcycle or moped, c in a car, truck or bus, o anything else (scooters, wheelchairs and the like)
def ways(y):
    """{crash: {way: [killed, seriously hurt]}} for every person killed or seriously hurt since day y."""
    P = soda({'$select': 'crash_record_id,crash_date,person_type,vehicle_id,injury_classification', '$where': f"crash_date >= '{y}' AND injury_classification in('FATAL','INCAPACITATING INJURY')", '$limit': 500000}, 'u6pd-qa9d')
    M = {r['vehicle_id'] for r in soda({'$select': 'vehicle_id,vehicle_type', '$where': f"crash_date >= '{y}' AND (vehicle_type like '%MOTORCYCLE%' OR vehicle_type like '%MOTOR DRIVEN CYCLE%' OR vehicle_type like '%MOPED%' OR vehicle_type like '%AUTOCYCLE%')", '$limit': 500000}, '68nd-jvt3') if r['vehicle_id']}
    D = {}
    for r in P:
        t = r['person_type']; g = 'w' if t == 'PEDESTRIAN' else 'b' if t == 'BICYCLE' else ('m' if r['vehicle_id'] in M else 'c') if t in ('DRIVER', 'PASSENGER') else 'o'
        D.setdefault(r['crash_record_id'], {}).setdefault(g, [0, 0])[0 if r['injury_classification'] == 'FATAL' else 1] += 1
    print('ways', collections.Counter(r['person_type'] for r in P).most_common(), 'motorcycles', len(M)); return P, D, M
def main():
    if '--raw' in sys.argv:
        G = {}; R = list(csv.DictReader(gzip.open(sys.argv[sys.argv.index('--raw') + 1], 'rt'))); thru = max(r['crash_date'] for r in R)[:10]
    else:
        thru = soda({'$select': 'max(crash_date) as m'})[0]['m'][:10]; y = datetime.date.fromisoformat(thru) - datetime.timedelta(days=366)
        R = soda({'$select': COLS, '$where': f"crash_date >= '{y}' AND (injuries_incapacitating > 0 OR injuries_fatal > 0)", '$limit': 50000}); G = {}
        try: G = ways(y)[1]
        except Exception as e: print('who was hurt: not this time', e)
    t = datetime.date.fromisoformat(thru); since = (t - datetime.timedelta(days=364)).isoformat(); rows, S, lost = [], collections.defaultdict(lambda: [0, 0, 0]), [0, 0]
    for r in R:
        k, h = n(r['injuries_fatal']), n(r['injuries_incapacitating'])
        if not (k or h) or not since <= r['crash_date'][:10] <= thru: continue
        s = S[name(r['street_name'])]; s[0] += k; s[1] += h; s[2] += 1
        try: x, y = float(r['longitude']), float(r['latitude'])
        except ValueError: x = y = 0
        g = G.get(r.get('crash_record_id'), {}); g = ''.join(f'{w}{g[w][0]}{g[w][1]}' for w in 'wbmco' if w in g and max(g[w]) < 10)      # "w01c10" = one person walking seriously hurt, one person in a car killed
        if -87.95 < x < -87.5 and 41.6 < y < 42.05: rows.append([round(x, 4), round(y, 4), k, h, name(r['street_name']), g])
        else: lost[0] += k; lost[1] += h
    if len(rows) < 500: raise RuntimeError(f'only {len(rows)} crashes; keeping the last file')
    top = sorted(((k, *v) for k, v in S.items() if k), key=lambda r: -(r[1] + r[2]))[:12]
    # for looking up a street: every street's name and totals, and which street each dot is on (same order as rows)
    rows.sort(); names = sorted(k for k in S if k); at = {k: i for i, k in enumerate(names)}
    json.dump({'since': since, 'through': thru, 'rows': [r[:4] for r in rows], 'names': names, 'by': [S[k][:2] for k in names], 'on': [at.get(r[4], -1) for r in rows], **({'who': [r[5] for r in rows]} if G else {}), 'streets': [list(r) for r in top], 'noplace': lost}, open(OUT, 'w'), separators=(',', ':'))
    print(len(rows), 'crashes', since, thru, 'killed', sum(r[2] for r in rows), 'hurt', sum(r[3] for r in rows), 'no place', lost, top[:4])
if __name__ == '__main__': main()
