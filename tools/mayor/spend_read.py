import re, urllib.request, urllib.error, html, json, time
exec(open('tools/mayor/_get.py').read())
S = 'https://illinoissunshine.org'
d = get(S + '/api-documentation/')[2]; x = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', d))); k = x.find('Terms of use and attribution'); print('TERMS', x[k:k + 2500])
a = get(S + '/about/')[2]; i = a.find('id="data"'); i = i if i > 0 else a.find("id='data'"); print('ABOUT', re.sub(r'\s+', ' ', a[i:i + 2500])); print('AHREF', [h for h in re.findall(r'href=["\']([^"\']+)', a) if re.search(r'zip|csv|amazon|sql|dump', h)])
mask = lambda b: re.sub(r'"(last_name|first_name|address1|address2|employer|occupation|zipcode)": "[^"]*"', r'"\1": "x"', b)
for u in ('/api/expenditures/?committee_id=25960&last_name__ilike=Democratic%20Party%25', '/api/expenditures/?committee_id=19323', '/api/expenditures/?committee_id=19323&expended_date__ge=2026-07-01&datatype=csv', '/api/receipts/?committee_id=25185&amount__ge=50000&received_date__ge=2015-01-01', '/committees/19323', '/committees/citizens-for-giannoulias-19323/', '/committees/'):
    s, c, b = get(S + u); print('URL', u, s, c, len(b), re.sub(r'\s+', ' ', mask(b))[:700] if s == 200 else ''); time.sleep(1)
