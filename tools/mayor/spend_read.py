import re, urllib.request, urllib.error, html, json
exec(open('tools/mayor/_get.py').read())
S = 'https://illinoissunshine.org'
t = get(S + '/mayoral-races/')[2]; L = sorted(set(re.findall(r'href="([^"]*(?:committees|candidates)/[^"]*)"', t))); print('HREFS', L[:30])
d = get(S + '/api-documentation/')[2]; x = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', re.sub(r'<script.*?</script>|<style.*?</style>', ' ', d, flags=re.S)))); print('DOC links', sorted(set(re.findall(r'href="([^"]*api[^"]*)"', d)))[:60])
i = x.lower().find('expenditures'); print('DOC', [x[m.start() - 200:m.start() + 500] for m in re.finditer(r'xpenditures? ', x)][:6])
for u in [S + l if l.startswith('/') else l for l in L if '19323' in l][:2]:
    s, c, t = get(u); print('COMMITTEE', u, s, len(t)); y = re.sub(r'<script.*?</script>|<style.*?</style>', ' ', t, flags=re.S)
    for m in re.finditer(r'<table.*?</table>', y, re.S): print('TABLE', [re.sub(r'<[^>]+>|\s+', ' ', q).strip() for q in re.findall(r'<th[^>]*>(.*?)</th>', m[0], re.S)][:12], m[0].count('<tr'))
    print('LINKS', sorted(set(re.findall(r'(?:href|src|url|sAjaxSource)["\']?\s*[=:]\s*["\']([^"\']*(?:expend|api|csv|download|receipt|d2)[^"\']*)', t)))[:40])
    z = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', y))); j = z.lower().find('spen'); print('TEXT', z[:1500])
t = get('https://publicgoodpolicy.github.io/mayoral-money/mayoral-money-data.js')[2]; i = t.index('__MM_DATA__'); D, _ = json.JSONDecoder().raw_decode(t, t.index('{', i)); print('CASH', json.dumps(D['cash'])[:3000], D['vintage']); print('COMMS', {k: (v['cand'], v['name']) for k, v in D['committees'].items()})
