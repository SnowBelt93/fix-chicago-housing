"""The site's header nav, defined once. Run `python3 tools/site/nav.py` after changing it: it rewrites the
<nav class="sc-nav"> in every page (with the right item marked as the current page), and tools/progress/build.py
and tools/site/hubs.py import nav_for() for the pages they write. Phones get a single Menu button built from this
same markup (shape/shape.js), with the line under each name.

Five plain links, no menus (owner, Dec. 29, 2026): each opens a page that leads to everything under it. News, stories
and the rest are on the home page and in the footer. The names never change from page to page, so the tabs never move.
"""
import os, re

# url, name, the line under it on phones
TOP = [('/2027-budget/', '2027 budget', 'What passed, and what changes'),
       ('/mayor/', 'Race for mayor', 'Fourteen candidates, and your ballot'),
       ('/address/', 'Your address', 'Your ward, ballot, zoning and grants'),
       ('/progress/', 'City data', 'Housing, getting around, city money'),
       ('/simulators/', 'Tools', 'Simulators, lessons and shared plans')]
RACE_OFF = '2027-04-06'      # after the runoff shape.js takes the race out of the bar; the footer keeps it

# pages that sit under another item light up that item (longest match wins)
UNDER = {'/progress/decisions/city-budget-2027/': '/2027-budget/', '/progress/decisions/city-election-2027/': '/mayor/', '/ballot/': '/mayor/', '/lot/': '/address/', '/grants/': '/address/', '/wards/': '/address/',
         '/tracker/': '/progress/', '/housing/': '/simulators/', '/transit/': '/simulators/', '/budget/': '/simulators/', '/pensions/': '/simulators/', '/bears/': '/simulators/',
         '/learn/': '/simulators/', '/plans/': '/simulators/', '/history/': '/simulators/'}
ALONE = ('/progress/decisions/',)     # What's next covers every subject, so no tab lights up

def current(path):
    if path.startswith(ALONE) and path not in UNDER: return None
    best = max((k for k in [*UNDER, *(t[0] for t in TOP)] if path.startswith(k)), key=len, default=None)
    return UNDER.get(best, best)

def nav_for(path):
    cur = current(path)
    def a(u, n, s):
        race = f' class="sc-race" data-off="{RACE_OFF}"' if u == '/mayor/' else ''
        name = f'<span class="sc-nl">{n}</span><span class="sc-ns" aria-hidden="true">Mayor</span>' if race else n
        return f'<a href="{u}"{race} data-s="{s}"' + (' aria-current="page"' if u == cur else '') + f'>{name}</a>'
    return '<nav class="sc-nav" aria-label="Shape Chicago pages">' + ''.join(a(*t) for t in TOP) + '</nav>'

NAV_RE = re.compile(r'<nav class="sc-nav" aria-label="[^"]*">.*?</nav>', re.S)

def rewrite(root):
    n = 0
    for dp, dn, fn in os.walk(root):
        dn[:] = [d for d in dn if d not in ('node_modules', 'tools', '.git', 'progress')]   # progress pages come from build.py
        for f in fn:
            if not f.endswith('.html'): continue
            p = os.path.join(dp, f); s = open(p, encoding='utf-8').read()
            if not NAV_RE.search(s): continue
            rel = '/' + os.path.relpath(dp, root).replace(os.sep, '/') + '/'
            rel = '/' if rel == '/./' else rel
            t = NAV_RE.sub(lambda m: nav_for(rel), s, count=1)
            if t != s: open(p, 'w', encoding='utf-8').write(t); n += 1
    return n

if __name__ == '__main__':
    root = os.path.join(os.path.dirname(__file__), '..', '..')
    print(rewrite(os.path.abspath(root)), 'pages updated')
