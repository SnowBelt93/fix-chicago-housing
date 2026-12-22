"""Street details for the downtown model (lanes, one-way, crosswalks, parking lots, rail yards) from the Geofabrik extract of OpenStreetMap.
Writes tools/art/osm_streets.json.gz. No names of people or businesses are kept, only street names."""
import gzip, json, re, sys
import osmium
W, S_, E, N = -87.665, 41.840, -87.590, 41.925
KEEP = {"building", "building:part", "height", "building:height", "min_height", "building:levels", "building:min_level", "roof:shape", "roof:height", "roof:levels", "roof:colour", "roof:orientation", "building:colour", "building:material", "natural", "water", "waterway", "leisure", "landuse", "man_made", "surface", "amenity", "highway", "railway", "bridge", "layer", "tunnel", "sport", "type", "start_date", "lanes", "width"}
KEEP |= {"oneway", "footway", "crossing", "crossing:markings", "cycleway", "cycleway:left", "cycleway:right", "cycleway:both", "lanes:forward", "lanes:backward", "lanes:bus", "busway", "service", "parking", "junction", "turn:lanes", "parking:both", "parking:left", "parking:right"}

RD = re.compile("motorway|trunk|primary|secondary|tertiary|residential|unclassified|living_street|service|cycleway")
out = {"streets": [], "cross": [], "ground": []}
class H(osmium.SimpleHandler):
    def way(self, w):
        t = dict(w.tags); hw = t.get("highway", ""); k = None
        if RD.search(hw): k = "streets"
        elif t.get("footway") in ("crossing", "sidewalk"): k = "cross"
        elif t.get("amenity") == "parking" or t.get("landuse") in ("railway", "construction") or t.get("railway") == "platform" or t.get("leisure") in ("swimming_pool", "playground"): k = "ground"
        if not k: return
        try: g = [[round(n.lon, 6), round(n.lat, 6)] for n in w.nodes]
        except osmium.InvalidLocationError: return
        if not any(W < x < E and S_ < y < N for x, y in g): return
        out[k].append({"id": w.id, "t": {a: b for a, b in t.items() if a in KEEP or (a == "name" and k == "streets")}, "g": g})
    def node(self, n):
        h = n.tags.get("highway")
        if h in ("traffic_signals", "crossing", "bus_stop") and W < n.location.lon < E and S_ < n.location.lat < N: out["cross"].append({"t": {a.k: a.v for a in n.tags if a.k in KEEP}, "p": [round(n.location.lon, 6), round(n.location.lat, 6)]})
H().apply_file(sys.argv[1], locations=True)
print({k: len(v) for k, v in out.items()})
json.dump(out, gzip.open("tools/art/osm_streets.json.gz", "wt"), separators=(",", ":"))
