"""The transit and housing ideas on the campaigns' form (campaign/form.js) and on a candidate's page (campaign/plan.js).
Numbers come from our own simulators (facts.json, written by facts.cjs), the background and links from housing/index.html and transit/data/presets.json,
so nothing is typed twice. Titles say what the idea does, in neutral words. Never add an idea with a number that has no source.
   python3 tools/mayor/items.py  ->  campaign/items.json.   Ids are kept in saved drafts: never reuse or rename one."""
import json, os, re
H = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(H)); P = lambda *a: os.path.join(ROOT, *a)
F = json.load(open(os.path.join(H, 'facts.json'))); HO, TR = F['homes'], F['transit']
rn = lambda v, k=100: int(round(v / k) * k)
# ---- background text and links, from the housing simulator's own policy cards
t = open(P('housing', 'index.html')).read(); i = t.index('const POLICIES = ['); body = t[i:t.index('\n];', i)]; POL = {}
for c in re.split(r'\n  \{(?=key:)', body)[1:]:
    k = re.match(r'key:"(\w+)"', c)[1]; w = re.search(r'what:"((?:[^"\\]|\\.)*)"', c); s = re.search(r'\bsrc:(\[\[.*?\]\])', c, re.S); POL[k] = (w[1].replace('\\"', '"') if w else '', json.loads(s[1]) if s else [])
LVL = 'We count what each height would add by 2041, on its own, beyond what today’s zoning already allows.'
OWN = 'Homes are what this would add by 2041 on its own, in our housing simulator.'
WITH = 'This one only changes what gets built where taller buildings are allowed. The number is what it adds if six-story buildings were allowed near every L station.'
tier = lambda k, n: [[l, rn(v)] for l, v in list(zip(['Up to 3 stories', 'Up to 4 stories', 'Up to 6 stories', 'Up to 12 stories'], HO[k]))[:n]]
def pol(k, title, homes=None, note=OWN, key=None, **x): return dict(id=key or k, t=title, **({'homes': rn(homes)} if homes is not None else {}), i=[POL[k][0], note], s=POL[k][1][:6], **x)
CODE = [['Chicago Zoning Ordinance', 'https://codelibrary.amlegal.com/codes/chicago/latest/chicagozoning_il/0-0-0-49197']]
HOUSING = [
  ['Where new homes can go', [
    dict(id='tod', t='Allow taller buildings near L stations', q='How tall?', lv=tier('tod', 4) + [['Towers at the busiest stations', rn(HO['tod'][4])]], i=['Within half a mile of every L station in the city.', LVL], s=CODE),
    dict(id='metra', t='Allow taller buildings near Metra stations', q='How tall?', lv=tier('metra', 4), i=['Within half a mile of every Metra station in the city.', LVL], s=CODE),
    dict(id='corr', t='Allow apartments on main streets', q='How tall?', lv=tier('corr', 4), i=['Along 38 commercial streets, such as Western, Ashland, Pulaski and 63rd.', LVL], s=CODE),
    pol('build', 'Allow two- and three-flats on every residential lot', HO['build']),
    pol('camb', 'Allow four-story apartment buildings on every residential lot', HO['camb']),
    pol('comm', 'Let apartments go up on commercial land without a zoning change', HO['comm']),
    pol('adu', 'Allow coach houses and basement units in every ward', HO['adu'])]],
  ['Getting homes approved and built', [
    pol('pre', 'Limit an alderperson’s say over housing in their ward', HO['pre+'], WITH, more=1),
    pol('permits', 'Speed up building permits', HO['permits+'], WITH, more=1),
    pol('stair', 'Allow small apartment buildings with one staircase', HO['stair+'], WITH, more=1),
    pol('mega', 'Help the nine biggest planned projects get built', HO['mega'], 'We count half of the homes still planned as built by 2041. That share is our assumption.'),
    dict(id='office', t='Turn empty downtown offices into homes', q='How much?', lv=[[f'{p}% of the space that could convert', rn(v)] for p, v in zip((10, 25, 50), HO['office'])], i=['About 27% of downtown office space could be converted, by one estimate. Projects already in the works cover about a tenth of that.', OWN], s=[['Sun-Times', 'https://chicago.suntimes.com/other-views/2026/08/03/building-housing-affordable-requirements-ordinance-regulations-development-lylena-estabine'], ['WBEZ', 'https://www.wbez.org/real-estate-development/2025/04/25/office-residential-conversions-apartments-housing-downtown']]),
    pol('lots', 'Build on the city’s empty lots', HO['lots'], 'We count two homes a lot on half of the lots.'),
    pol('vland', 'Help pay to build on private empty lots', HO['vland'])]],
  ['Affordable homes and renters', [
    dict(id='aro', t='Change how many homes in new buildings must be affordable', q='To what?', lv=[[l, rn(v[0]), rn(v[1])] for l, v in zip(['10% of homes', 'Keep it at 20%', '30% of homes', 'End the requirement'], HO['aro'])], i=[POL['aro'][0], 'The numbers are for six-story buildings near every L station. Studies disagree on how much a higher requirement slows building; ours is a middle estimate.'], s=POL['aro'][1][:6]),
    pol('social', 'Triple the city’s fund for social housing', HO['social'], 'About 30% of them would be affordable. We count the homes by 2041.'),
    pol('vac', 'Tax homes that sit empty', HO['vac'], 'We count one in ten of them coming back into use. That share is our assumption.'),
    dict(id='str', t='Limit short-term rentals like Airbnb', q='How far?', lv=[['Let wards ban new ones', rn(HO['str'][0])], ['Only in someone’s main home', rn(HO['str'][1])]], i=[POL['str'][0], 'We count the homes that would go back to long-term renters.'], s=POL['str'][1]),
    pol('rentc', 'Limit how much rents can go up (rent control)', HO['rentc'], 'The number is for rent control that covers new buildings too. We don’t have one for rent control that leaves them out.')]]]
