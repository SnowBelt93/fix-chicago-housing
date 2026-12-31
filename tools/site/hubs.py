"""The pages that lead to everything else (owner, Dec. 29, 2026: "a one stop shop ... but it needs to make sense"): /2027-budget/, /address/, /simulators/ (named Tools),
and, called by tools/progress/build.py, City data (/progress/ and its three groups) and What's next (/progress/decisions/).   python3 tools/site/hubs.py writes the first three.
Styles: shape/hub.css. News cards: shape/topics.js. Never edit the pages; edit here.

The 2027 budget: rates and start dates come from the ordinances in the City Clerk's records (fetched by tools/budget/fetch_2027.py on main -> tools/raw/budget/b27.json), not from news stories.
Revenue ordinance SO2026-0030854, Article XII: Article V (the ticket tax) and Section 7 of Article I (Uber and Lyft) start Jan. 6, Section 13 of Article I (nicotine pouches) April 1, the rest Jan. 1."""
import json, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); sys.path.insert(0, os.path.join(ROOT, 'tools', 'site'))
from nav import nav_for, NAV_RE
P = lambda *a: os.path.join(ROOT, *a)
esc = lambda s: str(s).replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;').replace('"', '&quot;')
MON = ['', 'Jan.', 'Feb.', 'March', 'April', 'May', 'June', 'July', 'Aug.', 'Sept.', 'Oct.', 'Nov.', 'Dec.']
FULL = ['', 'January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December']
SITE = 'https://shapechicago.city'
def header(path):
    h = open(P('press', 'index.html'), encoding='utf-8').read(); m = re.search(r'<header class="sc-head.*?</header>', h, re.S).group(0)
    return NAV_RE.sub(lambda _: nav_for(path), m, count=1)
