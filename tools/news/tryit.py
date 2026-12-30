"""Our own number beside a news story, with a button that opens the tool at that choice (owner, Dec. 30, 2026).
wardtag.py runs this after it tags wards, so every news update gets both. It adds to each story
  "y": {"k": rule, "n": number, "l": what it is, "b": button, "u": link}
and writes news/data/top.json: the newest stories for each subject on the home page.

Rules read the headline only. The exact ones win over the general ones (the 2028 gap, all the stadium sites, a building's ward), and the one named first in the headline wins. Every number comes from our own tools (tools/news/facts.json, tools/mayor/facts.json,
bears/data/sites.json) or the permit records, never from the story. Labels say what the number is and never whether an idea is good.
   python3 tools/news/tryit.py -v   lists what matched."""
import json, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); P = lambda *a: os.path.join(ROOT, *a); J = lambda *a: json.load(open(P(*a), encoding='utf-8'))
B, M = J('tools', 'news', 'facts.json'), J('tools', 'mayor', 'facts.json'); LV, HO, TR = B['levers'], M['homes'], {k: v['riders'] for k, v in M['transit'].items()}
usd = lambda v: f'${v / 1000:.1f}B'.replace('.0B', 'B') if v >= 1000 else f'${v:.0f}M'          # v in $ millions
opt = lambda k, i: abs(LV[k][i][1])
hm = lambda v: f'{round(v, -2):,}'
trips = lambda k: f'{round(TR[k], -2) if TR[k] >= 1000 else round(TR[k], -1):,}'
# outside the city, or not the city's own budget
SUB = r'\b(Evanston|Skokie|Oak Park|Naperville|Aurora|Elgin|Joliet|Elmhurst|Barrington|Schaumburg|Highland Park|Wilmette|Cicero|Berwyn|Wheaton|Lombard|Rosemont|Glenview|Deerfield|Hinsdale|Lake Forest|Bolingbrook|suburb\w*)\b'
OTHER = SUB + r'|\b(CPS|school|schools|state budget|transit budget|NITA|CTA|Metra|Pace|Cook County|Cook Co|county|federal|Illinois’? budget)\b'
def bud(k, rx, n, l, b='Try it in the budget', v='', no=OTHER): return (k, rx, no, n, l, b, f'/budget/?try={k}{v}')
def line(k, rx, name=''): return ('t-' + k, rx, None, trips(k), 'weekday trips that wouldn’t be on transit today, in our model', 'See the route', f'/transit/?try={k}')
def home(k, rx, v, l='homes by 2041, in our simulator', q=None, no=SUB): return ('h-' + k, rx, no, hm(v), l, 'Try it on the map', f'/housing/?try={q or k}')
BUS = r'(bus|BRT|lane|corridor)'
R = [
  # the budget
  bud('head', r'head tax|tax on (large|big|corporate) employers|corporate head', usd(LV['head']), 'a year from $25 a month per worker at large employers'),
  bud('lease', r'(lease|cloud) tax', usd(opt('lease', 4)), 'more a year if the lease and cloud tax goes to 20%', v=':4'),
  bud('garb', r'(garbage|trash|refuse) (fee|tax|charge)|pickup fee', usd(opt('garb', 2)), 'a year if the garbage fee covered the full cost', v=':2'),
  bud('cong', r'congestion (fee|charge|pric\w+|tax|toll)', usd(opt('cong', 1)), 'a year from a $3 downtown fee, by the Metropolitan Planning Council’s estimate', v=':1'),
  bud('tnc', r'(uber|lyft|rideshare|ride-share|ride-hail\w*).{0,40}(tax|fee|surcharge)|(tax|fee|surcharge).{0,40}(uber|lyft|rideshare|ride-share|ride-hail)', usd(opt('tnc', 3)), 'a year from 77 cents more on every Uber and Lyft trip', v=':3', no=OTHER + r'|divvy|bike'),
  bud('groc', r'grocery tax', usd(LV['groc']), 'a year from a 1% city tax on groceries'),
  bud('amuse', r'(amusement|ticket) tax', usd(opt('amuse', 1)), 'a year from raising the ticket tax to 10%'),
  bud('bet', r'(sports betting|gambling|sportsbook).{0,30}tax|tax.{0,30}(sports betting|sportsbook)', usd(opt('bet', 0)), 'a year from raising the sports betting tax to 20%'),
  bud('bch', r'bring chicago home|(real estate )?transfer tax|mansion tax', usd(LV['bch']), 'a year from a higher tax on sales over $1 million'),
  bud('vlot', r'(vacant|empty) (lot|land|propert\w+).{0,25}(tax|fee|fine)|(tax|fee|fine).{0,25}(vacant|empty) (lot|land|propert)', usd(opt('vlot', 0)), 'a year from the new charge on empty lots and buildings'),
  bud('cams', r'(bus|bike)[ /\w]{0,18}lane.{0,30}(camera|enforce|ticket)|smart streets|(camera|enforce\w*).{0,30}(bus|bike)[ /\w]{0,12}lane', usd(opt('cams', 0)), 'a year from citywide bus and bike lane cameras', no=SUB),
  bud('tif', r'\bTIF\b.{0,20}surplus|surplus.{0,20}\bTIF\b', usd(opt('tif', 3)), 'more for the city if the TIF surplus matched 2026’s $1 billion', v=':3'),
  bud('svct', r'(tax on services|services? tax)', usd(opt('svct', 2)), 'a year at most from the city’s share of a sales tax on services', v=':2'),
  bud('bonds', r'(police|misconduct|legal).{0,30}settlements?.{0,30}(borrow|bond)|(borrow|bond)\w*.{0,30}settlement', usd(LV['bonds']), 'of a police settlement comes due in 2028. The city can borrow it or pay it', no=SUB + r'|county'),
  bud('ptax', r'property tax(es)?.{0,30}(hike|increase|raise|levy|freeze)|(hike|raise|raising|increase|freeze|levy).{0,30}property tax', f'${B["home100"]}', 'more a year on a typical home for each $100 million added to the city’s levy', 'Try a change', ':100', OTHER + r'|refund|assess\w*|exemption|delinquent|\bsales?\b|\bTIF\b'),
  ('pens', r'pension', r'\b(CPS|teacher\w*|state pension|suburb\w*|county|CTA|Metra)\b', re.search(r'2027 payment\s*(\$[\d.]+B)', B['pensionsText'])[1], 'the city’s pension payment in 2027', 'Change the payments', '/pensions/'),
  # trains and buses
  line('rle', r'red line extension|\bRLE\b'), line('ashland', rf'ashland.{{0,40}}{BUS}|{BUS}.{{0,40}}ashland'), line('western', rf'western (ave\w*)?.{{0,40}}{BUS}|{BUS}.{{0,40}}western ave'), line('pulaski', rf'pulaski.{{0,40}}{BUS}|{BUS}.{{0,40}}pulaski'),
  line('orange', r'orange line extension|ford city.{0,20}(extension|orange)'), line('yellow', r'yellow line extension|old orchard.{0,20}extension'), line('circle', r'circle line'), line('midcity', r'mid-?city transitway'),
  line('through', r'through[- ]?(running|trains?|service)|union station.{0,40}(o.hare|through)'), line('tunnel', r'metra.{0,30}tunnel|downtown tunnel'), line('every', r'metra.{0,40}(electrif|electric (train|service|locomotive))|electrif\w+.{0,30}metra'), line('ri', r'rock island'),
  # homes
  home('adu', r'coach house|\badus?\b|granny flat|accessory dwelling|basement (unit|apartment)', HO['adu'], 'homes by 2041 from coach houses and basement units citywide, in our simulator', no=SUB + r'|demoli|replace'),
  home('build', r'build act|state housing (bill|law|plan|package)|missing middle|pritzker.{0,40}(housing|zoning)', HO['build'], 'homes in Chicago by 2041 from allowing two- and three-flats on every residential lot'),
  home('stair', r'single[- ]stair|one[- ]stair', HO['stair+'], 'more homes by 2041 with six stories allowed near the L, in our simulator', 'tod:3,stair'),
  home('aro', r'affordable requirements? ordinance|\bARO\b|inclusionary zoning', HO['aro'][1][1], 'affordable homes by 2041 at today’s 20%, with six stories allowed near the L', 'tod:3,aro:1'),
  home('pre', r'aldermanic prerogative|alderperson\w* veto', HO['pre+'], 'more homes by 2041 with six stories allowed near the L, in our simulator', 'tod:3,pre'),
  home('office', r'office.{0,35}(conver|into (apartments|homes|housing|residen))|conver\w+.{0,35}office|lasalle (street|corridor|st\b).{0,30}(conver|apartment|housing|residen)', HO['office'][1], 'homes by 2041 if a quarter of the office space that could convert does', 'office:2'),
  home('str', r'airbnb|short-?term rental|vacation rental|home-?shar', HO['str'][1], 'homes back on the market if short-term rentals were limited to main homes', 'str:2'),
  home('social', r'social housing|residential investment corp', HO['social'], 'homes by 2041 from tripling the city’s social housing fund'),
  home('vac', r'vacan\w+ tax|empty homes tax', HO['vac'], 'homes back in use by 2041 from a tax on empty homes'),
  home('rentc', r'rent control|rent cap', abs(HO['rentc']), 'fewer homes by 2041 if rent control covers new buildings, in our simulator'),
  home('down', r'downzon', abs(HO['down']), 'fewer homes by 2041 from downzoning, in our simulator'),
  home('tod', r'(transit-oriented|upzon\w*|near (the |CTA |L )?(train|transit|L stations?))', HO['tod'][2], 'homes by 2041 from allowing six stories near every L station', 'tod:3'),
  home('lots', r'city-owned (lots?|land)|(vacant|empty) lots? (program|sale|initiative)|chiblockbuilder', HO['lots'], 'homes by 2041 from two-flats on half of the city’s empty lots'),
]
# the Bears: a site's name in the headline, and the share of fans who could come by train there
S = J('bears', 'data', 'sites.json')['sites']
for k, name, rx in (('hammond', 'Hammond', r'hammond|wolf lake|indiana'), ('arlington', 'Arlington Park', r'arlington'), ('southworks', 'South Works', r'south works|quantum'), ('reese', 'Michael Reese', r'michael reese|bronzeville'), ('bridgeport', 'Rate Field', r'bridgeport|rate field|35th street'), ('onecentral', 'the north end of Soldier Field', r'one central'), ('rebuild', 'Soldier Field', r'soldier field')):
    if k in S: R.append(('b-' + k, rx, None, f'{round(S[k]["share"] * 100)}%', f'of fans would take a train to {name}, by our estimate', 'See this site', f'/bears/#s={k}', 'bears'))
