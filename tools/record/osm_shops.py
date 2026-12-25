"""Every shop, restaurant, office, clinic and gym on OpenStreetMap in Chicago -> tools/raw/record/src/osm_shops.json.gz:
[[kind, lon, lat, house number, street], ...]. A second source for which ground floors are in use. No names are kept: an office can carry a person's own name."""
import json, gzip, os, urllib.request, urllib.parse
OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'raw', 'record', 'src'); os.makedirs(OUT, exist_ok=True)
BB = '41.64,-87.95,42.03,-87.52'
Q = '[out:json][timeout:600];(' + ''.join(f'nwr[{k}]({BB});' for k in ('shop', 'office', 'healthcare', 'craft', 'amenity~"^(restaurant|cafe|bar|fast_food|pub|bank|pharmacy|dentist|doctors|clinic|childcare|kindergarten|veterinary|ice_cream|studio|theatre|cinema|coworking_space|place_of_worship|arts_centre|community_centre|social_facility|library|post_office)$"'.replace('amenity~', '"amenity"~'), 'leisure~"^(fitness_centre|sports_centre|dance|escape_game)$"'.replace('leisure~', '"leisure"~'))) + ');out center tags;'
d = None
for host in ('https://overpass-api.de/api/interpreter', 'https://overpass.kumi.systems/api/interpreter', 'https://overpass.private.coffee/api/interpreter'):
    try:
        d = json.load(urllib.request.urlopen(urllib.request.Request(host, urllib.parse.urlencode({'data': Q}).encode(), {'User-Agent': 'shapechicago-data/1.0'}), timeout=900))
        if len(d.get('elements', [])) > 5000: break
        print(host, len(d.get('elements', [])), str(d.get('remark'))[:200], flush=True)
    except Exception as e: print(host, e, flush=True)
rows = []
for e in (d or {}).get('elements', []):
    t, c = e.get('tags', {}), e.get('center') or e
    if 'lat' in c: rows.append([next((f'{k}={t[k]}' for k in ('shop', 'amenity', 'leisure', 'healthcare', 'office', 'craft') if k in t), '?'), round(c['lon'], 6), round(c['lat'], 6), t.get('addr:housenumber', ''), t.get('addr:street', '')])
print(len(rows), rows[:3])
if len(rows) > 5000: gzip.open(os.path.join(OUT, 'osm_shops.json.gz'), 'wt').write(json.dumps(rows))