def doc(path, title, desc, main, og='progress', tail=''):
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<link rel="icon" href="/shape/icon.svg" type="image/svg+xml"><link rel="icon" href="/favicon.ico" sizes="32x32"><link rel="apple-touch-icon" href="/shape/icon-180.png"><link rel="manifest" href="/site.webmanifest"><script src="/shape/guard.js"></script>
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{esc(title)} · Shape Chicago</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{SITE}{path}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:image" content="{SITE}/shape/art/og-{og}.jpg">
<meta name="twitter:card" content="summary_large_image">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Instrument+Sans:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/shape/shape.css"><link rel="stylesheet" href="/shape/hub.css">
</head>
<body>
{header(path)}
<main class="hub">
{main}
</main>
<footer class="sc-foot" data-sc-foot>Not affiliated with the City of Chicago.</footer>
<script src="/shape/shape.js"></script><script src="/shape/topics.js" defer></script>{tail}
</body>
</html>
'''
def img(src):      # an icon's or a picture's path, with its size so nothing jumps
    p = src if src.startswith('/') else f'/shape/art/icons/{src}.webp'
    return f'<img src="{p}" alt="" loading="lazy">'
def top(h, lede, art='', trail=None, updated=''):
    t = '<a href="/">Home</a> › ' + ''.join(f'<a href="{u}">{n}</a> › ' for u, n in trail or []) + h
    pic = f'<img class="sc-pgart" src="{art}" alt="" decoding="async">' if art else ''
    return f'<div class="top sc-pghead"><div><p class="sc-trail">{t}</p><h1>{h}</h1><p class="sc-lede">{lede}</p>{f"<p class=sc-updated>{updated}</p>" if updated else ""}</div>{pic}</div>'
def q(i, name, line, url): return f'<a class="h-q" href="{url}">{img(i)}<span><b>{name}</b><span>{line}</span></span><i aria-hidden="true">›</i></a>'
def qg(*L): return '<div class="h-qg">' + ''.join(q(*x) for x in L) + '</div>'
def card(h, body, extra=''): return f'<section class="h-card"{extra}><h2>{h}</h2>{body}</section>'
def tryit(y): return f'<a class="sc-try" href="{y["u"]}"><b>{y["n"]}</b><span>{y["l"]}</span><em>{y["b"]}</em></a>'      # our number and the tool behind it (tools/news/tryit.py); shape/guard.js scTry() writes the same
def news(k, **d): return f'<section class="h-card" data-news="{k}"' + ''.join(f' data-{a}="{b}"' for a, b in d.items()) + ' hidden></section>'
def art(slug): return f'/shape/art/progress/{slug}.webp'

# ------------------------------------------------------------------ the 2027 budget
CLERK = lambda r: f'https://chicityclerkelms.chicago.gov/Search/Legislation?keywords={r}'
# what it's called, today, the Mayor's last plan (Dec. 24), what passed. Blue marks a change from today.
TAX = [('Property tax', '$1.87 billion levy', 'No increase', 'No increase'),
       ('Uber and Lyft airport trips', '$5 a trip', '$7 a trip', '$7 a trip'),
       ('Uber and Lyft, every trip', '$1.13', '$1.90', '$1.13'),
       ('Event tickets', '9%', '9%', '10% for two years'),
       ('Alcohol sold in stores', '1.5%', '3%', '3%'),
       ('Sports betting', '10.25%', '20%', '20%'),
       ('Cigarettes, a pack', '$1.18', '$1.18', '$2'),
       ('Nicotine pouches, a can', 'None', 'None', '$1.75'),
       ('Short-term rental surcharge', '6%', '6%', '8%'),
       ('Leased equipment and cloud software', '15%', '16.25%', '15%'),
       ('Tax on large employers', 'None', 'Dropped Dec. 11', 'None'),
       ('Empty lots', 'None', '$1,900 a lot', '$2,500 a lot'),
       ('Bus and bike lane cameras', 'Downtown pilot', 'Citywide in 2028', 'Citywide in 2027'),
       ('Borrowing for police settlements', '$283 million', '$351 million', '$350 million')]
HOME = [TAX[1], TAX[3], TAX[4]]
SPEND = [('Homelessness', '$30.5 million', '$15.5 million'), ('Libraries', '$30.1 million', 'About $30 million'), ('Summer jobs', '$14 million', 'None added'), ('Violence prevention', '$4 million', '$4.1 million')]
YOU = [('b_property', 'No city property tax increase', 'The city sets about a fifth of a typical bill.'), ('b_drive', 'Airport rides cost $2 more', 'The city’s fee on Uber and Lyft trips to O’Hare, Midway and McCormick Place goes from $5 to $7.'),
       ('b_sales', 'Higher taxes on some purchases', 'Event tickets, store-bought alcohol, cigarettes, nicotine pouches and short-term rentals.'), ('bus_lane', 'Bus and bike lane cameras citywide', 'Today they cover downtown only.')]
CITY = [('$614M', 'short in 2028, by our estimate'), ('$350M', 'borrowed to pay police settlements'), ('$60M+', 'may not come in, says the Mayor’s budget office'), ('304', 'empty city jobs frozen')]
WHEN = [('Jan. 1', 'The budget year begins', 'Higher taxes start on store-bought alcohol, cigarettes, sports betting, short-term rentals and car rentals. The city begins adding bus and bike lane cameras outside downtown.'),
        ('Jan. 6', 'Event tickets and airport rides', 'The ticket tax goes to 10%. Streaming stays at 10.25%. Uber and Lyft trips to O’Hare, Midway and McCormick Place go to $7.'),
        ('April 1', 'Nicotine pouches', 'A new tax of $1.75 a can.'),
        ('May 3', 'Relief on old parking and camera tickets', 'Pay the original fine by Aug. 31 and the city waives the late penalties. It covers tickets finalized by the end of 2025.'),
        ('July 1', 'Empty lots', 'Whoever owns a lot that day owes $2,500 and has to register it, for $25 a year. Side yards, community gardens, sites about to be built on and some lower-income owners are exempt.'),
        ('Jan. 1, 2029', 'The ticket tax returns to 9%', 'The increase lasts two years.')]
ALSO = [('Car rentals', 'From 50 cents to $2.75 a rental'), ('New driveways at homes', 'A one-time permit goes from $10 to $50'), ('Backyard hens', 'Register by July 1, up to six on a standard lot'), ('Budget analysis', 'The City Council gets its own budget office')]
SRC27 = [('2027 Revenue Ordinance, City Clerk', CLERK('SO2026-0030854')), ('2027 Management Ordinance, City Clerk', CLERK('SO2026-0030855')), ('Chicago Sun-Times, Dec. 29', 'https://chicago.suntimes.com/city-hall/2026/12/29/chicago-city-council-budget-mayor-brandon-johnson'),
         ('CBS Chicago, Dec. 29', 'https://www.cbsnews.com/chicago/news/chicago-city-council-less-than-24-hours-2027-budget/'), ('WTTW, Dec. 29', 'https://news.wttw.com/2026/12/29/budget-set-vote-would-use-funds-earmarked-mental-health-services-prevent-library-cuts'),
         ('Streetsblog Chicago, Dec. 29', 'https://chi.streetsblog.org/2026/12/29/council-passes-budget-that-speeds-up-citywide-bus-bike-lane-enforcement-but-creates-new-hurdles-for-complete-streets'),
         ('Chicago Tribune via Yahoo, Dec. 29', 'https://www.yahoo.com/news/politics/articles/chicago-aldermen-narrowly-pass-budget-232500022.html'), ('FOX 32, Dec. 29', 'https://www.fox32chicago.com/news/chicago-government-shutdown-midnight-budget-deadline'),
         ('ABC7, Dec. 24, the Mayor’s last plan', 'https://abc7chicago.com/post/mayor-brandon-johnson-shares-amended-budget-proposal-chicago-city-council-christmas-eve-deadline-looms/20194472/'),
         ('Illinois Policy, Dec. 29, on borrowing', 'https://www.illinoispolicy.org/chicago-passes-record-17-6-billion-budget-that-risks-credit-downgrade/'), ('Fitch’s rating, Dec. 7', 'https://sg.finance.yahoo.com/news/fitch-cuts-chicago-credit-rating-223421219.html')]
CHECKED27 = 'Dec. 29, 2026'
def cmp(R, cols=('Today', 'Mayor’s plan', 'Passed')):
    cls = lambda r: 'ch' if r[-1] != r[1] and not re.match(r'No |None|About', r[-1]) and len(cols) == 3 else 'n'
    return (f'<table class="h-cmp"' + (f' style="--c:{len(cols)}"' if len(cols) != 3 else '') + '><thead><tr>' + ''.join(f'<th>{c}</th>' for c in cols) + '</tr></thead><tbody>'
            + ''.join(f'<tr><th scope="row">{r[0]}</th>' + ''.join(f'<td>{v}</td>' for v in r[1:-1]) + f'<td class="{cls(r)}">{r[-1]}</td></tr>' for r in R) + '</tbody></table>')
nums = lambda L: '<div class="h-nums">' + ''.join(f'<div><b>{a}</b><span>{b}</span></div>' for a, b in L) + '</div>'
def votes27():
    """Each alderperson's vote on the budget, once the City Clerk posts the roll call (tools/raw/budget/b27.json, copied here from main)."""
    try: L = json.load(open(P('tools', 'raw', 'budget', 'b27.json'), encoding='utf-8'))
    except FileNotFoundError: L = []
    V = next((a['votes'] for r in L if r['record'] == 'SO2026-0030854' for a in r['actions'] if len(a.get('votes') or []) >= 45), None)
    if not V: return '<p class="h-p">This list appears when the City Clerk posts the roll call. Each name will link to the ward’s record.</p>'
    W = {w['ald']['name'].split(',')[0].lower(): (w['w'], w['ald']['name']) for w in json.load(open(P('wards', 'data', 'wards.json'), encoding='utf-8'))['wards'] if w.get('ald', {}).get('name')}
    g = {'Yes': [], 'No': []}
    for n, v in V:
        w = W.get(n.split(',')[0].lower()); k = 'Yes' if v.lower().startswith('y') else 'No' if v.lower().startswith('n') else None
        if k and w: g[k].append((w[0], n.split(',')[0]))
    return '<div class="h-vote">' + ''.join(f'<div><h3>{k}, {len(L)}</h3><ul>' + ''.join(f'<li><a href="/wards/#{w}" translate="no">{esc(n)}, {w}</a></li>' for w, n in sorted(L)) + '</ul></div>' for k, L in g.items()) + '</div>'
def budget():
    V = votes27(); im = lambda L: '<ul class="h-im">' + ''.join(f'<li>{img(i)}<div><b>{b}</b><span>{s}</span></div></li>' for i, b, s in L) + '</ul>'
    b = (top('The 2027 budget', 'The City Council passed a $17.6 billion budget 27–23 on Dec. 29, hours before the deadline to avoid a shutdown.', art('capital'), updated=f'Checked {CHECKED27}')
         + f'<div class="h-g2">{card("What changes for you", im(YOU))}{card("What it means for the city", nums(CITY) + "<p class=h-note>Fitch cut the city’s credit rating to BBB-, one step above junk, on Dec. 7.</p>")}</div>'
         + card('Taxes, fees and borrowing', cmp(TAX[:6]) + '<p class="h-note">Blue marks a change from today.</p>' + f'<details class="h-more"><summary>Show the other {len(TAX) - 6}</summary>{cmp(TAX[6:])}</details>', ' id="compare"')
         + '<div class="h-g2">' + card('When each change starts', '<ol class="h-tl">' + ''.join(f'<li><time>{d}</time><div><b>{t}</b><span>{x}</span></div></li>' for d, t, x in WHEN) + '</ol>', ' id="dates"')
         + '<div>' + card('Money added for programs', cmp(SPEND, ('Mayor’s plan', 'Passed'))) .replace('<section class="h-card">', '<section class="h-card" style="margin:0">', 1) + card('Also in the budget', '<ul class="h-rows">' + ''.join(f'<li>{a}<span>{b_}</span></li>' for a, b_ in ALSO) + '</ul>') + (card('How your alderperson voted', V, ' id="votes"') if 'h-vote' not in V else '') + '</div></div>'
         + (card('How your alderperson voted', V, ' id="votes"') if 'h-vote' in V else '') + news('budget')
         + '<section class="h-sec"><h2>Next steps</h2>' + qg(('b_spend', 'Balance the 2028 budget', 'Choose taxes, cuts and spending to close the next gap.', '/budget/'), ('m_vote', 'Race for mayor', 'The next mayor takes office in May and writes the 2028 budget.', '/mayor/')) + '</section>'
         + '<div class="h-go"><button type="button" class="sc-btn" id="shr">Share the comparison</button></div>'
         + '<section class="h-card"><details class="h-src"><summary>Methodology and sources</summary><p>Rates and start dates come from the revenue ordinance the Council passed, as filed with the City Clerk. The Mayor’s column is his last plan, from Dec. 24. The ticket tax covers concerts, sports, theater and other events; streaming and cable are taxed at 10.25% and don’t change. The $7 fee covers O’Hare, Midway and McCormick Place; Navy Pier and Wintrust Arena stay at $5. The vote was 27–23 on taxes and spending and 26–24 on the ordinance that carries them out. WTTW reports that the Mayor won’t veto the budget.</p>'
           '<p>The $614 million is our estimate: the city’s own August forecast for 2028, less the 2027 changes that continue. <a href="/budget/">The budget tool</a> shows the calculation. Dollar figures for programs are the ones each side or the outlets below reported. The $350 million in borrowing is by Illinois Policy’s and the Chicago Tribune’s count.</p>'
           '<p><b>Sources:</b> ' + ' · '.join(f'<a href="{u}" target="_blank" rel="noopener">{t}</a>' for t, u in SRC27) + '</p></details></section>'
         + '<dialog class="h-pic" id="pic" aria-label="Share the comparison"><div class="t"><h2>Share the comparison</h2><button type="button" class="sc-btn" data-x>Close</button></div><img alt="Chicago’s 2027 budget: today, the Mayor’s plan and what passed, in a table" data-src="/shape/art/share-budget-2027.jpg" width="1080" height="1350"><div class="h-go"><button type="button" class="sc-btn primary" data-s hidden>Share the picture</button><a class="sc-btn" href="/shape/art/share-budget-2027.jpg" download="Chicago 2027 budget.jpg">Save the picture</a><button type="button" class="sc-btn" data-c>Copy link</button></div></dialog>')
    tail = '''<script>