R.append(('b-all', r'.', None, str(len(S)), 'stadium sites compared on trains, traffic, parking and hotels', 'Compare the sites', '/bears/', 'bears'))
R.append(('gap', r'\bbudget\b|shutdown|deficit|credit rating|downgrade|\bbond rating', OTHER, usd(B['gap']), 'short in the 2028 budget, by our estimate', 'Close the gap', '/budget/', 'budget'))
R = [(r[0], re.compile(r[1], re.I), re.compile(r[2], re.I) if r[2] else None, *r[3:7], r[7] if len(r) > 7 else None) for r in R]

def num(k):
    """One rule's number by its name, for pages that aren't news (decisions, bills, the calendar)."""
    r = next(r for r in R if r[0] == k); return dict(k=k, n=r[3], l=r[4], b=r[5], u=r[6])

ADDR = re.compile(r'\b(\d{1,5})(?:-\d+)? (North|South|East|West|N\.?|S\.?|E\.?|W\.?) ((?:\d+(?:st|nd|rd|th)|[A-Z][a-z]+(?: [A-Z][a-z]+)?)) (Street|Avenue|Road|Boulevard|Drive|Place|Parkway|Court|Terrace|St|Ave|Rd|Blvd|Dr|Pl|Pkwy|Ct)\b')
AB = {'Street': 'St', 'Avenue': 'Ave', 'Road': 'Rd', 'Boulevard': 'Blvd', 'Drive': 'Dr', 'Place': 'Pl', 'Parkway': 'Pkwy', 'Court': 'Ct', 'Terrace': 'Ter'}
try: WD = {w['ward']: w['last12'] for w in J('tracker', 'data.json')['wards']}
except Exception: WD = {}
def match(i):
    t, g = i['t'].replace("'", '’'), i.get('g') or []
    hit = {}
    for k, rx, no, n, l, b, u, need in R:
        if (need and need not in g) or ('bears' in g) != k.startswith('b-'): continue
        m = rx.search(t)
        if m and not (no and no.search(t)): hit[k] = (m.start(), dict(k=k, n=n, l=l, b=b, u=u))
    one = {k: v for k, v in hit.items() if k not in ('gap', 'b-all')}
    if one and not ('bears' in g and len(one) > 1): return min(one.values(), key=lambda v: v[0])[1]
    if hit: return (hit.get('b-all') or hit.get('gap') or next(iter(hit.values())))[1]
    if {'housing', 'development', 'zoning'} & set(g) and 'bears' not in g and (i.get('wq') or [''])[0] == 'addr' and i['w'][0] in WD:      # a building with an address: what's going up around it, and what that lot allows
        m = ADDR.search(i['t']) or ADDR.search(i.get('x') or '')
        if m: a = f'{m[1]} {m[2][0]} {m[3]} {AB.get(m[4], m[4])}'; w = i['w'][0]; return dict(k='lot', n=f'{WD[w]:,}', l=f'home{"" if WD[w] == 1 else "s"} permitted in Ward {w} in the past year', b='See the zoning here', u='/lot/?q=' + a.replace(' ', '+'))
    return None

