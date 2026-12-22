"""Downtown Chicago from OpenStreetMap for the home page city: shoreline, water, piers, parks, beaches, paths of the parks,
buildings and building parts (heights, levels, roofs). Runs in Actions. Output: tools/art/osm_downtown.json.gz"""
import gzip, json, time, urllib.parse, urllib.request
HOSTS = ["https://overpass-api.de/api/interpreter", "https://overpass.kumi.systems/api/interpreter", "https://overpass.private.coffee/api/interpreter"]
BOX = "41.840,-87.665,41.925,-87.590"
KEEP = {"building", "building:part", "height", "building:height", "min_height", "building:levels", "building:min_level", "roof:shape", "roof:height", "roof:levels", "roof:colour", "roof:orientation", "building:colour", "building:material", "natural", "water", "waterway", "leisure", "landuse", "man_made", "surface", "amenity", "highway", "railway", "bridge", "layer", "tunnel", "sport", "type", "start_date", "lanes", "width"}
Q = {"water": 'way["natural"~"coastline|water|beach|sand"];relation["natural"~"water|beach"];way["waterway"];way["man_made"~"breakwater|pier|groyne"];relation["man_made"~"breakwater|pier"];',
     "green": 'way["leisure"~"park|garden|pitch|marina|stadium|track"];relation["leisure"~"park|garden|stadium"];way["landuse"~"grass|recreation_ground|railway"];relation["landuse"~"grass|railway"];way["natural"~"wood|scrub"];node["natural"="tree"];',
     "build": 'way["building"];relation["building"];way["building:part"];relation["building:part"];',
     "roads": 'way["highway"~"motorway|trunk|primary|secondary|tertiary|residential|unclassified|pedestrian|footway|path|_link"];way["railway"~"rail|subway|light_rail"];'}
def ask(q):
    for k in range(9):
        try:
            r = urllib.request.Request(HOSTS[k % 3], data=urllib.parse.urlencode({"data": q}).encode(), headers={"User-Agent": "shape-chicago art prep"}); return json.loads(urllib.request.urlopen(r, timeout=300).read())
        except Exception as e: print("retry", k, e, flush=True); time.sleep(15 + 10 * k)
    raise SystemExit("gave up")
out = {}
pt = lambda g: [[round(p["lon"], 6), round(p["lat"], 6)] for p in g]
for name, body in Q.items():
    d = ask(f"[out:json][timeout:240][bbox:{BOX}];({body});out geom;"); L = []
    for e in d["elements"]:
        t = {k: v for k, v in e.get("tags", {}).items() if k in KEEP or (k == "name" and name != "roads" or k == "name" and "highway" in e["tags"])}
        if e["type"] == "node": L.append({"t": t, "p": [round(e["lon"], 6), round(e["lat"], 6)]})
        elif e["type"] == "way" and e.get("geometry"): L.append({"id": e["id"], "t": t, "g": pt(e["geometry"])})
        elif e["type"] == "relation": L.append({"id": -e["id"], "t": t, "m": [[m.get("role", ""), pt([p for p in m["geometry"] if p])] for m in e.get("members", []) if m["type"] == "way" and m.get("geometry")]})
    out[name] = L; print(name, len(L), flush=True)
json.dump(out, gzip.open("tools/art/osm_downtown.json.gz", "wt"), separators=(",", ":"))