(function(){ const d = document.getElementById("pic"), i = d.querySelector("img"), s = d.querySelector("[data-s]"), c = d.querySelector("[data-c]"), url = location.origin + "/2027-budget/"; let f = null;
  document.getElementById("shr").onclick = async () => { if (!i.src) i.src = i.dataset.src; d.showModal(); if (f || !navigator.canShare) return; try { f = new File([await (await fetch(i.dataset.src)).blob()], "Chicago 2027 budget.jpg", {type: "image/jpeg"}); s.hidden = !navigator.canShare({files: [f]}); } catch (e) {} };
  s.onclick = () => navigator.share({files: [f], text: url}).catch(() => {}); c.onclick = () => navigator.clipboard.writeText(url).then(() => { const t = c.textContent; c.textContent = "Copied"; setTimeout(() => c.textContent = t, 1500); }).catch(() => {});
  d.addEventListener("click", e => { if (e.target === d || e.target.closest("[data-x]")) d.close(); }); })();
</script>'''
    return doc('/2027-budget/', 'Chicago’s 2027 budget', 'What Chicago’s 2027 budget changes: every tax and fee today, in the Mayor’s plan and as passed, when each one starts, and what it means for 2028.', b, 'budget-2027', tail)

def share():
    """The 1080 x 1350 picture people share. `python3 tools/site/hubs.py share` writes tools/site/share-budget.html; open it from the site's own server at that size and save it as shape/art/share-budget-2027.jpg."""
    row = {t[0]: t for t in TAX}; L = [('City property tax', '$1.87 billion', 'No increase', 'No increase'), row['Uber and Lyft airport trips'], row['Uber and Lyft, every trip'], row['Event tickets'][:3] + ('10%',), row['Alcohol sold in stores'], row['Cigarettes, a pack'], ('Empty lots', 'None', '$1,900', '$2,500'), ('Cloud and equipment lease tax',) + row['Leased equipment and cloud software'][1:]]
    css = """*{box-sizing:border-box}body{margin:0;width:1080px;height:1350px;background:#e9f2f7;font-family:'Instrument Sans',sans-serif;color:#1a1d21;position:relative}
.h{height:330px;background:linear-gradient(rgba(8,20,38,.15),rgba(8,20,38,.9)),url(/shape/art/home/city-holiday-dusk.webp) 50% 42%/cover;color:#fff;padding:0 60px 34px;display:flex;flex-direction:column;justify-content:flex-end}
h1{font:600 68px/1.04 'Instrument Sans';letter-spacing:-.022em;margin:0}.h p{font-size:31px;margin:12px 0 0}
table{width:960px;margin:30px 60px 0;border-collapse:collapse;background:#fff;border-radius:26px;overflow:hidden}
th,td{padding:21px 18px;text-align:left;font-size:29px;line-height:1.22;border-top:2px solid #dce6ec}thead th{border:0;font-size:25px;color:#5a6069;font-weight:600;padding-top:26px}
td:first-child,thead th:first-child{padding-left:32px}tbody td:first-child{font-weight:600;width:350px}.p{color:#1d4580;font-weight:700;background:#eef4f9}thead .p{color:#1d4580}
.f{position:absolute;left:60px;right:60px;bottom:38px;display:flex;align-items:center;font-size:27px}.f svg{width:38px;height:38px;margin-right:12px}.f b{font-weight:600}.f span{margin-left:auto;color:#5a6069;font-size:22px}"""
    return ('<!doctype html><meta charset="utf-8"><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Instrument+Sans:wght@400;500;600;700&display=swap"><style>' + css + '</style><div class="h"><h1>Chicago’s 2027 budget</h1><p>$17.6 billion, passed 27–23 on Dec. 29, 2026</p></div>'
            '<table><thead><tr><th></th><th>Today</th><th>Mayor’s plan</th><th class="p">Passed</th></tr></thead><tbody>' + ''.join(f'<tr><td>{a}</td><td>{b.replace(" a trip", "")}</td><td>{c.replace(" a trip", "")}</td><td class="p">{d.replace(" a trip", "")}</td></tr>' for a, b, c, d in L) + '</tbody></table>'
            '''<div class="f"><svg viewBox="0 0 24 24"><path fill="#e4002b" d="M12 1 L14.4 7.84 L21.53 6.5 L16.8 12 L21.53 17.5 L14.4 16.16 L12 23 L9.6 16.16 L2.47 17.5 L7.2 12 L2.47 6.5 L9.6 7.84 Z"/></svg><b>shapechicago.city</b><span>Not affiliated with the City of Chicago</span></div>''')

# ------------------------------------------------------------------ Tools, and an address
def simulators():
    b = (top('Tools', 'Test a change to Chicago and see its effect.', '/shape/art/hero.webp')
         + qg(('z_mid', 'Housing', 'Change the zoning and see how many homes get built.', '/housing/'), ('train', 'Transit', 'Draw a new line and see who would ride it.', '/transit/'), ('b_spend', 'Budget', 'Close the 2028 gap: $614 million, by our estimate.', '/budget/'),
              ('p_pay', 'Pensions', 'Change the payments and see what the city owes.', '/pensions/'), ('stadium', 'Bears stadium', 'Compare eight sites, or add your own.', '/bears/'), ('b_people', 'Learn', 'Short lessons on housing, transit and city money.', '/learn/'),
              ('m_vs', 'Community plans', 'Plans other people have shared.', '/plans/'), ('/shape/art/stories/tf_before.webp', 'Then and now', 'Every building, by the decade it was built.', '/history/')))
    return doc('/simulators/', 'Tools', 'Simulators for Chicago housing, transit, the city budget, pensions and the Bears stadium, plus short lessons and plans people have shared.', b, 'simulators')
def address():
    b = (top('Your address', 'One address, everything we have on it.', '/shape/art/wards.webp').replace('class="top sc-pghead"', 'class="top sc-pghead" id="ph"')
         + '<section class="h-card"><form class="h-addr" id="af"><div class="h-in"><input type="text" id="ain" aria-label="A Chicago address" placeholder="2150 N Milwaukee Ave" autocomplete="street-address" autocapitalize="words" enterkeyhint="search"><div class="sugg" id="asg" hidden></div></div><button class="sc-btn primary">Search</button></form>'
           '<button type="button" class="h-loc" id="aloc">Use my location</button><p class="h-msg" id="amsg" aria-live="polite"></p></section>'
         + '<div id="aout"></div>'
         + '<div id="amore">' + qg(('b_civic', 'Ward records', 'Votes, rezonings and street projects in all 50 wards.', '/wards/'), ('m_vote', 'Your ballot', 'Every race and question on Feb. 23.', '/ballot/'), ('coach_house', 'Zoning and rules', 'What can be built on a lot, in 3D.', '/lot/'), ('b_property', 'Grants and assistance', 'Programs for buyers, owners, renters and businesses.', '/grants/')) + '</div>')
    return doc('/address/', 'Your address', 'Type a Chicago address for its alderperson, ballot, zoning, new buildings nearby, grants and ward news.', b, 'address', '<script src="/shape/addr.js"></script><script src="/lot/rules.js"></script><script src="/address/address.js"></script>')

# ------------------------------------------------------------------ What's next: every date, from four places, on one calendar
KIND = {'h': ('City Hall', ''), 'e': ('Elections', 'e'), 's': ('Springfield', 's')}
# dates the elections board, the budget ordinances and the city set. Meetings, debates and open decisions are added by next_events()
FIXED = [('2027-01-01', 'h', 'The 2027 budget takes effect', 'The Council passed it 27–23 on Dec. 29.', 'Higher taxes start on store-bought alcohol, cigarettes, sports betting, short-term rentals and car rentals.', '/2027-budget/#dates', 'When each change starts'),
         ('2027-01-06', 'h', 'Ticket tax and airport ride fees go up', 'Event tickets go to 10%, and airport trips on Uber and Lyft to $7.', 'The ticket tax returns to 9% in 2029. Streaming doesn’t change.', '/2027-budget/#dates', 'When each change starts'),
         ('2027-01-21', 'e', 'Early voting opens downtown', '137 S. State St. and 69 W. Washington St.', 'Any Chicago voter can use either location.', '/ballot/#where', 'Where to vote'),
         ('2027-01-26', 'e', 'Last day for regular voter registration', 'After this, you register in person when you vote.', 'Check your registration with the Board of Elections.', 'https://chicagoelections.gov/', 'Chicago Board of Elections'),
         ('2027-02-08', 'e', 'Early voting opens in every ward', 'Any Chicago voter can use any location.', '', '/ballot/#where', 'Find the nearest three'),
         ('2027-02-23', 'e', 'Election Day', 'Mayor, all 50 City Council seats and three questions.', 'Polls are open 6 a.m. to 7 p.m.', '/ballot/', 'See your ballot'),
         ('2027-04-01', 'h', 'New tax on nicotine pouches', '$1.75 a can.', '', '/2027-budget/#dates', 'When each change starts'),
         ('2027-04-06', 'e', 'Runoff election, if needed', 'If no one wins more than half the vote for mayor.', 'The top two candidates advance. City Council races can go to a runoff too.', '/mayor/', 'Race for mayor'),
         ('2027-05-03', 'h', 'Relief on old parking and camera tickets', 'Pay the original fine and the late penalties are waived.', 'It runs through Aug. 31 and covers tickets finalized by the end of 2025.', '/2027-budget/#dates', 'When each change starts'),
         ('2027-05-17', 'h', 'New term begins', 'The next mayor and City Council take office.', '', '/mayor/', 'Race for mayor'),
         ('2027-06-30', 'h', 'City labor contracts expire', 'Contracts with 30 trade unions and the police.', 'The next mayor will negotiate the new ones.', '/mayor/money/', 'Unions in the mayor’s race'),
         ('2027-07-01', 'h', 'Empty lot tax and registration', 'Owners owe $2,500 a lot, and have to register it.', 'Side yards, community gardens, sites about to be built on and some lower-income owners are exempt.', '/2027-budget/#dates', 'When each change starts')]
def next_events(decisions, meetings, debates):
    """decisions: DECISIONS still open with a date; meetings: build.py meetings() rows; debates: tools/mayor/debates.py UP + its sources."""
    E = [dict(d=d, k=k, n=n, l=l, x=x, u=u, c=c) for d, k, n, l, x, u, c in FIXED]
    fx = {e['d'] for e in E if e['k'] == 'e'}
    for D in decisions:
        if D['vote'] in fx: continue
        E.append(dict(d=D['vote'], k=D.get('kind', 'h'), n=D.get('cal') or D['name'], l=D.get('calx') or D['card'].rstrip('.') + '.', x=D['h1'], u=f'/progress/decisions/{D["slug"]}/', c='How it gets decided', y=D.get('try')))
    for iso, d, h, n, a, u, due, ts in meetings: E.append(dict(d=iso, t=ts, k='h', n='City Council meeting' if 'full City Council' in n else n, l=f'{h[:1].upper() + h[1:]}, City Hall. {a}.', x=(f'Written comments are due {due}. ' if due else '') + 'Open to the public, in person and online.', u=u, c='Agenda and how to comment', m=1))
    for x, src in debates: E.append(dict(d=x['day'], k='e', n=x['n'], l=f'{x["t"].rstrip(".")}. {x["see"].rstrip(".")}.', x=f'{x["who"].rstrip(".")}. {x["at"].rstrip(".")}.', u=src[1], c=src[0]))
    return sorted(E, key=lambda e: (e['d'], e['k'] != 'e'))
def evs(E, months=True):
    out, m = [], ''
    for e in E:
        y, mo, d = e['d'].split('-'); mo = int(mo); name, cl = KIND[e['k']]
        if months and mo != m: out.append(f'<h3 class="h-mon" data-m="{y}-{mo:02d}">{FULL[mo]}</h3>')
        m = mo; ext = ' target="_blank" rel="noopener"' if e['u'].startswith('http') else ''
        out.append(f'<details class="h-ev" data-d="{e["d"]}"{f' data-t="{e["t"]}"' if e.get("t") else ""} data-k="{e["k"]}"><summary><span class="d"><small>{MON[mo]}</small><b>{int(d)}</b></span><span><strong>{e["n"]}</strong><span class="l">{e["l"]}</span><em class="h-tag {cl}">{name}</em></span></summary><div class="h-evb">' + (f'<p>{e["x"]}</p>' if e['x'] else '') + (tryit(e['y']) if e.get('y') else '') + f'<a href="{e["u"]}"{ext}>{e["c"]}</a></div></details>')
    return ''.join(out)
CALADD = card('Add City Hall to your calendar', '<p class="h-p">Every City Council and committee meeting, kept up to date.</p><div class="h-go"><a class="sc-btn" href="webcal://shapechicago.city/api/calendar.ics">Apple or Outlook</a><a class="sc-btn" href="https://calendar.google.com/calendar/r?cid=webcal%3A%2F%2Fshapechicago.city%2Fapi%2Fcalendar.ics" target="_blank" rel="noopener">Google Calendar</a></div>')
def next_page(E, waiting, decided, bills):
    small = lambda L: '<ul class="h-rows">' + ''.join(f'<li><a href="{u}">{n}</a><span>{c}</span></li>' for n, u, c in L) + '</ul>'
    at = [i for i in range(1, len(E)) if E[i]['d'][:7] != E[i - 1]['d'][:7]]; k = min(at, key=lambda i: abs(2 * i - len(E))) if at else len(E)   # two columns, split between months
    b = (top('What’s next', 'City Hall meetings, elections and Springfield deadlines on one calendar.', art('decisions'))
         + '<div class="chips" id="nf" role="group" aria-label="Show" style="margin-top:14px">' + ''.join(f'<button type="button" class="chip" data-f="{k}" aria-pressed="{str(k == "all").lower()}">{t}</button>' for k, t in (('all', 'All'), ('h', 'City Hall'), ('e', 'Elections'), ('s', 'Springfield'))) + '</div>'
         + f'<div class="h-cols" id="nl"><div><section class="h-card" data-cal>{evs(E[:k])}</section></div><div>' + (f'<section class="h-card" data-cal>{evs(E[k:])}</section>' if E[k:] else '') + '<section class="h-card" id="nn" hidden><p class="h-p">Nothing scheduled.</p></section>'
         + (card('Waiting for a date', small(waiting)) if waiting else '') + (card('Decided', small(decided)) if decided else '') + CALADD + '</div></div>'
         + '<section class="h-sec"><h2>Follow along</h2>' + qg(('b_state', 'Springfield bills', f'{bills} state bills on Chicago housing, transit, taxes and pensions.', '/progress/springfield/'), ('b_civic', 'Ward records', 'How each alderperson votes, ward by ward.', '/wards/')) + '</section>')
    tail = '''<script>
