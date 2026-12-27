"""The newest renovation permits, for the two-flats story's count of flats turned into one house without a teardown.
Same query as tools/record/wanted.json (no names or contacts are requested). Used by .github/workflows/stories.yml, which
doesn't commit the file. Keeps the copy already here if the city's portal doesn't answer or sends back less than before."""
import csv, gzip, io, json, os, time, urllib.parse, urllib.request
TOOLS = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); OUT = os.path.join(TOOLS, 'raw', 'record', 'permits_reno_units.csv.gz')
w = next(x for x in json.load(open(os.path.join(TOOLS, 'record', 'wanted.json'))) if x.get('save_as') == 'permits_reno_units')
url = f"https://data.cityofchicago.org/resource/{w['id']}.csv?" + urllib.parse.urlencode({'$limit': 5000000, '$select': w['select'], '$where': w['where']})
count = lambda b: sum(1 for _ in csv.DictReader(io.StringIO(b.decode('utf-8'))))
old = count(gzip.open(OUT, 'rb').read())
for t in range(4):
    try:
        b = urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0 (compatible; shapechicago-data/1.0)'}), timeout=900).read(); n = count(b)
        if n < old * .99: print(f'only {n:,} rows, had {old:,}: keeping the copy already here')
        else: gzip.open(OUT, 'wb').write(b); print(f'{n:,} renovation permits (had {old:,})')
        break
    except Exception as e: print('retry', t, e, flush=True); time.sleep(30 * (t + 1))
else: print('the portal didn’t answer: keeping the copy already here')
