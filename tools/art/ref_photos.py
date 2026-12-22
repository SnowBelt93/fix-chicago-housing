"""Prints small openly licensed reference photos (Wikimedia Commons) into the run log, so nothing is stored in the repo."""
import base64, json, sys, time, urllib.parse, urllib.request
UA = {"User-Agent": "shape-chicago reference (hello@shapechicago.city)"}
api = lambda **k: json.loads(urllib.request.urlopen(urllib.request.Request("https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode({"format": "json", "action": "query", **k}), headers=UA), timeout=60).read())
seen = set()
for q in sys.argv[1:]:
    time.sleep(6)
    d = api(generator="search", gsrsearch="filetype:bitmap " + q, gsrnamespace=6, gsrlimit=8, prop="imageinfo", iiprop="url|extmetadata|size", iiurlwidth=500)
    for _ in range(4):
        if "query" in d: break
        time.sleep(12); d = api(generator="search", gsrsearch="filetype:bitmap " + q, gsrnamespace=6, gsrlimit=8, prop="imageinfo", iiprop="url|extmetadata|size", iiurlwidth=960)
    got = 0
    if "query" not in d: print("NOQ|", q, json.dumps(d)[:200])
    for p in sorted(d.get("query", {}).get("pages", {}).values(), key=lambda p: p["index"]):
        i = p["imageinfo"][0]
        if p["title"] in seen or i["width"] < 900: continue
        if got >= 5: break
        got += 1; seen.add(p["title"]); lic = i["extmetadata"].get("LicenseShortName", {}).get("value", "?")
        try: b = urllib.request.urlopen(urllib.request.Request(i["thumburl"], headers=UA), timeout=60).read()
        except Exception as e: print("skip", p["title"], e); continue
        print("IMG|" + q + "::" + p["title"] + "|" + lic); s = base64.b64encode(b).decode()
        for k in range(0, len(s), 4000): print("B64|" + s[k:k + 4000])
        time.sleep(.6)
