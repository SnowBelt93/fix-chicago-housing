"""Facade facts for every small residential building in Chicago, from the Cook County Assessor (x54s-btds, latest year).
Only the building's own columns: no names, no addresses."""
import urllib.request, urllib.parse, json, csv, io, gzip, time
B = 'https://datacatalog.cookcountyil.gov'
def get(u):
    for t in range(6):
        try: return urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'shapechicago.city'}), timeout=300).read()
        except Exception as e: print('retry', e, flush=True); time.sleep(10 * (t + 1))
    raise SystemExit('failed')
y = json.loads(get(B + '/resource/x54s-btds.json?$select=max(year)%20as%20y'))[0]['y']
sel = 'pin,card,class,char_ext_wall,char_roof_cnst,char_type_resd,char_porch,char_gar1_size,char_gar1_att,char_bsmt,char_attic_type,char_bldg_sf,char_renovation'
rows, head, off = [], None, 0
while True:
    q = urllib.parse.urlencode({'$select': sel, '$where': f"year={y} AND township_code in('70','71','72','73','74','75','76','77')", '$order': 'pin,card', '$limit': 50000, '$offset': off})
    r = list(csv.reader(io.StringIO(get(f'{B}/resource/x54s-btds.csv?{q}').decode())))
    head = head or r[0]; rows += r[1:]; print(off, len(r) - 1, flush=True)
    if len(r) - 1 < 50000: break
    off += 50000
with gzip.open('cook_facade_chi.csv.gz', 'wt', newline='') as f: w = csv.writer(f); w.writerow(head); w.writerows(rows)