(function(){ const L = document.getElementById("nl"), now = /^\\d{4}-\\d\\d-\\d\\d$/.test(new URLSearchParams(location.search).get("day") || "") ? new URLSearchParams(location.search).get("day") : new Intl.DateTimeFormat("en-CA", {timeZone: "America/Chicago"}).format(new Date()); let f = "all";
  const draw = () => { let any = 0; L.querySelectorAll(".h-ev").forEach(e => { const on = e.dataset.d >= now && !(+e.dataset.t * 1000 < Date.now() - 36e5) && (f === "all" || e.dataset.k === f); e.hidden = !on; any += on; }); L.querySelectorAll(".h-mon").forEach(m => { let n = m.nextElementSibling, on = false; while (n && !n.matches(".h-mon")){ if (n.matches(".h-ev") && !n.hidden) on = true; n = n.nextElementSibling; } m.hidden = !on; }); const C = [...L.querySelectorAll("[data-cal]")]; C.forEach(c => { c.hidden = !c.querySelector(".h-ev:not([hidden])"); }); L.classList.toggle("h-one", C.filter(c => !c.hidden).length < 2); document.getElementById("nn").hidden = !!any; };
  document.getElementById("nf").addEventListener("click", e => { const b = e.target.closest("[data-f]"); if (!b) return; f = b.dataset.f; document.querySelectorAll("#nf button").forEach(x => x.setAttribute("aria-pressed", x === b)); draw(); }); draw(); })();
