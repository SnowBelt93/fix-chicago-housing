import sys, urllib.robotparser, urllib.request, urllib.parse as U, re
src = open('tools/mayor/watch.py').read(); src = src[:src.index('def crawl(')]; exec(src)
P = '''https://johnkellyforchi.com/about
https://alexiforchi.com/about
https://mattbrewer.com/about
https://www.quigleyforchicago.com/about
https://brandonforchicago.com/about
https://susanamendoza.com/bio
https://www.lisaneeforchicago.com/about
https://quinlanforchicago.com/about
https://zoemaformayor.com/meet-zoe
https://williewilson2027.com/
https://dannicformayor.com/
https://cardenas4chicago.com/
https://joeforchicago.com/about
https://joeforchicago.com/
https://www.cookcountytreasurer.com/aboutmaria.aspx
https://www.cookcountytreasurer.com/treasurerbio.aspx
https://www.cookcountyboardofreview.com/commissioner/george-cardenas
https://www.cookcountyboardofreview.com/about/commissioners
https://quigley.house.gov/about
https://illinoiscomptroller.gov/about/susana-a-mendoza
https://www.ilsos.gov/about/bio.html'''.split()
for u in P:
    print('=====', u)
    try:
        rp = urllib.robotparser.RobotFileParser()
        try: rp.parse(urllib.request.urlopen(urllib.request.Request(U.urljoin(u, '/robots.txt'), headers={'User-Agent': UA}), timeout=20).read().decode('utf-8', 'replace').splitlines())
        except Exception: rp.parse([])
        if not rp.can_fetch('ShapeChicagoBot', u): print('robots says no'); continue
        real, h = get(u); t = paras(h)
        if len(' '.join(t).split()) < 60: t = paras(rendered(u)) or t
        print(real); s = 0
        for p in t:
            s += len(p); print('-', p[:900])
            if s > 6500: break
    except Exception as e: print('failed', e)
