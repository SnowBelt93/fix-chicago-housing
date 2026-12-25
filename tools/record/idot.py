"""Vehicles a day on Chicago streets from the Illinois Department of Transportation (Average Annual Daily Traffic, newest
year published) -> tools/raw/record/src/idot_aadt.json.gz: {"layer", "rows": [[road, year counted, vehicles, [[lon, lat], ...]], ...]}."""
import json, gzip, os, urllib.request, urllib.parse
OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'raw', 'record', 'src'); os.makedirs(OUT, exist_ok=True)
BASE = 'https://gis1.dot.illinois.gov/arcgis/rest/services/AdministrativeData/AADT_Historical/MapServer'
def get(u, **q):
    q.setdefault('f', 'json'); r = urllib.request.Request(u + '?' + urllib.parse.urlencode(q), headers={'User-Agent': 'Mozilla/5.0 (compatible; shapechicago-data/1.0)'})
    return json.load(urllib.request.urlopen(r, timeout=180))
svc = get(BASE); L = sorted(svc['layers'], key=lambda l: l['name']); print([(l['id'], l['name']) for l in L], flush=True)
lay = L[-1]; info = get(f"{BASE}/{lay['id']}"); F = [f['name'] for f in info['fields']]; print(lay, F, flush=True)
pick = lambda *w: next((f for x in w for f in F if f.upper() == x), None)
V, Y, N = pick('AADT'), pick('AADT_YR', 'AADT_YEAR'), pick('ROAD_NAME')
rows, off, step = [], 0, min(1000, info.get('maxRecordCount') or 1000)
while True:
    d = get(f"{BASE}/{lay['id']}/query", where='1=1', geometry='-87.95,41.64,-87.52,42.03', geometryType='esriGeometryEnvelope', inSR=4326, outSR=4326,
            spatialRel='esriSpatialRelIntersects', outFields=','.join(x for x in (V, Y, N) if x), returnGeometry='true', geometryPrecision=5, resultOffset=off, resultRecordCount=step)
    fs = d.get('features') or []
    if not fs: print('end', off, d.get('error')); break
    for f in fs:
        a = f['attributes']
        for p in (f.get('geometry') or {}).get('paths', []): rows.append([a.get(N), a.get(Y), a.get(V), p])
    off += len(fs)
    if len(fs) < step and not d.get('exceededTransferLimit'): break
print(len(rows), rows[:2])
if len(rows) > 1000: gzip.open(os.path.join(OUT, 'idot_aadt.json.gz'), 'wt').write(json.dumps({'layer': lay['name'], 'rows': rows}))