</script>'''
    return doc('/progress/decisions/', 'What’s next', 'Chicago’s City Hall meetings, elections, debates and Springfield deadlines on one calendar.', b, 'decisions', tail)

# ------------------------------------------------------------------ City data: three groups (build.py passes today's numbers: A = {key: (question, answer, line)})
GROUPS = {'housing': ('Housing', ['homes', 'zoning', 'affordable', 'rents', 'projects'], 'housing'), 'around': ('Getting around', ['transit', 'streets'], 'transit'), 'money': ('City money', ['capital'], 'money')}
def data_hub(A, updated):
    b = (top('City data', 'Public records on how Chicago is doing, updated daily.', '/shape/art/progress.webp', updated=f'Updated {updated}')
         + qg((art('homes'), 'Housing', A['homes'][2], '/progress/housing/'), (art('transit'), 'Getting around', A['transit'][2], '/progress/around/'), (art('capital'), 'City money', 'The 2027 budget, building and repairs, and pensions.', '/progress/money/'), ('/shape/art/tracker.webp', 'Permit tracker', 'Every new building in Chicago, on a map.', '/tracker/')))
    return doc('/progress/', 'City data', 'How Chicago is doing on homes, rents, transit, streets and city money, answered from public records every day.', b)
def group(k, A, updated):
    name, ks, nk = GROUPS[k]; L = [(art(x), A[x][0], f'{A[x][1]}. {A[x][2]}', f'/progress/{x}/') for x in ks]
    if k == 'housing': L.append(('/shape/art/tracker.webp', 'Permit tracker', 'Every new building in Chicago, on a map.', '/tracker/')); lede = 'Homes, rents and what gets built.'
    if k == 'around': lede = 'Transit and street safety.'
    if k == 'money':
        lede = 'Where Chicago’s money goes.'
        L = [('/shape/art/budget.webp', 'What is in the 2027 budget?', '$17.6 billion, passed 27–23 on Dec. 29.', '/2027-budget/'), (art('capital'), 'What is Chicago building?', A['capital'][2], '/progress/capital/'), ('/shape/art/pensions.webp', 'What does the city owe on pensions?', 'About $36 billion. 27% of what the four funds need is saved.', '/pensions/')]
    b = top(name, lede, '', [('/progress/', 'City data')], f'Updated {updated}') + qg(*L) + news(nk)
    return doc(f'/progress/{k}/', name, f'{name} in Chicago, from public records: ' + '; '.join(x[1].rstrip('?').lower() for x in L) + '.', b)

# ------------------------------------------------------------------ the home page
EGGS = [('wheel', 'Navy Pier', 55.8, 81.7), ('willis', 'Willis Tower', 56.8, 20), ('fountain', 'Buckingham Fountain', 34.7, 47.3), ('soldier', 'Soldier Field', 6.2, 39.7), ('adler', 'Adler Planetarium', 4.3, 53.1), ('train', 'The L', 49.3, 37.1),
        ('crane', '1010 S. Wells, under construction', 36.3, 16.1), ('fire', 'The Fire’s new stadium, under construction', 25.3, 15.9)]
def home_cards():
    """The stories, their bars and the list inside index.html, written by the page's own script (shape/today.js) run in node, so they show before any script does. The page then swaps in the newest ones."""
    import subprocess
    H, T = P('progress', 'data', 'home.json'), P('news', 'data', 'top.json')
    if not os.path.exists(H): return
    js = 'require(process.argv[1]);const f=globalThis.scToday,R=f=>JSON.parse(require("fs").readFileSync(f,"utf8"));process.stdout.write(JSON.stringify(f(R(process.argv[2]),R(process.argv[3]),new Intl.DateTimeFormat("en-CA",{timeZone:"America/Chicago"}).format(new Date()),{plain:1})))'
    out = json.loads(subprocess.run(['node', '-e', js, P('shape', 'today.js'), H, T], capture_output=True, text=True, check=True).stdout)
    p = P('index.html'); h = open(p, encoding='utf-8').read()
    for k in ('st', 'bars', 'rows'): a, b = f'<!--{k}-->', f'<!--/{k}-->'; h = h[:h.index(a) + len(a)] + out[k] + h[h.index(b):]
    open(p, 'w', encoding='utf-8').write(h)
def home():
    eg = ''.join(f'<button type="button" class="eg" data-e="{k}"{" id=egT" if k == "train" else ""} aria-label="{n}" style="left:{x}%;top:{y}%"></button>' for k, n, x, y in EGGS)
    star = 'M12 1 L14.4 7.84 L21.53 6.5 L16.8 12 L21.53 17.5 L14.4 16.16 L12 23 L9.6 16.16 L2.47 17.5 L7.2 12 L2.47 6.5 L9.6 7.84 Z'
    more = ''.join(f'<a href="{u}">{img(i)}<b>{n}</b><span>{t}</span></a>' for u, i, n, t in (('/progress/', art('homes'), 'City data', 'Housing, getting around and city money'), ('/simulators/', 'z_mid', 'Tools', 'Simulators, lessons and shared plans'), ('/stories/', 'z_3flat', 'Our analysis', 'Two-flats, empty shops and stalled projects'), ('/tracker/', '/shape/art/tracker.webp', 'Permit tracker', 'Every new building, on a map')))
    desc = 'What’s new in Chicago: the city budget, housing, transit, the Bears stadium, the race for mayor and Springfield, with tools to test a change.'
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<link rel="icon" href="/shape/icon.svg" type="image/svg+xml"><link rel="icon" href="/favicon.ico" sizes="32x32"><link rel="apple-touch-icon" href="/shape/icon-180.png"><link rel="manifest" href="/site.webmanifest"><script src="/shape/guard.js"></script>
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>Shape Chicago</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{SITE}/">
<meta property="og:title" content="Shape Chicago">
<meta property="og:description" content="{desc}">
<meta property="og:type" content="website">
<meta property="og:image" content="{SITE}/shape/art/og-home.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#ffffff">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Instrument+Sans:wght@400;500;600;700&display=swap">
<link rel="stylesheet" href="/shape/shape.css"><link rel="stylesheet" href="/shape/hub.css">
<script src="/shape/shape.js" defer></script><script src="/shape/addr.js" defer></script>
<style>
/* The home page (tools/site/hubs.py home()). The city fills the top; everything under it uses shape/hub.css. */
.city{{position:relative;overflow:hidden;margin-top:var(--sc-head);height:clamp(480px,64vh,620px);background:#16203a;color:#fff;isolation:isolate}}.city [hidden]{{display:none !important}}
.pic{{position:absolute;inset:0;overflow:hidden}}.fit{{position:absolute;left:0;top:0;transform-origin:0 0;will-change:transform}}.fit img{{position:absolute;inset:0;width:100%;height:100%;display:block;max-width:none;user-select:none;-webkit-user-drag:none}}
#live,#flakes{{position:absolute;inset:0;width:100%;height:100%;pointer-events:none}}
#dim{{position:absolute;inset:0;background:rgb(10,20,44,var(--dm,.42));opacity:0;transition:opacity .9s}}.city[data-look$=dawn]{{--dm:.38}}.city[data-look$=dusk]{{--dm:.32}}.city[data-look$=night]{{--dm:.24}}
#hl div{{position:absolute;opacity:0;transition:opacity .7s}}#hl div.in{{opacity:1}}#hl img + img{{opacity:0;transform:translateY(1.6%);transition:opacity .7s,transform .9s cubic-bezier(.2,.8,.2,1)}}#hl .in img{{opacity:1;transform:none}}
.eg{{position:absolute;width:48px;height:48px;margin:-24px 0 0 -24px;border:0;background:none;padding:0;cursor:pointer;border-radius:50%;transform:scale(var(--iz,1))}}
.shade{{position:absolute;inset:0;pointer-events:none;background:linear-gradient(rgba(8,20,38,.66),transparent 22%),linear-gradient(90deg,rgba(8,20,38,.82),rgba(8,20,38,.6) 34%,transparent 62%),linear-gradient(transparent 62%,rgba(8,20,38,.88) 88%)}}
.top{{position:absolute;left:0;right:0;top:0;pointer-events:none;box-sizing:border-box;max-width:1120px;margin:0 auto;padding:16px 20px 0;display:flex;flex-wrap:wrap;align-items:baseline;gap:0 14px}}
.city h1{{font:600 24px/1.2 var(--sc-font);letter-spacing:-.015em;margin:0;color:#fff}}.city .day{{margin:0;font-size:15.5px;font-weight:500;color:#fff}}.city #hU{{margin-left:8px}}
#cap{{position:absolute;right:max(20px,calc(50vw - 540px));top:16px;margin:0;background:#fff;color:var(--sc-ink);border-radius:10px;padding:7px 12px;font-size:14px;line-height:1.35;box-shadow:0 3px 14px rgba(10,20,40,.3);pointer-events:none;animation:capin .5s 1.1s both}}#cap b{{display:block;font-weight:600}}#cap span{{color:var(--sc-ink2)}}@keyframes capin{{from{{opacity:0;transform:translateY(6px)}}}}
#trk{{position:absolute;inset:0;display:flex;overflow-x:auto;overflow-y:hidden;scroll-snap-type:x mandatory;scrollbar-width:none;overscroll-behavior-x:contain}}#trk::-webkit-scrollbar{{display:none}}
.st{{flex:0 0 100%;scroll-snap-align:start;scroll-snap-stop:always;display:flex;align-items:flex-end;justify-content:center;padding-bottom:84px;box-sizing:border-box}}.st-in{{width:100%;max-width:1120px;box-sizing:border-box;padding:0 20px}}.st-in > *{{max-width:640px}}
.city .st-k{{margin:0 0 4px;font-size:16px;font-weight:600;color:#fff}}.city .st h2{{margin:0;font:600 32px/1.16 var(--sc-font);letter-spacing:-.018em;text-wrap:balance;color:#fff}}.st h2 a{{color:#fff;text-decoration:none;display:-webkit-box;-webkit-box-orient:vertical;-webkit-line-clamp:3;overflow:hidden}}
.city .st-m{{margin:7px 0 0;font-size:15px;color:#fff;display:flex;flex-wrap:wrap;gap:0 10px;align-items:center}}.st .n-new{{background:#fff;color:var(--sc-navy)}}
.st-y{{display:flex;align-items:center;gap:18px;margin-top:18px}}.st-y p{{margin:0;display:flex;align-items:center;gap:12px;color:#fff}}.st-y b{{font:600 34px/1 var(--sc-font);letter-spacing:-.02em;white-space:nowrap}}.st-y span{{font-size:15px;line-height:1.35;max-width:19.5em;text-wrap:pretty}}.st-y .sc-btn{{flex:none;border-color:#fff}}
.ctl{{position:absolute;left:0;right:0;bottom:0;box-sizing:border-box;max-width:1120px;margin:0 auto;padding:0 20px 16px;display:flex;gap:14px;align-items:flex-start;pointer-events:none}}.ctl button{{pointer-events:auto;cursor:pointer;border:0;background:none;color:#fff;font:500 14.5px/1.3 var(--sc-font);padding:0}}
#bars{{flex:1;display:flex;gap:10px}}#bars button{{flex:1 1 0;min-width:0;min-height:44px;text-align:left;padding:10px 0 0;display:flex;flex-direction:column;gap:8px;opacity:.86}}#bars i{{display:block;height:4px;border-radius:4px;background:rgba(255,255,255,.38);overflow:hidden}}#bars i b{{display:block;height:100%;background:#fff;border-radius:4px;transform:scaleX(0);transform-origin:0 50%}}#bars button[aria-current=true]{{opacity:1;font-weight:600}}
.ctl > button{{flex:none;width:44px;height:44px;border-radius:50%;display:grid;place-items:center;background:rgba(8,20,38,.45) !important}}.ctl svg{{width:20px;height:20px;fill:none;stroke:#fff;stroke-width:2.2;stroke-linecap:round;stroke-linejoin:round}}#play .pa,#play.on .pl{{display:none}}#play.on .pa{{display:block}}#prev{{margin-right:-8px}}#play{{order:9}}
.egg{{position:absolute;left:50%;top:58px;transform:translateX(-50%);margin:0;background:#fff;color:var(--sc-ink);border-radius:14px;padding:9px 16px;font-size:15px;font-weight:600;box-shadow:0 4px 18px rgba(10,20,40,.3);z-index:5;width:max-content;max-width:calc(100% - 32px);box-sizing:border-box;text-align:center;animation:eggin .35s cubic-bezier(.2,.8,.2,1)}}.egg small{{display:block;font-weight:500;color:var(--sc-mute);font-size:13.5px}}
@keyframes eggin{{from{{opacity:0;transform:translate(-50%,-8px)}}}}
.city :focus-visible{{outline:3px solid #41b6e6;outline-offset:2px}}
.city[data-at=bears] .shade{{background:linear-gradient(rgba(8,20,38,.62),transparent 20%),linear-gradient(transparent 38%,rgba(8,20,38,.9) 78%)}}
@media (hover:hover){{.st h2 a:hover{{text-decoration:underline;text-underline-offset:4px;text-decoration-thickness:2px}}#bars button:hover{{opacity:1}}}}
@media (max-width:899px){{ #prev,#next{{display:none}} }}
@media (max-width:699px){{ .city{{height:clamp(440px,69svh,520px)}} .top{{padding:12px 16px 0}} .city h1{{font-size:19px;flex-basis:100%}} .city #hU{{display:none}} .city .day{{font-size:14.5px}} #cap{{right:16px;top:auto;bottom:calc(100% - var(--ct,50%) + 2px);font-size:13px;padding:5px 10px}}
  .st{{padding-bottom:58px}} .st-in{{padding:0 16px}} .city .st h2{{font-size:23px;line-height:1.2}} .city .st-k{{font-size:15px}} .st-y{{display:grid;grid-template-columns:minmax(0,1fr) auto;gap:6px 12px;margin-top:14px}} .st-y p{{display:contents}} .st-y b{{font-size:29px;grid-area:1/1}} .st-y .sc-btn{{grid-area:1/2}} .st-y span{{grid-area:2/1/auto/-1;max-width:none;font-size:14.5px}}
  .ctl{{padding:0 16px 6px;gap:10px}} #bars{{gap:5px}} #bars span{{display:none}} #bars button{{padding-top:20px}} .shade{{background:linear-gradient(rgba(8,20,38,.62),transparent 22%),linear-gradient(transparent 26%,rgba(8,20,38,.92) 64%)}} }}
@media (prefers-reduced-motion:reduce){{ .egg,#cap{{animation:none}} }}
</style>
</head>
<body>
{header('/')}
<main>
  <section class="city" id="city" aria-roledescription="carousel" aria-label="What’s new in Chicago">
    <div class="pic" id="pic"><div class="fit" id="fit"><img id="still" alt="Downtown Chicago seen from over the lake: Soldier Field, Grant Park, the towers of the Loop, the river and Navy Pier." width="3040" height="1600" fetchpriority="high"><div id="dim"></div><div id="hl"></div></div><canvas id="live" aria-hidden="true"></canvas><div class="fit" id="pins">{eg}</div></div>
    <script src="/shape/when.js"></script>
    <canvas id="flakes" aria-hidden="true"></canvas><div class="shade" aria-hidden="true"></div>
    <div id="trk"><!--st--><!--/st--></div>
    <div class="top"><h1>What’s new in Chicago</h1><p class="day"><span id="hD"></span><span id="hU" hidden></span></p></div>
    <p id="cap" hidden></p>
    <div class="ctl"><button type="button" id="prev" aria-label="Previous story"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M15 5l-7 7 7 7"/></svg></button><div id="bars"><!--bars--><!--/bars--></div><button type="button" id="next" aria-label="Next story"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M9 5l7 7-7 7"/></svg></button><button type="button" id="play" aria-label="Play"><svg viewBox="0 0 24 24" aria-hidden="true"><path class="pl" d="M8 5.5l11 6.500-11 6.500z" fill="#fff"/><path class="pa" d="M8.500 5.500v13M15.500 5.500v13"/></svg></button></div>
    <p class="egg" id="egg" role="status" hidden></p>
  </section>
  <main class="hub" role="presentation">
  <ul class="h-card r-l" id="new6" aria-label="Every subject"><!--rows--><!--/rows--></ul>
  <script src="/shape/today.js"></script><script src="/shape/live.js"></script><script src="/shape/home.js"></script>
  <div class="h-go n-go"><a class="sc-btn" href="/news/">All news</a><a class="sc-btn" href="/progress/decisions/">Full calendar</a></div>
  <section class="h-card n-adr" id="secA"><div><h2>Look up your address</h2><form class="h-addr" id="af"><div class="h-in"><input type="text" id="ain" aria-label="A Chicago address" placeholder="2150 N Milwaukee Ave" autocomplete="street-address" autocapitalize="words" enterkeyhint="search"><div class="sugg" id="asg" hidden></div></div><button class="sc-btn primary">Search</button></form><p class="h-msg" id="amsg" aria-live="polite"></p></div>
    <div class="h-ask"><a href="/wards/">Your alderperson</a><a href="/ballot/">Your ballot</a><a href="/lot/">Zoning and new buildings</a><a href="/grants/">Grants</a></div></section>
  <section class="h-sec"><h2>More from Shape Chicago</h2><div class="h-ex">{more}</div></section>
  <div data-ad="home"></div>
  </main>
</main>
<footer class="sc-foot" data-sc-foot>Not affiliated with the City of Chicago.</footer>
<script>
/* an address goes to its own page; it stays in this browser */
addEventListener("DOMContentLoaded", () => {{ const $ = i => document.getElementById(i), say = t => {{ $("amsg").textContent = t || ""; }}, go = (l, u) => {{ if (window.scSetAddr) scSetAddr(l); location.href = u || "/address/"; }};
  let hit = false, to = ""; const box = SCAddr.attach($("ain"), $("asg"), P => {{ hit = true; go(P.label, to); }}, say);
  const find = () => {{ say(""); hit = false; return box.pickText().then(() => {{ if (!hit && !$("amsg").textContent) say("We couldn’t find that street. Try a number and a street name."); }}); }};
  $("af").addEventListener("submit", e => {{ e.preventDefault(); to = ""; $("ain").value.trim() ? find() : $("ain").focus(); }});
  document.querySelectorAll(".h-ask a").forEach(a => a.addEventListener("click", e => {{ if (!$("ain").value.trim()) return; e.preventDefault(); to = a.getAttribute("href") === "/wards/" ? "" : a.getAttribute("href"); find(); }})); }});
</script>
</body>
</html>
""".replace('<main class="hub" role="presentation">', '<div class="hub hub-in">').replace('  </main>\n</main>', '  </div>\n</main>')

if __name__ == '__main__':
    if sys.argv[1:] == ['share']: open(P('tools', 'site', 'share-budget.html'), 'w', encoding='utf-8').write(share()); sys.exit()
    for d, h in (('2027-budget', budget()), ('address', address()), ('simulators', simulators()), ('', home())):
        os.makedirs(P(d) if d else ROOT, exist_ok=True); open(P(d, 'index.html') if d else P('index.html'), 'w', encoding='utf-8').write(h)
    home_cards(); print('home, budget, address and tools pages written; now run tools/progress/build.py (it writes the numbers and dates the home page shows)')
