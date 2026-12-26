import re, urllib.request, urllib.error, html, json
UA = 'Mozilla/5.0 (compatible; ShapeChicagoBot/1.0; +https://shapechicago.city/about/)'
def get(u, n=None):
    try:
        with urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': UA}), timeout=60) as r: b = r.read(n) if n else r.read(); return r.status, r.headers.get('content-type'), b.decode('utf8', 'replace')
    except urllib.error.HTTPError as x: return x.code, '', x.read(300).decode('utf8', 'replace')
    except Exception as x: return 0, '', repr(x)
S = 'https://illinoissunshine.org'
print('ROBOTS', get(S + '/robots.txt')[2][:600])
s, c, t = get(S + '/committees/19323/'); print('COMMITTEE', s, len(t)); x = re.sub(r'<script.*?</script>|<style.*?</style>', ' ', t, flags=re.S); print('LINKS', sorted(set(re.findall(r'(?:href|src|url)[=:]\s*["\']([^"\']*(?:expend|api|csv|download|receipt)[^"\']*)', t)))[:40])
for m in re.finditer(r'<table.*?</table>', x, re.S): h = re.findall(r'<th[^>]*>(.*?)</th>', m[0], re.S); print('TABLE', [re.sub(r'<[^>]+>|\s+', ' ', q).strip() for q in h][:12], m[0].count('<tr'))
print('SCRIPT', re.findall(r'(?:ajax|fetch|getJSON|\$\.get)[^;]{0,200}', t)[:8])
for u in ('/api/expenditures/?committee_id=19323&limit=2', '/api/expenditures/?committee_id=19323&limit=2&order_by=expended_date', '/api-documentation/', '/api/committees/?id=19323', '/api/filed-docs/?committee_id=19323&limit=2', '/committees/19323/expenditures/', '/expenditures/?committee_id=19323'):
    s, c, b = get(S + u); b = re.sub(r'"(last_name|first_name|address1|address2|employer|occupation)": "[^"]*"', r'"\1": "x"', b); print('URL', u, s, c, len(b), re.sub(r'\s+', ' ', b)[:500])
t = get('https://publicgoodpolicy.github.io/mayoral-money/mayoral-money-data.js')[2]; i = t.index('__MM_DATA__'); D, _ = json.JSONDecoder().raw_decode(t, t.index('{', i)); print('MM keys', list(D), D['fields']); k, v = next(iter(D['committees'].items())); print('committee', k, {a: (b if not isinstance(b, list) else b[-2:]) for a, b in v.items()})
print('other scripts', re.findall(r'src="([^"]+)"', get('https://publicgoodpolicy.github.io/mayoral-money/')[2])[:20])
