import concurrent.futures as cf, urllib.request, urllib.error, re, html, json, time, socket
UA='Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0 Safari/537.36'
def go(u):
    for t in range(2):
        try:
            r=urllib.request.urlopen(urllib.request.Request(html.unescape(u),headers={'User-Agent':UA,'Accept':'text/html,application/pdf,*/*','Accept-Language':'en-US,en'}),timeout=40)
            b=r.read(300000); m=re.search(rb'<title[^>]*>(.*?)</title>',b,re.S|re.I)
            return [u,r.status,r.geturl() if r.geturl()!=u else '',(m.group(1).decode('utf8','replace').strip()[:140] if m else r.headers.get('content-type',''))]
        except urllib.error.HTTPError as e: s=[u,e.code,'','']; 
        except Exception as e: s=[u,0,'',type(e).__name__+' '+str(e)[:80]]
        if s[1] in (404,410): return s
        time.sleep(3)
    return s
L=[l.strip() for l in open('links.txt') if l.strip()]
with cf.ThreadPoolExecutor(12) as x: R=list(x.map(go,L))
json.dump(R,open('results.json','w'),indent=0)
print(len(R))
