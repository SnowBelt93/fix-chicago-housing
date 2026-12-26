UA = 'Mozilla/5.0 (compatible; ShapeChicagoBot/1.0; +https://shapechicago.city/about/)'
def get(u, n=None):
    try:
        with urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': UA}), timeout=60) as r: b = r.read(n) if n else r.read(); return r.status, r.headers.get('content-type'), b.decode('utf8', 'replace')
    except urllib.error.HTTPError as x: return x.code, '', x.read(300).decode('utf8', 'replace')
    except Exception as x: return 0, '', repr(x)