# ---- the newest stories on each subject of the home page. A story goes to the first subject that fits, so two cards never show the same one
RACE = re.compile(r'\b(mayoral|mayor[’\']?s race|race for mayor|run(?:ning)? for mayor|giannoulias|mendoza|quigley|pappas|holberg|cardenas|quinlan|carter[- ]walters|willie wilson|matt(?:hew)? brewer|lisa nee|zoe ma)\b', re.I)
STATE = re.compile(r'\b(illinois (?:law|house|senate|lawmaker|legislat|bill)\w*|new illinois laws|springfield|pritzker|state (?:law|lawmaker|rep|sen|bill|house|senate|legislat)\w*|general assembly|statehouse|veto session)\b', re.I)
has = lambda i, *k: any(x in (i.get('g') or []) for x in k)
SUBJ = [('bears', lambda i: has(i, 'bears')), ('race', lambda i: bool(RACE.search(i['t']))), ('state', lambda i: bool(STATE.search(i['t']))), ('budget', lambda i: has(i, 'budget') and not re.search(OTHER, i['t'], re.I)),
        ('transit', lambda i: has(i, 'transit')), ('housing', lambda i: has(i, 'housing', 'development', 'zoning') and not re.search(SUB + r'|fannie|freddie|mortgage rate|private equity|\bfund\b|refinanc|\bheat’?s\b', i['t'], re.I))]
