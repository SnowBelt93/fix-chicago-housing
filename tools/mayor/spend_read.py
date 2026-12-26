import re, urllib.request, urllib.error, html, json
exec(open('tools/mayor/_get.py').read())
S = 'https://illinoissunshine.org'
d = get(S + '/api-documentation/')[2]; i = d.find('download all of the data'); print('NEAR', re.sub(r'\s+', ' ', d[i - 500:i + 200]))
for m in re.finditer(r'href="([^"]*(?:amazonaws|\.zip|\.csv|bulk|data)[^"]*)"', d): print('HREF', m[1])
import urllib.parse
def head(u):
    try:
        r = urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': UA}, method='HEAD'), timeout=60); return r.status, dict(r.headers)
    except Exception as x: return repr(x)
for m in sorted(set(re.findall(r'href="([^"]*(?:amazonaws|\.zip|bulk)[^"]*)"', d))): print('HEAD', m, head(m if m.startswith('http') else S + m))
x = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', d))); j = x.find('expenditures Information about committee expenditures'); print('FIELDS', x[j:j + 2600]); k = x.find('/api/expenditures'); print('ENDPOINT', x[k - 300:k + 2500])