PR = json.load(open(P('transit', 'data', 'presets.json'))); PR = {p['id']: p for p in (PR if isinstance(PR, list) else PR['presets'])}
rc = lambda v: int(round(v, -6 if v < 1e9 else -8))
def pre(k, title, info): p = PR[k]; c = sorted({rc(x) for x in TR[k]['cost']}); return dict(id=k, t=title, trips=rn(TR[k]['riders'], 100 if TR[k]['riders'] >= 1000 else 10), cost=c, i=[info, 'New trips are ones that wouldn’t be on transit today, in our model. The cost is in today’s dollars.'], s=p.get('sources') or [])
BUS = 'All-day bus lanes and priority at traffic lights for today’s buses, about 15% faster. In the region’s 2026 plan.'
M9 = [k for k in PR if k.startswith('m-')] + ['ri', 'me']; assert len(M9) == 9
TRANSIT = [
  ['Buses', [pre('western', 'Faster buses on Western Avenue', BUS), pre('ashland', 'Bus rapid transit on Ashland Avenue', 'Buses in their own lanes with stations, as the CTA planned in 2013 and then shelved. In the region’s 2026 plan.'), pre('pulaski', 'Faster buses on Pulaski Road', BUS), pre('fullerton', 'Faster buses on Fullerton', BUS), pre('garfield', 'Faster buses on 55th and Garfield', BUS), pre('cottage', 'Faster buses on Cottage Grove', BUS),
     dict(id='ebus', t='Switch all CTA buses to electric', cost=[1800000000, 3100000000], i=['The CTA plans an all-electric fleet by 2040. The cost is what that adds, from its 2022 plan.'], s=[['CTA Charging Forward', 'https://www.transitchicago.com/assets/1/6/Charging_Forward_Report_2-10-22_(FINAL).pdf']])]],
  ['The L', [pre('orange', 'Extend the Orange Line to Ford City', 'Studied in 2009. The CTA isn’t studying it now.'), pre('greenjp', 'Bring the Green Line back to Jackson Park', 'The tracks east of Cottage Grove closed in 1982. An idea in the region’s 2026 plan, with no official cost, so the cost is ours.'), pre('yellow', 'Extend the Yellow Line to Old Orchard', 'Studied from 2009 to 2012. The CTA isn’t studying it now.'), pre('circle', 'Build the Circle Line’s southern half', 'Studied from 2006 to 2009. It would link the lines without going through the Loop. The CTA isn’t studying it now.'), pre('midcity', 'Build the Mid-City line near Cicero Avenue', 'A new L from Jefferson Park past Midway to 87th Street. An idea in the region’s 2026 plan, with no official cost, so the cost is ours.')]],
  ['Metra', [pre('through', 'Run Metra trains through Union Station', 'Trains from one side of the region would carry on to the other, such as Aurora to O’Hare. In Metra’s October 2026 draft plan.'), pre('tunnel', 'Dig a downtown tunnel for Metra', 'Proposed by the group Star:Line Chicago, not by Metra. It would join the lines on both sides of downtown.'),
     dict(id='allday', t='Run more trains all day on Metra’s lines', cost=[rc(min(TR[k]['cost'][0] for k in M9)), rc(max(TR[k]['cost'][0] for k in M9))], each=1, i=['Nine line projects are in the region’s 2026 plan. Say which ones come first.', 'The cost is for each line, in today’s dollars.'], s=PR['m-bnsf']['sources']),
     pre('every', 'Make every Metra line electric with level boarding', 'No agency has priced it, so the cost is ours.')]],
  ['Riding every day', [dict(id='often', t='Run CTA buses and trains more often', ask='How much more often, and how would you pay for it?', i=['The cost depends on how much service you’d add, so we don’t give one.'], s=[]), dict(id='police', t='Put more police on trains and buses', ask='How many, and how would you pay for it?', i=['The cost depends on the plan, so we don’t give one.'], s=[]), dict(id='staff', t='Put more transit workers on trains and in stations', ask='How many, and how would you pay for it?', i=['The cost depends on the plan, so we don’t give one.'], s=[]), dict(id='fare', t='Keep CTA fares where they are', ask='For how long?', i=['Fares are frozen until the middle of 2027 under the state’s new transit law.'], s=[['NITA transition plan', 'https://nita.illinois.gov/uploads/files/meeting-materials/Ad-Hoc-Transition-Committee/072226-Ad-Hoc-Committee-meeting/Ad-Hoc-Committee-Meeting-7.22.26.pdf']])]]]
OUT = dict(read=F['read'], t=TRANSIT, h=HOUSING); ids = [x['id'] for g in TRANSIT for x in g[1]] + [x['id'] for g in HOUSING for x in g[1]]; assert len(ids) == len(set(ids))
for g in TRANSIT + HOUSING:
    for x in g[1]: assert all(u.startswith('http') for _, u in x['s']) and all(x['i']), x['id']
json.dump(OUT, open(P('campaign', 'items.json'), 'w'), ensure_ascii=False, separators=(',', ':')); print(len(ids), 'ideas;', os.path.getsize(P('campaign', 'items.json')) // 1024, 'KB')
for g in TRANSIT + HOUSING:
    print('\n' + g[0]); [print('  ', x['id'], '|', x['t'], '|', x.get('homes', ''), x.get('trips', ''), x.get('cost', ''), x.get('lv', ''), '|', len(x['s'])) for x in g[1]]