DIGEST = re.compile(r'^(daily chicagoan|the rundown|morning)|chicago report$|deal sheet$|^(photos?|video)\b', re.I)      # newsletters and round-ups
STOP = set('the a an of in on for to and as is at with chicago chicagos city new by from after its it over amid could be will what who how has have'.split())
words = lambda t: {w for w in re.split(r'[^a-z0-9$]+', re.sub(r'[’\']', '', t.lower())) if len(w) > 2 and w not in STOP}
def top(L, n=4):
    out, of = {}, {}
    for i in L: of[i['u']] = next((k for k, f in SUBJ if f(i)), None) if not DIGEST.search(i['t'].strip()) else None
    for k, _ in SUBJ:
        pick = []
        for i in sorted(L, key=lambda i: i['d'], reverse=True):
            if of[i['u']] != k: continue
            w = words(i['t'])
            if any(len(w & p[1]) >= 3 for p in pick) or sum(p[0]['s'] == i['s'] for p in pick) >= 2: continue
            pick.append((i, w))
            if len(pick) == n: break
        out[k] = [{x: (re.sub(r'\s*\|\s*(LIVE|Opinion|Video)$', '', p[0][x], flags=re.I) if x == 't' else p[0][x]) for x in ('t', 'u', 's', 'd', 'y', 'x') if x in p[0]} for p in pick]
    return out
def run(N):
    for i in N['items']:
        i.pop('y', None); y = match(i)
        if y: i['y'] = y
    json.dump(dict(updated=N.get('updated'), **top(N['items'])), open(P('news', 'data', 'top.json'), 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
if __name__ == '__main__':
    f = P('news', 'data', 'news.json'); N = json.load(open(f, encoding='utf-8')); run(N); json.dump(N, open(f, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    if '-v' in sys.argv:
        from collections import Counter
        print(Counter(i['y']['k'] for i in N['items'] if 'y' in i).most_common()); print(sum('y' in i for i in N['items']), 'of', len(N['items']))
        for i in N['items']:
            if 'y' in i and i['y']['k'] not in ('gap', 'lot', 'b-all'): print(i['y']['k'], '|', i['y']['n'], i['y']['l'][:50], '|', i['t'][:110])
        T = json.load(open(P('news', 'data', 'top.json')))
        for k in T:
            if k != 'updated': print('\n' + k); [print('  ', x['d'][5:10], x['s'][:14], '|', x['t'][:100], '|', x.get('y', {}).get('k')) for x in T[k]]
