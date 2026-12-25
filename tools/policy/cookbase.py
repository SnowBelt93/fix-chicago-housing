"""Would Chicago win or lose if Cook County's towns shared the growth in their business property, the way the Twin Cities have since 1971?
Reads the Cook County Assessor's assessed values (dataset uzyt-m557) as sums by year, township and major class. No parcel, owner or address is requested. Chicago is exactly eight of the townships.
Writes tools/raw/policy/cook_base.json: {year: {township: {class digit: [assessed value, parcels]}}}.   Runs in Actions (the county's portal isn't reachable from the workspace)."""
import json, os, sys, time, urllib.parse, urllib.request
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); OUT = os.path.join(ROOT, 'tools', 'raw', 'policy'); os.makedirs(OUT, exist_ok=True)
B = 'https://datacatalog.cookcountyil.gov/resource/'
def get(i, **q):
    u = f'{B}{i}.json?' + urllib.parse.urlencode({'$' + k: v for k, v in q.items()})
    for t in range(4):
        try: return json.load(urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'shapechicago.city data job'}), timeout=280))
        except Exception as x:
            b = getattr(x, 'read', lambda: b'')(); print('retry', type(x).__name__, str(x)[:80], b[:200], flush=True); time.sleep(8 * (t + 1))
    return []
print('columns', sorted((get('uzyt-m557', limit=1) or [{}])[0]), flush=True)
D = {}
for y in range(2007, 2027):
    R = get('uzyt-m557', select='township_name,substring(class,1,1) as c,sum(board_tot) as v,sum(certified_tot) as w,count(*) as n', where=f"year='{y}'" if '--str' in sys.argv else f'year={y}', group='township_name,c', limit=5000)
    if not R: print(y, 'nothing', flush=True); continue
    for r in R:
        v = float(r.get('v') or r.get('w') or 0)
        if v: D.setdefault(str(y), {}).setdefault(r.get('township_name', '?'), {})[r.get('c', '?')] = [round(v), int(r['n'])]
    print(y, len(R), 'rows', f"{sum(x[0] for t in D.get(str(y), {}).values() for x in t.values()):,}", flush=True)
json.dump(D, open(os.path.join(OUT, 'cook_base.json'), 'w'), separators=(',', ':'), sort_keys=True)
